# 0060 — Verified lets 128K of the memory above 1 MiB go untested

**Status:** Accepted
**Date:** 2026-12-10
**Amends:** [ADR-0055](0055-a-motherboard-whose-own-tests-pass-is-verified.md)

## Context

ADR-0055 verifies a board only when the survey tested all of the memory above 1 MiB
that the BIOS counts, less the 64 KiB of the HMA. tinydiag reaches that memory through
HIMEM.SYS, and tests every block the driver will give it. It cannot test a block that
another program is holding.

The boot LAN loads a CD-ROM driver at every boot on a 386 or later, before the log-on
menu, and UDVD2 keeps 128 KiB of XMS as its buffer whenever it finds an IDE CD drive.
So every survey of such a PC from the boot LAN came up 128 KiB short, and verified
nothing. The first was HenryBox 0023 (RH-YHRA, survey 38, board RH-196Q): a Pentium
with 64 MiB whose board tests all passed, and whose RAM test reached 64320K of XMS and
the HMA, against 64512K above 1 MiB. An Apricot VS 340 with the same 64 MiB and no CD
drive (survey 39) reached all of it and was verified.

The owner was offered three ways out. The boot LAN could load the CD-ROM driver after
the log-on menu, so that a survey has all the memory free. tinydiag could test the
memory other programs hold, saving and restoring it as its RAM-in-use test does below
640 KiB. Or the register could allow 128 KiB short. The owner chose the last, and asked
for the surveys already taken to be judged again, having no time to survey the
machines again.

## Decision

- **Up to 128 KiB of the memory above 1 MiB may go untested**, besides the HMA. A
  survey verifies a board when the memory above 1 MiB that the BIOS counts, less the
  HMA and less what the RAM test reached through the XMS driver, comes to no more than
  128 KiB. More than that decides nothing, as before.
- **It is an amount, not a reason.** The register cannot tell which program held the
  memory, or whether one did, so any shortfall up to 128 KiB is allowed whatever caused
  it. 128 KiB is UDVD2's buffer.
- **The survey's page says how much was not tested**, in KiB as tinydiag writes it:
  `Passed (128K of the memory above 1 MiB was not tested)`, or, for more than 128 KiB,
  `3008K of the memory above 1 MiB was not tested` in place of ADR-0055's "The memory
  above 1 MiB was not all tested". The number leaves out the HMA, as the rule does. A
  report that does not count the memory above 1 MiB still says it was not all tested,
  since there is no number to give.
- **Surveys already taken are judged again** by the new rule (migration 0055), as 0052
  judged them again for the clock's battery. A board that this newly verifies is marked
  Working where its condition is below that (ADR-0057), as 0053 caught up the boards
  verified on its day. Only those boards: one verified before this, which somebody has
  since marked Faulty, keeps it. Nothing is written in their histories, and the
  upgrade's log names each board it marked.

## Consequences

- On the register as it stands, migration 0055 verifies RH-196Q (HenryBox's board).
  No other survey taken so far fell short by 128 KiB or less.
- A board can be verified with up to 128 KiB of its memory above 1 MiB untested, from
  any cause. Everything the RAM test did reach still has to pass.
- A PC with no more than 192 KiB above 1 MiB (the HMA and 128 KiB) can be verified
  without HIMEM.SYS, with none of it tested and the A20 gate unproved. None has been
  surveyed, and the survey's page would say how much went untested.
- Where tinydiag takes the memory above 1 MiB from the XMS driver because the BIOS
  counted less or nothing (`EXTKB_FROM=XMS`), the count is the driver's free memory and
  the HMA, so memory another program held is not seen at all. That was so before this
  decision too, and is accepted.
- If tinydiag one day tests the memory other programs hold, or reports how much they
  held, the allowance can go back to nothing, or become what the report says was held.
