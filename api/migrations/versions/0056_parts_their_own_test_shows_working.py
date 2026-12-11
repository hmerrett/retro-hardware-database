"""a part its own test shows working is marked Working

ADR-0061. Some of a survey's findings name a part that a test is of: the video card
(`VIDEO`, by the video memory test), the network card (`NIC`, which the survey came
through, so it always passes), the card with the ports (`PORTS`, by the serial test
where the survey found a serial port, the parallel test where it found a parallel port,
and the floppy test where the card's typed ports list a floppy controller), floppy drive
A: (`FLOPPY1`, by the floppy test where it read every track of the disk in A:), drive B:
(`FLOPPY2`, where /WRITEB wrote every track of it), and a memory card given under
Anything else (`EXTRA<n>`, by both memory tests, with all the memory tested as a
verified board's must be). A survey marks such a part Working from any condition below
Working, as a verified board is marked (ADR-0057), where every test of it passed and no
newer survey, by when it was taken and then the order it arrived, decided about it. This
catches up the parts the surveys already taken show working, by the same rule.

As in 0051 to 0055, the rule is copied here on purpose rather than imported, and nothing
is written in the history. The upgrade's log names each part it marked and what its
condition was, so an installation can see what changed.

Downgrading leaves the conditions it raised: what they were is not kept anywhere but in
the upgrade's log, and Working is what the surveys showed.

Revision ID: 0056_parts_shown_working
Revises: 0055_verified_128k_untested
Create Date: 2026-12-11
"""

import json
import logging
import re

import sqlalchemy as sa
from alembic import op

revision = "0056_parts_shown_working"
down_revision = "0055_verified_128k_untested"
branch_labels = None
depends_on = None

log = logging.getLogger("alembic.runtime.migration")

# As surveys.BELOW_WORKING has them, compared without regard to case.
BELOW_WORKING = ("", "untested", "partially working", "faulty", "for parts/repair")
_SERIAL = re.compile(r"^COM\d+$")
_PARALLEL = re.compile(r"^LPT\d+$")
# As surveys._HMA_KB, _UNTESTED_KB and _REACHED.
HMA_KB = 64
UNTESTED_KB = 128
_REACHED = re.compile(r"\b(\d+)K XMS\b")
# The floppy test's detail where it read every track of the disk in A:, and where
# /WRITEB wrote every track of B:, as surveys._READ_A and _WROTE_B.
_READ_A = re.compile(r"^\d+ cyl x \d side")
_WROTE_B = ", B: ok"


def _loads(text, empty):
    try:
        value = json.loads(text or "")
    except ValueError:
        return empty
    return value if isinstance(value, type(empty)) else empty


def _floppy_cards(conn):
    """The parts whose typed ports list a floppy controller."""
    rows = conn.execute(sa.text("SELECT part_id FROM part_port WHERE port = 'Floppy'")).all()
    return {(tag or "").upper() for (tag,) in rows}


def _memory(conn):
    """The parts of the part form's Memory type, not disposed of."""
    rows = conn.execute(sa.text("SELECT asset_id FROM parts WHERE type = 'ram' AND NOT disposed"))
    return {(tag or "").upper() for (tag,) in rows.all()}


def _tests_of(keys, finding, floppy, memory):
    """The tests of the part a finding names, as surveys._own_tests has them; None for a
    finding no test is of."""
    kind = finding.get("kind")
    thing = finding.get("thing")
    tag = (finding.get("part") or "").upper()
    if kind == "video":
        return ["VRAM"]
    if kind == "nic":
        return []
    if kind == "ports":
        tests = []
        if any(_SERIAL.match(k) and str(v).strip() for k, v in keys.items()):
            tests.append("COM")
        if any(_PARALLEL.match(k) and str(v).strip() for k, v in keys.items()):
            tests.append("LPT")
        if tag in floppy:
            tests.append("FDC")
        return tests
    if thing in ("FLOPPY1", "FLOPPY2"):
        return ["FDC:A" if thing == "FLOPPY1" else "FDC:B"]
    if kind == "extra" and tag in memory:
        return ["RAM", "RAMSYS"]
    return None


