# 0064 — A ROM read again is the file already kept

**Status:** Accepted
**Date:** 2026-12-16
**Amends:** [ADR-0043](0043-a-survey-gives-everything-it-finds-one-of-three-answers.md)

## Context

ADR-0043 made a ROM a survey copies a file, "one per content": "The same bytes read
again are the same file, linked to one more thing." The register matched them by the
SHA-256 of the bytes, and the manual promised that a ROM read again, from this machine
or another of the same model, is the file already kept.

The owner re-surveys machines often (after a fix, after a new survey program, or twice
in a row), and saw each survey bring the same ROMs again. On 2026-12-16 production held
106 files, 79 of them ROMs surveys had sent, and not one pair of them had the same
bytes. What it did have was 18 copies of a BIOS that was already kept:

| Board | BIOS | Copies | What differed |
| --- | --- | --- | --- |
| RH-5711 (the 5150 RH-ZN79) | IBM 10/27/82, F000, 64K | 7 in 7 surveys | 8 to 13 bytes, all in F0000-F5FFF |
| RH-0190 (an XT board) | GLaBIOS, F000, 64K | 4 in 4 surveys | 57,335 bytes, all in F0000-FDFFF |
| RH-05FH (the PCI test PC) | Award 03/22/99, E000, 128K | 9 in 17 surveys | 283 to 373 bytes, in F0000-F07FF and FB000-FDFFF |
| RH-U7NJ | AMI 07/15/95, F000, 64K | 2 in 2 surveys | 7 bytes |

None of it is the ROM. A 5150 has empty sockets from F0000 to F5FFF, which read C2h, the
last byte on the bus, with a stray or two each time; the GLaBIOS board has one 8K chip
at FE000 and reads CFh or C2h below it. The Award and AMI copies are shadow RAM, which
the BIOS writes its Plug and Play and interrupt routing tables into as it starts.

Two other pairs looked the same and were not. RH-SHY0's Phoenix BIOS (RH-HHA3) was read
on 2026-11-10 and on 2026-11-12, and the second differs in six bytes of a disk table at
FE6E1 and in its last byte: both sum to zero, so somebody patched the table and put the
checksum right. RH-F7VZ and RH-5711, two 5150 boards, carry the IBM BIOS of 10/27/82 a
byte of a part number and the checksum apart: two revisions of the chip. A rule that
counted differing bytes alone would have folded both.

## Decision

**A copy is the same ROM read again when it agrees with a kept ROM in every byte that is
ROM.** Two copies of one size are compared, and two kinds of byte are not ROM:

- **What the bus floated below the ROM.** A 2K block (the boundary option ROMs sit on)
  that is one byte, other than 00 or FF, over fifteen sixteenths of it, is the bus's. The
  run of such blocks from the start of the copy is left out, as far as both copies have
  it. Only from the start, because a gap inside a ROM is ROM (IBM filled the gaps in its
  PS/2 BIOSes with CCh, and a patch written into one is a change); and never 00 or FF,
  because those are what an erased chip and its padding hold.
- **What firmware wrote into its own copy.** A ROM as it was burnt sums to zero: a BIOS
  checks that at every start, and a card's ROM is not run unless it does. So a copy whose
  ROM does not sum to zero has been written into, and if it differs from the kept ROM in
  no more than one byte in 64 of it, it is that ROM with the writes in it. The most seen
  is one byte in 350; a BIOS that has really changed differs in most of its bytes.

**A copy that sums to zero and differs is a ROM burnt again, and a file of its own**,
however few bytes it differs in.

**A copy read again names the file, and keeps what it differed in.** The survey's record
of the ROM carries the file's id, how many bytes its copy differs in, and a delta: the
two XORed and compressed, a few hundred bytes. The survey's page says it is the file read
again and hands over the copy as it was read, rebuilt from the file and the delta, so
nothing a survey sent is lost. The API says how many bytes, and leaves the delta out.

**The file looked for is any ROM a survey kept**, of the same size, one already linked to
the board or card first and then the fewest bytes apart. A second machine of the same
model reading the same BIOS is the same file, linked to one more thing, as ADR-0043 had
it for the same bytes. An upload is never one, as it never matched by digest.

**The register does not change the survey program.** Its copies are the evidence, and the
register reads them better than a hash from the machine could: a hash of a copy with the
bus in it would never match, and tinydiag has a few hundred bytes of its 64K segment
left.

**The copies already kept are folded by hand.** `python -m app.rommerge` finds them by
the same rule and says what it would fold into what; `--write` folds each into the oldest
file it is a read of, the surveys naming it renamed with their deltas and its links moved
to that file, after keeping its bytes, its row and its links in a folder beside the files;
`--undo` puts them back from that folder. It is a command and not a migration so that a
deploy changes no file until the owner has read the report and said so.

## Consequences

- Re-surveying a machine adds no file for a ROM already kept, unless the ROM was burnt
  again. The 18 copies above fold into 4 files when `rommerge --write` is run, freeing
  1.6 MiB; RH-SHY0's patched BIOS and the two 5150 revisions stay apart.
- A survey arriving reads every kept ROM of its copy's size to compare. That is a few
  dozen files of 64K or 128K now; when it is not, a cheaper first look (the top 16 bytes,
  where a BIOS keeps its date) can narrow it.
- A ROM patched without its checksum put right, in a machine that runs it anyway, is
  taken for the old ROM with the firmware's writes in it. Its survey still hands over the
  copy byte for byte, and says how many bytes it differs in.
- Floating that reads FF, on a bus with pull-ups, is not recognised as floating. Such a
  copy is compared as ROM and kept as a file of its own when it differs: the safe side.
- Deleting the file a survey's copy was read again of leaves that survey with nothing to
  rebuild its copy from, as deleting any file a survey names leaves it a link to nothing.
