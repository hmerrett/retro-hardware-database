"""a board a survey has verified is marked Working

ADR-0057. A survey that verifies a board marks it Working, over a condition that is
blank, Untested, Partially working, Faulty or For parts/repair; Working, Restored and
any word outside that list are left. This catches up the boards already verified on the
day it runs, by the same rule: a board is verified where the newest of its surveys to
decide passed it (ADR-0055), newest by when it was taken. What is marked is what the
survey's `board` names, which is the motherboard, or a machine whose board is part of
its own record, and never the computer a board is fitted in.

As in 0051 and 0052, the rule is copied here on purpose rather than imported, and
nothing is written in the history. The upgrade's log names each thing it marked and
what its condition was, so an installation can see what changed.

Downgrading leaves the conditions it raised: what they were is not kept anywhere, and
Working is what the owner asked for.

Revision ID: 0053_verified_boards_working
Revises: 0052_clock_battery_left_out
Create Date: 2026-11-29
"""

import logging

import sqlalchemy as sa
from alembic import op

revision = "0053_verified_boards_working"
down_revision = "0052_clock_battery_left_out"
branch_labels = None
depends_on = None

log = logging.getLogger("alembic.runtime.migration")

# As surveys.BELOW_WORKING has them, compared without regard to case.
BELOW_WORKING = ("", "untested", "partially working", "faulty", "for parts/repair")


def _verified(conn):
    """Every tag the newest deciding survey passed."""
    rows = conn.execute(
        sa.text(
            "SELECT board, board_result FROM surveys "
            "WHERE board IS NOT NULL AND board_result != '' ORDER BY taken, id"
        )
    ).all()
    newest = {}
    for board, result in rows:
        newest[(board or "").upper()] = result
    return sorted(tag for tag, result in newest.items() if tag and result == "PASS")


def upgrade():
    conn = op.get_bind()
    tags = _verified(conn)
    if not tags:
        return
    # A board is a motherboard among the parts; a machine that carries its own Verified
    # is a computer. Neither once it has been disposed of, as a survey would not file
    # against one.
    for table, which in (("parts", "type = 'motherboard' AND "), ("computers", "")):
        rows = conn.execute(
            sa.text(
                f"SELECT asset_id, `condition` FROM {table} "
                f"WHERE {which}NOT disposed AND asset_id IN :tags"
            ).bindparams(sa.bindparam("tags", expanding=True)),
            {"tags": tags},
        ).all()
        for tag, was in rows:
            if (was or "").strip().casefold() not in BELOW_WORKING:
                continue
            conn.execute(
                sa.text(f"UPDATE {table} SET `condition` = 'Working' WHERE asset_id = :tag"),
                {"tag": tag},
            )
            log.info("Marked %s Working, as a survey verified it (was %r).", tag, was or "")


def downgrade():
    pass