def _result(keys, name):
    """One test's result, as surveys._result has it: a floppy drive's from the floppy
    test's detail."""
    result = (keys.get(f"TEST_{name.partition(':')[0]}") or "").strip().upper()
    if name not in ("FDC:A", "FDC:B"):
        return result
    detail = (keys.get("DETAIL_FDC") or "").strip()
    if name == "FDC:A":
        passed, failed = bool(_READ_A.match(detail)), detail.startswith("A:")
    else:
        passed = detail.endswith(_WROTE_B)
        failed = detail.startswith("B:") and " at cyl " in detail
    if result == "PASS":
        return "PASS" if passed else ""
    return "FAIL" if result == "FAIL" and failed else ""


def _all_but_128k(keys):
    """ADR-0060's rule: no more than 128 KiB of the memory above 1 MiB untested, the HMA
    aside. A report that does not count it has not shown it tested."""
    if (keys.get("CPU") or "").strip().upper().startswith(("808", "8018", "V2", "V3")):
        return True
    above = (keys.get("EXTKB") or "").strip()
    if not above.isdigit():
        return False
    reached = _REACHED.search(keys.get("DETAIL_RAM") or "")
    return int(above) - HMA_KB - (int(reached.group(1)) if reached else 0) <= UNTESTED_KB


def _verdicts(keys, findings, floppy, memory):
    """{part: PASS, FAIL or ""} for each part of its own a test of the survey is of."""
    tests_of = {}
    expanded = set()
    for f in findings:
        if not isinstance(f, dict) or f.get("answer") != "part" or not f.get("part"):
            continue
        if f.get("thing") == "EMS":
            expanded.add(str(f["part"]).upper())
        tests = _tests_of(keys, f, floppy, memory)
        if tests is not None:
            tests_of.setdefault(str(f["part"]).upper(), []).extend(tests)
    out = {}
    for tag, tests in tests_of.items():
        tests = list(dict.fromkeys(tests))
        results = [_result(keys, name) for name in tests]
        if tag in expanded:
            out[tag] = ""
        elif "FAIL" in results:
            out[tag] = "FAIL"
        elif all(r == "PASS" for r in results) and ("RAM" not in tests or _all_but_128k(keys)):
            out[tag] = "PASS"
        else:
            out[tag] = ""
    return out


def upgrade():
    conn = op.get_bind()
    floppy = _floppy_cards(conn)
    memory = _memory(conn)
    rows = conn.execute(
        sa.text("SELECT `keys`, findings FROM surveys WHERE machine IS NOT NULL ORDER BY taken, id")
    ).all()
    # Each part's newest word: later surveys overwrite earlier ones, and a survey that
    # decided nothing about a part leaves the word before it.
    newest = {}
    for keys_text, findings_text in rows:
        keys = {str(k): str(v) for k, v in _loads(keys_text, {}).items()}
        for tag, result in _verdicts(keys, _loads(findings_text, []), floppy, memory).items():
            if result:
                newest[tag] = result
    tags = sorted(tag for tag, result in newest.items() if result == "PASS")
    if not tags:
        return
    # A motherboard is ADR-0057's, and a part disposed of is left as it was.
    found = conn.execute(
        sa.text(
            "SELECT asset_id, `condition` FROM parts "
            "WHERE (type IS NULL OR type != 'motherboard') AND NOT disposed "
            "AND asset_id IN :tags"
        ).bindparams(sa.bindparam("tags", expanding=True)),
        {"tags": tags},
    ).all()
    for tag, was in found:
        if (was or "").strip().casefold() not in BELOW_WORKING:
            continue
        conn.execute(
            sa.text("UPDATE parts SET `condition` = 'Working' WHERE asset_id = :tag"),
            {"tag": tag},
        )
        log.info("Marked %s Working, as its own test passed in a survey (was %r).", tag, was or "")


def downgrade():
    pass
