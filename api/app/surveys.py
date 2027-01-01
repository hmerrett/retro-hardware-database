"""Surveys: a machine's report of itself, filed against it (MANUAL §23; ADR-0043).

A survey program on the machine tests it and writes a report; an agent beside it sends
the report here. Everything the report says the machine has is a *finding*, and every
finding gets one of three answers: left out, part of the machine (written into the
machine's own record or its motherboard's), or a part of its own (a tagged part fitted
in the machine). The machine itself is one the register has, or a new one.

Most answers are the register's own. What it keeps on a machine's record -- the
processor, the memory, the BIOS, the chipset, the floppy drives -- is always part of
the machine; a hard disk is a part or nothing, because the drives rule says so; a disk
or a card the register has met before is recognised. The rest are asked once, at the
machine or on the survey's page, and remembered: by serial number or address for a
thing that has one, wherever it turns up, and otherwise in the machine it was found in.

Nothing new is made without an answer, nothing recorded is overwritten, and a survey
that cannot be sure which machine it is about does nothing and waits.
"""

from __future__ import annotations

import contextlib
import json
import os
import re
import secrets
import textwrap
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field
from datetime import UTC, datetime
from typing import NamedTuple, TypedDict, cast

from sqlalchemy import and_, or_
from sqlalchemy.orm import Session

from . import (
    drivedb,
    edid,
    entry,
    filesdb,
    locations,
    machinedb,
    machines,
    pciids,
    pnpids,
    printing,
    ramdb,
    romreads,
    romtext,
    settings,
    specdb,
    surveyreport,
    tree,
    vgachips,
)
from .common import to_dict
from .history import SURVEY_ENTRY, add_log
from .ids import exact_tag, next_asset_id
from .models import (
    Computer,
    FileAsset,
    Location,
    LogEntry,
    Part,
    PartPort,
    StoredFile,
    Survey,
    SurveyAnswer,
    SurveySeen,
    SurveyVerdict,
    Thing,
)

# The three answers, as the register stores them.
PART, MACHINE, OUT = "part", "machine", "out"

# What a survey can be waiting for.
FOR_MACHINE, FOR_ANSWER = "machine", "answer"

# How the machine was found.
TYPED, NEW, RECOGNISED, FILED = "typed", "new", "recognised", "filed"

# B at the machine (ADR-0052): a motherboard on its own that the register does not
# have yet, which the report says as `TAG=NEW BOARD`. It stands for the board until
# the board is made.
NEW_BOARD = "new board"


def _now() -> datetime:
    return datetime.now(UTC).replace(tzinfo=None)


# --- the agents --------------------------------------------------------------------


class Agent(NamedTuple):
    """A survey agent, as the environment names it: `name:key`, and a print agent's
    name after them where the labels of the tags its surveys make are printed."""

    name: str
    key: str
    printer: str


def agents() -> dict[str, Agent]:
    """`RHDB_SURVEY_AGENTS=name:key[:printer],...`, read on every call for the reason
    the print agents are: a value read once is one that lies after it is changed."""
    out: dict[str, Agent] = {}
    for item in os.getenv("RHDB_SURVEY_AGENTS", "").split(","):
        bits = [b.strip() for b in item.split(":")]
        if len(bits) < 2 or not bits[0] or not bits[1]:
            continue
        out[bits[0]] = Agent(bits[0], bits[1], bits[2] if len(bits) > 2 else "")
    return out


def agent_for(key: str) -> Agent | None:
    """The agent a key belongs to, compared in constant time against every one."""
    found = None
    for agent in agents().values():
        if secrets.compare_digest(agent.key, key):
            found = agent
    return found


# --- what a report says, in the register's words ----------------------------------------

# What a BIOS writes where it has nothing to say. A survey that copied one of these into
# a serial number would make every machine of that board the same machine.
PLACEHOLDERS = frozenset(
    {
        "to be filled by o.e.m.",
        "to be filled by oem",
        "system product name",
        "system manufacturer",
        "system serial number",
        "system version",
        "base board serial number",
        "chassis serial number",
        "default string",
        "not specified",
        "not applicable",
        "none",
        "n/a",
        "na",
        "oem",
        "o.e.m.",
        "x",
        "-",
        "0123456789",
        "123456789",
        "1234567890",
        "xxxxxxxx",
    }
)


def said(value: str | None) -> str:
    """What a BIOS said, or "" where what it said is a placeholder or nothing."""
    text = " ".join((value or "").split())
    if not text or text.lower() in PLACEHOLDERS or set(text) <= set("0 F"):
        return ""
    # What a survey program prints for bytes that are not text: an interface with no
    # disk on it reads as noise, and noise is not a serial number.
    if set(text) <= set("? "):
        return ""
    return text


def _disk_model(keys: Mapping[str, str], thing: str) -> str:
    """What a disk or a drive calls itself, or "" where that is only the question marks
    a survey program prints for bytes that are not text."""
    text = keys.get(f"{thing}_MODEL", "").strip()
    return "" if set(text) <= set("? ") else text


def _int(value: str | None) -> int | None:
    text = (value or "").strip()
    return int(text) if text.isdigit() else None


# CPUID's vendor strings, as the maker a person would write.
_CPU_MAKERS = {
    "GENUINEINTEL": "Intel",
    "AUTHENTICAMD": "AMD",
    "CYRIXINSTEAD": "Cyrix",
    "CENTAURHAULS": "IDT",
    "NEXGENDRIVEN": "NexGen",
    "UMCUMCUMC": "UMC",
    "RISERISERISE": "Rise",
    "GENUINETMX86": "Transmeta",
    "SIS SIS SIS": "SiS",
}

# The speeds chips were sold at. A measured speed close to one of these is that one:
# a 486DX2-66 runs at 66.67 MHz and is never called a 486DX2-67.
_NOMINAL_MHZ = (
    4.77,
    6,
    7.16,
    8,
    10,
    12,
    16,
    20,
    25,
    33,
    40,
    50,
    60,
    66,
    75,
    80,
    90,
    100,
    120,
    133,
    150,
    166,
    180,
    200,
    233,
    266,
    300,
    333,
    350,
    366,
    400,
    433,
    450,
    466,
    500,
    533,
    550,
    600,
)


def _mhz(khz: int) -> str:
    measured = khz / 1000
    near = min(_NOMINAL_MHZ, key=lambda n: abs(n - measured))
    value = near if abs(near - measured) <= max(0.04 * near, 0.5) else round(measured)
    return f"{value:g}"


# What CPUID's family and model call a chip, by its maker: the chips a register of old
# machines meets. A survey program says only the family (tinydiag's PENTIUM is anything
# of the Pentium's generation, an AMD K6-2 included), so the model is what tells them
# apart. One the table does not know is called by the family the program said.
_CPU_MODELS: dict[tuple[str, int], dict[int, str]] = {
    ("Intel", 4): {
        0: "486DX",
        1: "486DX",
        2: "486SX",
        3: "486DX2",
        4: "486SL",
        5: "486SX2",
        7: "486DX2",
        8: "486DX4",
        9: "486DX4",
    },
    ("Intel", 5): {
        1: "Pentium",
        2: "Pentium",
        3: "Pentium OverDrive",
        4: "Pentium MMX",
        7: "Pentium",
        8: "Pentium MMX",
    },
    ("Intel", 6): {
        1: "Pentium Pro",
        3: "Pentium II",
        5: "Pentium II",
        6: "Celeron",
        7: "Pentium III",
        8: "Pentium III",
        9: "Pentium M",
        10: "Pentium III",
        11: "Pentium III",
        13: "Pentium M",
    },
    ("AMD", 4): {3: "486DX2", 7: "486DX2", 8: "486DX4", 9: "486DX4", 14: "5x86", 15: "5x86"},
    ("AMD", 5): {0: "K5", 1: "K5", 2: "K5", 3: "K5", 6: "K6", 7: "K6", 8: "K6-2", 9: "K6-III"},
    ("AMD", 6): {1: "Athlon", 2: "Athlon", 3: "Duron", 4: "Athlon", 6: "Athlon XP", 7: "Duron"},
    ("Cyrix", 4): {4: "MediaGX", 9: "5x86"},
    ("Cyrix", 5): {2: "6x86", 4: "MediaGX"},
    ("Cyrix", 6): {0: "6x86MX"},
    ("IDT", 5): {4: "WinChip C6", 8: "WinChip 2", 9: "WinChip 3"},
    ("UMC", 4): {1: "U5D", 2: "U5S"},
    ("NexGen", 5): {0: "Nx586"},
    ("Rise", 5): {0: "mP6", 2: "mP6"},
}

# A family as the program says it, as the CPU box would write it.
_CPU_FAMILIES = {"PENTIUM": "Pentium"}


def _chip(chip: str, maker: str, signature: str) -> str:
    """Which chip it is: from CPUID's family and model where the table knows them,
    otherwise the family the survey program said."""
    sig = signature.strip()
    if len(sig) == 4 and all(c in "0123456789ABCDEFabcdef" for c in sig):
        value = int(sig, 16)
        family, model = (value >> 8) & 0xF, (value >> 4) & 0xF
        named = _CPU_MODELS.get((maker, family), {}).get(model)
        if named:
            return named
    return _CPU_FAMILIES.get(chip.upper(), chip)


def cpu_line(keys: Mapping[str, str]) -> str:
    """The processor the way the CPU box asks for it: maker, model and speed, as
    `Intel 486DX2-66`. A chip that answers CPUID is named by what it answers; one too
    old to say who made it is written without a maker, and the speed is the one
    measured."""
    chip = keys.get("CPU", "").strip()
    if not chip:
        return ""
    vendor = keys.get("CPUVENDOR", "").strip()
    maker = _CPU_MAKERS.get(vendor.replace(" ", "").upper(), "")
    if not maker and vendor and vendor.isalpha() and len(vendor) <= 12:
        maker = vendor
    khz = _int(keys.get("CPUKHZ"))
    line = f"{maker} {_chip(chip, maker, keys.get('CPUSIG', ''))}".strip()
    return f"{line}-{_mhz(khz)}" if khz else line


