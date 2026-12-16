"""a floppy controller fitted in a machine goes by the floppy test

ADR-0063. ADR-0061 gave the floppy test to the card a survey's ports were given as,
where that card's typed ports list a floppy controller, and to no other part: no finding
is a floppy controller of its own. So a card that is only a floppy controller, as an
IBM PC's or an XT's is, was given the test by no survey. It is fitted in the machine, and
the survey only asks whether it is still there. The test is now also the one part's
fitted directly in the computer a survey was filed against whose typed ports list a
floppy controller, where no other part fitted there lists one (its motherboard
included), that one is not the motherboard, and no finding gave the test to a part.

This keeps each survey's verdict on that controller, as surveys.part_tests now has it,
beside what 0057 kept, and marks Working, from any condition below that, a controller
whose newest verdict passed, as 0056 did for the parts ADR-0061 named. Where a
controller is fitted is where it is now, so a survey taken before it was last moved into
its machine is passed over. As in 0051 to 0057, the rule is copied here on purpose
rather than imported, and nothing is written in the history: the upgrade's log names
each part it marked and what its condition was.

Downgrading leaves what it kept and the conditions it raised, as 0056 leaves them:
Working is what the surveys showed, and a verdict too many is one the code before this
would not have kept, not a wrong one.

Revision ID: 0058_floppy_controller
Revises: 0057_survey_verdicts
Create Date: 2026-12-16
"""

import json
import logging
from collections import defaultdict

import sqlalchemy as sa
from alembic import op

revision = "0058_floppy_controller"
down_revision = "0057_survey_verdicts"
branch_labels = None
depends_on = None

log = logging.getLogger("alembic.runtime.migration")

# As surveys.BELOW_WORKING.
BELOW_WORKING = frozenset({"", "untested", "partially working", "faulty", "for parts/repair"})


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


def _controllers(conn):
    """{computer: its floppy controller}, as surveys._floppy_controller has it: the one
    part fitted directly in it, not disposed of, whose typed ports list a floppy
    controller, where that one is not its motherboard."""
    rows = conn.execute(
        sa.text(
            "SELECT DISTINCT r.inside_id, p.asset_id, p.type FROM parts p "
            "JOIN register r ON r.asset_id = p.asset_id "
            "JOIN part_port pp ON pp.part_id = p.asset_id "
            "JOIN computers c ON c.asset_id = r.inside_id "
            "WHERE pp.port = 'Floppy' AND NOT p.disposed"
        )
    ).all()
    fitted = defaultdict(list)
    for machine, tag, ptype in rows:
        fitted[(machine or "").upper()].append(((tag or "").upper(), ptype or ""))
    return {
        machine: parts[0][0]
        for machine, parts in fitted.items()
        if len(parts) == 1 and parts[0][1] != "motherboard"
    }


def _arrived(conn, tag, machine):
    """When the part was last moved into the machine, or None where no move of it there
    is recorded: it has been there since before moves were (ADR-0036)."""
    return conn.execute(
        sa.text("SELECT MAX(moved_at) FROM moves WHERE asset_id = :t AND to_id = :m"),
        {"t": tag, "m": machine},
    ).scalar()


def _given_the_test(findings, floppy):
    """Whether a finding gave the floppy test to a part: the card the ports were given
    as, where its typed ports list a floppy controller (ADR-0061)."""
    return any(
        isinstance(f, dict)
        and f.get("kind") == "ports"
        and f.get("answer") == "part"
        and (f.get("part") or "").upper() in floppy
        for f in findings
    )


def upgrade():
    conn = op.get_bind()
    floppy = _floppy_cards(conn)
    controllers = _controllers(conn)
    if not controllers:
        return
    decided = set()
    for machine, tag in sorted(controllers.items()):
        since = _arrived(conn, tag, machine)
        rows = conn.execute(
            sa.text("SELECT id, taken, `keys`, findings FROM surveys WHERE machine = :m"),
            {"m": machine},
        ).all()
        for sid, taken, keys_text, findings_text in rows:
            if since is not None and taken < since:
                continue
            if _given_the_test(_loads(findings_text, []), floppy):
                continue
            keys = {str(k): str(v) for k, v in _loads(keys_text, {}).items()}
            fdc = (keys.get("TEST_FDC") or "").strip().upper()
            fdc = fdc if fdc in ("PASS", "FAIL") else ""
            # What the survey said of the part by any other test of it, as part_tests
            # judges all of a part's tests together: a failure fails it, and a test that
            # decided nothing leaves it undecided.
            had = conn.execute(
                sa.text(
                    "SELECT result FROM survey_verdicts WHERE survey_id = :s AND asset_id = :t"
                ),
                {"s": sid, "t": tag},
            ).scalar()
            if had == "FAIL":
                decided.add(tag)
                continue
            now = fdc
            if had is not None and now != had:
                conn.execute(
                    sa.text("DELETE FROM survey_verdicts WHERE survey_id = :s AND asset_id = :t"),
                    {"s": sid, "t": tag},
                )
            if now and now != had:
                conn.execute(
                    sa.text(
                        "INSERT INTO survey_verdicts (survey_id, asset_id, result) "
                        "VALUES (:s, :t, :r)"
                    ),
                    {"s": sid, "t": tag, "r": now},
                )
            if now:
                decided.add(tag)
    for tag in sorted(decided):
        newest = conn.execute(
            sa.text(
                "SELECT v.result FROM survey_verdicts v JOIN surveys s ON s.id = v.survey_id "
                "WHERE v.asset_id = :t ORDER BY s.taken DESC, s.id DESC LIMIT 1"
            ),
            {"t": tag},
        ).scalar()
        was = conn.execute(
            sa.text("SELECT `condition` FROM parts WHERE asset_id = :t"), {"t": tag}
        ).scalar()
        if newest != "PASS" or (was or "").strip().casefold() not in BELOW_WORKING:
            continue
        conn.execute(
            sa.text("UPDATE parts SET `condition` = 'Working' WHERE asset_id = :t"), {"t": tag}
        )
        log.info(
            "Marked %s Working, as the floppy test passed in a survey (was %r).", tag, was or ""
        )


def downgrade():
    pass
