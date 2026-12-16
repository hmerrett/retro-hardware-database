"""whatever a survey's tests show working has the blue check

ADR-0062. The blue check was a verified motherboard's (ADR-0055, ADR-0056), read from
`surveys.board` and `board_result`. It is now also on a part whose own tests passed, by
ADR-0061's rules (the video card, the network card the survey came through, the card
with the ports, a floppy drive, a memory card), and on a computer whose every test
passed. Each goes by the newest survey that decided about it, so each survey's verdict
on each of them is kept: a row in `survey_verdicts`, PASS or FAIL, for each thing it
decided about. A survey that decided nothing about a thing has no row for it, and no
motherboard has one.

This makes the table and fills it from every survey already filed. As in 0051 to 0056,
the rule is copied here on purpose rather than imported. Nothing is written in the
history, and no condition changes: 0056 has already marked Working what these surveys
showed working.

Revision ID: 0057_survey_verdicts
Revises: 0056_parts_shown_working
Create Date: 2026-12-16
"""

import json
import logging
import re

import sqlalchemy as sa
from alembic import op

revision = "0057_survey_verdicts"
down_revision = "0056_parts_shown_working"
branch_labels = None
depends_on = None

log = logging.getLogger("alembic.runtime.migration")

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


def _has_table(name):
    return name in sa.inspect(op.get_bind()).get_table_names()


def _loads(text, empty):
    try:
        value = json.loads(text or "")
    except ValueError:
        return empty
    return value if isinstance(value, type(empty)) else empty


def _floppy_cards(conn):
    """The parts whose typed ports list a floppy controller, as surveys._has_floppy."""
    rows = conn.execute(sa.text("SELECT part_id FROM part_port WHERE port = 'Floppy'")).all()
    return {(tag or "").upper() for (tag,) in rows}


def _parts(conn):
    """Every part's type, by tag."""
    rows = conn.execute(sa.text("SELECT asset_id, type FROM parts")).all()
    return {(tag or "").upper(): ptype or "" for tag, ptype in rows}


def _tests_of(keys, finding, floppy, types):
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
    if kind == "extra" and types.get(tag) == "ram":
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


def _part_verdicts(keys, findings, floppy, types):
    """{part: PASS or FAIL} for each part of its own, not a motherboard, that the
    survey's own tests of it decided about, as surveys.part_tests has it."""
    tests_of = {}
    expanded = set()
    for f in findings:
        if not isinstance(f, dict) or f.get("answer") != "part" or not f.get("part"):
            continue
        if f.get("thing") == "EMS":
            expanded.add(str(f["part"]).upper())
        tests = _tests_of(keys, f, floppy, types)
        if tests is not None:
            tests_of.setdefault(str(f["part"]).upper(), []).extend(tests)
    out = {}
    for tag, tests in tests_of.items():
        # No test reaches expanded memory; a part no longer in the register is told
        # nothing; and a motherboard goes by its board tests.
        if tag in expanded or tag not in types or types[tag] == "motherboard":
            continue
        tests = list(dict.fromkeys(tests))
        results = [_result(keys, name) for name in tests]
        if "FAIL" in results:
            out[tag] = "FAIL"
        elif all(r == "PASS" for r in results) and ("RAM" not in tests or _all_but_128k(keys)):
            out[tag] = "PASS"
    return out


def _machine_verdict(keys):
    """PASS where every test passed, as surveys.full_pass has it (one that does not apply
    does not count, one skipped does), FAIL where one failed, and "" otherwise."""
    results = [str(v).strip().upper() for k, v in keys.items() if k.startswith("TEST_")]
    if (
        (keys.get("RESULT") or "").strip().upper() == "PASS"
        and any(r == "PASS" for r in results)
        and all(r in ("PASS", "NA") for r in results)
    ):
        return "PASS"
    return "FAIL" if "FAIL" in results else ""


def upgrade():
    if not _has_table("survey_verdicts"):
        op.create_table(
            "survey_verdicts",
            sa.Column("survey_id", sa.Integer(), nullable=False),
            sa.Column("asset_id", sa.String(length=16), nullable=False),
            sa.Column("result", sa.String(length=8), nullable=False),
            sa.PrimaryKeyConstraint("survey_id", "asset_id"),
            sa.ForeignKeyConstraint(
                ["survey_id"],
                ["surveys.id"],
                name="fk_survey_verdicts_survey_id",
                ondelete="CASCADE",
            ),
        )
        op.create_index("ix_survey_verdicts_asset_id", "survey_verdicts", ["asset_id"])
    conn = op.get_bind()
    # Run again after a failure part way, it starts from nothing.
    conn.execute(sa.text("DELETE FROM survey_verdicts"))
    floppy = _floppy_cards(conn)
    types = _parts(conn)
    computers = {
        (tag or "").upper()
        for (tag,) in conn.execute(sa.text("SELECT asset_id FROM computers")).all()
    }
    rows = conn.execute(
        sa.text("SELECT id, machine, `keys`, findings FROM surveys WHERE machine IS NOT NULL")
    ).all()
    kept = 0
    for sid, machine, keys_text, findings_text in rows:
        keys = {str(k): str(v) for k, v in _loads(keys_text, {}).items()}
        said = _part_verdicts(keys, _loads(findings_text, []), floppy, types)
        if (machine or "").upper() in computers:
            whole = _machine_verdict(keys)
            if whole:
                said[(machine or "").upper()] = whole
        for tag, result in said.items():
            conn.execute(
                sa.text(
                    "INSERT INTO survey_verdicts (survey_id, asset_id, result) VALUES (:s, :t, :r)"
                ),
                {"s": sid, "t": tag, "r": result},
            )
            kept += 1
    log.info("Kept %s verdicts from %s surveys already taken.", kept, len(rows))


def downgrade():
    if _has_table("survey_verdicts"):
        op.drop_table("survey_verdicts")