def memory_kb(keys: Mapping[str, str]) -> int | None:
    """The memory the BIOS counts: the conventional memory and the memory above 1 MiB,
    added up. The 384 KiB between them is in neither -- a chipset may move it above
    1 MiB, shadow the ROMs with it, or lose it -- so where there is anything above 1 MiB
    the total is rounded up to whole MiB (MANUAL §23, "Part of the machine")."""
    base, extended = _int(keys.get("RAMKB")), _int(keys.get("EXTKB"))
    if base is None and extended is None:
        return None
    total = (base or 0) + (extended or 0)
    if extended:
        total = -(-total // 1024) * 1024
    return total or None


# How a survey program found the memory above 1 MiB (EXTKB_FROM), in words for the
# survey's page. A word not here is not repeated: the figures are shown without it, as
# an older program's are.
_EXTKB_FROM = {
    "E801H": "INT 15h E801h",
    "88H": "INT 15h 88h",
    "CMOS": "the CMOS",
    "XMS": "the XMS driver",
}


def memory_worked_out(keys: Mapping[str, str]) -> str:
    """The memory total with the two figures it came from, for the survey's page:
    `16 MiB: 639 KiB below 1 MiB and 15220 KiB above it (INT 15h E801h)`. The total
    alone where there is no figure above 1 MiB to add (an XT's), and "" where the
    report gives no memory at all."""
    kb = memory_kb(keys)
    if kb is None:
        return ""
    base, extended = _int(keys.get("RAMKB")), _int(keys.get("EXTKB"))
    if extended is None:
        return entry.fmt_kb(kb)
    above = "nothing above" if extended == 0 else f"{extended} KiB above"
    said = (
        f"{entry.fmt_kb(kb)}: {above} 1 MiB"
        if base is None
        else f"{entry.fmt_kb(kb)}: {base} KiB below 1 MiB and {above} it"
    )
    source = _EXTKB_FROM.get(keys.get("EXTKB_FROM", "").strip().upper(), "")
    return f"{said} ({source})" if source else said


# How far a TopBench score reaches: the INT column it is kept in, which a typed one is
# held to by the form and the API alike (forms._REACH, schemas.Score).
_TOPBENCH_REACH = 2**31


def topbench(keys: Mapping[str, str]) -> int | None:
    """The score TopBench gave, where the survey program ran it (MANUAL §5, "About
    TopBench"), or None for anything the TopBench box would refuse, which is ignored.
    Read as the form reads one -- the digits int() reads, and no more of them than the
    column holds -- because str.isdigit() alone says yes to a superscript two, which a
    code page 437 report can carry and int() refuses."""
    text = keys.get("TOPBENCH", "").strip()
    if not (text.isascii() and text.isdigit()) or len(text) > len(str(_TOPBENCH_REACH)):
        return None
    score = int(text)
    return score if score < _TOPBENCH_REACH else None


# A floppy drive as a BIOS reports it, as the drives table holds it.
_FLOPPIES = {
    "160K": ('5.25"', "160K"),
    "180K": ('5.25"', "180K"),
    "320K": ('5.25"', "320K"),
    "360K": ('5.25"', "360K"),
    "1.2M": ('5.25"', "1.2MB"),
    "720K": ('3.5"', "720K"),
    "1.44M": ('3.5"', "1.44MB"),
    "2.88M": ('3.5"', "2.88MB"),
}


def _drive(kind: str, form: str = "", size: str = "", model: str = "") -> drivedb.Drive:
    return drivedb.Drive(
        count=1,
        kind=kind,
        form_factor=form,
        size=size,
        media="",
        speed="",
        model=model,
        colour="",
        yellowing="",
    )


def _numbers(keys: Mapping[str, str], prefix: str) -> list[int]:
    """The numbers a report gives things of one kind: DISK1, DISK2, PCI3..."""
    pattern = re.compile(rf"^{prefix}(\d+)(?:_|$)")
    return sorted({int(m.group(1)) for k in keys if (m := pattern.match(k))})


# The drives a survey asks about (ADR-0048): a floppy drive, as the BIOS has it, and a
# CD-ROM drive and a CompactFlash card, as the survey program's IDENTIFY sees them.
# What each is called; the rows of a machine's Drives that stand for one, the first
# being the kind a new row is written as; and the Kind a part of it has, in the part
# form's words, so that a survey's part and a typed one are described alike.
FLOPPY, OPTICAL, CARD = "floppy", "optical", "CF"
_DRIVE_TYPES = {"ATAPI": OPTICAL, "CFA": CARD}
_DRIVE_WORDS = {FLOPPY: "floppy drive", OPTICAL: "CD-ROM drive", CARD: "CompactFlash card"}
_DRIVE_ROWS = {FLOPPY: ("floppy", "Gotek"), OPTICAL: ("optical",), CARD: ("CF", "SD")}
_DRIVE_PARTS = {FLOPPY: entry.FLOPPY_KIND, OPTICAL: entry.OPTICAL_KIND, CARD: entry.CARD_KIND}


def _floppy(keys: Mapping[str, str], n: int) -> tuple[str, str]:
    """Floppy drive n as the BIOS has it, as (bay, size) in the drives table's words:
    ('3.5"', '1.44MB'), or ("", what it said) for a size the table does not know."""
    said_as = keys.get(f"FLOPPY{n}", "").strip()
    folded = said_as.upper().replace("MB", "M").replace("KB", "K")
    return _FLOPPIES.get(folded, ("", said_as))


def _drive_of(keys: Mapping[str, str], f: Finding) -> tuple[str, str, str]:
    """A drive found, as (kind, bay, size): a floppy drive's bay and size, and only the
    kind of a CD-ROM drive or a CompactFlash card."""
    thing = f["thing"]
    if thing.startswith("FLOPPY"):
        bay, size = _floppy(keys, int(thing.removeprefix("FLOPPY")))
        return FLOPPY, bay, size
    return _DRIVE_TYPES.get(keys.get(f"{thing}_TYPE", "").strip().upper(), ""), "", ""


def _drive_specs(keys: Mapping[str, str], f: Finding) -> str:
    """A drive part's specification, as the part form asks it of that kind of drive:
    a floppy drive's disk and size, a CD-ROM drive's interface, a card's capacity and
    geometry. A floppy drive's ribbon is not asked: the BIOS cannot tell a 34-pin
    drive from a laptop's 26-pin one."""
    kind, bay, size = _drive_of(keys, f)
    pairs = [("Kind", _DRIVE_PARTS.get(kind, ""))]
    if kind == FLOPPY:
        pairs += [("Media", bay), ("Size", size)]
    elif kind == OPTICAL:
        pairs += [("Interface", "IDE"), ("Protocol", "ATAPI")]
    elif kind == CARD:
        n = f["thing"].removeprefix("DISK")
        pairs += [("Interface", "CF"), ("Protocol", "ATA")]
        if (kb := _int(keys.get(f"DISK{n}_KB"))) is not None:
            pairs.append(("Capacity", entry.fmt_kb(kb)))
        pairs.append(("CHS", keys.get(f"DISK{n}_CHS", "").strip()))
    return entry.build_specs([(k, v) for k, v in pairs if v])


def _row_fits(row: drivedb.Drive, kind: str, size: str) -> bool:
    """Whether a row of a machine's Drives stands for a drive of this kind: a floppy
    drive's or a Gotek's of the same size, or of none recorded."""
    if row["kind"] not in _DRIVE_ROWS.get(kind, ()):
        return False
    return kind != FLOPPY or not row["size"] or row["size"] == size


def _part_fits(part: Part, kind: str, bay: str, size: str, serial: str) -> bool:
    """Whether a drive part fitted in a machine is the drive found: the same Kind, the
    same size and disk for a floppy drive where it has them, and never a part whose
    serial number says it is another."""
    specs = {k.lower(): v for k, v in entry.parse_specs(part.specs or "")}
    if part.type != "storage" or specs.get("kind") != _DRIVE_PARTS.get(kind):
        return False
    if part.serial and serial and part.serial != serial:
        return False
    if kind == FLOPPY:
        if specs.get("size") and size and specs["size"] != size:
            return False
        if specs.get("media") and bay and specs["media"] != bay:
            return False
    return True


class _Kept:
    """What a machine already records of its drives (ADR-0048): each row of its Drives
    as many times as it counts, and the parts fitted in it, for the drives a survey
    finds to be taken for, one each, so that nothing is recorded twice."""

    def __init__(self, db: Session, t: tree.Tree, machine: str | None) -> None:
        self.rows: list[drivedb.Drive] = []
        self.parts: list[Part] = []
        computer = db.get(Computer, machine) if machine else None
        if not isinstance(computer, Computer) or machine is None:
            return
        for row in drivedb.read(db, computer):
            self.rows += [row] * max(row["count"], 1)
        for tag in t.within(machine):
            found = db.get(Thing, tag)
            if isinstance(found, Part) and found.type == "storage" and not found.disposed:
                self.parts.append(found)

    def take(self, keys: Mapping[str, str], f: Finding, answer: str | None, part: str) -> None:
        """What an answer already given to a drive stands for: its part, or a row."""
        kind, _bay, size = _drive_of(keys, f)
        if answer == PART and part:
            self.parts = [p for p in self.parts if p.asset_id.upper() != part.upper()]
        elif answer == MACHINE:
            spent = next((i for i, row in enumerate(self.rows) if _row_fits(row, kind, size)), None)
            if spent is not None:
                del self.rows[spent]

    def claim(self, keys: Mapping[str, str], f: Finding) -> tuple[str, str | None] | None:
        """The answer what the machine records gives a drive: a fitted part of its
        kind, or a row of its kind; None when nothing recorded stands for it."""
        kind, bay, size = _drive_of(keys, f)
        for i, part in enumerate(self.parts):
            if _part_fits(part, kind, bay, size, f["identifier"]):
                del self.parts[i]
                return PART, part.asset_id.upper()
        for i, row in enumerate(self.rows):
            if _row_fits(row, kind, size):
                del self.rows[i]
                return MACHINE, None
        return None


def _rows_to_add(
    db: Session, computer: Computer, keys: Mapping[str, str], found: list[Finding]
) -> list[drivedb.Drive]:
    """The rows to write for the drives answered as part of the machine: one for each
    that no row already stands for. A floppy drive's row has its bay and size, the
    others' their model, and a card's its capacity."""
    rows: list[drivedb.Drive] = []
    for row in drivedb.read(db, computer):
        rows += [row] * max(row["count"], 1)
    out: list[drivedb.Drive] = []
    for f in found:
        if f["kind"] != "drive" or f["answer"] != MACHINE:
            continue
        kind, bay, size = _drive_of(keys, f)
        spent = next((i for i, row in enumerate(rows) if _row_fits(row, kind, size)), None)
        if spent is not None:
            del rows[spent]
            continue
        if kind == FLOPPY:
            out.append(_drive("floppy", bay, size))
        elif kind in _DRIVE_ROWS:
            model = _disk_model(keys, f["thing"])
            kb = _int(keys.get(f"{f['thing']}_KB")) if kind == CARD else None
            out.append(
                _drive(_DRIVE_ROWS[kind][0], size=entry.fmt_kb(kb) if kb else "", model=model)
            )
    return out


def _roms(keys: Mapping[str, str]) -> list[tuple[int, str, int, str]]:
    """Each ROM a report copied, as (n, segment, size, filename)."""
    out = []
    for n in _numbers(keys, "ROM"):
        bits = keys.get(f"ROM{n}", "").split()
        if len(bits) >= 3 and bits[1].isdigit():
            out.append((n, bits[0].upper(), int(bits[1]), bits[2]))
    return out


# The top of the first megabyte, where the system BIOS ends.
_TOP = 0x100000


def _is_bios(segment: str, size: int) -> bool:
    """The system BIOS: the ROM that runs to the top of the first megabyte. An XT's
    starts at F000; a later board's is bigger and starts lower, at E000 or E800, where
    the survey program copied it from. An option ROM never reaches the top."""
    try:
        start = int(segment, 16) * 16
    except ValueError:
        return False
    return start + size >= _TOP


def nic_pci(keys: Mapping[str, str]) -> tuple[int, str, str, str] | None:
    """The network card on the PCI bus that the survey ran through, as (n, vendor,
    device, class): the first one, when a packet driver ran a card at all. The survey
    program counts it as the network card rather than a card of its own (tinydiag's
    docs/survey.md), and so does the register."""
    if not mac(keys.get("NIC_MAC", "")):
        return None
    for n in _numbers(keys, "PCI"):
        vendor, device, cls = pciids.split(keys.get(f"PCI{n}", ""))
        if vendor and device and cls.startswith("02"):
            return n, vendor, device, cls
    return None


# The computer makers who wrote the BIOS in their own machines, as the BIOS's copy
# (`romtext.bios`) or the survey program's BIOSVENDOR names them, and as the register
# writes them. Such a BIOS says who made the board it is on and, unless a badge says
# otherwise, the machine (ADR-0047). The BIOS houses (AMI, Award, Phoenix and the
# rest) wrote BIOSes for everybody's boards, and name nobody.
_BIOS_MAKERS = {
    "compaq": "Compaq",
    "ibm": "IBM",
    "amstrad": "Amstrad",
    "olivetti": "Olivetti",
    "tandy": "Tandy",
    "zenith": "Zenith Data Systems",
    "toshiba": "Toshiba",
    "commodore": "Commodore",
}


def _bios_text(keys: Mapping[str, str], texts: Mapping[str, list[str]]) -> list[str]:
    """The words in the copy of the system BIOS, the ROM that reaches the top of the
    first megabyte; none when no copy came."""
    return [
        line
        for _, segment, size, _ in _roms(keys)
        if _is_bios(segment, size)
        for line in texts.get(segment, [])
    ]


def bios_maker(keys: Mapping[str, str], texts: Mapping[str, list[str]]) -> str:
    """Who made the board, and nearly always the machine, as its BIOS says (ADR-0047):
    the computer maker that wrote it, or the one whose name is in a BIOS somebody else
    wrote. Who wrote it is read from its copy where one came, which knows the BIOS
    houses first (so a clone carrying COMPAQ is Phoenix's), and from the survey
    program's reading only where none did. "" for a BIOS house's."""
    words = _bios_text(keys, texts)
    wrote = romtext.bios(words)[0] or keys.get("BIOSVENDOR", "").strip()
    return _BIOS_MAKERS.get(wrote.casefold(), "") or romtext.oem(words)


def _board_name(keys: Mapping[str, str], texts: Mapping[str, list[str]]) -> str:
    """The motherboard as a later PC's SMBIOS tables name it, its maker and model where
    both are there and neither is a placeholder; otherwise the computer maker whose BIOS
    is on it (ADR-0047); "" for a board nothing names."""
    maker, model = said(keys.get("BOARD_MAKER")), said(keys.get("BOARD_MODEL"))
    if maker and model:
        return f"{maker} {model}"
    return bios_maker(keys, texts)


def _display(keys: Mapping[str, str]) -> tuple[str, str] | None:
    """The video card on the PCI bus, as (vendor, device): the first display device."""
    for n in _numbers(keys, "PCI"):
        vendor, device, cls = pciids.split(keys.get(f"PCI{n}", ""))
        if vendor and device and cls.startswith("03"):
            return vendor, device
    return None


def rom_texts(keys: Mapping[str, str], roms: Mapping[str, bytes]) -> dict[str, list[str]]:
    """The text in each ROM a report or a question names, by segment, from the copies
    that came with it. A ROM that did not come has no text."""
    by_name = {name.upper(): data for name, data in roms.items()}
    out: dict[str, list[str]] = {}
    for _n, segment, _size, filename in _roms(keys):
        data = by_name.get(filename.replace("\\", "/").rsplit("/", 1)[-1].upper(), b"")
        if data:
            out[segment] = romtext.strings(data)
    return out


def _boot_rom(keys: Mapping[str, str], texts: Mapping[str, list[str]]) -> str:
    """The segment of the network card's boot ROM, where the survey program could not
    tell and the ROM's own text can: in a machine whose card a packet driver ran, the
    one ROM, and only one, that says it starts a machine from the network (ADR-0044).
    netboot's ROM carries neither a PCI class nor a Plug and Play type to know it by."""
    if keys.get("NIC_ROM", "").strip() or not mac(keys.get("NIC_MAC", "")):
        return ""
    found = [
        segment
        for _n, segment, size, _filename in _roms(keys)
        if not _is_bios(segment, size) and romtext.boot_rom(texts.get(segment, []))
    ]
    return found[0] if len(found) == 1 else ""


# --- findings --------------------------------------------------------------------------


class Finding(TypedDict):
    """One thing a survey found, and the answer it was given.

    `thing` is the report's own name for it (DISK1, NIC, VIDEO, PCI3, ROM2, PORTS,
    CPU). A thing that can say which one it is has `id_kind` and `identifier` (a disk's
    serial number, a card's address); one that cannot has `signature`, what it says it
    is, and `nth`, which of the same in the machine it is. `fits` is which of the three
    answers it may have, and `ptype` the type of a part made of it."""

    thing: str
    kind: str
    name: str
    id_kind: str
    identifier: str
    signature: str
    nth: int
    fits: list[str]
    answer: str | None
    part: str | None
    bench: bool
    segment: str
    ptype: str


def _finding(
    thing: str,
    kind: str,
    name: str,
    fits: list[str],
    *,
    id_kind: str = "",
    identifier: str = "",
    signature: str = "",
    segment: str = "",
    ptype: str = "",
) -> Finding:
    answer = MACHINE if fits == [MACHINE] else None
    return Finding(
        thing=thing,
        kind=kind,
        name=name,
        id_kind=id_kind,
        identifier=identifier,
        signature=signature,
        nth=0,
        fits=fits,
        answer=answer,
        part=None,
        bench=False,
        segment=segment,
        ptype=ptype,
    )


ALL = [PART, MACHINE, OUT]
PART_OR_OUT = [PART, OUT]


def mac(value: str) -> str:
    """An Ethernet address in the one spelling the register keeps: six pairs of hex
    digits in capitals, between colons."""
    digits = re.sub(r"[^0-9A-Fa-f]", "", value or "")
    if len(digits) != 12:
        return ""
    return ":".join(digits[i : i + 2] for i in range(0, 12, 2)).upper()


# What a Sound Blaster's DSP version says it is, by its major number. A clone answers
# with the version of the card it copies.
_SOUND_BLASTERS = {1: "Sound Blaster", 2: "Sound Blaster 2.0", 3: "Sound Blaster Pro"}


def _sound_blaster(dsp: str) -> str:
    major = _int(dsp.partition(".")[0])
    if major is None:
        return "Sound Blaster"
    return _SOUND_BLASTERS.get(major, "Sound Blaster 16")


def _before_386(keys: Mapping[str, str]) -> bool:
    """Whether the processor is one whose expanded memory can only be a card's: on a 386
    or later it is EMM386's, made by the processor (ADR-0050)."""
    cpu = keys.get("CPU", "").strip().upper()
    return cpu.startswith(("808", "8018", "V2", "V3")) or cpu == "80286"


def vga_chip(keys: Mapping[str, str]) -> tuple[str, str]:
    """(maker, chip) for the VGA chip the survey program named by its registers, which
    it reads only where no video card is on the PCI bus: ("", "") for none."""
    if _display(keys) is not None:
        return "", ""
    return vgachips.name(keys.get("VIDEO_CHIP", ""))


class PnpCard(NamedTuple):
    """A Plug and Play ISA card as the survey program read it (ADR-0051)."""

    n: int
    code: str  # its ID, CTL0045
    serial: str  # 1A2B3C4D, or "" where it gives one that says nothing
    own: str  # its own name, Creative SB AWE64 PnP
    ports: frozenset[str]  # the first port of each device switched on, 220


_PNP_ID = re.compile(r"^[A-Z]{3}[0-9A-F]{4}$")

# What kind of card a Plug and Play card's own name says it is, by its words.
_PNP_KINDS = (
    ("network", re.compile(r"\b(ethernet|etherlink|network|lan|ne ?2000|token.ring|arcnet)\b")),
    (
        "sound",
        re.compile(
            r"\b(sound|audio|blaster|sb|awe\d*|wave\w*|music|midi|ultrasound|opl\d*"
            r"|synth\w*|codec|vibra\w*)\b"
        ),
    ),
    ("video", re.compile(r"\b(vga|video|graphics)\b")),
    ("io", re.compile(r"\b(scsi|e?ide|floppy|controller)\b")),
)


def _port(text: str) -> str:
    """A port as the register writes one, in hex with no leading zeros: 220."""
    try:
        value = int(text, 16)
    except ValueError:
        return ""
    return f"{value:X}" if 0 < value < 0x10000 else ""


def pnp_cards(keys: Mapping[str, str]) -> list[PnpCard]:
    """Each Plug and Play card a report names (PNP1=CTL0045 1A2B3C4D). A serial number
    of FFFFFFFF or 0, which many cards give, says nothing."""
    out = []
    for n in _numbers(keys, "PNP"):
        words = keys.get(f"PNP{n}", "").upper().split()
        if not words or not _PNP_ID.match(words[0]):
            continue
        serial = words[1] if len(words) > 1 and re.fullmatch(r"[0-9A-F]{8}", words[1]) else ""
        ports = frozenset(filter(None, (_port(w) for w in keys.get(f"PNP{n}_IO", "").split())))
        own = " ".join(keys.get(f"PNP{n}_ANSI", "").split())[:64]
        out.append(
            PnpCard(n, words[0], "" if serial in ("FFFFFFFF", "00000000") else serial, own, ports)
        )
    return out


def _pnp_made(card: PnpCard) -> tuple[str, str]:
    """(maker, model) for a Plug and Play card: its maker by its code, and its own name
    without the maker's word it starts with. No model where it gave no name."""
    made_by = pnpids.maker(card.code)
    return made_by, pnpids.model(card.own, made_by) if card.own else ""


def _pnp_type(card: PnpCard) -> str:
    words = card.own.lower()
    return next((ptype for ptype, said_so in _PNP_KINDS if said_so.search(words)), "other")


def pnp_nic(keys: Mapping[str, str]) -> PnpCard | None:
    """The Plug and Play card that is the network card the survey ran through: where
    that card is not on the PCI bus and exactly one Plug and Play card says it is a
    network card (ADR-0051)."""
    if not mac(keys.get("NIC_MAC", "")) or nic_pci(keys) is not None:
        return None
    named = [c for c in pnp_cards(keys) if _pnp_type(c) == "network"]
    return named[0] if len(named) == 1 else None


def folded(keys: Mapping[str, str]) -> dict[str, str]:
    """What the survey program found twice, as {thing: the thing it is}: a Sound
    Blaster, an AdLib, an UltraSound or an MPU-401 at a Plug and Play card's own port
    is that card, a Sound Blaster 16's MPU-401 is the Sound Blaster's, and the Plug and
    Play card that is the network card is the network card (ADR-0051). Each is one
    finding, and the machine is told which so that it asks once."""
    cards = pnp_cards(keys)

    def card_at(port: str) -> str:
        return next((f"PNP{c.n}" for c in cards if port and port in c.ports), "")

    out: dict[str, str] = {}
    sound = keys.get("SOUND", "").strip()
    base, _, dsp = sound.partition(" ")
    for thing, port in (
        ("SOUND", _port(base) if sound else ""),
        ("ADLIB", _port(keys.get("ADLIB", "").strip())),
        ("GUS", _port(keys.get("GUS", "").strip().partition(" ")[0])),
        ("MPU", _port(keys.get("MPU", "").strip())),
    ):
        if at := card_at(port):
            out[thing] = at
    sixteen = sound and (_int(dsp.partition(".")[0]) or 0) >= 4
    if _port(keys.get("MPU", "").strip()) and "MPU" not in out and sixteen:
        out["MPU"] = "SOUND"
    if (plug := pnp_nic(keys)) is not None:
        out[f"PNP{plug.n}"] = "NIC"
    return out


def edid_text(keys: Mapping[str, str]) -> str:
    """The monitor's EDID as the report carries it: 128 bytes in hex, 32 to a line
    (EDID1= to EDID4=) so that each line fits the machine's screen."""
    return "".join(keys.get(f"EDID{n}", "") for n in _numbers(keys, "EDID"))


def _monitor_made(m: edid.Monitor) -> tuple[str, str]:
    """(maker, model) for a monitor: its maker by its code, and its own name without the
    maker's word it starts with. No model where it gave no name."""
    made_by = pnpids.maker(m.code)
    return made_by, pnpids.model(m.name, made_by) if m.name else ""


def findings(
    keys: Mapping[str, str], texts: Mapping[str, list[str]] | None = None
) -> list[Finding]:
    """Everything a report says the machine has, in the register's terms. `texts` is
    the text in its ROMs, by segment, where they came with it: a network boot ROM the
    survey program could not place is known by what it says."""
    out: list[Finding] = []
    roms = _roms(keys)

    def machine_thing(thing: str, name: str) -> None:
        out.append(_finding(thing, MACHINE, name, [MACHINE]))

    if cpu := cpu_line(keys):
        machine_thing("CPU", cpu)
    fpu = keys.get("FPU", "").strip()
    if fpu and fpu.upper() not in ("NONE", "NO", "0", "ABSENT"):
        machine_thing("FPU", fpu)
    if (kb := memory_kb(keys)) is not None:
        machine_thing("MEMORY", entry.fmt_kb(kb))
    if keys.get("OS", "").strip():
        machine_thing("OS", keys["OS"].strip())
    if keys.get("BIOSVENDOR", "").strip() or keys.get("BIOSDATE", "").strip():
        machine_thing(
            "BIOS", " ".join(filter(None, (keys.get("BIOSVENDOR"), keys.get("BIOSDATE"))))
        )
    if any(said(keys.get(k)) for k in ("SYSTEM_MAKER", "SYSTEM_MODEL", "SYSTEM_SERIAL")):
        machine_thing(
            "SYSTEM",
            " ".join(
                filter(None, (said(keys.get("SYSTEM_MAKER")), said(keys.get("SYSTEM_MODEL"))))
            ),
        )

    # The PCI bus: the chipset's bridges are the board's, and say which chipset it is.
    pci = []
    for n in _numbers(keys, "PCI"):
        vendor, device, cls = pciids.split(keys.get(f"PCI{n}", ""))
        if vendor and device:
            pci.append((n, vendor, device, cls))
    bridges = [(v, d) for _, v, d, c in pci if pciids.is_chipset(c)]
    chip_vendors = {v for v, _ in bridges}
    if bridges:
        names = [pciids.chipset(v, d) for v, d in bridges]
        machine_thing("CHIPSET", next((n for n in names if n), pciids.name(*bridges[0])))

    # The motherboard, which every PC has and which its BIOS, its chipset and a later
    # PC's SMBIOS tables speak for. It is a part of its own or left out; whether the
    # machine has one on record already is the register's to say (ADR-0045).
    if (
        keys.get("BIOSVENDOR", "").strip()
        or keys.get("BIOSDATE", "").strip()
        or bridges
        or any(_is_bios(segment, size) for _, segment, size, _ in roms)
        or any(said(keys.get(k)) for k in ("BOARD_MAKER", "BOARD_MODEL", "BOARD_SERIAL"))
    ):
        out.append(
            _finding(
                "BOARD",
                "board",
                _board_name(keys, texts or {}) or "Motherboard",
                PART_OR_OUT,
                signature="board",
                ptype="motherboard",
            )
        )

    for n in _numbers(keys, "DISK"):
        model = _disk_model(keys, f"DISK{n}")
        serial = said(keys.get(f"DISK{n}_SERIAL"))
        kind = keys.get(f"DISK{n}_TYPE", "").strip().upper() or ("ATA" if serial else "BIOS")
        if kind in _DRIVE_TYPES:
            # A CD-ROM drive or a CompactFlash card: known by its serial number, as a
            # disk is, and otherwise by what it says it is (ADR-0048).
            out.append(
                _finding(
                    f"DISK{n}",
                    "drive",
                    model or _DRIVE_WORDS[_DRIVE_TYPES[kind]],
                    ALL,
                    id_kind="disk" if serial else "",
                    identifier=serial,
                    signature="" if serial else f"drive:{kind}:{model}",
                    ptype="storage",
                )
            )
        elif serial:
            out.append(
                _finding(
                    f"DISK{n}",
                    "disk",
                    model or "Hard disk",
                    PART_OR_OUT,
                    id_kind="disk",
                    identifier=serial,
                    ptype="storage",
                )
            )
        else:
            chs = keys.get(f"DISK{n}_CHS", "").strip()
            size = keys.get(f"DISK{n}_KB", "").strip()
            out.append(
                _finding(
                    f"DISK{n}",
                    "disk",
                    model or f"Hard disk {chs}".strip(),
                    PART_OR_OUT,
                    signature=f"disk:{chs}:{size}",
                    ptype="storage",
                )
            )

    # Each floppy drive the BIOS has, known in the machine by its size (ADR-0048).
    for n in _numbers(keys, "FLOPPY"):
        bay, size = _floppy(keys, n)
        if size:
            out.append(
                _finding(
                    f"FLOPPY{n}",
                    "drive",
                    " ".join(filter(None, (bay, size, _DRIVE_WORDS[FLOPPY]))),
                    ALL,
                    signature=f"floppy:{size}",
                    ptype="storage",
                )
            )

    nic_rom = keys.get("NIC_ROM", "").strip().upper() or _boot_rom(keys, texts or {})
    on_pci = nic_pci(keys)
    plug_nic = pnp_nic(keys)
    if address := mac(keys.get("NIC_MAC", "")):
        named = pciids.known(on_pci[1], on_pci[2]) if on_pci else False
        out.append(
            _finding(
                "NIC",
                "nic",
                (pciids.name(on_pci[1], on_pci[2]) if on_pci and named else "")
                or (" ".join(filter(None, _pnp_made(plug_nic))) if plug_nic else "")
                or keys.get("NIC_DRIVER", "").strip()
                or "Network card",
                ALL,
                id_kind="mac",
                identifier=address,
                segment=nic_rom,
                ptype="network",
            )
        )

    video = keys.get("VIDEO", "").strip()
    display = next(((n, v, d) for n, v, d, c in pci if c.startswith("03")), None)
    if video:
        rom_seg = "C000" if any(seg == "C000" for _, seg, _, _ in roms) else ""
        chip = " ".join(filter(None, vga_chip(keys)))
        name = pciids.name(display[1], display[2]) if display else chip or video
        out.append(
            _finding(
                "VIDEO",
                "video",
                name,
                ALL,
                signature=f"video:{video}",
                segment=rom_seg,
                ptype="video",
            )
        )
    for n, vendor, device, cls in pci:
        if pciids.is_chipset(cls):
            continue
        if video and display is not None and n == display[0]:
            continue
        if on_pci is not None and n == on_pci[0]:
            continue
        # The disk and USB controllers built into the chipset are the chipset's too.
        if vendor in chip_vendors and cls[:2] in ("01", "0C"):
            continue
        ptype, _word = pciids.kind(cls)
        out.append(
            _finding(
                f"PCI{n}",
                "card",
                pciids.name(vendor, device),
                ALL,
                signature=f"pci:{vendor}:{device} {cls}",
                ptype=ptype,
            )
        )

    claimed = {f["segment"] for f in out if f["segment"]}
    for rom_n, segment, rom_size, _filename in roms:
        if _is_bios(segment, rom_size) or segment in claimed or (video and segment == "C000"):
            continue
        out.append(
            _finding(
                f"ROM{rom_n}",
                "card",
                f"Card with a ROM at {segment}",
                ALL,
                signature=f"rom:{segment}:{rom_size}",
                segment=segment,
                ptype="io",
            )
        )

    ports = sorted(
        keys[k].split()[0].upper()
        for k in keys
        if re.match(r"^(COM|LPT)\d+$", k) and keys[k].strip()
    )
    if ports:
        out.append(
            _finding(
                "PORTS",
                "ports",
                _ports_words(keys),
                ALL,
                signature="ports:" + ",".join(ports),
                ptype="io",
            )
        )

    # Plug and Play cards (ADR-0051): known by their ID and serial number where they
    # give one that says something, and otherwise per machine by their ID. What was
    # found twice is one finding: the card that is the network card is that card,
    # above, and a sound card at a card's own port is that card, below.
    fold = folded(keys)
    for card in pnp_cards(keys):
        if f"PNP{card.n}" in fold:
            continue
        made_by, model = _pnp_made(card)
        out.append(
            _finding(
                f"PNP{card.n}",
                "card",
                " ".join(filter(None, (made_by, model)))
                if model
                else f"Plug and Play card {card.code}",
                ALL,
                id_kind="pnp" if card.serial else "",
                identifier=f"{card.code}:{card.serial}" if card.serial else "",
                signature="" if card.serial else f"pnp:{card.code}",
                ptype=_pnp_type(card),
            )
        )

    # A sound card and expanded memory, which the survey program looks for since neither
    # has a ROM or a PCI number (ADR-0050). A Sound Blaster's own FM chip answers at
    # 388h too, so an AdLib is a card of its own only where no Sound Blaster is.
    sound = keys.get("SOUND", "").strip()
    base, _, dsp = sound.partition(" ")
    if sound and "SOUND" not in fold:
        out.append(
            _finding(
                "SOUND",
                "card",
                f"{_sound_blaster(dsp)}-compatible sound card at {base}h",
                ALL,
                signature=f"sound:{base}:{dsp}",
                ptype="sound",
            )
        )
    elif (adlib := keys.get("ADLIB", "").strip()) and not sound and "ADLIB" not in fold:
        out.append(
            _finding(
                "ADLIB",
                "card",
                f"AdLib-compatible sound card at {adlib}h",
                ALL,
                signature=f"adlib:{adlib}",
                ptype="sound",
            )
        )
    if (kb := _int(keys.get("EMS_KB"))) and _before_386(keys):
        out.append(
            _finding(
                "EMS",
                "card",
                f"Expanded memory card, {entry.fmt_kb(kb)}",
                ALL,
                signature=f"ems:{kb}",
                ptype="ram",
            )
        )
    # A Gravis UltraSound and an MPU-401, which the survey program looks for only where
    # its network card is on the PCI bus (ADR-0051).
    gus_base, _, gus_kb = keys.get("GUS", "").strip().partition(" ")
    if _port(gus_base) and "GUS" not in fold:
        memory = f", {entry.fmt_kb(kb)}" if (kb := _int(gus_kb)) else ""
        out.append(
            _finding(
                "GUS",
                "card",
                f"Gravis UltraSound at {_port(gus_base)}h{memory}",
                ALL,
                signature=f"gus:{_port(gus_base)}",
                ptype="sound",
            )
        )
    mpu = _port(keys.get("MPU", "").strip())
    if mpu and "MPU" not in fold:
        out.append(
            _finding(
                "MPU",
                "card",
                f"MPU-401 MIDI interface at {mpu}h",
                ALL,
                signature=f"mpu:{mpu}",
                ptype="sound",
            )
        )
    # A monitor that says what it is, through DDC: a part of its own or left out, and
    # known by its serial number where it gives one (ADR-0051).
    if (screen := edid.read(edid_text(keys))) is not None:
        made_by, model = _monitor_made(screen)
        product = f"{screen.code}{screen.product}"
        out.append(
            _finding(
                "MONITOR",
                "monitor",
                " ".join(filter(None, (made_by, model))) if model else f"Monitor {product}",
                PART_OR_OUT,
                id_kind="monitor" if screen.serial else "",
                identifier=f"{product}:{screen.serial}" if screen.serial else "",
                signature="" if screen.serial else f"monitor:{product}",
                ptype="display",
            )
        )
    # Anything else given at the machine, by its tag or as N with a make and model.
    for n in _numbers(keys, "EXTRA"):
        if keys.get(f"EXTRA{n}_ANSWER", "").strip():
            typed = " ".join(filter(None, _typed(keys, f"EXTRA{n}")))
            out.append(
                _finding(
                    f"EXTRA{n}", "extra", typed or "Something else fitted", [PART], ptype="other"
                )
            )

    # Which of the same in one machine each is: the survey cannot tell two alike apart,
    # so they are counted.
    counted: dict[str, int] = {}
    for f in out:
        if f["signature"]:
            f["nth"] = counted.get(f["signature"], 0)
            counted[f["signature"]] = f["nth"] + 1
    return out


def _ports(keys: Mapping[str, str]) -> tuple[int, int]:
    serial = sum(1 for k in keys if re.match(r"^COM\d+$", k) and keys[k].strip())
    parallel = sum(1 for k in keys if re.match(r"^LPT\d+$", k) and keys[k].strip())
    return serial, parallel


def _ports_words(keys: Mapping[str, str]) -> str:
    serial, parallel = _ports(keys)
    bits = []
    if serial:
        bits.append(f"{serial} serial")
    if parallel:
        bits.append(f"{parallel} parallel")
    return "Ports: " + ", ".join(bits)


# What the port tests say a port is: a serial port's chip, and a parallel port's mode
# (ADR-0051). Anything else in their lines (IRQ4, PLUG:NONE) is about the test.
_UARTS = {"8250": "8250", "16450": "16450", "16550": "16550", "16550A": "16550A"}
_LPT_MODES = {"ECP": "ECP", "BIDIR": "bidirectional"}


def _counted(words: Iterable[str]) -> list[tuple[str, int]]:
    """Each word with how many times it comes, in the order it first came."""
    counts: dict[str, int] = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return list(counts.items())


def _ports_lines(keys: Mapping[str, str]) -> list[tuple[str, str]]:
    """The ports for a board's Onboard I/O ports or an I/O card's Ports, in the words
    the forms count them in (`2× Serial, Parallel`), and what the port tests said of
    each on a line of its own: `UART` for the serial ports' chips (`2× 16550A`) and
    `Parallel mode` for the parallel ports' (ADR-0059). Not inside the entries, as
    `Serial (16550A)`: neither form knows that as a port, so an I/O card's read it as
    letter codes and a board's grid dropped it."""
    ports: list[tuple[str, int]] = []
    lines: list[tuple[str, str]] = []
    for word, name, line, said_by in (
        ("COM", "Serial", "UART", _UARTS),
        ("LPT", "Parallel", "Parallel mode", _LPT_MODES),
    ):
        said = [keys.get(f"{word}{n}", "").upper().split() for n in _numbers(keys, word)]
        said = [words for words in said if words]
        if said:
            ports.append((name, len(said)))
        what = [said_by[words[1]] for words in said if len(words) > 1 and words[1] in said_by]
        if what:
            lines.append((line, entry.format_counts(_counted(what))))
    if not ports:
        return []
    return [("Ports", entry.format_counts(ports)), *lines]


# A port list's entries as the forms count them (`2× Serial`), read as they are written
# whatever the words, since a list typed by hand may name what no form does.
_COUNT = re.compile(r"^\s*(?:(\d+)\s*[×x]\s*)?(.+?)\s*$")


def _port_counts(value: str) -> list[tuple[str, int]]:
    out = []
    for item in value.split(","):
        if item.strip() and (m := _COUNT.match(item)) is not None:
            out.append((m.group(2), int(m.group(1) or 1)))
    return out


def _same_counts(a: str, b: str) -> bool:
    """Whether two counted lists say the same, in whatever order."""

    def tally(value: str) -> dict[str, int]:
        out: dict[str, int] = {}
        for name, n in _port_counts(value):
            out[name.lower()] = out.get(name.lower(), 0) + n
        return out

    return tally(a) == tally(b)


def _merge_ports(
    specs: str, keys: Mapping[str, str]
) -> tuple[str, list[str], list[dict[str, str]]]:
    """The ports the survey found, written into a board's or an I/O card's specs by
    ADR-0059's rules, as (the specs, the lines written, what differs). With no serial or
    parallel port recorded, the survey's go after the rest; with as many as it found,
    each is kept, and its UART and Parallel mode lines are added where missing; with a
    different number, nothing is added, and the difference is shown. A UART or Parallel
    mode line recorded that says something else is shown either way."""
    found = dict(_ports_lines(keys))
    if not found:
        return specs, [], []
    have = {k.lower(): v for k, v in entry.parse_specs(specs) if k}
    recorded = have.get("ports", "")
    ours = [(name, n) for name, n in _port_counts(recorded) if name in ("Serial", "Parallel")]
    written: list[str] = []
    differs: list[dict[str, str]] = []
    same = True
    if not ours:
        specs = entry.merge_spec(
            specs, "Ports", ", ".join(filter(None, (recorded, found["Ports"])))
        )
        written.append("Ports")
    elif not _same_counts(entry.format_counts(ours), found["Ports"]):
        same = False
        differs.append(
            {"field": "Ports", "recorded": entry.format_counts(ours), "found": found["Ports"]}
        )
    for line in ("UART", "Parallel mode"):
        if line not in found:
            continue
        if have.get(line.lower()):
            if not _same_counts(have[line.lower()], found[line]):
                differs.append(
                    {"field": line, "recorded": have[line.lower()], "found": found[line]}
                )
        elif same:
            specs = entry.merge_spec(specs, line, found[line])
            written.append(line)
    return specs, written, differs


def name_of(keys: Mapping[str, str], f: Finding, texts: Mapping[str, list[str]]) -> str:
    """What the register can call a thing found, from what the thing says of itself
    and nothing else: a disk by its own model, a card on the PCI bus by its chip where
    the table knows both maker and chip, a card or a video card by its ROM's banner.
    "" for a thing it can only describe (a card with a ROM at C800, VGA, the ports, a
    disk the BIOS knows by its size), whose make and model the machine asks when it
    is made (ADR-0044)."""
    kind = f["kind"]
    if kind == "board":
        return _board_name(keys, texts)
    if kind == "disk":
        return _disk_model(keys, f["thing"])
    if kind == "drive":
        # A CD-ROM drive or a card by its own model; a floppy drive cannot say.
        return "" if f["thing"].startswith("FLOPPY") else _disk_model(keys, f["thing"])
    if kind == "nic":
        on_pci = nic_pci(keys)
        if on_pci is not None and pciids.known(on_pci[1], on_pci[2]):
            return pciids.name(on_pci[1], on_pci[2])
        plug = pnp_nic(keys)
        return " ".join(filter(None, _pnp_made(plug))) if plug and plug.own else ""
    if kind == "monitor":
        return f["name"] if (screen := edid.read(edid_text(keys))) and screen.name else ""
    if f["thing"].startswith("PNP"):
        card = next((c for c in pnp_cards(keys) if f"PNP{c.n}" == f["thing"]), None)
        return " ".join(filter(None, _pnp_made(card))) if card and card.own else ""
    if f["thing"] == "GUS":
        return "Advanced Gravis UltraSound"
    if f["signature"].startswith("pci:"):
        vendor, device, _cls = pciids.split(f["signature"][4:])
        return pciids.name(vendor, device) if pciids.known(vendor, device) else ""
    if kind == "video":
        display = _display(keys)
        if display is not None and pciids.known(*display):
            return pciids.name(*display)
    if kind in ("video", "card") and f["segment"]:
        named = romtext.card(texts.get(f["segment"], []))
        if named or kind == "card":
            return named
    if kind == "video":
        # Its chip, read from the chip's own registers, where nothing else names it.
        return " ".join(filter(None, vga_chip(keys)))
    return ""


def _typed(keys: Mapping[str, str], thing: str) -> tuple[str, str]:
    """The make and model typed at the machine for a new thing nobody could name: what
    a person said, so what the record is called, and never how the thing is known the
    next time (ADR-0044). The board's keys are its SMBIOS tables' where nothing was
    typed, so a placeholder from those says nothing here either."""

    def said_at(key: str) -> str:
        return said(keys.get(key))[:64]

    return said_at(f"{thing}_MAKER"), said_at(f"{thing}_MODEL")


def answer_in(keys: Mapping[str, str], f: Finding) -> tuple[str, str]:
    """The answer given at the machine for a finding, as (how, tag): `link` with the
    tag typed, `new`, `machine` or `out` -- or ("", "") for none, or one that does not
    fit it."""
    value = keys.get(f"{f['thing']}_ANSWER", "").strip().upper()
    if not value:
        return "", ""
    if value == "NEW" and PART in f["fits"]:
        return "new", ""
    if value == "MACHINE" and MACHINE in f["fits"]:
        return MACHINE, ""
    if value == "OUT" and OUT in f["fits"]:
        return OUT, ""
    tag = exact_tag(value.split()[0])
    if tag and PART in f["fits"]:
        return "link", tag
    return "", ""


# --- what the register already knows ------------------------------------------------------


def _part(db: Session, tag: str | None) -> Part | None:
    found = db.get(Thing, tag.upper()) if tag else None
    return found if isinstance(found, Part) and not found.disposed else None


def known_part(db: Session, f: Finding) -> Part | None:
    """The part a finding that can say which one it is turns out to be, by its serial
    number or its address, or by what it was answered as before."""
    found: Part | None = None
    if f["id_kind"] == "disk":
        found = (
            db.query(Part).filter(Part.serial == f["identifier"], Part.disposed.is_(False)).first()
        )
    elif f["id_kind"] == "mac":
        found = (
            db.query(Part)
            .filter(Part.ethernet_address == f["identifier"], Part.disposed.is_(False))
            .first()
        )
    elif f["id_kind"] == "monitor":
        # A display with that serial number on its label; the maker's code and model are
        # only to keep two makers' numbers apart among those seen (ADR-0051).
        serial = f["identifier"].partition(":")[2]
        found = (
            db.query(Part)
            .filter(Part.serial == serial, Part.type == "display", Part.disposed.is_(False))
            .first()
        )
    elif f["id_kind"] != "pnp":
        # A Plug and Play card's serial number is on no label, so only an answer given
        # before says which part it is.
        return None
    if found is not None:
        return found
    row = seen_row(db, f["id_kind"], f["identifier"])
    if row is not None and row.answer == PART:
        return _part(db, row.asset_id)
    return None


def seen_row(db: Session, kind: str, value: str) -> SurveySeen | None:
    return db.query(SurveySeen).filter(SurveySeen.kind == kind, SurveySeen.value == value).first()


def on_bench(db: Session, t: tree.Tree, tag: str) -> bool:
    """Whether a part is the bench's own equipment: kept directly on a bench, or
    mounted on something that is (ADR-0046). A box or a tray on a bench is storage
    like any other, so only the first location up the chain is asked. A machine
    standing on a bench keeps its own parts, because what is fitted in it is not kept
    anywhere."""
    for up in t.up(tag.upper()):
        what = t.what(up)
        if what == tree.PART:
            continue
        if what == tree.LOCATION:
            found = db.get(Location, up)
            return found is not None and found.kind == locations.BENCH
        return False
    return False


def _board_of(db: Session, t: tree.Tree, machine: str) -> Part | None:
    """The motherboard fitted in a machine, if one is on record."""
    for child in t.children(machine):
        found = db.get(Thing, child)
        if isinstance(found, Part) and found.type == "motherboard":
            return found
    return None


def _subject(db: Session, tag: str) -> Computer | Part | None:
    found = db.get(Thing, tag.upper())
    if isinstance(found, Computer) and not found.disposed:
        return found
    if isinstance(found, Part) and found.type == "motherboard" and not found.disposed:
        return found
    return None


def pointed_at(
    db: Session, keys: Mapping[str, str], found: list[Finding], t: tree.Tree
) -> dict[str, str]:
    """{machine: what says so} for everything inside that names a machine: a disk or a
    card the register has fitted in one, an address recorded as part of one, and a
    serial number from the BIOS that matches a machine's or a fitted board's. Anything
    kept on a bench says nothing: it goes into every machine on the bench in turn."""
    out: dict[str, str] = {}
    for f in found:
        # A monitor is moved from machine to machine more often than anything inside
        # them, so it says nothing about which one this is (ADR-0051).
        if not f["identifier"] or f["id_kind"] == "monitor":
            continue
        part = known_part(db, f)
        if part is not None:
            tag = part.asset_id.upper()
            if on_bench(db, t, tag):
                continue
            if (machine := t.machine(tag)) is not None:
                out.setdefault(machine, tag)
            continue
        row = seen_row(db, f["id_kind"], f["identifier"])
        if row is not None and row.answer == MACHINE and row.asset_id:
            out.setdefault(row.asset_id.upper(), f["identifier"])
    if serial := said(keys.get("SYSTEM_SERIAL")):
        for c in db.query(Computer).filter(Computer.serial == serial, Computer.disposed.is_(False)):
            out.setdefault(c.asset_id.upper(), serial)
    if serial := said(keys.get("BOARD_SERIAL")):
        boards = db.query(Part).filter(
            Part.serial == serial, Part.type == "motherboard", Part.disposed.is_(False)
        )
        for board in boards:
            tag = board.asset_id.upper()
            out.setdefault(t.machine(tag) or tag, serial)
    return out


class Identity(NamedTuple):
    """Which machine a survey is about, how that was found, and, when it cannot be
    sure, why."""

    machine: str | None
    how: str
    by: str
    reason: str


def identify(db: Session, keys: Mapping[str, str], found: list[Finding], t: tree.Tree) -> Identity:
    """The answer at the machine first, then what is inside it; and where those
    disagree, or point at two machines, or name something that is not a machine,
    nothing (MANUAL §23, "Which machine it is")."""
    pointed = pointed_at(db, keys, found, t)
    typed = keys.get("TAG", "").strip().upper()
    if " ".join(typed.split()) == NEW_BOARD.upper():
        # B: a board the register does not have (ADR-0052). Anything inside it that the
        # register has in a machine says otherwise, as it does for N, and so does a board
        # on its own known by its serial number: that is this board, which B would add
        # a second time.
        if pointed:
            machine, by = next(iter(pointed.items()))
            return Identity(None, "", "", f"B was answered, and {by} says this is {machine}.")
        return Identity(NEW_BOARD, NEW, "", "")
    if typed:
        # A board in no machine, known by its serial number, says this is that board
        # only when nothing was typed (a bare board on the bench). With a machine
        # named, or N, it is a board being put in one, which disagrees with nothing.
        pointed = {m: by for m, by in pointed.items() if not isinstance(db.get(Thing, m), Part)}
    if typed == "NEW":
        if pointed:
            machine, by = next(iter(pointed.items()))
            return Identity(None, "", "", f"N was answered, and {by} says this is {machine}.")
        return Identity(NEW, NEW, "", "")
    if typed:
        tag = exact_tag(typed) or typed
        thing = db.get(Thing, tag)
        subject = _subject(db, tag) if thing is not None else None
        if thing is None or thing.what == tree.DELETED:
            return Identity(None, "", "", f"{typed} is not a tag the register has issued.")
        if subject is None:
            return Identity(
                None, "", "", f"{tag} is not a machine or a motherboard in the register."
            )
        machine = tag
        if isinstance(subject, Part):
            machine = t.machine(tag) or tag
        others = {m: by for m, by in pointed.items() if m != machine}
        if others:
            other, by = next(iter(others.items()))
            return Identity(None, "", "", f"{tag} was typed, and {by} says this is {other}.")
        return Identity(machine, TYPED, tag, "")
    if not pointed:
        return Identity(None, "", "", "Nothing was typed, and nothing inside it is known.")
    if len(pointed) > 1:
        return Identity(None, "", "", "What is inside it points at " + " and ".join(pointed) + ".")
    machine, by = next(iter(pointed.items()))
    return Identity(machine, RECOGNISED, by, "")


# --- taking a report --------------------------------------------------------------------------


# What a survey changed that was recorded but not wrong: the newest TopBench score over
# an older one (ADR-0058). Said "Updated", where a memory total it put right is
# "Corrected".
UPDATED = "updated"


@dataclass
class Filing:
    """What filing one survey did, for the receipt, the history line and the labels."""

    filled: list[str] = field(default_factory=list)
    differs: list[dict[str, str]] = field(default_factory=list)
    # What it changed that was recorded, as a difference is kept: the field, what was
    # recorded and what was read (ADR-0054); and `how`, UPDATED, for a TopBench score,
    # which was not wrong when it was written (ADR-0058).
    corrected: list[dict[str, str]] = field(default_factory=list)
    made: list[tuple[str, str]] = field(default_factory=list)
    # "Verified." or "No longer verified.", where the survey changed that of the thing it
    # is filed against, for the end of its line (ADR-0055).
    verified: str = ""
    # The condition somebody chose that the survey raised to Working on the computer it
    # is filed against (`Faulty`), for its line to say, so that it is not lost (ADR-0065).
    was: str = ""


def _clock(keys: Mapping[str, str]) -> str:
    return " ".join(filter(None, (keys.get("DATE", "").strip(), keys.get("TIME", "").strip())))[:32]


def take(
    db: Session,
    agent: Agent,
    raw: bytes,
    roms: Mapping[str, bytes],
    taken: datetime | None,
) -> list[tuple[Survey, Filing]]:
    """A file of reports, as an agent sent it: each report a survey, filed as far as it
    can be, with what filing it did. Raises surveyreport.Unreadable for a file that is
    not a report. The caller commits, and then queues the labels (`labels_for`)."""
    reports = surveyreport.read(surveyreport.decode(raw))
    when = taken or _now()
    made: list[tuple[Survey, Filing]] = []
    for report in reports:
        keys = report.keys
        texts = rom_texts(keys, roms)
        s = Survey(
            agent=agent.name,
            taken=when,
            clock=_clock(keys),
            report=report.text,
            keys=json.dumps(keys),
            result=keys.get("RESULT", "").strip().upper()[:16],
            board_result=board_tests(keys).result,
            findings=json.dumps(findings(keys, texts)),
            filled="[]",
            differs="[]",
            corrected="[]",
            missing="[]",
            roms="[]",
        )
        db.add(s)
        db.flush()
        _keep_rom_text(s, keys, roms)
        made.append((s, settle(db, s, roms, who=agent.name)))
    return made


def _keep_rom_text(s: Survey, keys: Mapping[str, str], roms: Mapping[str, bytes]) -> None:
    """The text in each ROM, kept with the survey whatever becomes of the ROM itself."""
    by_name = {name.upper(): data for name, data in roms.items()}
    kept = []
    for n, segment, size, filename in _roms(keys):
        data = by_name.get(filename.upper(), b"")
        kept.append(
            {
                "thing": f"ROM{n}",
                "segment": segment,
                "size": size,
                "filename": filename,
                "file": None,
                "text": romtext.strings(data) if data else [],
            }
        )
    s.roms = json.dumps(kept)


def keys_of(s: Survey) -> dict[str, str]:
    return cast(dict[str, str], json.loads(s.keys or "{}"))


def findings_of(s: Survey) -> list[Finding]:
    return cast(list[Finding], json.loads(s.findings or "[]"))


def roms_of(s: Survey) -> list[dict[str, object]]:
    return cast(list[dict[str, object]], json.loads(s.roms or "[]"))


def settle(
    db: Session,
    s: Survey,
    roms: Mapping[str, bytes],
    who: str,
    machine: str | None = None,
    how: str = "",
    by: str = "",
) -> Filing:
    """File a survey: against `machine` when the caller has settled which it is (the
    page's File, a new computer's form), and otherwise against the machine the report
    and the register agree on, or nothing, in which case it waits."""
    keys = keys_of(s)
    found = findings_of(s)
    t = tree.load(db)
    done = Filing()
    if machine is None:
        who_is = identify(db, keys, found, t)
        machine, how, by = who_is.machine, who_is.how, who_is.by
        if machine is None:
            s.waiting, s.reason = FOR_MACHINE, who_is.reason[:255]
            _record_seen(db, s, found, None)
            return done
    if machine == NEW:
        made = Computer(asset_id=next_asset_id(db))
        db.add(made)
        db.flush()
        _dated(add_log(db, made.asset_id, "created by a survey", "created"), s.taken)
        done.made.append(("computer", made.asset_id))
        machine = made.asset_id
        t = tree.load(db)
    elif machine == NEW_BOARD:
        machine = _new_board(db, s, keys, found, who, t, done).asset_id
        t = tree.load(db)
    s.machine, s.how, s.by, s.reason = machine, how, by[:128], ""
    _apply(db, s, keys, found, roms, who, t, done)
    return done


def _dated(line: LogEntry | None, taken: datetime) -> None:
    """The line that made something, dated no later than the survey that made it. The
    survey's own line is dated when the survey was taken, so the history reads in the
    order it happened: made, then surveyed."""
    if line is not None and line.created_at is not None:
        line.created_at = min(line.created_at, taken)


def _new_board(
    db: Session,
    s: Survey,
    keys: Mapping[str, str],
    found: list[Finding],
    who: str,
    t: tree.Tree,
    done: Filing,
) -> Part:
    """B at the machine (ADR-0052): the board the survey is about, made as a new board
    in a machine is and kept nowhere until somebody puts it away. A report that says
    nothing of its board still makes one, since B said there is one."""
    board = next((f for f in found if f["kind"] == "board"), None) or _finding(
        "BOARD", "board", "Motherboard", PART_OR_OUT, signature="board", ptype="motherboard"
    )
    return _new_part(db, keys, board, None, who, t, done, texts=_rom_texts(s), taken=s.taken)


def _apply(
    db: Session,
    s: Survey,
    keys: Mapping[str, str],
    found: list[Finding],
    roms: Mapping[str, bytes],
    who: str,
    t: tree.Tree,
    done: Filing,
) -> None:
    machine = s.machine or ""
    subject = _subject(db, machine)
    if subject is None:
        s.waiting, s.reason = FOR_MACHINE, f"{machine} is not a machine or a motherboard."
        return
    texts = _rom_texts(s)
    for f in found:
        if f["kind"] in (MACHINE, "drive"):
            continue
        if f["kind"] == "board":
            _answer_board(db, keys, f, subject, machine, who, t, done, texts)
        elif f["identifier"]:
            _answer_identified(db, keys, f, machine, who, t, done, texts)
        else:
            _answer_remembered(db, keys, f, machine, who, t, done, texts)
        if f["kind"] == "nic" and f["bench"] and f["part"]:
            s.bench_card = f["part"]
    drives = [f for f in found if f["kind"] == "drive"]
    _answer_drives(db, keys, drives, machine, who, t, done, texts)
    _take_out(db, keys, machine, who, t)
    # The board, found only now: it may have been made, or joined to the machine, by
    # the answer just given for it.
    board = subject if isinstance(subject, Part) else _board_of(db, tree.load(db), machine)
    _fill(db, s, keys, found, subject, board, texts, done)
    _fill_parts(db, s, keys, found, texts, done)
    recorded = (subject.condition or "").strip()
    tested = _tested_board(db, found, subject, board, machine)
    done.verified = _point_board_tests(db, s, tested, keys, done, own_line=True)
    _point_part_tests(db, s, keys, found, done, subject)
    # After the verdicts are kept, since only the newest survey to decide about the
    # computer marks it (ADR-0065).
    _condition(db, s, keys, subject, done)
    if (
        isinstance(subject, Computer)
        and "condition" in done.filled
        and recorded.casefold() not in ("", "untested")
    ):
        done.was = recorded
    _keep_roms(db, s, keys, found, roms, subject, board, texts)
    s.missing = json.dumps(_missing(db, t, machine, found))
    s.filled = json.dumps(done.filled)
    s.differs = json.dumps(done.differs)
    s.corrected = json.dumps(done.corrected)
    s.findings = json.dumps(found)
    s.waiting = FOR_ANSWER if any(f["answer"] is None for f in found) else None
    _history(db, s, keys, done)
    _record_seen(db, s, found, machine)


def _place(db: Session, f: Finding, part: Part, machine: str, who: str, t: tree.Tree) -> None:
    """A part the register has, found in this machine: left where it is when it is kept
    on a bench, confirmed when it is fitted here, moved in from a shelf or from nowhere
    -- and never taken out of another machine."""
    tag = part.asset_id.upper()
    if on_bench(db, t, tag):
        f["answer"], f["part"], f["bench"] = PART, tag, True
        return
    here = t.machine(tag) or (t.holder(tag) if t.what(t.holder(tag)) == tree.PART else None)
    if here == machine or t.holder(tag) == machine:
        f["answer"], f["part"] = PART, tag
        return
    if t.machine(tag) is not None:
        f["answer"], f["part"] = None, None
        return
    try:
        tree.put(db, part, machine, tree.SURVEY, who, t)
    except tree.Refused:
        f["answer"], f["part"] = None, None
        return
    f["answer"], f["part"] = PART, tag


def _identify_part(part: Part, f: Finding) -> None:
    """Give a part the serial number or the address a survey read off it, where its
    record has none."""
    if f["id_kind"] == "disk" and not part.serial:
        part.serial = f["identifier"][:64]
    if f["id_kind"] == "mac" and not part.ethernet_address:
        part.ethernet_address = f["identifier"]
    if f["id_kind"] == "monitor" and not part.serial:
        part.serial = f["identifier"].partition(":")[2][:64]


def _identified(
    db: Session, keys: Mapping[str, str], f: Finding, machine: str, who: str, t: tree.Tree
) -> bool:
    """A thing that says which one it is, answered by what the register knows of its
    serial number or address: the part that has it, or the answer it was given
    before. False when the register knows nothing of it."""
    part = known_part(db, f)
    if part is not None:
        _identify_part(part, f)
        _place(db, f, part, machine, who, t)
        return True
    row = seen_row(db, f["id_kind"], f["identifier"])
    if row is not None and row.answer in (MACHINE, OUT) and row.answer in f["fits"]:
        f["answer"] = row.answer
        return True
    return False


def _remembered(db: Session, f: Finding, machine: str, t: tree.Tree) -> bool:
    """A thing with no serial number, answered as it was in this machine before. False
    when it was not, and when the part it named has been taken out since: that answer
    no longer holds, and the thing is asked again."""
    row = (
        db.query(SurveyAnswer)
        .filter(
            SurveyAnswer.machine == machine,
            SurveyAnswer.thing == f["signature"][:191],
            SurveyAnswer.nth == f["nth"],
        )
        .first()
    )
    if row is None:
        return False
    if row.answer != PART:
        f["answer"] = row.answer
        return True
    part = _part(db, row.part)
    if part is not None:
        tag = part.asset_id.upper()
        if on_bench(db, t, tag):
            f["answer"], f["part"], f["bench"] = PART, tag, True
            return True
        if t.machine(tag) == machine or t.holder(tag) == machine:
            f["answer"], f["part"] = PART, tag
            return True
    db.delete(row)
    db.flush()
    return False


def _answered_at_machine(
    db: Session,
    keys: Mapping[str, str],
    f: Finding,
    machine: str,
    who: str,
    t: tree.Tree,
    done: Filing,
    texts: Mapping[str, list[str]],
) -> None:
    """The answer given at the machine, for a thing the register had none for."""
    how, tag = answer_in(keys, f)
    if how == "link" and (linked := _part(db, tag)) is not None:
        _identify_part(linked, f)
        _place(db, f, linked, machine, who, t)
    elif how == "new":
        made = _new_part(db, keys, f, machine, who, t, done, texts=texts)
        f["answer"], f["part"] = PART, made.asset_id
    elif how in (MACHINE, OUT):
        f["answer"] = how


def _answer_identified(
    db: Session,
    keys: Mapping[str, str],
    f: Finding,
    machine: str,
    who: str,
    t: tree.Tree,
    done: Filing,
    texts: Mapping[str, list[str]],
) -> None:
    if not _identified(db, keys, f, machine, who, t):
        _answered_at_machine(db, keys, f, machine, who, t, done, texts)


def _answer_remembered(
    db: Session,
    keys: Mapping[str, str],
    f: Finding,
    machine: str,
    who: str,
    t: tree.Tree,
    done: Filing,
    texts: Mapping[str, list[str]],
) -> None:
    if _remembered(db, f, machine, t):
        return
    _answered_at_machine(db, keys, f, machine, who, t, done, texts)
    if f["answer"] is not None:
        remember(db, machine, f)


def _take_out(db: Session, keys: Mapping[str, str], machine: str, who: str, t: tree.Tree) -> None:
    """The parts said at the machine to have been taken out (`GONE1=RH-4K7Q`, ADR-0050):
    each one directly in this machine is taken out, by survey, and left with no
    location until somebody puts it away. A part anywhere else is left alone."""
    for n in _numbers(keys, "GONE"):
        said_of = keys.get(f"GONE{n}", "").split()
        part = _part(db, exact_tag(said_of[0]) if said_of else None)
        if part is not None and t.holder(part.asset_id.upper()) == machine.upper():
            with contextlib.suppress(tree.Refused):
                tree.put(db, part, None, tree.SURVEY, who, t)


def _answer_drives(
    db: Session,
    keys: Mapping[str, str],
    drives: list[Finding],
    machine: str,
    who: str,
    t: tree.Tree,
    done: Filing,
    texts: Mapping[str, list[str]],
) -> None:
    """The drives a survey found, answered (ADR-0048): first as anything is, by what
    the register knows of each (its serial number, or its answer remembered in this
    machine); then by what the machine already records, a fitted drive part or a row
    of its Drives, one each; and last as answered at the machine."""
    kept = _Kept(db, t, machine)
    still: list[Finding] = []
    for f in drives:
        known = (
            _identified(db, keys, f, machine, who, t)
            if f["identifier"]
            else _remembered(db, f, machine, t)
        )
        if known:
            kept.take(keys, f, f["answer"], f["part"] or "")
        else:
            still.append(f)
    for f in still:
        claimed = kept.claim(keys, f)
        if claimed is None:
            _answered_at_machine(db, keys, f, machine, who, t, done, texts)
        else:
            f["answer"], f["part"] = claimed
            if (part := _part(db, f["part"])) is not None:
                _identify_part(part, f)
        if not f["identifier"] and f["answer"] is not None:
            remember(db, machine, f)


def keeps_bios(db: Session, subject: Computer | Part | None) -> bool:
    """Whether a machine's catalogue model keeps its BIOS in a socket of its own (an
    IBM 5150's BIOS ROM): its BIOS is written there, and it has no board to be asked
    about."""
    if not isinstance(subject, Computer):
        return False
    return "bios" in machines.roles(machinedb.read(db, subject)["model_key"])


def board_by_serial(db: Session, keys: Mapping[str, str]) -> Part | None:
    """A motherboard the register has, by the serial number a later PC's SMBIOS tables
    keep for the board."""
    serial = said(keys.get("BOARD_SERIAL"))
    if not serial:
        return None
    return (
        db.query(Part)
        .filter(Part.serial == serial, Part.type == "motherboard", Part.disposed.is_(False))
        .first()
    )


def _answer_board(
    db: Session,
    keys: Mapping[str, str],
    f: Finding,
    subject: Computer | Part,
    machine: str,
    who: str,
    t: tree.Tree,
    done: Filing,
    texts: Mapping[str, list[str]],
) -> None:
    """The motherboard (ADR-0045): the board fitted in the machine, or the board being
    surveyed on its own, or the machine's own record where its catalogue model keeps
    the BIOS; then a board the register has, known by its serial number; then the
    answer remembered for the machine, or the one given at the machine. A tag typed
    for it that is not a motherboard's is not an answer."""
    if isinstance(subject, Part):
        f["answer"], f["part"] = PART, subject.asset_id.upper()
        return
    fitted = _board_of(db, t, machine)
    if fitted is not None:
        f["answer"], f["part"] = PART, fitted.asset_id.upper()
        return
    if keeps_bios(db, subject):
        f["answer"] = MACHINE
        return
    known = board_by_serial(db, keys)
    if known is not None:
        _place(db, f, known, machine, who, t)
        remember(db, machine, f)
        return
    how, tag = answer_in(keys, f)
    if how == "link" and ((linked := _part(db, tag)) is None or linked.type != "motherboard"):
        keys = {k: v for k, v in keys.items() if k != "BOARD_ANSWER"}
    _answer_remembered(db, keys, f, machine, who, t, done, texts)


def remember(db: Session, machine: str, f: Finding) -> None:
    """Keep the answer for a thing with no serial number, for the machine it is in."""
    if not f["signature"] or f["answer"] is None:
        return
    row = (
        db.query(SurveyAnswer)
        .filter(
            SurveyAnswer.machine == machine,
            SurveyAnswer.thing == f["signature"][:191],
            SurveyAnswer.nth == f["nth"],
        )
        .first()
    )
    if row is None:
        row = SurveyAnswer(machine=machine, thing=f["signature"][:191], nth=f["nth"], answer="")
        db.add(row)
    row.answer, row.part = f["answer"], f["part"]
    db.flush()


def _new_part(
    db: Session,
    keys: Mapping[str, str],
    f: Finding,
    into: str | None,
    who: str,
    t: tree.Tree,
    done: Filing,
    how: str = tree.SURVEY,
    texts: Mapping[str, list[str]] | None = None,
    taken: datetime | None = None,
) -> Part:
    """A new part for a finding, fitted in the machine (or put where `into` is, or
    nowhere), named as it names itself: a disk by what IDENTIFY says, a card by its ROM
    or by its chip on the PCI bus, a network card by its chip or by the driver it was
    run with. What was typed at the machine for one that names nothing is its name
    instead. A part the survey is about is dated with it (`taken`), as a machine is."""
    part = Part(asset_id=next_asset_id(db), type=f["ptype"] or "other")
    part.manufacturer, part.model = _made_as(keys, f, texts or {})
    if f["kind"] == "board":
        part.serial = said(keys.get("BOARD_SERIAL"))[:64]
    elif f["kind"] in ("disk", "drive"):
        part.serial = f["identifier"][:64]
    elif f["kind"] == "nic":
        part.ethernet_address = f["identifier"]
    elif f["kind"] == "monitor":
        # With the serial number on its label (ADR-0051).
        screen = edid.read(edid_text(keys))
        if screen is not None:
            part.serial = screen.serial[:64]
    part.specs = entry.build_specs(_part_specs(keys, f))
    db.add(part)
    db.flush()
    specdb.write(db, part)
    line = add_log(db, part.asset_id, "created by a survey", "created")
    if taken is not None:
        _dated(line, taken)
    # A machine that has been disposed of takes nothing in. The part is still made, and
    # is kept where any new part is kept, rather than the survey failing over it.
    with contextlib.suppress(tree.Refused):
        tree.put(db, part, into, how, who, t)
    done.made.append(("part", part.asset_id))
    return part


def _made_as(
    keys: Mapping[str, str], f: Finding, texts: Mapping[str, list[str]]
) -> tuple[str, str]:
    """(maker, model) for a new part of a finding, named as it names itself: a board by
    the computer maker whose BIOS is on it, unless its SMBIOS tables or what was typed
    name it; a disk by what IDENTIFY says; a card by its ROM or by its chip on the PCI
    bus; a network card by its chip or by the driver it was run with. What was typed at
    the machine for one that names nothing is its name instead. A part the register has
    with neither a maker nor a model is named the same way (ADR-0059)."""
    maker, model = "", ""
    if f["kind"] == "board":
        # Its BIOS and chipset are written on it when the survey fills what is empty.
        maker = bios_maker(keys, texts)
    elif f["kind"] in ("disk", "drive"):
        # A CD-ROM drive or a card by its own model; a floppy drive by its size until
        # what was typed at the machine names it, below (ADR-0048).
        model = f["name"]
    elif f["kind"] == "nic":
        on_pci = nic_pci(keys)
        plug = pnp_nic(keys)
        if on_pci is not None and pciids.known(on_pci[1], on_pci[2]):
            maker, model = pciids.maker(on_pci[1]), pciids.model(on_pci[1], on_pci[2])
        elif plug is not None and plug.own:
            maker, model = _pnp_made(plug)
        else:
            model = f["name"]
    elif f["kind"] == "monitor":
        # As it names itself (ADR-0051).
        screen = edid.read(edid_text(keys))
        if screen is not None:
            maker, model = _monitor_made(screen)
            model = model or f"{screen.code}{screen.product}"
    elif f["thing"].startswith("PNP"):
        # Its maker by its code and its own name; its serial number is on no label.
        card = next((c for c in pnp_cards(keys) if f"PNP{c.n}" == f["thing"]), None)
        maker, model = _pnp_made(card) if card else ("", "")
        model = model or f["name"]
    elif f["thing"] == "GUS":
        maker, model = "Advanced Gravis", "UltraSound"
    elif f["kind"] == "ports":
        model = "I/O card"
    elif f["signature"].startswith("pci:"):
        vendor, device, _cls = pciids.split(f["signature"][4:])
        maker, model = pciids.maker(vendor), pciids.model(vendor, device)
    else:
        # The maker its ROM names, and the rest of the ROM's name for it, as a card on
        # the PCI bus has its chip's maker and its chip (ADR-0047).
        own = texts.get(f["segment"], []) if f["segment"] else []
        maker, model = romtext.card_made(own)
        if not (maker or model) and f["kind"] == "video":
            # Its chip, by the chip's own registers (ADR-0051).
            maker, model = vga_chip(keys)
        if not (maker or model):
            model = f["name"]
    typed_maker, typed_model = _typed(keys, f["thing"])
    return typed_maker or maker, typed_model or model


# The video card as the BIOS sees it (`VIDEO=`), in the words its Type is written in.
_VIDEO_TYPES = {
    "MDA": "MDA",
    "HGC": "Hercules",
    "HGCPLUS": "Hercules Plus",
    "INCOLOR": "Hercules InColor",
    "CGA": "CGA",
    "EGA": "EGA",
    "MCGA": "MCGA",
    "VGA": "VGA",
    "PGA": "PGA",
}


def _on_pci(vendor: str, device: str) -> list[tuple[str, str]]:
    """A card on the PCI bus: its chip, where the table knows it, and its interface."""
    chip = [("Chip", pciids.name(vendor, device))] if pciids.known(vendor, device) else []
    return [*chip, ("Interface", "PCI")]


def _behind_a_bridge(keys: Mapping[str, str]) -> bool:
    """Whether the PCI bus has a bridge to another bus on it, as the AGP slot of a later
    board is: a video card the survey sees there may be in that slot, and not in a PCI
    one."""
    return any(
        pciids.split(keys.get(f"PCI{n}", ""))[2].startswith("0604") for n in _numbers(keys, "PCI")
    )


def _video_specs(keys: Mapping[str, str]) -> list[tuple[str, str]]:
    """A video card's chip, from the PCI bus or from the chip's own registers; its
    interface where it is on the PCI bus and nothing says it could be on an AGP slot;
    and its type, as the BIOS sees it."""
    pairs: list[tuple[str, str]] = []
    display = _display(keys)
    if display is not None:
        pairs = _on_pci(*display)
        if _behind_a_bridge(keys):
            pairs = [p for p in pairs if p[0] != "Interface"]
    elif chip := " ".join(filter(None, vga_chip(keys))):
        pairs = [("Chip", chip)]
    if said_as := _VIDEO_TYPES.get(keys.get("VIDEO", "").strip().upper()):
        pairs.append(("Type", said_as))
    return pairs


def _sound_specs(keys: Mapping[str, str], f: Finding) -> list[tuple[str, str]]:
    """Where a sound card answered, each address a Plug and Play card's devices answer
    at, and what was found at one of them; a Sound Blaster's DSP version, which says
    which Sound Blaster it answers as; an UltraSound's memory."""
    fold = folded(keys)

    def into(thing: str) -> str:
        # What a thing found twice is, followed as far as it goes: a Sound Blaster 16's
        # MPU-401 is the Sound Blaster's, which may be a Plug and Play card's.
        seen = {thing}
        while thing in fold and fold[thing] not in seen:
            thing = fold[thing]
            seen.add(thing)
        return thing

    things = [f["thing"], *(t for t in fold if into(t) == f["thing"])]
    addresses: list[str] = []
    pairs: list[tuple[str, str]] = []
    card = next((c for c in pnp_cards(keys) if f"PNP{c.n}" == f["thing"]), None)
    if card is not None:
        addresses += card.ports
    for thing in things:
        base, _, more = keys.get(thing, "").strip().partition(" ")
        if thing in ("SOUND", "ADLIB", "GUS", "MPU"):
            addresses.append(_port(base))
        if thing == "SOUND" and re.fullmatch(r"\d{1,2}\.\d{1,2}", more.strip()):
            pairs.append(("DSP", more.strip()))
        if thing == "GUS" and (kb := _int(more)):
            pairs.append(("Memory", entry.fmt_kb(kb)))
    shown = sorted({a for a in addresses if a}, key=lambda a: int(a, 16))
    if shown:
        pairs.insert(0, ("Address", ", ".join(f"{a}h" for a in shown)))
    return pairs


def _part_specs(keys: Mapping[str, str], f: Finding) -> list[tuple[str, str]]:
    """What a part says about itself, as its specification's lines (ADR-0059). A
    monitor's are left out: what its EDID says of it is not used yet."""
    if f["kind"] == "disk":
        return entry.parse_specs(_disk_specs(keys, f))
    if f["kind"] == "drive":
        return entry.parse_specs(_drive_specs(keys, f))
    if f["kind"] == "video":
        return _video_specs(keys)
    if f["kind"] == "ports":
        return _ports_lines(keys)
    if f["kind"] == "nic":
        on_pci = nic_pci(keys)
        return _on_pci(on_pci[1], on_pci[2]) if on_pci is not None else []
    if f["signature"].startswith("pci:"):
        vendor, device, _cls = pciids.split(f["signature"][4:])
        return _on_pci(vendor, device)
    if f["ptype"] == "sound":
        return _sound_specs(keys, f)
    if f["thing"] == "EMS" and (kb := _int(keys.get("EMS_KB"))):
        return [("Size", entry.fmt_kb(kb))]
    return []


def _disk_specs(keys: Mapping[str, str], f: Finding) -> str:
    n = f["thing"].removeprefix("DISK")
    pairs = [("Kind", "Hard disk")]
    if keys.get(f"DISK{n}_TYPE", "").strip().upper() in ("ATA", "") and f["identifier"]:
        pairs.append(("Interface", "IDE"))
    if (kb := _int(keys.get(f"DISK{n}_KB"))) is not None:
        pairs.append(("Capacity", entry.fmt_kb(kb)))
    if chs := keys.get(f"DISK{n}_CHS", "").strip():
        pairs.append(("CHS", chs))
    return entry.build_specs(pairs)


# What each line of a part's specification is called where the survey says it filled it in.
_PART_WORDS = {
    "manufacturer": "maker",
    "model": "model",
    "Kind": "kind",
    "Interface": "interface",
    "Protocol": "protocol",
    "Capacity": "capacity",
    "CHS": "geometry",
    "Media": "media",
    "Size": "size",
    "Chip": "chip",
    "Type": "type",
    "Address": "address",
    "DSP": "DSP version",
    "Memory": "memory",
    "Ports": "ports",
    "UART": "UART",
    "Parallel mode": "parallel mode",
}


def _fill_parts(
    db: Session,
    s: Survey,
    keys: Mapping[str, str],
    found: list[Finding],
    texts: Mapping[str, list[str]],
    done: Filing,
) -> None:
    """Every part the survey settled, filled in with what it says about itself however
    it was answered (ADR-0059): known by its serial number or address, by its tag at the
    machine, by an answer remembered; fitted here, moved in, or on a bench. A part made
    by this survey was made with all of it, and the board is the machine's business."""
    made = {tag.upper() for kind, tag in done.made if kind == "part"}
    for f in found:
        if f["answer"] != PART or not f["part"] or f["kind"] in ("board", "extra"):
            continue
        if f["part"].upper() in made:
            continue
        if (part := _part(db, f["part"])) is not None:
            _fill_part(db, s, part, keys, f, texts, done)


def _fill_part(
    db: Session,
    s: Survey,
    part: Part,
    keys: Mapping[str, str],
    f: Finding,
    texts: Mapping[str, list[str]],
    done: Filing,
) -> None:
    """What a part the register has says about itself, written where its record has
    nothing, and never over what it has (ADR-0059). One with neither a maker nor a model
    is named as a new one would be, and a disk with no model gets the one it gives
    itself. The survey says what it filled in on the part, and so does the part's own
    history, dated with the survey."""
    words: list[str] = []
    if not (part.manufacturer or "").strip() and not (part.model or "").strip():
        maker, model = _made_as(keys, f, texts)
        for name, value in (("manufacturer", maker), ("model", model)):
            if value:
                setattr(part, name, value[:255])
                words.append(_PART_WORDS[name])
    elif (
        f["kind"] in ("disk", "drive")
        and not (part.model or "").strip()
        and (own := _disk_model(keys, f["thing"]))
    ):
        part.model = own[:255]
        words.append(_PART_WORDS["model"])
    specs = part.specs or ""
    have = {k.lower() for k, v in entry.parse_specs(specs) if k and v}
    for key, value in _part_specs(keys, f):
        if key in ("Ports", "UART", "Parallel mode") or not value or key.lower() in have:
            continue
        specs = entry.merge_spec(specs, key, value)
        words.append(_PART_WORDS.get(key, key.lower()))
    if f["kind"] == "ports":
        specs, written, differs = _merge_ports(specs, keys)
        words += [_PART_WORDS[line] for line in written]
        done.differs += [{**d, "field": f"{part.asset_id}'s {d['field']}"} for d in differs]
    if specs != (part.specs or ""):
        part.specs = specs
        specdb.write(db, part)
    if not words:
        return
    what = _joined(words)
    done.filled.append(f"{part.asset_id}'s {what}")
    row = add_log(db, part.asset_id, f"Filled in {what} in a survey of {s.machine}.", SURVEY_ENTRY)
    if row is not None:
        row.created_at = s.taken


def _rom_texts(s: Survey) -> dict[str, list[str]]:
    """The text in each ROM, by segment."""
    out: dict[str, list[str]] = {}
    for rom in roms_of(s):
        text = rom.get("text")
        if isinstance(text, list):
            out[str(rom.get("segment", ""))] = [str(x) for x in text]
    return out


# --- filling in what is empty --------------------------------------------------------------

_FILLED_WORDS = {
    "cpu": "CPU",
    "topbench": "TopBench score",
    "installed_ram": "memory",
    "os": "operating system",
    "manufacturer": "maker",
    "model": "model",
    "serial": "serial number",
    "drives": "drives",
    "BIOS": "BIOS",
    "FPU": "FPU",
    "Chipset": "chipset",
    # A bare board's score, on its own line (ADR-0058).
    "TopBench": "TopBench score",
}


def _fill_field(obj: Computer | Part, name: str, value: str, done: Filing, word: str = "") -> None:
    """Fill one field when it is empty, and otherwise note what was read if it differs."""
    if not value:
        return
    recorded = getattr(obj, name) or ""
    if not recorded:
        setattr(obj, name, value)
        done.filled.append(word or _FILLED_WORDS.get(name, name))
    elif str(recorded).strip().lower() != value.strip().lower():
        done.differs.append({"field": name, "recorded": str(recorded), "found": value})


def _newer_score(db: Session, s: Survey) -> bool:
    """Whether a survey of the same machine taken after this one ran TopBench: newer by
    when it was taken, then by the order it arrived, as ADR-0055 orders surveys. Such a
    survey has already said what the machine scores now (ADR-0058)."""
    later = db.query(Survey).filter(
        Survey.machine == s.machine,
        Survey.id != s.id,
        or_(Survey.taken > s.taken, and_(Survey.taken == s.taken, Survey.id > s.id)),
    )
    return any(topbench(keys_of(other)) is not None for other in later)


def _score(db: Session, s: Survey, c: Computer, score: int | None, done: Filing) -> None:
    """The TopBench score, which is the newest survey's (ADR-0058): filled in where none
    is recorded, and written over one that is, whoever recorded it and by however little
    it differs. Not through _fill_field: a score is a number, and only None is blank --
    a nought on file is a score somebody recorded, which is updated, not filled in."""
    if score is None or c.topbench == score or _newer_score(db, s):
        return
    if c.topbench is None:
        done.filled.append(_FILLED_WORDS["topbench"])
    else:
        done.corrected.append(
            {"field": "topbench", "recorded": str(c.topbench), "found": str(score), "how": UPDATED}
        )
    c.topbench = score


def _board_score(
    db: Session, s: Survey, board: Part, keys: Mapping[str, str], done: Filing
) -> None:
    """A bare board's TopBench score, on a line of its specification that says what it
    ran with (`TopBench: 1051 (Intel Pentium MMX-233, 64 MiB)`), since a score is the
    whole machine's and a board on the bench runs with whatever is to hand. The newest
    survey's, as a machine's is (ADR-0058)."""
    score = topbench(keys)
    if score is None or _newer_score(db, s):
        return
    kb = memory_kb(keys)
    ran_with = ", ".join(filter(None, (cpu_line(keys), entry.fmt_kb(kb) if kb else "")))
    line = f"{score} ({ran_with})" if ran_with else str(score)
    recorded = next(
        (v for k, v in entry.parse_specs(board.specs or "") if k.lower() == "topbench"), ""
    )
    if recorded == line:
        return
    board.specs = entry.merge_spec(board.specs or "", "TopBench", line)
    specdb.write(db, board)
    if recorded:
        done.corrected.append(
            {"field": "TopBench", "recorded": recorded, "found": line, "how": UPDATED}
        )
    else:
        done.filled.append(_FILLED_WORDS["topbench"])


def _written_short(c: Computer, keys: Mapping[str, str]) -> bool:
    """A memory total an older survey wrote short (ADR-0054): exactly the conventional
    memory this report gives, which is all a survey that could not see above 1 MiB
    under HIMEM.SYS had to write, on a machine this report finds memory above 1 MiB in.
    The caller has already seen that it is a bare total, as a survey writes one."""
    recorded = c.installed_ram_kb
    return (
        recorded is not None
        and recorded == _int(keys.get("RAMKB"))
        and bool(_int(keys.get("EXTKB")))
    )


def _bios_line(keys: Mapping[str, str], texts: Mapping[str, list[str]]) -> str:
    """The BIOS as the motherboard's BIOS line says it: maker, version and date, the
    date as the BIOS writes it, month first."""
    maker, version = romtext.bios(_bios_text(keys, texts))
    maker = maker or keys.get("BIOSVENDOR", "").strip()
    date = keys.get("BIOSDATE", "").strip()
    return " ".join(filter(None, (maker, version, date)))


def _spec_fill(db: Session, board: Part, pairs: list[tuple[str, str]], done: Filing) -> None:
    """Lines of a board's specification, each written where the board has none."""
    have = {k.lower(): v for k, v in entry.parse_specs(board.specs or "")}
    specs = board.specs or ""
    for key, value in pairs:
        if not value:
            continue
        if key.lower() in have and have[key.lower()]:
            if have[key.lower()].strip().lower() != value.strip().lower() and key in (
                "BIOS",
                "Chipset",
            ):
                done.differs.append({"field": key, "recorded": have[key.lower()], "found": value})
            continue
        specs = entry.merge_spec(specs, key, value)
        have[key.lower()] = value
        done.filled.append(_FILLED_WORDS.get(key, key))
    if specs != (board.specs or ""):
        board.specs = specs
        specdb.write(db, board)


def _socket(key: str, role: str, wanted: str) -> str:
    """The catalogue's own spelling of a chip for a socket, where one of its variants
    is the chip read off the machine (`BIOS 10/27/82`, `Intel 8087`)."""
    found = machines.chip(key, role)
    for variant in found["variants"] if found else []:
        if wanted and wanted.lower() in variant.lower():
            return variant
    return ""


def _fill(
    db: Session,
    s: Survey,
    keys: Mapping[str, str],
    found: list[Finding],
    subject: Computer | Part,
    board: Part | None,
    texts: Mapping[str, list[str]],
    done: Filing,
    filing: bool = True,
) -> None:
    on_board: list[tuple[str, str]] = []
    ports_on_board = False
    bios_line = _bios_line(keys, texts)
    fpu = next((f["name"] for f in found if f["thing"] == "FPU"), "")
    bios_in_socket = fpu_in_socket = False
    if isinstance(subject, Computer):
        c = subject
        _fill_field(c, "cpu", cpu_line(keys), done)
        # Written when the survey is filed, and not again when an answer on its page
        # fills the rest in: by then the score may be somebody else's to say.
        if filing:
            _score(db, s, c, topbench(keys), done)
        if (kb := memory_kb(keys)) is not None:
            mods, ram_chips = ramdb.read(db, c)
            # A bare total, which is how a survey writes one: no modules, chips or note.
            bare = not mods and not ram_chips and not c.installed_ram_note
            if bare and not c.installed_ram_kb:
                ramdb.write(db, c, total_kb=kb)
                done.filled.append("memory")
            elif c.installed_ram_kb != kb:
                memory = {
                    "field": "installed_ram",
                    "recorded": c.installed_ram or "",
                    "found": entry.fmt_kb(kb),
                }
                if bare and _written_short(c, keys):
                    ramdb.write(db, c, total_kb=kb)
                    done.corrected.append(memory)
                else:
                    done.differs.append(memory)
        _fill_field(c, "os", keys.get("OS", "").strip(), done)
        _fill_field(c, "manufacturer", said(keys.get("SYSTEM_MAKER")), done)
        _fill_maker(c, bios_maker(keys, texts), done, "maker")
        _fill_field(c, "model", said(keys.get("SYSTEM_MODEL")), done)
        _fill_field(c, "serial", said(keys.get("SYSTEM_SERIAL")), done)
        # A row for each drive answered as part of the machine that no row already
        # stands for (ADR-0048).
        if added := _rows_to_add(db, c, keys, found):
            drivedb.write(db, c, [*drivedb.read(db, c), *added])
            done.filled.append("drives")
        identity = machinedb.read(db, c)
        model_key = identity["model_key"]
        if model_key:
            roles = machines.roles(model_key)
            chips: dict[str, str] = {}
            date = keys.get("BIOSDATE", "").strip()
            if "bios" in roles and date:
                bios_in_socket = True
                if not identity["chips"].get("bios"):
                    chips["bios"] = _socket(model_key, "bios", date) or f"BIOS {date}"
            if "fpu" in roles and fpu:
                fpu_in_socket = True
                if not identity["chips"].get("fpu"):
                    chips["fpu"] = _socket(model_key, "fpu", fpu) or fpu
            if chips:
                machinedb.write(db, c, chips=chips)
                done.filled += ["BIOS" if role == "bios" else "FPU" for role in chips]
    if board is not None:
        if not bios_in_socket:
            on_board.append(("BIOS", bios_line))
        if fpu and not fpu_in_socket:
            on_board.append(("FPU", fpu))
        chipset = next((f["name"] for f in found if f["thing"] == "CHIPSET"), "")
        on_board.append(("Chipset", chipset))
        for f in found:
            if f["answer"] != MACHINE or f["kind"] == MACHINE:
                continue
            if f["kind"] == "video":
                on_board.append(("Onboard video", _video_name(f, texts)))
            elif f["kind"] == "ports":
                ports_on_board = True
            elif f["kind"] in ("card", "nic"):
                word = "network" if f["kind"] == "nic" else _built_in_word(f)
                on_board.append((f"Onboard {word}", _card_name(f, texts)))
        _spec_fill(db, board, on_board, done)
        if ports_on_board:
            _board_ports(db, board, keys, done)
        if filing and isinstance(subject, Part):
            _board_score(db, s, board, keys, done)
        if serial := said(keys.get("BOARD_SERIAL")):
            _fill_field(board, "serial", serial, done, "board's serial number")
        _fill_maker(board, bios_maker(keys, texts), done, "board's maker")


def _board_ports(db: Session, board: Part, keys: Mapping[str, str], done: Filing) -> None:
    """The ports answered as part of the machine, on its board's Onboard I/O ports by
    ADR-0059's rules, with their UART and Parallel mode lines."""
    specs, written, differs = _merge_ports(board.specs or "", keys)
    done.differs += differs
    if written:
        board.specs = specs
        specdb.write(db, board)
        done.filled.append("ports")


def _fill_maker(obj: Computer | Part, maker: str, done: Filing, word: str) -> None:
    """The maker a BIOS names, written where nothing is recorded and never set against
    what is: a badge can say otherwise, and an AT&T 6300 with its Olivetti BIOS is not
    a difference worth showing (ADR-0047)."""
    if maker and not (obj.manufacturer or "").strip():
        obj.manufacturer = maker
        done.filled.append(word)


def _built_in_word(f: Finding) -> str:
    if f["signature"].startswith("pci:"):
        _vendor, _device, cls = pciids.split(f["signature"][4:])
        return pciids.kind(cls)[1]
    return {"sound": "sound", "ram": "memory"}.get(f["ptype"], "card")


def _video_name(f: Finding, texts: Mapping[str, list[str]]) -> str:
    named = romtext.card(texts.get(f["segment"], [])) if f["segment"] else ""
    return named or f["name"]


def _card_name(f: Finding, texts: Mapping[str, list[str]]) -> str:
    named = romtext.card(texts.get(f["segment"], [])) if f["segment"] else ""
    if f["kind"] == "nic":
        return named or f["name"]
    return named or f["name"]


# --- Working, from the tests ---------------------------------------------------------------


def full_pass(keys: Mapping[str, str]) -> bool:
    """Every test passed, apart from those that do not apply to the machine. A test
    that was skipped counts against it, because it has not been run."""
    if keys.get("RESULT", "").strip().upper() != "PASS":
        return False
    results = [v.strip().upper() for k, v in keys.items() if k.startswith("TEST_")]
    return any(r == "PASS" for r in results) and all(r in ("PASS", "NA") for r in results)


def machine_tests(keys: Mapping[str, str]) -> str:
    """What a survey's tests said of the computer it was filed against (ADR-0062): PASS
    where every test passed, FAIL where one failed, and "" where neither did, as when a
    test was skipped and none failed, or the run was stopped part way."""
    if full_pass(keys):
        return "PASS"
    failed = any(v.strip().upper() == "FAIL" for k, v in keys.items() if k.startswith("TEST_"))
    return "FAIL" if failed else ""


def _condition(
    db: Session, s: Survey, keys: Mapping[str, str], subject: Computer | Part, done: Filing
) -> None:
    """Working from a full pass (MANUAL §23, "Working, from the tests").

    A computer is raised from any condition but Working and Restored (`below_working`),
    a chosen one too, as a verified board and a part whose own tests passed are (ADR-0065). Only by
    the newest survey that decided about it, as ADR-0062 orders them, so one filed late
    marks nothing; and by every such survey, so a Faulty written since the last one
    stands until the next. Its verdict must already be kept.

    A board surveyed on its own keeps ADR-0043's rule: a full pass fills a blank or
    Untested condition, and a Faulty one is pointed out unless its board tests verify it
    and mark it (ADR-0057), since `survey_verdicts` holds no board to order a pass by."""
    if not full_pass(keys):
        return
    recorded = (subject.condition or "").strip()
    if isinstance(subject, Computer):
        newest = _newest_verdicts(db, [subject.asset_id]).get(subject.asset_id.upper())
        if newest is None or newest[2] != s.id or not below_working(recorded):
            return
        subject.condition = "Working"
        if "condition" not in done.filled:
            done.filled.append("condition")
        return
    if recorded in ("", "Untested"):
        subject.condition = "Working"
        if "condition" not in done.filled:
            done.filled.append("condition")
    elif recorded == "Faulty":
        done.differs.append(
            {"field": "condition", "recorded": recorded, "found": "every test passed"}
        )


# --- Verified, from the board's tests --------------------------------------------------------

# tinydiag's tests of the board and its memory (ADR-0055). The rest are of cards and
# peripherals: the option ROMs, the ports, the keyboard (and its controller, which
# tinydiag tests only with a keyboard), the video memory and the floppy.
BOARD_TESTS = ("TICK", "CPU", "FPU", "ROM", "PIT", "DMA", "PIC", "NMI", "RTC", "RAM", "RAMSYS")
# There is always memory to test, so neither memory test is one that does not apply.
_MEMORY_TESTS = ("RAM", "RAMSYS")
# The HMA, which DOS may have (DOS=HIGH): then it is neither free to test nor memory the
# test missed.
_HMA_KB = 64
# How much more of the memory above 1 MiB may go untested (ADR-0060): the 128 KiB that a
# CD-ROM driver (UDVD2, for an IDE CD drive) keeps as its buffer, which the RAM test
# cannot reach while the driver holds it. The register cannot tell what held the memory,
# or whether anything did, so this is an amount and not a reason.
_UNTESTED_KB = 128
# How much of the memory above 1 MiB the RAM test reached through the XMS driver, which
# tinydiag 0.14.0 says only in its detail: `516K, 15156K XMS, HMA: March-U, bus ok`.
_REACHED = re.compile(r"\b(\d+)K XMS\b")
# The clock test's failures that its battery explains (ADR-0056), as tinydiag words
# them in DETAIL_RTC: what the battery keeps was lost, as when a flat or missing one
# starts the clock at 1 January 1980. The clock's memory said not valid, its SET bit
# left on, its divider stopped, the CMOS's power or checksum lost. A clock that runs
# and fails (its seconds wrong, IRQ8 lost) is the board's, and still counts.
_BATTERY = re.compile(
    r"^(battery flat|clock halted|oscillator off|BIOS: CMOS lost power|BIOS: CMOS checksum bad"
    r"|CMOS checksum:)",
    re.IGNORECASE,
)
_BATTERY_WORDS = "the clock's battery does not count"


class BoardTests(NamedTuple):
    """What a report's board tests said of the board: PASS, FAIL, or "" where they
    decided nothing; and why, in words (the tests that failed, what was not tested,
    or, for a pass, what was left out: the clock's battery, or what memory went
    untested)."""

    result: str
    why: str


def clock_battery(keys: Mapping[str, str]) -> bool:
    """Whether the clock test failed on what its battery keeps, which does not count
    against the board (ADR-0056)."""
    return keys.get("TEST_RTC", "").strip().upper() == "FAIL" and bool(
        _BATTERY.match(keys.get("DETAIL_RTC", "").strip())
    )


def untested_kb(keys: Mapping[str, str]) -> int | None:
    """How much of the memory above 1 MiB the RAM test did not reach, in KiB, the HMA
    aside. A processor before the 286 has none. On a later one it is what the BIOS
    counts, less the HMA and less what was reached through the XMS driver, so a survey
    run without one has reached none of it. None where the report does not say how much
    there is above 1 MiB."""
    if keys.get("CPU", "").strip().upper().startswith(("808", "8018", "V2", "V3")):
        return 0
    above = _int(keys.get("EXTKB"))
    if above is None:
        return None
    reached = _REACHED.search(keys.get("DETAIL_RAM", ""))
    return max(0, above - _HMA_KB - (int(reached.group(1)) if reached else 0))


def board_tests(keys: Mapping[str, str]) -> BoardTests:
    """How the board's tests went (MANUAL §23, "Verified, from the board's tests"). A
    failure is a failure whatever else was run. Otherwise each must have passed or not
    applied, and no more than 128 KiB of the memory above 1 MiB gone untested
    (ADR-0060), or the survey says nothing either way: a test skipped or never run has
    not been run. A clock that failed on its battery is taken as not applying, as a
    clock on an XT is (ADR-0056)."""
    results = {name: keys.get(f"TEST_{name}", "").strip().upper() for name in BOARD_TESTS}
    battery = clock_battery(keys)
    if battery:
        results["RTC"] = "NA"
    failed = [_TEST_WORDS.get(name, name) for name, result in results.items() if result == "FAIL"]
    if failed:
        return BoardTests("FAIL", ", ".join(failed))
    if any(r != "PASS" and (r != "NA" or n in _MEMORY_TESTS) for n, r in results.items()):
        return BoardTests("", "not every board test was run")
    untested = untested_kb(keys)
    if untested is None:
        # No count to give: the report did not say how much there is above 1 MiB.
        return BoardTests("", "the memory above 1 MiB was not all tested")
    memory = f"{untested}K of the memory above 1 MiB was not tested"
    if untested > _UNTESTED_KB:
        return BoardTests("", memory)
    left_out = [_BATTERY_WORDS] if battery else []
    if untested:
        left_out.append(memory)
    return BoardTests("PASS", "; ".join(left_out))


def board_words(keys: Mapping[str, str]) -> str:
    """How the board's tests went, for the survey's page: `Passed`, `Passed (the
    clock's battery does not count)`, `Passed (128K of the memory above 1 MiB was not
    tested)`, `Failed (RAM)`, or why they decided nothing."""
    said = board_tests(keys)
    if said.result == "PASS":
        return f"Passed ({said.why})" if said.why else "Passed"
    if said.result == "FAIL":
        return f"Failed ({said.why})"
    return said.why[:1].upper() + said.why[1:]


def _tested_board(
    db: Session, found: list[Finding], subject: Computer | Part, board: Part | None, machine: str
) -> str | None:
    """The motherboard a survey's board tests were of: the one it answered for its
    motherboard (the board itself, the board fitted in the machine, or the machine where
    its board is part of its own record), or, where the report said nothing of a board,
    the board filed against or fitted. None while that answer is still to come, and
    where there is no board."""
    f = next((x for x in found if x["kind"] == "board"), None)
    if f is not None:
        if f["answer"] == PART and f["part"]:
            return f["part"].upper()
        return machine.upper() if f["answer"] == MACHINE else None
    if board is not None:
        return board.asset_id.upper()
    return machine.upper() if keeps_bios(db, subject) else None


class Verified(NamedTuple):
    """A thing's Verified: the survey that gave it, when that survey was taken, and the
    program that ran its tests (`TINYDIAG 0.14.0`). On a computer showing its
    motherboard's (ADR-0056), `board` is that board's tag."""

    survey: int
    taken: datetime
    program: str
    board: str = ""


def _board_verdicts(
    db: Session, tags: Iterable[str] | None = None
) -> dict[str, tuple[datetime, int]]:
    """{board: (when, survey)} for every board, or every one of `tags`, that its board
    tests verify: the newest survey of it that decided passed it (ADR-0055). Newest by
    when it was taken, so a survey filed late does not outvote a newer one."""
    query = db.query(Survey.board, Survey.board_result, Survey.taken, Survey.id).filter(
        Survey.board.is_not(None), Survey.board_result != ""
    )
    if tags is not None:
        wanted = {t.upper() for t in tags if t}
        if not wanted:
            return {}
        query = query.filter(Survey.board.in_(wanted))
    newest: dict[str, tuple[str, datetime, int]] = {}
    for board, result, taken, sid in query.order_by(Survey.taken, Survey.id):
        newest[(board or "").upper()] = (result, taken, sid)
    return {tag: (taken, sid) for tag, (result, taken, sid) in newest.items() if result == "PASS"}


def _newest_verdicts(
    db: Session, tags: Iterable[str] | None = None
) -> dict[str, tuple[str, datetime, int]]:
    """{tag: (PASS or FAIL, when, survey)}: the newest kept verdict on each part or
    computer, or each of `tags`, that a survey decided about by anything but its board
    tests (ADR-0062), newest as ADR-0055 orders surveys."""
    query = db.query(SurveyVerdict.asset_id, SurveyVerdict.result, Survey.taken, Survey.id).join(
        Survey, Survey.id == SurveyVerdict.survey_id
    )
    if tags is not None:
        wanted = {t.upper() for t in tags if t}
        if not wanted:
            return {}
        query = query.filter(SurveyVerdict.asset_id.in_(wanted))
    newest: dict[str, tuple[str, datetime, int]] = {}
    for tag, result, taken, sid in query.order_by(Survey.taken, Survey.id):
        newest[tag.upper()] = (result, taken, sid)
    return newest


def verified(db: Session, tags: Iterable[str] | None = None) -> dict[str, tuple[datetime, int]]:
    """{tag: (when, survey)} for everything, or every one of `tags`, that a survey has
    verified (ADR-0062): a board whose newest board tests to decide passed (ADR-0055),
    and a part or a computer whose newest verdict did. Where both are of one thing, a
    machine whose board is part of its own record, the newer survey is the one named."""
    found = _board_verdicts(db, tags)
    for tag, (result, taken, sid) in _newest_verdicts(db, tags).items():
        if result == "PASS" and (tag not in found or (taken, sid) > found[tag]):
            found[tag] = (taken, sid)
    return found


def program(keys: Mapping[str, str]) -> str:
    """The survey program and its version, as its report names them."""
    return " ".join(filter(None, (keys.get("TOOL", "").strip(), keys.get("VERSION", "").strip())))


def verification(db: Session, tag: str) -> Verified | None:
    """A thing's Verified, for its page; None where it is not verified."""
    found = verified(db, [tag]).get(tag.upper())
    if found is None:
        return None
    taken, sid = found
    s = db.get(Survey, sid)
    return Verified(sid, taken, program(keys_of(s)) if s is not None else "")


def machine_verification(db: Session, tag: str) -> Verified | None:
    """A computer's Verified, for its page: its own, where every test passed (ADR-0062)
    or its board is part of its own record, or else the Verified of a motherboard fitted
    in it, which names the board (ADR-0056). None where neither is."""
    own = verification(db, tag)
    if own is not None:
        return own
    fitted = (
        db.query(Part.asset_id)
        .filter(Part.inside_id == tag.upper(), Part.type == "motherboard")
        .order_by(Part.asset_id)
    )
    for (board,) in fitted:
        found = verification(db, board)
        if found is not None:
            return found._replace(board=board.upper())
    return None


def marked(db: Session, tags: Iterable[str] | None = None) -> set[str]:
    """The tags, of everything or of `tags`, that carry the blue check (ADR-0056,
    ADR-0062): everything a survey has verified (a board, a machine whose board is part
    of its own record, a computer whose every test passed, a part whose own tests
    passed), and every computer with a verified motherboard fitted in it."""
    shown = set(verified(db))
    if not shown:
        return set()
    holders = {
        (inside or "").upper()
        for (inside,) in db.query(Part.inside_id).filter(
            Part.asset_id.in_(shown), Part.type == "motherboard", Part.inside_id.is_not(None)
        )
    }
    machines = (
        {c.upper() for (c,) in db.query(Computer.asset_id).filter(Computer.asset_id.in_(holders))}
        if holders
        else set()
    )
    shown |= machines
    if tags is not None:
        shown &= {t.upper() for t in tags if t}
    return shown


# The conditions that say a thing works, compared without regard to case. Restored says
# more than Working does.
_SAYS_WORKING = frozenset({"working", "restored"})


def below_working(condition: str | None) -> bool:
    """Whether a survey that passes a thing raises its condition to Working: a board its
    board tests verify (ADR-0057), a part whose own tests passed (ADR-0061), a computer
    whose every test passed (ADR-0065). Every condition does but Working and Restored:
    blank, Untested, Partially working, Faulty, For parts/repair, and a word somebody
    typed outside the list (`RAM fault`), since a passing test is the newest word on the
    thing (ADR-0065)."""
    return (condition or "").strip().casefold() not in _SAYS_WORKING


def _mark_working(db: Session, tag: str) -> str | None:
    """Mark what a survey has just verified Working, where its condition is below that
    (ADR-0057): the board, or the machine whose board is part of its own record, and
    never the computer a board is fitted in. The condition it replaced, blank included,
    for the history to say; None where it changed nothing."""
    thing = _subject(db, tag)
    if thing is None or not below_working(thing.condition):
        return None
    was = (thing.condition or "").strip()
    thing.condition = "Working"
    return was


def _point_board_tests(
    db: Session,
    s: Survey,
    board: str | None,
    keys: Mapping[str, str],
    done: Filing,
    own_line: bool,
) -> str:
    """Say which board the survey's board tests were of, and where that changes whether
    the board is verified, say so in its history, dated with the survey. A survey of the
    board itself whose own line is still to be written (`own_line`) gets the words for
    the end of that line instead, back from here.

    A survey that verifies the board -- its tests passed, and it is the newest of the
    board's surveys to decide -- marks it Working as well (ADR-0057). Every one does, and
    not only the one that first verified it, since somebody may have written Faulty on
    the board in between; so the board's line can be about that alone."""
    before = board is not None and board in _board_verdicts(db, [board])
    s.board = board
    db.flush()
    if board is None:
        return ""
    deciding = _board_verdicts(db, [board]).get(board)
    now = deciding is not None
    was = _mark_working(db, board) if deciding is not None and deciding[1] == s.id else None
    marked = was is not None
    # A condition somebody chose is said, so that what it said is not lost (ADR-0065).
    chosen = was if was and was.casefold() != "untested" else ""
    if now == before and not marked:
        return ""
    if own_line and board == (s.machine or "").upper():
        if marked:
            # The machine's own line says Marked Working, and a Faulty that every test
            # passing would otherwise have pointed out is no longer a difference.
            if "condition" not in done.filled:
                done.filled.append("condition")
            done.differs[:] = [d for d in done.differs if d["field"] != "condition"]
            done.was = done.was or chosen
        if now == before:
            return ""
        return "Verified." if now else "No longer verified."
    if now == before:
        line = f"Marked Working in a survey of {s.machine}." + (
            f" It was {chosen}." if chosen else ""
        )
    elif now:
        line = f"Verified in a survey of {s.machine}." + (" Marked Working." if marked else "")
        line += f" It was {chosen}." if chosen else ""
    else:
        # Only this survey's verdict was added, so a board that stopped being verified
        # did so because the survey failed it.
        line = f"No longer verified: a survey of {s.machine} failed ({board_tests(keys).why})."
    row = add_log(db, board, line, SURVEY_ENTRY)
    if row is not None:
        row.created_at = s.taken
    return ""


def board_line(db: Session, s: Survey) -> str:
    """What the survey said of its board, for the machine's screen: its board tests,
    and whether the board is verified now."""
    if not s.board:
        return ""
    said = board_tests(keys_of(s))
    now = s.board in _board_verdicts(db, [s.board])
    if said.result == "PASS":
        head = "Board tests passed"
    elif said.result == "FAIL":
        head = f"Board tests failed ({said.why})"
    else:
        head = said.why[:1].upper() + said.why[1:]
    state = "verified" if now else "not verified"
    if not said.result and now:
        state = "still verified"
    return f"{head}: {s.board} is {state}."


# --- Working, from a part's own test --------------------------------------------------------

# A part whose own test passed is raised to Working as a verified board is
# (`below_working`, ADR-0057), over a condition somebody chose as well (ADR-0061). A
# failure of its own test is pointed out on the survey's page against a condition that
# says it works (_SAYS_WORKING) instead.
# How a part a survey marked Working is kept among what it filled in (`RH-K7Q2's
# condition`), as what it filled in on a part is (`RH-K7Q2's capacity`, ADR-0059).
_CONDITION_OF = "'s condition"
# A floppy drive's own test (ADR-0061): the floppy test as it went for drive A: or B:,
# read from its detail, since one test covers the controller and both drives.
_DRIVE_A = "FDC:A"
_DRIVE_B = "FDC:B"
# The floppy test's detail where it read every track of the disk in A: (tinydiag's
# `80 cyl x 2 sides, write ok, 300.1 rpm`), and where it wrote every track of B: too
# (`, B: ok`, with /WRITEB). It passes without reading A: where A: is empty (`IRQ6 ok;
# no disk in A: to read`), which shows the controller and nothing of the drive.
_READ_A = re.compile(r"^\d+ cyl x \d side")
_WROTE_B = ", B: ok"
# The memory tests, which test all the memory the PC counts and not one card's.
_RAM_TESTS = ["RAM", "RAMSYS"]
# A part's own tests in its history line's words, where they are not the board's.
_OWN_TEST_WORDS = {"RAM": "memory", "RAMSYS": "memory", _DRIVE_A: "floppy", _DRIVE_B: "floppy"}


class PartTest(NamedTuple):
    """What a survey's tests said of one part (ADR-0061): PASS, FAIL, or "" where they
    decided nothing; and why, in words for its history and the survey's page."""

    result: str
    why: str


def _has_floppy(db: Session, tag: str) -> bool:
    """Whether a card's record lists a floppy controller among its ports."""
    row = db.query(PartPort.id).filter(PartPort.part_id == tag, PartPort.port == "Floppy")
    return row.first() is not None


def _floppy_controller(db: Session, machine: str) -> str:
    """The tag of the one part fitted directly in a machine whose record lists a floppy
    controller among its ports, a card of its own (ADR-0063): the controller the floppy
    test reset and read through, where no other part in the machine, its motherboard
    included, lists one. "" where none does, where two do, since the survey cannot tell
    which answered at 3F0h, and where the one that does is the motherboard, which goes
    by its own tests (ADR-0055)."""
    if not machine:
        return ""
    fitted = (
        db.query(Part.asset_id, Part.type)
        .join(PartPort, PartPort.part_id == Part.asset_id)
        .filter(
            Part.inside_id == machine.upper(),
            Part.disposed.is_(False),
            PartPort.port == "Floppy",
        )
        .distinct()
        .all()
    )
    if len(fitted) != 1 or fitted[0][1] == "motherboard":
        return ""
    return fitted[0][0].upper()


def _is_memory(db: Session, tag: str) -> bool:
    """Whether a part is a memory card or module: the part form's Memory type."""
    part = _part(db, tag)
    return part is not None and part.type == "ram"


def _own_tests(db: Session, keys: Mapping[str, str], f: Finding) -> list[str] | None:
    """The tests, by tinydiag's names, of the part a finding names (ADR-0061): the video
    memory, for the video card; the serial and parallel tests for the card with the
    ports, as it has those ports, and the floppy test where its record lists a floppy
    controller, since the survey cannot tell whose controller answered; the floppy test
    as it went for drive A: or B:, for that drive; and both memory tests, for a memory
    card given under Anything else, since its memory is among what the PC counts and
    they test all of that. None where no test is of it. The network card needs none, and
    has none: the survey came through it."""
    tag = (f["part"] or "").upper()
    if f["kind"] == "video":
        return ["VRAM"]
    if f["kind"] == "nic":
        return []
    if f["kind"] == "ports":
        serial, parallel = _ports(keys)
        tests = (["COM"] if serial else []) + (["LPT"] if parallel else [])
        return tests + (["FDC"] if _has_floppy(db, tag) else [])
    if f["thing"] in ("FLOPPY1", "FLOPPY2"):
        return [_DRIVE_A if f["thing"] == "FLOPPY1" else _DRIVE_B]
    if f["kind"] == "extra" and _is_memory(db, tag):
        return list(_RAM_TESTS)
    return None


def _result(keys: Mapping[str, str], name: str) -> str:
    """How one of a part's own tests went: its TEST_ key, or for a floppy drive the
    floppy test as it went for that drive. Drive A: passes where the test read every
    track of its disk, and fails where the test failed on A: (its boot sector, a track,
    its speed or the write); drive B: passes where /WRITEB wrote every track of it, and
    fails where a track of it would not write. A controller that did not answer, and a
    test that passed with no disk in A:, say nothing of either drive."""
    result = keys.get(f"TEST_{name.partition(':')[0]}", "").strip().upper()
    if name not in (_DRIVE_A, _DRIVE_B):
        return result
    detail = keys.get("DETAIL_FDC", "").strip()
    if name == _DRIVE_A:
        passed, failed = bool(_READ_A.match(detail)), detail.startswith("A:")
    else:
        passed, failed = detail.endswith(_WROTE_B), detail.startswith("B:") and " at cyl " in detail
    if result == "PASS":
        return "PASS" if passed else ""
    return "FAIL" if result == "FAIL" and failed else ""


def _verdict(keys: Mapping[str, str], tests: list[str]) -> PartTest:
    """A part's own tests, together: a failure fails it, and otherwise each must have
    passed or it decides nothing. NA among them is a test that did not try the part (a
    floppy controller with no drive), so it decides nothing either. A memory card is
    shown working only where all the memory was tested, as a verified board's is: no
    more than 128 KiB above 1 MiB left out (ADR-0060)."""
    results = {name: _result(keys, name) for name in tests}
    if not results:
        return PartTest("PASS", "the survey came through it")
    plural = "s" if len(results) > 1 else ""

    def words(names: list[str]) -> str:
        said = [_OWN_TEST_WORDS.get(n) or _TEST_WORDS.get(n, n) for n in names]
        return _joined(list(dict.fromkeys(said)))

    failed = [name for name, r in results.items() if r == "FAIL"]
    if failed:
        return PartTest("FAIL", f"its {words(failed)} test{'s' if len(failed) > 1 else ''} failed")
    if any(r != "PASS" for r in results.values()):
        return PartTest("", "not every test of it was run")
    if "RAM" in results:
        untested = untested_kb(keys)
        if untested is None:
            return PartTest("", "the memory above 1 MiB was not all tested")
        if untested > _UNTESTED_KB:
            return PartTest("", f"{untested}K of the memory above 1 MiB was not tested")
    return PartTest("PASS", f"its {words(list(results))} test{plural} passed")


def part_tests(
    db: Session, keys: Mapping[str, str], found: list[Finding], machine: str = ""
) -> dict[str, PartTest]:
    """What a survey's tests said of each part of its own that a test is of (MANUAL §23,
    "A part its own test shows working"), by tag: the video card, the network card, the
    card with the ports, a floppy drive, a memory card, and the floppy controller fitted
    in the `machine` the survey was filed against. A part given for more than one of
    them is judged on all their tests together. A card given for the expanded memory the
    survey found decides nothing, since no test reaches expanded memory. Built into the
    motherboard, left out or not answered yet, a finding names no part, and the
    motherboard goes by its own tests (ADR-0055)."""
    tests_of: dict[str, list[str]] = {}
    expanded: set[str] = set()
    for f in found:
        if f["answer"] != PART or not f["part"]:
            continue
        if f["thing"] == "EMS":
            expanded.add(f["part"].upper())
        tests = _own_tests(db, keys, f)
        if tests is not None:
            tests_of.setdefault(f["part"].upper(), []).extend(tests)
    # No finding is a floppy controller of its own, so the card the ports were given as
    # is the only one a finding gives the floppy test to. Where none took it, it is the
    # machine's one floppy controller's, fitted in it, which nothing need have answered
    # for (ADR-0063).
    if not any("FDC" in tests for tests in tests_of.values()):
        controller = _floppy_controller(db, machine)
        if controller:
            tests_of.setdefault(controller, []).append("FDC")
    return {
        tag: PartTest("", "its expanded memory is not tested")
        if tag in expanded
        else _verdict(keys, list(dict.fromkeys(tests)))
        for tag, tests in tests_of.items()
    }


def _part_verdicts(
    db: Session, keys: Mapping[str, str], found: list[Finding], subject: Computer | Part | None
) -> dict[str, tuple[Part, PartTest]]:
    """The parts this survey's own tests decided about, passed or failed, by tag, with
    the part itself. A motherboard is the board tests' (ADR-0055), and a tag no longer
    in the register is told nothing. A bare board has no floppy controller fitted in it
    to be told about."""
    machine = subject.asset_id if isinstance(subject, Computer) else ""
    decided: dict[str, tuple[Part, PartTest]] = {}
    for tag, said in part_tests(db, keys, found, machine).items():
        part = _part(db, tag)
        if said.result and part is not None and part.type != "motherboard":
            decided[tag] = (part, said)
    return decided


def _keep_verdicts(
    db: Session,
    s: Survey,
    keys: Mapping[str, str],
    parts: Mapping[str, tuple[Part, PartTest]],
    subject: Computer | Part | None,
) -> None:
    """Keep what this survey's tests decided about each thing but its board (ADR-0062):
    the computer it was filed against, where every test passed or one failed, and each
    part its own tests decided about. Written afresh each time, so an answer given on
    the survey's page moves what it said to the part given."""
    db.query(SurveyVerdict).filter(SurveyVerdict.survey_id == s.id).delete()
    said = {tag: test.result for tag, (_, test) in parts.items()}
    whole = machine_tests(keys)
    if isinstance(subject, Computer) and whole:
        said[subject.asset_id.upper()] = whole
    db.add_all(SurveyVerdict(survey_id=s.id, asset_id=tag, result=r) for tag, r in said.items())
    db.flush()


def _point_part_tests(
    db: Session,
    s: Survey,
    keys: Mapping[str, str],
    found: list[Finding],
    done: Filing,
    subject: Computer | Part | None,
    only: str | None = None,
) -> None:
    """Keep this survey's verdicts, and say what they change of each part its own tests
    decided about (ADR-0061, ADR-0062); `only` the one part an answer on the page has
    just given, or "" for none.

    A part whose test passed, in the newest survey to decide about it, is marked Working
    from any condition below that, a chosen one too, as a verified board is (ADR-0057),
    and every survey that passes it raises it again. One already Working or Restored is
    left, and where this survey gave it the check its history says so; where this survey
    took the check away, its history says why. A part recorded Working or Restored whose
    test failed is pointed out instead: a survey never writes Faulty."""
    parts = _part_verdicts(db, keys, found, subject)
    before = _newest_verdicts(db, parts)
    _keep_verdicts(db, s, keys, parts, subject)
    after = _newest_verdicts(db, parts)
    for tag, (part, said) in parts.items():
        if only is not None and tag != only.upper():
            continue
        checked = before.get(tag, ("",))[0] == "PASS"
        newest = after.get(tag)
        recorded = (part.condition or "").strip()
        was = recorded.casefold()
        line = ""
        if newest is not None and newest[2] == s.id and said.result == "PASS":
            if below_working(was):
                part.condition = "Working"
                done.filled.append(f"{tag}{_CONDITION_OF}")
                # A condition somebody chose is said, so that what it said is not lost.
                chosen = f" It was {recorded}." if was not in ("", "untested") else ""
                line = f"Marked Working in a survey of {s.machine}: {said.why}.{chosen}"
            elif not checked:
                line = f"Verified in a survey of {s.machine}: {said.why}."
        elif checked and (newest is None or newest[0] != "PASS"):
            # Only this survey's verdict changed, so it is what took the check away.
            line = f"No longer verified: {said.why} in a survey of {s.machine}."
        if said.result == "FAIL" and was in _SAYS_WORKING:
            done.differs.append(
                {"field": f"{tag}{_CONDITION_OF}", "recorded": recorded, "found": said.why}
            )
        if line:
            row = add_log(db, tag, line, SURVEY_ENTRY)
            if row is not None:
                row.created_at = s.taken


def _filled_words(filled: list[str], too: bool = False) -> tuple[str, str]:
    """What a survey filled in, as two sentences for its history line and its receipt,
    either of them empty: the fields (`Filled in CPU and RH-K7Q2's capacity.`), and the
    parts it marked Working (`Marked RH-K7Q2 Working.`, ADR-0061), `too` where the line
    has just said the machine was. The machine's own condition is said apart."""
    words = [w for w in filled if w != "condition" and not w.endswith(_CONDITION_OF)]
    marked = [w.removesuffix(_CONDITION_OF) for w in filled if w.endswith(_CONDITION_OF)]
    return (
        f"Filled in {_joined(words)}." if words else "",
        f"Marked {_joined(marked)} Working{' too' if too else ''}." if marked else "",
    )


# --- ROMs ------------------------------------------------------------------------------------


def _owner(f: Finding | None, subject: Computer | Part, board: Part | None) -> str | None:
    """What a ROM's file is linked to: the card it is on, or the machine (or its board)
    when the card is part of it. None where it is not decided yet, or left out."""
    if f is None or f["answer"] is None or f["answer"] == OUT:
        return None
    if f["answer"] == PART:
        return f["part"]
    return (board or subject).asset_id


def _keep_roms(
    db: Session,
    s: Survey,
    keys: Mapping[str, str],
    found: list[Finding],
    roms: Mapping[str, bytes],
    subject: Computer | Part,
    board: Part | None,
    texts: Mapping[str, list[str]],
) -> None:
    by_name = {name.upper(): data for name, data in roms.items()}
    by_segment = {f["segment"]: f for f in found if f["segment"]}
    kept = roms_of(s)
    for rom in kept:
        segment = str(rom.get("segment", ""))
        data = by_name.get(str(rom.get("filename", "")).upper(), b"")
        if not data:
            continue
        size = rom.get("size")
        if _is_bios(segment, size if isinstance(size, int) else len(data)):
            owner: str | None = (board or subject).asset_id
            note = "BIOS, " + (_bios_line(keys, texts) or "as read by a survey")
        else:
            f = by_segment.get(segment)
            if f is not None and f["answer"] == OUT:
                continue
            owner = _owner(f, subject, board)
            what = romtext.card(texts.get(segment, []))
            note = f"option ROM at {segment}" + (f", {what}" if what else "")
        stored = filesdb.keep_rom(db, str(rom.get("filename", "ROM.BIN")), data, note, owner)
        if stored is None:
            continue
        rom["file"] = stored.file.id
        # A copy that is the kept ROM read again, with bytes of its own that are not ROM,
        # keeps them here, so the copy as it was read can be had again (ADR-0064).
        rom.pop("differs", None)
        rom.pop("delta", None)
        if stored.delta:
            rom["differs"], rom["delta"] = stored.differs, stored.delta
        if owner:
            filesdb.link(db, stored.file.id, owner)
    s.roms = json.dumps(kept)


def rom_as_read(db: Session, s: Survey, n: int) -> tuple[str, bytes, StoredFile] | None:
    """The `n`th ROM a survey copied (from 1), as it was read: its name, its bytes, and
    the file those are kept in. The file's own bytes, unless the copy was the file read
    again with bytes of its own, which its delta puts back. None where the survey kept no
    file of it, or the file is gone."""
    roms = roms_of(s)
    if not 1 <= n <= len(roms):
        return None
    rom = roms[n - 1]
    file_id = rom.get("file")
    row = db.get(StoredFile, file_id) if isinstance(file_id, int) else None
    if row is None:
        return None
    try:
        data = filesdb.path_of(row).read_bytes()
    except OSError:
        return None
    kept_delta = rom.get("delta")
    if isinstance(kept_delta, str) and kept_delta:
        try:
            data = romreads.rebuilt(data, kept_delta)
        except ValueError:
            return None
    return str(rom.get("filename") or row.filename), data, row


# --- what was expected and not found ------------------------------------------------------------


def _missing(db: Session, t: tree.Tree, machine: str, found: list[Finding]) -> list[str]:
    """What the register has in the machine that the survey would have seen and did
    not: a hard disk with a serial number, when the survey read the disks; a part a
    remembered answer named, when the survey did not find that thing again."""
    out: list[str] = []
    serials = {f["identifier"] for f in found if f["id_kind"] == "disk"}
    if any(f["kind"] == "disk" for f in found):
        for tag in t.within(machine):
            part = db.get(Thing, tag)
            if (
                isinstance(part, Part)
                and part.type == "storage"
                and part.serial
                and part.serial not in serials
                and not on_bench(db, t, tag)
            ):
                out.append(tag)
    signatures = {(f["signature"][:191], f["nth"]) for f in found if f["signature"]}
    for row in db.query(SurveyAnswer).filter(
        SurveyAnswer.machine == machine, SurveyAnswer.answer == PART
    ):
        if (
            (row.thing, row.nth) not in signatures
            and row.part
            and row.part not in out
            and t.machine(row.part.upper()) == machine
        ):
            out.append(row.part)
    return out


# --- the history line ----------------------------------------------------------------------------

# What a test is called in a history line, where its key is not a word a reader knows.
_TEST_WORDS = {
    "FDC": "floppy",
    "KBD": "keyboard",
    "COM": "serial",
    "LPT": "parallel",
    "RTC": "clock",
    "VRAM": "video memory",
    "RAMSYS": "memory in use",
    "OPTROM": "option ROMs",
    "TICK": "timer tick",
}


def _hours(elapsed: str) -> str:
    bits = [int(b) for b in elapsed.split(":") if b.isdigit()]
    if len(bits) == 3:
        h, m, _ = bits
    elif len(bits) == 2:
        h, m = 0, bits[0]
    else:
        return ""
    if h:
        return f"{h} hour{'s' if h != 1 else ''}"
    return f"{m} minute{'s' if m != 1 else ''}"


def _joined(words: list[str]) -> str:
    unique = list(dict.fromkeys(words))
    if len(unique) <= 1:
        return "".join(unique)
    return ", ".join(unique[:-1]) + " and " + unique[-1]


def tests_line(keys: Mapping[str, str]) -> str:
    """How the tests went, as the start of the history line."""
    result = keys.get("RESULT", "").strip().upper()
    tests = {k[5:]: v.strip().upper() for k, v in keys.items() if k.startswith("TEST_")}
    failed = [_TEST_WORDS.get(name, name) for name, v in tests.items() if v == "FAIL"]
    # Of the tests that apply: one that does not (a clock on an XT) is no test at all.
    total = _int(keys.get("TESTS")) or len(tests)
    not_applying = _int(keys.get("NA"))
    if not_applying is None:
        not_applying = sum(1 for v in tests.values() if v == "NA")
    total = max(total - not_applying, 0)
    if result == "ABORTED":
        return "the tests were stopped before they finished"
    if failed or result == "FAIL":
        n = _int(keys.get("FAILED")) or len(failed) or 1
        named = f" ({', '.join(failed)})" if failed else ""
        return f"{n} of {total} test{'s' if total != 1 else ''} failed{named}"
    if result == "PASS":
        # Every test that applies, that is: one that was skipped or never run has not
        # passed, and the line says so rather than calling the run clean.
        passed = sum(1 for v in tests.values() if v == "PASS")
        skipped = sum(1 for v in tests.values() if v == "SKIP")
        not_run = sum(1 for v in tests.values() if v == "NOTRUN")
        if skipped or not_run:
            bits = [f"{passed} of {total} test{'s' if total != 1 else ''} passed"]
            bits += [f"{skipped} skipped"] if skipped else []
            bits += [f"{not_run} not run"] if not_run else []
            line = ", ".join(bits)
        else:
            line = "every test passed"
        if keys.get("MODE", "").strip().upper() == "SOAK":
            passes = _int(keys.get("PASSES"))
            how_long = _hours(keys.get("ELAPSED", ""))
            if passes and how_long:
                line += f", {passes} passes over {how_long}"
        return line
    return "no tests were run"


def _corrected(c: Mapping[str, str]) -> str:
    """A correction in the history's words: `Corrected memory from 639 KiB to 16 MiB.`,
    or for a TopBench score, `Updated TopBench score from 1049 to 1083.` Not a fill,
    since something was there, and said so wherever it is told."""
    word = _FILLED_WORDS.get(c["field"], c["field"])
    said = "Updated" if c.get("how") == UPDATED else "Corrected"
    return f"{said} {word} from {c['recorded']} to {c['found']}."


def corrections(s: Survey) -> list[str]:
    """What a survey corrected, a sentence each, for its page and its receipt."""
    return [_corrected(c) for c in cast(list[dict[str, str]], json.loads(s.corrected or "[]"))]


def _history(db: Session, s: Survey, keys: Mapping[str, str], done: Filing) -> None:
    """One line on the machine's history, marked survey and dated when it was taken.
    It is public, as every history line is, and says nothing that is not: no serial
    number, no address, nowhere anything is kept."""
    if s.log_id is not None or not s.machine:
        return
    filled, marked = _filled_words(done.filled, too="condition" in done.filled)
    line = f"Surveyed: {tests_line(keys)}."
    if filled:
        line += f" {filled}"
    line += "".join(f" {_corrected(c)}" for c in done.corrected)
    if "condition" in done.filled:
        line += f" Marked Working (it was {done.was})." if done.was else " Marked Working."
    if marked:
        line += f" {marked}"
    if done.verified:
        line += f" {done.verified}"
    row = add_log(db, s.machine, line, SURVEY_ENTRY)
    if row is not None:
        row.created_at = s.taken
        db.flush()
        s.log_id = row.id


# --- what surveys have seen ---------------------------------------------------------------------


def _record_seen(db: Session, s: Survey, found: list[Finding], machine: str | None) -> None:
    """Every serial number and address the survey read, recorded whatever its answer,
    with the machine it was in and when (MANUAL §23, "Serial numbers and addresses")."""
    keys = keys_of(s)
    seen: list[tuple[str, str, str | None, str | None]] = []
    for f in found:
        if f["identifier"]:
            owner = (
                f["part"] if f["answer"] == PART else machine if f["answer"] == MACHINE else None
            )
            seen.append((f["id_kind"], f["identifier"], f["answer"], owner))
    if serial := said(keys.get("SYSTEM_SERIAL")):
        seen.append(("system", serial, MACHINE if machine else None, machine))
    if serial := said(keys.get("BOARD_SERIAL")):
        # The board's own, once it is a part; until then it is kept with the machine.
        board = next((f for f in found if f["kind"] == "board" and f["part"]), None)
        if board is not None and board["answer"] == PART:
            seen.append(("board", serial, PART, board["part"]))
        else:
            seen.append(("board", serial, MACHINE if machine else None, machine))
    for kind, value, answer, owner in seen:
        row = seen_row(db, kind, value[:128])
        if row is None:
            row = SurveySeen(kind=kind, value=value[:128], first_seen=s.taken, last_seen=s.taken)
            db.add(row)
            # The session does not flush before a query, and one survey can read a
            # number twice: one disk answering at both addresses on its cable.
            db.flush()
        if answer is not None:
            row.answer, row.asset_id = answer, owner
        if s.taken >= row.last_seen or row.last_survey is None:
            row.last_seen, row.last_in, row.last_survey = s.taken, machine, s.id
    db.flush()


# --- the machine's question, and the register's answers -----------------------------------------


def _shown(text: str) -> str:
    """A name as the machine shows it: printable ASCII, no `=` to end the key early,
    and short enough for the line it is shown on."""
    plain = "".join(c if " " <= c <= "~" else "?" for c in text.replace("=", "-"))
    return " ".join(plain.split())[:60]


def answer_question(
    db: Session,
    text: str,
    roms: Mapping[str, bytes] | None = None,
    agent: Agent | None = None,
) -> str:
    """The answer to a machine's question before its tests (MANUAL §23, "At the
    machine"): which machine this is, when the register can tell, the answer it
    already has for each thing found, what it can call each thing, and which ROM is
    the network card's where the ROM says so. `roms` are the copies the question
    names, as the agent sends them; an agent from before they came with it sends none.
    Asking writes nothing: the ROMs are read for their text and kept nowhere."""
    keys = surveyreport.question(text)
    texts = rom_texts(keys, roms or {})
    found = findings(keys, texts)
    t = tree.load(db)
    lines = ["[RHDB]"]
    machine: str | None = None
    typed = keys.get("TAG", "").strip().upper()
    if typed and typed != "NEW":
        tag = exact_tag(typed) or typed
        if (subject := _subject(db, tag)) is not None:
            machine = (t.machine(tag) or tag) if isinstance(subject, Part) else tag
    if machine is None and not typed:
        pointed = pointed_at(db, keys, found, t)
        if len(pointed) == 1:
            machine = next(iter(pointed))
    if machine is not None:
        lines.append(f"TAG={machine}")
    drives = _held_drives(db, keys, found, machine, t)
    accounted: set[str] = set()
    for f in found:
        if f["kind"] == MACHINE:
            continue
        if f["kind"] == "board":
            value = _held_board(db, keys, f, machine, t)
        elif f["kind"] == "drive":
            value = drives[f["thing"]]
        else:
            value = _held(db, f, machine, t)
        if value:
            lines.append(f"{f['thing']}_ANSWER={value}")
            accounted.add(value.split()[0])
    # What the survey program found twice, which the machine is told is the other so
    # that it asks about it once (ADR-0051).
    for thing, other in folded(keys).items():
        lines.append(f"{thing}_ANSWER={other}")
    # The parts on record in the machine that nothing found accounts for, for the
    # machine to ask whether each is still fitted (ADR-0050).
    if machine is not None:
        for n, part in enumerate(_kept(db, t, machine, accounted), 1):
            name = entry.display_name(to_dict(part))
            lines.append(f"KEPT{n}={_shown(f'{part.asset_id.upper()} {name}')}")
    # What each thing is called, for the machine to show it by, and so that it asks the
    # make and model only of what nobody can name (ADR-0044). The machine itself is
    # named by its BIOS only when the BIOS says both who made it and what it is.
    for f in found:
        if f["kind"] != MACHINE and (named := name_of(keys, f, texts)):
            lines.append(f"{f['thing']}_NAME={_shown(named)}")
    maker, model = said(keys.get("SYSTEM_MAKER")), said(keys.get("SYSTEM_MODEL"))
    if maker and model:
        lines.append(f"SYSTEM_NAME={_shown(f'{maker} {model}')}")
    # The make a new machine is offered, which is what Enter keeps at the Make prompt:
    # its BIOS's own word for its maker, or the computer maker whose BIOS it is.
    elif offered := maker or bios_maker(keys, texts):
        lines.append(f"SYSTEM_MAKER={_shown(offered)}")
    nic = next((f for f in found if f["kind"] == "nic"), None)
    if nic is not None and nic["segment"] and not keys.get("NIC_ROM", "").strip():
        lines.append(f"NIC_ROM={nic['segment']}")
    # The printer the machine may offer to print the new tags' labels on (ADR-0049).
    if (printer := label_printer(agent)) is not None:
        lines.append(f"LABELS={_shown(printer.name)}")
    return "\r\n".join(lines) + "\r\n"


def _held_board(
    db: Session, keys: Mapping[str, str], f: Finding, machine: str | None, t: tree.Tree
) -> str:
    """What the register already has for the motherboard, as `_answer_board` would
    file it: the board fitted, or being surveyed on its own; MACHINE where the
    catalogue model keeps the BIOS; a board known by its serial number; else the
    answer remembered for the machine."""
    subject = _subject(db, machine) if machine else None
    if isinstance(subject, Part):
        return subject.asset_id.upper()
    if machine is not None:
        fitted = _board_of(db, t, machine)
        if fitted is not None:
            return fitted.asset_id.upper()
        if keeps_bios(db, subject):
            return MACHINE.upper()
    known = board_by_serial(db, keys)
    if known is not None:
        return known.asset_id.upper()
    return _held(db, f, machine, t)


# As many parts on record as the machine is asked about in one survey.
_KEPT_MOST = 8


def _kept(db: Session, t: tree.Tree, machine: str, accounted: set[str]) -> list[Part]:
    """The parts fitted directly in a machine that no answer accounts for, by tag: what
    the survey did not find, to be asked whether each is still there."""
    out: list[Part] = []
    for tag in t.children(machine.upper()):
        found = db.get(Thing, tag)
        if isinstance(found, Part) and not found.disposed and tag.upper() not in accounted:
            out.append(found)
    return out[:_KEPT_MOST]


def _held_drives(
    db: Session, keys: Mapping[str, str], found: list[Finding], machine: str | None, t: tree.Tree
) -> dict[str, str]:
    """What the register already has for each drive found, by thing, as
    `_answer_drives` would file it: what it knows of the drive itself, then what the
    machine records of its drives, one each (ADR-0048)."""
    kept = _Kept(db, t, machine)
    drives = [f for f in found if f["kind"] == "drive"]
    held: dict[str, str] = {}
    for f in drives:
        held[f["thing"]] = value = _held(db, f, machine, t)
        if value:
            answer = value.lower() if value in (MACHINE.upper(), OUT.upper()) else PART
            kept.take(keys, f, answer, value.split()[0] if answer == PART else "")
    for f in drives:
        if not held[f["thing"]] and (claimed := kept.claim(keys, f)) is not None:
            held[f["thing"]] = claimed[1] or MACHINE.upper()
    return held


def _held(db: Session, f: Finding, machine: str | None, t: tree.Tree) -> str:
    if f["identifier"]:
        part = known_part(db, f)
        if part is not None:
            tag = part.asset_id.upper()
            return f"{tag} BENCH" if on_bench(db, t, tag) else tag
        row = seen_row(db, f["id_kind"], f["identifier"])
        if row is not None and row.answer in (MACHINE, OUT):
            return row.answer.upper()
        return ""
    if machine is None:
        return ""
    kept = (
        db.query(SurveyAnswer)
        .filter(
            SurveyAnswer.machine == machine,
            SurveyAnswer.thing == f["signature"][:191],
            SurveyAnswer.nth == f["nth"],
        )
        .first()
    )
    if kept is None:
        return ""
    if kept.answer == PART:
        if kept.part and (part := _part(db, kept.part)) is not None:
            tag = part.asset_id.upper()
            if on_bench(db, t, tag):
                return f"{tag} BENCH"
            if t.machine(tag) == machine or t.holder(tag) == machine:
                return tag
        return ""
    return kept.answer.upper()


def receipt(db: Session, made: list[Survey]) -> str:
    """The register's answer, for the agent to leave beside the report and the survey
    program to show as it is: short lines a DOS screen can show."""
    lines: list[str] = []
    for s in made:
        keys = keys_of(s)
        if s.machine:
            subject = db.get(Thing, s.machine)
            name = (
                entry.display_name(to_dict(subject)) if isinstance(subject, Computer | Part) else ""
            )
            # A machine with nothing to be called but its tag is named by the tag once.
            if name.strip().upper() == s.machine.upper():
                name = ""
            lines.append(f"{s.machine} {name}".strip())
        else:
            lines.append("Not filed yet: which machine this is waits on the Surveys page.")
        # Only the first letter: capitalize() would also lower the tests' own names.
        said_of_tests = tests_line(keys)
        lines.append(said_of_tests[:1].upper() + said_of_tests[1:] + ".")
        lines += [w for w in _filled_words(cast(list[str], json.loads(s.filled or "[]"))) if w]
        lines += corrections(s)
        if said_of_board := board_line(db, s):
            lines.append(said_of_board)
        waiting = sum(1 for f in findings_of(s) if f["answer"] is None)
        if s.machine and waiting:
            are = "is" if waiting == 1 else "are"
            lines.append(
                f"{waiting} thing{'s' if waiting != 1 else ''} {are} waiting for you on the Surveys page."
            )
    # No wider than the screen, wrapped rather than cut: the survey program shows a line
    # as far as the screen is wide and drops the rest, so a machine that had a lot filled
    # in was told only most of it. Never broken at a hyphen, which would part a tag
    # (RH-K7Q2) or a chip (486DX2-66) from itself.
    shown: list[str] = []
    for line in lines:
        text = line.encode("ascii", "replace").decode("ascii")
        shown += textwrap.wrap(text, 79, break_on_hyphens=False) or [text]
    return "\r\n".join(shown) + "\r\n"


def label_printer(agent: Agent | None) -> printing.Agent | None:
    """The printer a survey offers to print the small labels of what it makes on
    (ADR-0049): the print agent the small label goes to, by its **Goes to**. None where
    it goes anywhere else, and for a survey agent with a printer of its own, which
    prints them without asking."""
    if agent is None or agent.printer:
        return None
    goes_to = settings.value("label_small_destination")
    if not goes_to.startswith(settings.AGENT):
        return None
    return printing.agents().get(goes_to.removeprefix(settings.AGENT))


def labels_asked(db: Session, agent: Agent, made: Iterable[tuple[Survey, Filing]]) -> str:
    """Put the small label of each tag a survey made on the printer offered at the
    machine, for each survey whose report says Y was answered there (`LABELS=YES`).
    The receipt's line saying so, or "" for none. Called after the surveys are saved,
    because putting a job on the queue saves it."""
    printer = label_printer(agent)
    if printer is None:
        return ""
    sent = 0
    for s, filing in made:
        if keys_of(s).get("LABELS", "").strip().upper() != "YES":
            continue
        for kind, tag in filing.made:
            printing.add(db, printer, kind, tag)
            sent += 1
    if not sent:
        return ""
    return f"{sent} small label{'s' if sent != 1 else ''} sent to {printer.name}."


def labels_for(db: Session, agent: Agent, made: Iterable[tuple[str, str]]) -> None:
    """Print the label of every tag a survey made on the agent's printer, if it names
    one the register knows. Called after the survey is saved, because putting a job on
    the queue saves it."""
    printer = printing.agents().get(agent.printer) if agent.printer else None
    if printer is None:
        return
    for kind, tag in made:
        printing.add(db, printer, kind, tag)


# --- the survey's page: filing, answering, deleting ------------------------------------------------


class Refused(ValueError):
    """What was asked of a survey cannot be done, and why, in words for the page."""


def machine_for(db: Session, tag: str) -> str | None:
    """The machine a tag typed on the page names: a computer, or a motherboard -- the
    machine it is fitted in, or itself on its own. None for anything else."""
    tag = (exact_tag(tag) or tag or "").strip().upper()
    subject = _subject(db, tag) if tag else None
    if subject is None:
        return None
    return (tree.load(db).machine(tag) or tag) if isinstance(subject, Part) else tag


def taken_out(db: Session, s: Survey, machine: str) -> list[tuple[str, str]]:
    """The parts filing a survey against `machine` would take out of another machine,
    as (part, machine): what the page says before it does it."""
    t = tree.load(db)
    out = []
    for f in findings_of(s):
        if not f["identifier"]:
            continue
        part = known_part(db, f)
        if part is None:
            continue
        tag = part.asset_id.upper()
        here = t.machine(tag)
        if here is not None and here != machine and not on_bench(db, t, tag):
            out.append((tag, here))
    return out


def file_against(db: Session, s: Survey, tag: str, who: str) -> Filing:
    """File a survey that waits for a machine against the one named, as if the tag had
    been typed at the machine. The parts it would take out of another machine are moved
    first, by edit, because a person has said so."""
    if s.waiting != FOR_MACHINE:
        raise Refused("This survey is not waiting for a machine.")
    tag = (exact_tag(tag) or tag).strip().upper()
    subject = _subject(db, tag)
    if subject is None:
        raise Refused(f"{tag or 'That'} is not a machine or a motherboard in the register.")
    t = tree.load(db)
    machine = (t.machine(tag) or tag) if isinstance(subject, Part) else tag
    for part_tag, _here in taken_out(db, s, machine):
        part = _part(db, part_tag)
        if part is not None:
            tree.put(db, part, machine, tree.EDIT, who, t)
    return settle(db, s, {}, who, machine=machine, how=FILED, by=who)


def answer_on_page(
    db: Session, s: Survey, thing: str, how: str, tag: str, bench: str, who: str
) -> Filing:
    """An answer given on the survey's page for one thing it found, done as if it had
    been given at the machine; an answer already given is changed."""
    if not s.machine:
        raise Refused("This survey is waiting for a machine first.")
    found = findings_of(s)
    f = next((x for x in found if x["thing"] == thing), None)
    if f is None or f["kind"] == MACHINE:
        raise Refused("That is not something this survey can be asked about.")
    wanted = {"new": PART, "link": PART, "bench": PART, MACHINE: MACHINE, OUT: OUT}.get(how)
    if wanted is None or wanted not in f["fits"] or (f["kind"] == "board" and how == "bench"):
        raise Refused("That answer does not fit it.")
    machine = s.machine
    t = tree.load(db)
    done = Filing()
    keys = keys_of(s)
    f["bench"] = False
    texts = _rom_texts(s)
    if how == "new":
        made = _new_part(db, keys, f, machine, who, t, done, tree.EDIT, texts)
        f["answer"], f["part"] = PART, made.asset_id
    elif how == "bench":
        place = db.get(Thing, (bench or "").strip().upper())
        if not isinstance(place, Location) or place.kind != locations.BENCH:
            raise Refused("Choose a bench to put it on.")
        made = _new_part(db, keys, f, place.asset_id, who, t, done, tree.EDIT, texts)
        f["answer"], f["part"], f["bench"] = PART, made.asset_id, True
    elif how == "link":
        part = _part(db, exact_tag(tag) or tag)
        if part is None:
            raise Refused(f"{tag or 'That'} is not a part in the register.")
        if f["kind"] == "board" and part.type != "motherboard":
            raise Refused(f"{part.asset_id} is not a motherboard.")
        _identify_part(part, f)
        if on_bench(db, t, part.asset_id):
            f["answer"], f["part"], f["bench"] = PART, part.asset_id.upper(), True
        else:
            if t.holder(part.asset_id.upper()) != machine:
                tree.put(db, part, machine, tree.EDIT, who, t)
            f["answer"], f["part"] = PART, part.asset_id.upper()
        if f["kind"] not in ("board", "extra"):
            _fill_part(db, s, part, keys, f, texts, done)
    else:
        f["answer"], f["part"] = how, None
    if f["identifier"]:
        _record_answer(db, f, machine)
    else:
        remember(db, machine, f)
    subject = _subject(db, machine)
    if f["answer"] == MACHINE and subject is not None:
        board = subject if isinstance(subject, Part) else _board_of(db, t, machine)
        if board is not None:
            if f["kind"] == "video":
                _spec_fill(db, board, [("Onboard video", _video_name(f, texts))], done)
            elif f["kind"] == "ports":
                _board_ports(db, board, keys, done)
            else:
                word = "network" if f["kind"] == "nic" else _built_in_word(f)
                _spec_fill(db, board, [(f"Onboard {word}", _card_name(f, texts))], done)
    if subject is not None:
        _link_rom(db, s, f, subject)
    # A board made or joined here gets what a survey writes on a board, as one answered
    # at the machine would have: its BIOS, its chipset, and the BIOS's ROM.
    board = _part(db, f["part"]) if f["kind"] == "board" and f["answer"] == PART else None
    if board is not None and isinstance(subject, Computer):
        _fill(db, s, keys, found, subject, board, texts, done, filing=False)
        _bios_to_board(db, s, subject, board)
    if f["kind"] == "nic":
        s.bench_card = f["part"] if f["bench"] else None
    if f["kind"] == "board" and subject is not None:
        tested = _tested_board(db, found, subject, None, machine)
        _point_board_tests(db, s, tested, keys, done, own_line=False)
    # Every answer writes the survey's verdicts again, so one that moves a part's
    # finding to another part, or leaves it out, moves what the survey said of it; only
    # a part just given is marked, or has a line written.
    given = f["part"] if f["answer"] == PART and f["part"] else ""
    _point_part_tests(db, s, keys, found, done, subject, only=given)
    s.findings = json.dumps(found)
    s.waiting = FOR_ANSWER if any(x["answer"] is None for x in found) else None
    # What an answer here filled in or found different is the survey's too, and its page
    # says so; the history line it wrote when it was filed is left as it was.
    for column, more in (("filled", done.filled), ("differs", done.differs)):
        kept = json.loads(getattr(s, column) or "[]")
        kept += [x for x in more if x not in kept]
        setattr(s, column, json.dumps(kept))
    return done


def _record_answer(db: Session, f: Finding, machine: str) -> None:
    row = seen_row(db, f["id_kind"], f["identifier"])
    if row is None:
        return
    row.answer = f["answer"]
    row.asset_id = f["part"] if f["answer"] == PART else machine if f["answer"] == MACHINE else None


def _bios_to_board(db: Session, s: Survey, machine: Computer, board: Part) -> None:
    """The BIOS's ROM, kept with the machine while it had no board, moved to the board
    it now has."""
    for rom in roms_of(s):
        segment, size, file_id = rom.get("segment"), rom.get("size"), rom.get("file")
        if not isinstance(file_id, int) or not isinstance(size, int):
            continue
        if _is_bios(str(segment), size):
            filesdb.link(db, file_id, board.asset_id)
            filesdb.unlink(db, file_id, machine.asset_id)


def _link_rom(db: Session, s: Survey, f: Finding, subject: Computer | Part) -> None:
    """A ROM whose card has just been answered for: linked to what it now belongs to,
    and a file nothing else uses forgotten when the card is left out."""
    if not f["segment"]:
        return
    t = tree.load(db)
    board = subject if isinstance(subject, Part) else _board_of(db, t, subject.asset_id)
    for rom in roms_of(s):
        if rom.get("segment") != f["segment"] or not isinstance(rom.get("file"), int):
            continue
        file_id = cast(int, rom["file"])
        owner = _owner(f, subject, board)
        if owner:
            filesdb.link(db, file_id, owner)
        elif f["answer"] == OUT:
            stored = db.get(StoredFile, file_id)
            linked = db.query(FileAsset).filter(FileAsset.file_id == file_id).count()
            if stored is not None and not linked:
                filesdb.remove(db, stored)


def delete(db: Session, s: Survey) -> None:
    """Delete a survey and its report. What it filled in stays, since that is the record
    now, and so do its ROM files and the serial numbers it recorded. Its verdicts go
    with it, so the checks it gave go too (ADR-0062)."""
    db.delete(s)
    db.flush()


# --- reading back -------------------------------------------------------------------------------


def as_dict(s: Survey) -> dict[str, object]:
    """A survey as the API answers with it."""
    return {
        "id": s.id,
        "agent": s.agent,
        "taken": s.taken.isoformat() if s.taken else None,
        "clock": s.clock,
        "machine": s.machine,
        "how": s.how,
        "by": s.by,
        "waiting": s.waiting,
        "reason": s.reason,
        "result": s.result,
        "board": s.board,
        "board_result": s.board_result,
        "bench_card": s.bench_card,
        "findings": [
            {
                "thing": f["thing"],
                "kind": f["kind"],
                "name": f["name"],
                "identifier": f["identifier"],
                "answer": f["answer"],
                "part": f["part"],
                "bench": f["bench"],
                "fits": f["fits"],
            }
            for f in findings_of(s)
        ],
        "filled": json.loads(s.filled or "[]"),
        "differs": json.loads(s.differs or "[]"),
        "corrected": json.loads(s.corrected or "[]"),
        "missing": json.loads(s.missing or "[]"),
        "roms": [
            {k: rom.get(k) for k in ("segment", "size", "filename", "file", "differs", "text")}
            for rom in roms_of(s)
        ],
        "report": s.report,
    }


def listing(db: Session) -> list[Survey]:
    """Every survey: waiting first, then newest first."""
    rows = db.query(Survey).order_by(Survey.taken.desc(), Survey.id.desc()).all()
    return [s for s in rows if s.waiting] + [s for s in rows if not s.waiting]


def seen(db: Session) -> list[SurveySeen]:
    return db.query(SurveySeen).order_by(SurveySeen.last_seen.desc(), SurveySeen.id.desc()).all()


def seen_matching(db: Session, q: str) -> list[SurveySeen]:
    """What surveys have seen with `q` in it: a serial number or an address, for a
    search by somebody signed in."""
    needle = " ".join((q or "").split())
    if len(needle) < 3:
        return []
    return (
        db.query(SurveySeen)
        .filter(SurveySeen.value.contains(needle))
        .order_by(SurveySeen.last_seen.desc())
        .limit(20)
        .all()
    )


def history_links(db: Session, log_ids: Iterable[int]) -> dict[int, int]:
    """{history line: survey} for survey lines, so a line can link to its survey."""
    ids = list(log_ids)
    if not ids:
        return {}
    return {
        s.log_id: s.id
        for s in db.query(Survey).filter(Survey.log_id.in_(ids))
        if s.log_id is not None
    }


def prefill(s: Survey) -> dict[str, str | int | None]:
    """What a new machine's form starts with, from a survey that waits for one: the
    words in its boxes, and the TopBench score as the number its box holds."""
    keys = keys_of(s)
    kb = memory_kb(keys)
    return {
        "cpu": cpu_line(keys),
        "topbench": topbench(keys),
        "os": keys.get("OS", "").strip(),
        "manufacturer": said(keys.get("SYSTEM_MAKER")) or bios_maker(keys, _rom_texts(s)),
        "model": said(keys.get("SYSTEM_MODEL")),
        "serial": said(keys.get("SYSTEM_SERIAL")),
        "installed_ram": entry.fmt_kb(kb) if kb else "",
    }


def prefill_board(s: Survey) -> dict[str, str]:
    """What a new board's form starts with, from a survey that waits for its machine:
    the board as a new one made by B would be named, and the serial number its BIOS
    keeps (ADR-0052)."""
    keys = keys_of(s)
    return {
        "manufacturer": said(keys.get("BOARD_MAKER"))[:64] or bios_maker(keys, _rom_texts(s)),
        "model": said(keys.get("BOARD_MODEL"))[:64],
        "serial": said(keys.get("BOARD_SERIAL"))[:64],
    }


def file_new(db: Session, raw: str, tag: str, who: str) -> tuple[Survey, Filing] | None:
    """A machine or a board made from a survey's page files the survey against it, as
    if its tag had been typed at the machine (MANUAL §23, "The Surveys page"). None for
    a form that came from no survey, or from one no longer waiting for its machine."""
    raw = (raw or "").strip()
    found = db.get(Survey, int(raw)) if raw.isdigit() else None
    if found is None or found.waiting != FOR_MACHINE:
        return None
    return found, settle(db, found, {}, who, machine=tag, how=FILED, by=who)


def benches(db: Session) -> list[Location]:
    return db.query(Location).filter(Location.kind == locations.BENCH).order_by(Location.name).all()
