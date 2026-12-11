"""a part its own test shows working is marked Working

ADR-0061. Three of a survey's findings name a part that a test is of: the video card
(`VIDEO`, by the video memory test), the network card (`NIC`, which the survey came
through, so it always passes) and the card with the ports (`PORTS`, by the serial test
where the survey found a serial port, the parallel test where it found a parallel port,
and the floppy test where the card's typed ports list a floppy controller). A survey
marks such a part Working from blank or Untested where every test of it passed and no
newer survey, by when it was taken and then the order it arrived, decided about it. This
catches up the parts the surveys already taken show working, by the same rule.

As in 0051 to 0055, the rule is copied here on purpose rather than imported, and nothing
is written in the history. The upgrade's log names each part it marked and what its
condition was, so an installation can see what changed.

Downgrading leaves the conditions it raised: what they were is not kept anywhere, and
Working is what the surveys showed.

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

# As surveys.FROM_UNTESTED has them, compared without regard to case.
FROM_UNTESTED = ("", "untested")
_SERIAL = re.compile(r"^COM\d+$")
_PARALLEL = re.compile(r"^LPT\d+$")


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


def _tests_of(keys, finding, floppy):
    """The tests of the part a finding names, as surveys._own_tests has them; None for a
    finding no test is of."""
    kind = finding.get("kind")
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
        if (finding.get("part") or "").upper() in floppy:
            tests.append("FDC")
        return tests
    return None


def _verdicts(keys, findings, floppy):
    """{part: PASS, FAIL or ""} for each part of its own a test of the survey is of."""
    tests_of = {}
    for f in findings:
        if not isinstance(f, dict) or f.get("answer") != "part" or not f.get("part"):
            continue
        tests = _tests_of(keys, f, floppy)
        if tests is not None:
            tests_of.setdefault(str(f["part"]).upper(), []).extend(tests)
    out = {}
    for tag, tests in tests_of.items():
        results = [
            (keys.get(f"TEST_{name}") or "").strip().upper() for name in dict.fromkeys(tests)
        ]
        if "FAIL" in results:
            out[tag] = "FAIL"
        elif all(r == "PASS" for r in results):
            out[tag] = "PASS"
        else:
            out[tag] = ""
    return out


def upgrade():
    conn = op.get_bind()
    floppy = _floppy_cards(conn)
    rows = conn.execute(
        sa.text("SELECT `keys`, findings FROM surveys WHERE machine IS NOT NULL ORDER BY taken, id")
    ).all()
    # Each part's newest word: later surveys overwrite earlier ones, and a survey that
    # decided nothing about a part leaves the word before it.
    newest = {}
    for keys_text, findings_text in rows:
        keys = {str(k): str(v) for k, v in _loads(keys_text, {}).items()}
        for tag, result in _verdicts(keys, _loads(findings_text, []), floppy).items():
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
        if (was or "").strip().casefold() not in FROM_UNTESTED:
            continue
        conn.execute(
            sa.text("UPDATE parts SET `condition` = 'Working' WHERE asset_id = :tag"),
            {"tag": tag},
        )
        log.info("Marked %s Working, as its own test passed in a survey (was %r).", tag, was or "")


def downgrade():
    pass
