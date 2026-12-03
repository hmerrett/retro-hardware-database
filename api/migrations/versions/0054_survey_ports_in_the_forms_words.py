"""the ports a survey wrote, in the form's own words

ADR-0059. A survey wrote what it read of a board's or an I/O card's serial and
parallel ports inside their entries: `2× Serial (16550A), Parallel (ECP)`. Neither form
knows an entry like that as a port, so saving an I/O card's form read it as letter codes
and gave the card ports it does not have, and a board's Onboard I/O ports showed none
of them and lost them when it was saved. A survey now counts the ports in the form's
words (`2× Serial, Parallel`) and writes each port's chip and mode on lines of their
own, `UART` and `Parallel mode`. This rewrites the ports already written the old way,
on every board and I/O card: entries of one name are counted together, where the first
of them stood, and what was in the brackets goes on the two lines, after the lines the
part already has, unless it has that line already.

The specification's string is kept in step with its tables: its Ports line is
rewritten and the new lines go at its end, which is where the register's own rendering
of a part (specstruct.format) puts the lines it has no column for, in the order they
were added. As in 0051 to 0053, the rules are copied here on purpose rather than
imported, and nothing is written in the history. The upgrade's log names each part it
rewrote.

Downgrading leaves the ports as they are: everything the brackets said is on the new
lines, and the old form is the fault this fixes.

Revision ID: 0054_ports_in_the_forms_words
Revises: 0053_verified_boards_working
Create Date: 2026-12-03
"""

import logging
import re

import sqlalchemy as sa
from alembic import op

revision = "0054_ports_in_the_forms_words"
down_revision = "0053_verified_boards_working"
branch_labels = None
depends_on = None

log = logging.getLogger("alembic.runtime.migration")

# An entry a survey wrote: a port, and what its test said of it.
SAID = re.compile(r"^(Serial|Parallel) \((.+)\)$")
# The line each kind of port's words go on.
LINES = {"Serial": "UART", "Parallel": "Parallel mode"}


def _counts(items):
    """[(name, n), ...] as the forms write a count list: `2× Serial, Parallel`."""
    return ", ".join(f"{n}× {name}" if n > 1 else name for name, n in items)


def _merged(rows):
    """The part's ports with each name counted once, where it first stood, and what the
    brackets said of each kind, as (ports, {line: value})."""
    ports, said = {}, {}
    for port, count in rows:
        n = count or 1
        m = SAID.match(port or "")
        name = m.group(1) if m else port
        ports[name] = ports.get(name, 0) + n
        if m:
            words = said.setdefault(LINES[name], {})
            words[m.group(2)] = words.get(m.group(2), 0) + n
    return list(ports.items()), {line: _counts(words.items()) for line, words in said.items()}


def _respecified(specs, ports, lines):
    """The specification's string with its Ports line rewritten and the new lines at its
    end, split and joined as the register splits and joins one."""
    out = []
    for chunk in (specs or "").split("|"):
        chunk = chunk.strip()
        if not chunk:
            continue
        key, sep, value = chunk.partition(":")
        if sep and key.strip().lower() == "ports":
            out.append(f"Ports: {_counts(ports)}")
        else:
            out.append(chunk if not sep else f"{key.strip()}: {value.strip()}")
    out += [f"{line}: {value}" for line, value in lines]
    return " | ".join(out)


def upgrade():
    conn = op.get_bind()
    parts = conn.execute(
        sa.text(
            "SELECT DISTINCT p.asset_id, p.specs FROM parts p "
            "JOIN part_port pp ON pp.part_id = p.asset_id "
            "WHERE p.type IN ('motherboard', 'io') AND pp.port LIKE '%(%)' "
            "ORDER BY p.asset_id"
        )
    ).all()
    for tag, specs in parts:
        rows = conn.execute(
            sa.text("SELECT port, count FROM part_port WHERE part_id = :t ORDER BY id"),
            {"t": tag},
        ).all()
        if not any(SAID.match(port or "") for port, _count in rows):
            continue
        ports, said = _merged(rows)
        have = {
            (key or "").lower()
            for (key,) in conn.execute(
                sa.text("SELECT akey FROM part_attribute WHERE part_id = :t"), {"t": tag}
            )
        }
        lines = [(line, value) for line, value in said.items() if line.lower() not in have]
        conn.execute(sa.text("DELETE FROM part_port WHERE part_id = :t"), {"t": tag})
        for name, n in ports:
            conn.execute(
                sa.text("INSERT INTO part_port (part_id, port, count) VALUES (:t, :p, :n)"),
                {"t": tag, "p": name, "n": n},
            )
        for line, value in lines:
            conn.execute(
                sa.text("INSERT INTO part_attribute (part_id, akey, avalue) VALUES (:t, :k, :v)"),
                {"t": tag, "k": line, "v": value},
            )
        conn.execute(
            sa.text("UPDATE parts SET specs = :s WHERE asset_id = :t"),
            {"s": _respecified(specs, ports, lines), "t": tag},
        )
        log.info("Wrote the ports of %s in the form's words: %s.", tag, _counts(ports))


def downgrade():
    pass
