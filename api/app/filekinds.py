"""What a file is, read from its name and its size: the drawing it gets on a list,
the list that finds it, and the size it is given as.

None of this decides anything. Where a file appears is what it is linked to, and
who may see it is a tick somebody made (ADR-0028, ADR-0009); this is only how it is
drawn. It is worked out on every page rather than stored, so a better answer for an
extension is a change here and nowhere else, and nothing already on file has to be
rewritten to get it.

A disk image is the one kind whose size says something its name does not. An .img
is a floppy as often as not, and the size says which floppy: 1,474,560 bytes is a
3½″ 1.44M disk and 368,640 a 5¼″ 360K one. So an image of a floppy is drawn as that
floppy and given the capacity printed on the disk -- which is what somebody writing
it back needs to know -- rather than "1.4 MiB", which nobody ever wrote on one.
"""

from __future__ import annotations

import re
from pathlib import PurePosixPath
from typing import NamedTuple

from .entry import GIB, KIB, MIB

# The lists a file can be found under, in the order the page offers them, and what
# each is called there. Written capitalised, as every tab is at the source: the page
# passes them through `ui`, which lowers the first word where the Button text
# setting asks for it and leaves the acronym its capitals either way
# (interface-text).
GROUPS: dict[str, str] = {
    "document": "Documents",
    "disk": "Disk images",
    "rom": "ROMs",
    "picture": "Pictures",
    "archive": "Archives",
    "program": "Programs",
    "sound": "Sounds",
    "other": "Other",
}

# Each drawing, and the list it belongs to. The five disks are one list: somebody
# looking for the image of a disk is not yet asking which sort of disk it was.
DRAWINGS: dict[str, str] = {
    "floppy35": "disk",
    "floppy525": "disk",
    "harddisk": "disk",
    "cd": "disk",
    "tape": "disk",
    "rom": "rom",
    "document": "document",
    "picture": "picture",
    "archive": "archive",
    "program": "program",
    "sound": "sound",
    "other": "other",
}

_EXTENSIONS: dict[str, str] = {}
for _drawing, _names in (
    # The images of a floppy that carry no size of their own worth reading: flux
    # captures, copy-protection formats, and the machines whose disks were one size.
    ("floppy35", "adf st msa d81 dsk hfe scp ipf imd td0 dmk fdi"),
    ("floppy525", "d64 d71 g64 nib woz ssd dsd"),
    ("harddisk", "vhd vhdx hdf hdi hdd vmdk qcow2"),
    ("cd", "iso cue ccd mdf mds nrg cdi gdi chd toast"),
    ("tape", "tap tzx tsx cas uef cdt t64 csw"),
    ("rom", "rom hex jed srec s19 ihx"),
    ("document", "pdf djvu djv txt doc docx rtf odt wri htm html md markdown nfo diz me 1st ps"),
    ("picture", "jpg jpeg png gif tif tiff bmp pcx iff lbm heic webp svg"),
    ("archive", "zip 7z rar lha lzh arj arc zoo tar gz tgz bz2 xz sit sea hqx cab cpt lzx dms"),
    ("program", "exe com bat cmd sys prg bas app sh"),
    ("sound", "wav mid midi voc mod s3m xm mp3 flac ogg aif aiff"),
):
    for _name in _names.split():
        _EXTENSIONS[_name] = _drawing

# The files read as a page of the register rather than saved (ADR-0035), by the end
# of their names. Markdown is set as the site's own markup; the rest are shown as
# they were typed. READ.ME and README.1ST are how a DOS disk said "read this first",
# and the .bat, .ini and .cfg files are where a machine's setup is kept.
MARKDOWN = frozenset({"md", "markdown"})
PLAIN = frozenset({"txt", "nfo", "diz", "me", "1st", "bat", "ini", "cfg"})
# And by the whole name, where the end of it says nothing: most files ending .sys are
# drivers, and CONFIG.SYS is the one that is a page of text.
PLAIN_NAMES = frozenset({"config.sys"})
# The largest text file shown as a page. A readme is a few KiB; a megabyte of text is
# a book, and work for the server on a route a visitor may ask for as often as they
# like. Over it, a text file is a download like anything else.
TEXT_LIMIT = 1024 * 1024

# A raw image of a PC floppy, under any of the names one goes by. What it is is
# decided by how big it is.
_BY_SIZE = frozenset({"img", "ima", "vfd", "flp"})

# The floppies a raw image can be, by the exact number of bytes on one, and what is
# printed on the disk. Exact, because an image is a copy of every sector: one byte
# either way is a file that happens to be near a floppy's size, not a floppy.
_FLOPPIES: dict[int, tuple[str, str]] = {
    160 * 1024: ("floppy525", "5¼″ 160K"),
    180 * 1024: ("floppy525", "5¼″ 180K"),
    320 * 1024: ("floppy525", "5¼″ 320K"),
    360 * 1024: ("floppy525", "5¼″ 360K"),
    1200 * 1024: ("floppy525", "5¼″ 1.2M"),
    720 * 1024: ("floppy35", "3½″ 720K"),
    1440 * 1024: ("floppy35", "3½″ 1.44M"),
    1680 * 1024: ("floppy35", "3½″ 1.68M"),
    2880 * 1024: ("floppy35", "3½″ 2.88M"),
}
# An Amiga disk is its own format, and its size means one thing.
_AMIGA = {880 * 1024: "3½″ 880K", 1760 * 1024: "3½″ 1.76M"}

