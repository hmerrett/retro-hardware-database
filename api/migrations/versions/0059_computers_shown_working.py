"""a computer whose every test passed is marked Working

ADR-0065. ADR-0043 let a survey whose every test passed mark the computer it was filed
against Working only over a blank or Untested condition, and pointed out a Faulty one
as a difference. A survey now marks it Working over any condition below Working, as a
verified board (ADR-0057) and a part whose own tests passed (ADR-0061) are, where it is
the newest survey that decided about the computer: by when it was taken, then the order
it arrived, among the verdicts 0057 began keeping (ADR-0062). Every condition is below
Working but Working itself and Restored, a word somebody typed outside the list too.

This catches up the computers the surveys already taken show working. A computer, not
disposed of, whose newest kept verdict passed and whose condition is below Working is
marked Working, unless its history records a change to its condition made after that
survey was taken: that is the owner's latest word, and would have stood against the
survey had the rule been in force. The survey that marked it keeps `condition` among
what it filled in and loses its `condition` difference, as filing it now would leave
them.

As in 0051 to 0058, the rule is copied here on purpose rather than imported. Unlike
them, it writes the history, as the owner asked ("mark it in the log"): the survey's own
line on the computer gets ` Marked Working.`, with what a chosen condition was in
brackets (`Marked Working (it was Faulty).`), as filing it now would write; where that
line is not there, a line of its own dated with the survey says it. The upgrade's log
also names each computer it marked and what its condition was, and each it left because
its condition was changed since.

Downgrading leaves the conditions it raised, as 0053, 0056 and 0058 leave theirs: what
they were is kept only in the upgrade's log, and Working is what the surveys showed.

Revision ID: 0059_computers_shown_working
Revises: 0058_floppy_controller
Create Date: 2026-12-16
"""

import json
import logging

import sqlalchemy as sa
from alembic import op

revision = "0059_computers_shown_working"
down_revision = "0058_floppy_controller"
branch_labels = None
depends_on = None

log = logging.getLogger("alembic.runtime.migration")

# As surveys.below_working: every condition but these, compared without regard to case.
SAYS_WORKING = frozenset({"working", "restored"})
# How an edit records a change of condition in the history, one change to a line
# (forms._field_diffs): `condition: Faulty → Working`.
CHANGED = "condition: "


def _loads(text, empty):
    try:
        value = json.loads(text or "")
    except ValueError:
        return empty
    return value if isinstance(value, type(empty)) else empty


def _newest(conn):
    """{computer: (PASS or FAIL, survey, when it was taken)}: the newest kept verdict on
    each computer, as surveys._newest_verdicts orders them."""
    rows = conn.execute(
        sa.text(
            "SELECT v.asset_id, v.result, s.id, s.taken FROM survey_verdicts v "
            "JOIN surveys s ON s.id = v.survey_id "
            "JOIN computers c ON c.asset_id = v.asset_id "
            "ORDER BY s.taken, s.id"
        )
    ).all()
    newest = {}
    for tag, result, sid, taken in rows:
        newest[(tag or "").upper()] = (result, sid, taken)
    return newest


def _changed_since(conn, tag, taken):
    """Whether the computer's history records a change to its condition made after the
    survey was taken."""
    rows = conn.execute(
        sa.text("SELECT message FROM log_entry WHERE asset_id = :t AND created_at > :w"),
        {"t": tag, "w": taken},
    ).all()
    return any(
        line.startswith(CHANGED) for (message,) in rows for line in (message or "").splitlines()
    )


def _write_history(conn, tag, taken, was):
    """Say so in the computer's history, as surveys._history would have on filing: on the
    survey's own line where it is there, and on a line of its own, dated with the survey,
    where it is not."""
    said = (
        f" Marked Working (it was {was})."
        if was.casefold() not in ("", "untested")
        else " Marked Working."
    )
    line = conn.execute(
        sa.text(
            "SELECT id, message FROM log_entry WHERE asset_id = :t AND kind = 'survey' "
            "AND created_at = :w AND message LIKE 'Surveyed:%' ORDER BY id LIMIT 1"
        ),
        {"t": tag, "w": taken},
    ).first()
    if line is not None:
        conn.execute(
            sa.text("UPDATE log_entry SET message = :m WHERE id = :i"),
            {"m": (line[1] or "").rstrip() + said, "i": line[0]},
        )
        return
    conn.execute(
        sa.text(
            "INSERT INTO log_entry (asset_id, created_at, kind, message) "
            "VALUES (:t, :w, 'survey', :m)"
        ),
        {"t": tag, "w": taken, "m": "Surveyed: every test passed." + said},
    )


def upgrade():
    conn = op.get_bind()
    for tag, (result, sid, taken) in sorted(_newest(conn).items()):
        if result != "PASS":
            continue
        row = conn.execute(
            sa.text("SELECT `condition`, disposed FROM computers WHERE asset_id = :t"),
            {"t": tag},
        ).first()
        if row is None or row[1]:
            continue
        was = row[0] or ""
        if was.strip().casefold() in SAYS_WORKING:
            continue
        if _changed_since(conn, tag, taken):
            log.info(
                "Left %s as %r: its condition was changed after survey %s passed every test.",
                tag,
                was,
                sid,
            )
            continue
        conn.execute(
            sa.text("UPDATE computers SET `condition` = 'Working' WHERE asset_id = :t"),
            {"t": tag},
        )
        kept = conn.execute(
            sa.text("SELECT filled, differs FROM surveys WHERE id = :s"), {"s": sid}
        ).first()
        filled = _loads(kept[0], [])
        differs = _loads(kept[1], [])
        if "condition" not in filled:
            filled.append("condition")
        differs = [d for d in differs if not (isinstance(d, dict) and d.get("field") == "condition")]
        conn.execute(
            sa.text("UPDATE surveys SET filled = :f, differs = :d WHERE id = :s"),
            {"f": json.dumps(filled), "d": json.dumps(differs), "s": sid},
        )
        _write_history(conn, tag, taken, was.strip())
        log.info("Marked %s Working, as every test passed in survey %s (was %r).", tag, sid, was)


def downgrade():
    pass
