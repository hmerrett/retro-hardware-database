"""Whether a copy of a ROM a survey sent is a ROM already kept, read again (ADR-0064).

A survey copies the top of the first megabyte and every option ROM it finds, and a
copy holds more than the ROM. Where nothing is fitted below the BIOS (a 5150's empty
sockets, an XT board with one 8K chip at FE000), the copy holds whatever the bus
floated to as it was read: one byte over and over, a different byte the next time,
and a stray here and there. And a BIOS run from shadow RAM writes into its own copy as
it starts (its Plug and Play and interrupt routing tables, a few variables), so one
survey's copy of a 1999 board's BIOS differs from the last by a few hundred bytes.
Neither is the ROM changing. Matched by digest alone, each of those reads was a new
file, and a machine surveyed seven times had seven copies of its BIOS.

So two copies of one size are the same ROM read again when they agree in every byte
that is ROM:

- **Below the ROM, what the bus floated is not ROM.** A 2K block that is one byte,
  other than 00 or FF, over fifteen sixteenths of it is the bus's. The run of such
  blocks from the start of the copy is left out, as far as both copies have it. Only
  from the start: IBM filled the gaps inside its PS/2 BIOS with CCh, and a gap inside a
  ROM is ROM. 00 and FF are left in because they are what an erased chip and its
  padding hold, and a patch written into padding is a change.
- **A copy that does not sum to zero has been written into.** A ROM as it was burnt
  sums to zero: a BIOS checks that it does at every start, and a card's ROM is not run
  unless it does. A copy whose ROM sums to anything else has had the firmware writing
  into it, and if it differs from the kept file in no more than one byte in 64 of it,
  it is that ROM with the firmware's writes in it. A copy that sums to zero and differs
  is a ROM burnt again (a disk table patched and the checksum put right, another
  revision of the chip), and is a file of its own.

What a copy differs in is kept as a delta against the file it is a read of, so the
copy as it was read can be had again byte for byte. Nothing here touches the database:
filesdb finds the files to compare with, and surveys keeps the delta.
"""

from __future__ import annotations

import base64
import zlib
from collections import Counter

# Option ROMs sit on 2K boundaries, so nothing smaller can be a ROM or a gap.
BLOCK = 2048

# How much of a block one floated byte fills. A 5150's empty sockets read C2h with one
# or two strays in each 2K; the XT board with an 8K BIOS reads CFh with a dozen or so.
FLOATED_SIXTEENTHS = 15

# How much of a copy the firmware's own writes may come to. The most seen is 373 bytes
# in a 128K Award copy, about one in 350; a BIOS that has really changed differs in most
# of its bytes.
FEWEST_IN = 64


def _floated(block: bytes) -> bool:
    value, count = Counter(block).most_common(1)[0]
    return value not in (0x00, 0xFF) and count * 16 >= len(block) * FLOATED_SIXTEENTHS


def floating(data: bytes) -> int:
    """How many bytes from the start of a copy are what the bus floated: a whole number
    of blocks, and 0 where the copy starts with ROM."""
    at = 0
    while at < len(data) and _floated(data[at : at + BLOCK]):
        at += BLOCK
    return min(at, len(data))


def differs(kept: bytes, read: bytes) -> int | None:
    """How many bytes `read` differs from `kept` in, where it is the same ROM read again:
    0 for the same bytes. None where it is not the same ROM: another size, another ROM,
    or the same ROM burnt again."""
    if len(kept) != len(read) or not read:
        return None
    if kept == read:
        return 0
    every = sum(1 for a, b in zip(kept, read, strict=True) if a != b)
    start = min(floating(kept), floating(read))
    if start >= len(read):
        # Nothing but the bus in either: no ROM to be the same as.
        return None
    in_rom = sum(1 for a, b in zip(kept[start:], read[start:], strict=True) if a != b)
    if in_rom == 0:
        return every
    if sum(read[start:]) % 256 == 0:
        return None
    if in_rom * FEWEST_IN > len(read):
        return None
    return every


def delta(kept: bytes, read: bytes) -> str:
    """What `read` differs from `kept` in, as text a survey can keep: the two XORed,
    which is nothing but zeros where they agree, compressed. A few hundred bytes for a
    BIOS read again."""
    return base64.b64encode(
        zlib.compress(bytes(a ^ b for a, b in zip(kept, read, strict=True)), 9)
    ).decode()


def rebuilt(kept: bytes, kept_delta: str) -> bytes:
    """The copy as it was read, from the file it is a read of and the delta kept for it.
    Raises ValueError for a delta that is not one, or that is not for a file of this
    size."""
    try:
        xor = zlib.decompress(base64.b64decode(kept_delta, validate=True))
    except (ValueError, zlib.error) as err:
        raise ValueError("not a delta") from err
    if len(xor) != len(kept):
        raise ValueError("a delta for a file of another size")
    return bytes(a ^ b for a, b in zip(kept, xor, strict=True))