# Above this a raw image is not a floppy of any size ever made, so it is a disk.
_LARGEST_FLOPPY = 3 * 1024 * 1024
# A .bin is a ROM dump or a CD image, and only the size tells them apart: the
# largest ROM chip anyone will have read is well under this, and a CD image well
# over it.
LARGEST_ROM = 4 * 1024 * 1024

# A ROM written out as text rather than as its bytes: Intel HEX, Motorola
# S-records, a JEDEC fuse map. Drawn as a chip, since that is what it is a copy of,
# but every character in it is a hex digit or a record mark, so `strings` would
# hand the whole file back as its words.
HEX_ROMS = frozenset({"hex", "jed", "srec", "s19", "ihx"})

# A ROM a survey copied (MANUAL §23, "ROMs"), under the name tinydiag gives it: the
# first three hex digits of the segment it was read from as the extension, DIAG01.C00
# for the ROM at C000 and DIAG01.E80 for a BIOS from E800. Option ROMs are looked for
# from C000 up, and every ROM starts on a 2K boundary, so the last digit is 0 or 8.
# That last digit is what keeps out the extensions that happen to be hex digits too
# (a dBASE table's .dbf, a linker's .def).
_SEGMENT = re.compile(r"[c-f][0-9a-f][08]")
# The top of the first megabyte, where the BIOS ends. No ROM runs past it.
_TOP = 0x100000


# What each drawing is called in a sentence, for the line under a file's name on
# its own page.
NOUNS: dict[str, str] = {
    "floppy35": "floppy image",
    "floppy525": "floppy image",
    "harddisk": "hard disk image",
    "cd": "CD image",
    "tape": "tape image",
    "rom": "ROM image",
    "document": "document",
    "picture": "picture",
    "archive": "archive",
    "program": "program",
    "sound": "sound",
    "other": "file",
}


class What(NamedTuple):
    """What a file is, for drawing it: the picture, the list it is found under, its
    size as it would be said, the extension to print under the picture, what to
    call it in a sentence, and whether the page offers to show it rather than save
    it -- which its name and its size decide here, and its bytes decide when it is
    asked for (filesdb.is_pdf, filesdb.text_of; ADR-0030, ADR-0035)."""

    drawing: str
    group: str
    size: str
    extension: str
    noun: str
    viewable: bool


def human_size(n: int | None) -> str:
    """A size as it would be said out loud, which is what a download link wants."""
    n = int(n or 0)
    if n < 1024:
        return f"{n} B"
    for unit, scale in ((KIB, 1024), (MIB, 1024**2), (GIB, 1024**3)):
        if n < scale * 1024 or unit == GIB:
            size = n / scale
            return f"{size:.0f} {unit}" if size >= 10 else f"{size:.1f} {unit}"
    return f"{n} B"


def extension(filename: str | None) -> str:
    """The end of a file's name, lower case and without its dot: "" for none."""
    return PurePosixPath(filename or "").suffix.lower().lstrip(".")


def reading(filename: str | None) -> str:
    """How a file is shown when it is viewed, by its name alone: "pdf", "markdown",
    "text", or "" for a file that is only ever downloaded."""
    ext = extension(filename)
    if ext == "pdf":
        return "pdf"
    if ext in MARKDOWN:
        return "markdown"
    if ext in PLAIN or PurePosixPath(filename or "").name.lower() in PLAIN_NAMES:
        return "text"
    return ""


def _copied_rom(ext: str, n: int) -> bool:
    """Whether a file is a ROM a survey copied, by its extension and its size: named
    for a segment a ROM can start at, and no bigger than the room from there to the
    top of the first megabyte, which is all a ROM read from there can be. The size is
    what keeps out a name that is a segment's by chance: a PC-98's .D88 floppy image
    is far bigger than the 158 KiB above D880."""
    return _SEGMENT.fullmatch(ext) is not None and (int(ext, 16) << 8) + n <= _TOP


def of(filename: str | None, size: int | None) -> What:
    """What this file is, from its name and how big it is."""
    ext = extension(filename)
    n = int(size or 0)
    said = human_size(n)
    if ext in _BY_SIZE:
        if n in _FLOPPIES:
            drawing, said = _FLOPPIES[n]
        else:
            drawing = "floppy35" if n < _LARGEST_FLOPPY else "harddisk"
    elif ext == "adf":
        drawing, said = "floppy35", _AMIGA.get(n, said)
    elif ext == "bin":
        drawing = "rom" if n < LARGEST_ROM else "cd"
    elif _copied_rom(ext, n):
        drawing = "rom"
    else:
        drawing = _EXTENSIONS.get(ext, "other")
    shown = reading(filename)
    viewable = shown == "pdf" or (bool(shown) and n <= TEXT_LIMIT)
    return What(drawing, DRAWINGS[drawing], said, ext, NOUNS[drawing], viewable)


def has_rom_text(filename: str | None, size: int | None) -> bool:
    """Whether a file's page shows the words in it (MANUAL §11, "The text in a ROM"):
    a ROM image holding the ROM's bytes as they are, which is a file drawn as a chip
    and not written out as hex, and no bigger than a ROM chip of the time. A .rom
    has no ceiling of its own on how it is drawn, and its words are read off disk on
    every view of its page, so the ceiling is here."""
    return (
        of(filename, size).drawing == "rom"
        and extension(filename) not in HEX_ROMS
        and int(size or 0) <= LARGEST_ROM
    )
