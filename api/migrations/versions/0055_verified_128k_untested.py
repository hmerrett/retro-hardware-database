"""a board may be verified with 128K of its memory above 1 MiB untested

ADR-0060. A survey verifies a board when no more than 128 KiB of the memory above 1 MiB
went untested, besides the HMA: the buffer a CD-ROM driver (UDVD2) keeps, which the RAM
test cannot reach while the driver holds it. ADR-0055 wanted all of it but the HMA, so
every survey of a PC with its CD drive working came up 128 KiB short.

Every survey already taken has its `board_result` worked out again by the new rule, as
0052 did for the clock's battery. Where that makes a survey the one that decides its
board, and the board is verified by it, the board is marked Working from a condition
below that (ADR-0057), as the survey would have marked it when it was filed and as 0053
did for the boards verified on its day. A board verified before this, which somebody
has since marked Faulty, keeps it: no survey of it changed. As in 0051 to 0054, the
rules are copied here on purpose rather than imported, and nothing is written in the
history. The upgrade's log names each board a survey now verifies, and each it marked.

Downgrading works the verdicts out again by 0052's rule, which wanted all of the memory
but the HMA, and leaves the conditions it raised: what they were is kept nowhere. Each
verdict is set outright, so running either way twice gives the same answer.

Revision ID: 0055_verified_128k_untested
Revises: 0054_ports_in_the_forms_words
Create Date: 2026-12-10
"""

import json
import logging
import re

import sqlalchemy as sa
from alembic import op

revision = "0055_verified_128k_untested"
down_revision = "0054_ports_in_the_forms_words"
branch_labels = None
depends_on = None

log = logging.getLogger("alembic.runtime.migration")

# tinydiag's tests of the board and its memory, as surveys.BOARD_TESTS has them.
BOARD_TESTS = ("TICK", "CPU", "FPU", "ROM", "PIT", "DMA", "PIC", "NMI", "RTC", "RAM", "RAMSYS")
MEMORY_TESTS = ("RAM", "RAMSYS")
HMA_KB = 64
# How much more of the memory above 1 MiB may go untested, as surveys._UNTESTED_KB.
UNTESTED_KB = 128
_REACHED = re.compile(r"\b(\d+)K XMS\b")
# The clock test's failures its battery explains, as tinydiag words them in DETAIL_RTC.
_BATTERY = re.compile(
    r"^(battery flat|clock halted|oscillator off|BIOS: CMOS lost power|BIOS: CMOS checksum bad"
    r"|CMOS checksum:)",
    re.IGNORECASE,
)
# As surveys.BELOW_WORKING has them, compared without regard to case.
BELOW_WORKING = ("", "untested", "partially working", "faulty", "for parts/repair")


def _before_the_286(keys):
    return (keys.get("CPU") or "").strip().upper().startswith(("808", "8018", "V2", "V3"))


def _all_but_128k(keys):
    """ADR-0060's rule: no more than 128 KiB of the memory above 1 MiB untested, the HMA
    aside. A report that does not count it has not shown it tested."""
    if _before_the_286(keys):
        return True
    above = (keys.get("EXTKB") or "").strip()
    if not above.isdigit():
        return False
    reached = _REACHED.search(keys.get("DETAIL_RAM") or "")
    untested = int(above) - HMA_KB - (int(reached.group(1)) if reached else 0)
    return untested <= UNTESTED_KB


def _all_but_the_hma(keys):
    """0052's rule, which downgrading goes back to: all of it but the HMA, reached
    through the XMS driver."""
    if _before_the_286(keys):
        return True
    above = (keys.get("EXTKB") or "").strip()
    if not above.isdigit():
        return False
    if int(above) == 0:
        return True
    reached = _REACHED.search(keys.get("DETAIL_RAM") or "")
    return reached is not None and int(reached.group(1)) + HMA_KB >= int(above)


def _board_result(keys, memory):
    results = {name: (keys.get(f"TEST_{name}") or "").strip().upper() for name in BOARD_TESTS}
    detail = (keys.get("DETAIL_RTC") or "").strip()
    if results["RTC"] == "FAIL" and _BATTERY.match(detail):
        results["RTC"] = "NA"
    if "FAIL" in results.values():
        return "FAIL"
    for name, result in results.items():
        if result != "PASS" and (result != "NA" or name in MEMORY_TESTS):
            return ""
    return "PASS" if memory(keys) else ""


def _loads(text):
    try:
        value = json.loads(text or "")
    except ValueError:
        return None
    return value


def _judge(conn, memory):
    """Every survey's verdict, worked out again by the rule for the memory given. The
    ids of the surveys it made a pass."""
    passed = set()
    rows = conn.execute(sa.text("SELECT id, `keys`, board_result FROM surveys")).all()
    for sid, keys_text, was in rows:
        keys = _loads(keys_text)
        keys = keys if isinstance(keys, dict) else {}
        now = _board_result({str(k): str(v) for k, v in keys.items()}, memory)
        if now != (was or ""):
            conn.execute(
                sa.text("UPDATE surveys SET board_result = :result WHERE id = :id"),
                {"result": now, "id": sid},
            )
            if now == "PASS":
                passed.add(sid)
    return passed


def _deciding(conn):
    """Each board's deciding survey (ADR-0055), the newest by when it was taken whose
    board tests decided, as {tag: (id, verdict)}."""
    rows = conn.execute(
        sa.text(
            "SELECT id, board, board_result FROM surveys "
            "WHERE board IS NOT NULL AND board_result != '' ORDER BY taken, id"
        )
    ).all()
    newest = {}
    for sid, board, result in rows:
        tag = (board or "").upper()
        if tag:
            newest[tag] = (sid, result)
    return newest


def _mark_working(conn, tags):
    """As 0053 marked them: a board among the parts, or a machine whose board is part
    of its own record, neither disposed of, from a condition below Working."""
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
            log.info("Marked %s Working, as a survey now verifies it (was %r).", tag, was or "")


def upgrade():
    conn = op.get_bind()
    passed = _judge(conn, _all_but_128k)
    tags = sorted(
        tag for tag, (sid, result) in _deciding(conn).items() if result == "PASS" and sid in passed
    )
    for tag in tags:
        log.info("%s is verified now, with up to 128K of its memory above 1 MiB untested.", tag)
    if tags:
        _mark_working(conn, tags)


def downgrade():
    _judge(op.get_bind(), _all_but_the_hma)
