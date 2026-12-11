# 0061 — A part its own test shows working is marked Working

**Status:** Proposed
**Date:** 2026-12-11
**Amends:** [ADR-0043](0043-a-survey-gives-everything-it-finds-one-of-three-answers.md)

## Context

ADR-0043 left the parts' conditions alone, because the tests were of the machine and
did not say which card each result belonged to. ADR-0055 found one part that has tests
of its own, the motherboard, and ADR-0057 marks a board **Working** when a survey
verifies it. Every other part a survey settles keeps whatever it had, so a video card
whose memory passed in survey after survey still reads blank, as does the network card
every one of those surveys came through.

The owner asked for more: "if a survey finds a part working, that should be flagged as
working in the database". Three more of tinydiag's tests are of one part, and the
survey knows which part, because the thing they test is a finding with an answer:

- `VRAM` tests the video memory of the adapter the BIOS shows, which is the `VIDEO`
  finding.
- `COM` and `LPT` test the serial and parallel ports the survey found, which are the
  `PORTS` finding, and `FDC` tests the floppy controller at 3F0h.
- The `NIC` finding is the card whose packet driver the survey ran through (MANUAL §23,
  `NIC_MAC`). The report reached the register through it, and that shows it sends and
  receives better than any register test the survey program could run.

Nothing else a survey finds has a test of its own. Disks are read, not tested; sound
cards, cards known by their ROM or on the PCI bus, and a monitor are found and named;
and what is given at the machine under **Anything else** is a tag with nothing tested
behind it.

## Decision

**A part whose own test passed in a survey is marked Working, from blank or
Untested.**

- **The evidence**, for a finding answered as a part of its own (fitted, or on a
  bench):

  | The finding | Its tests |
  |---|---|
  | `VIDEO`, the video card | `VRAM` |
  | `NIC`, the network card | none: the survey came through it, so it always passes |
  | `PORTS`, the card with the ports | `COM` where the survey found a serial port, `LPT` where it found a parallel port, and `FDC` where the card's **Ports** lists a floppy controller |

  A finding built into the motherboard (**On the motherboard**) or left out names no
  part. Onboard video and ports are the board's, and the board goes by its own tests
  (ADR-0055), which leave them out on purpose.
- **Every test of the part must pass.** One that failed fails the part. One that was
  skipped, not run, missing or `NA` decides nothing: the board takes `NA` as "this
  board has none" (no coprocessor), but here the part is there, so a test that did not
  apply to it did not try it. That is the floppy test on a card whose controller has
  no drive. A part given for two findings (a Hercules card given for the video and for
  its parallel port) is judged on all of their tests together.
- **`FDC` counts only where the card's record says it has a floppy controller**, in
  the typed **Ports** of an I/O card. The survey cannot tell whose controller answered
  at 3F0h: most ports cards have none, and a board with one of its own would otherwise
  fail a serial card every time a floppy disk was unreadable.
- **The newest survey decides**, by when it was taken, then the order it arrived, as
  ADR-0055 orders them. A survey marks a part only where no newer survey has decided
  about it, so one filed late, older than a survey that failed the part, marks
  nothing. The verdicts are not kept: they are worked out from each survey's findings
  and keys when they are needed. Only a survey filed or answered late has newer surveys
  to look through, and those are few.
- **From blank or Untested only**, as ADR-0043 marks the machine. **Partially
  working**, **Faulty**, **For parts/repair**, **Restored** and any other word somebody
  chose are left as they are. A part recorded as **Faulty** whose test passed is
  pointed out on the survey's page as a difference, as a Faulty machine that passed
  every test is. A verified board is raised over all of those (ADR-0057) because its
  eleven tests cover every chip on it and all of its memory. A card's one test covers
  much less (the video memory test does not see the screen, the serial and parallel
  tests stop at the chip without a loopback plug), so it is not enough to overrule
  what somebody wrote after looking at the card.
- **A later failure leaves the condition.** A survey never writes **Faulty**
  (ADR-0043). Where the part is recorded as **Working** or **Restored** and its test
  failed, the survey's page points the failure out as a difference instead.
- **An answer given on the survey's page** (a tag, **New part** or **Add to bench**)
  marks the part given where its test passed, as answering at the machine would have,
  and as ADR-0057 does for a board.
- **The history says so.** The part gets a line of its own, dated with the survey:
  `Marked Working in a survey of RH-F792: its video memory test passed.` The machine's
  line names the parts (`Marked RH-K7Q2 Working.`), as it names what a survey filled
  in on a part (ADR-0059), and so does the receipt at the machine. The survey keeps
  each as `RH-K7Q2's condition` in what it filled in.
- **Deleting a survey leaves the condition**, as it leaves everything else it filled
  in.
- **The surveys already taken are caught up** by migration 0056, by the rule above,
  without a line in any history. As 0051 to 0055 do, it copies the rule rather than
  importing it, and its log names each part it marked and what its condition was.

## Consequences

- ADR-0043's "leaves the parts' conditions alone" now has two exceptions, the board
  (ADR-0057) and these cards, and the two raise from different conditions. The
  owner may want one rule; making the cards follow ADR-0057 is one constant and one
  migration.
- Nothing is added to the schema. A part's own test result is not shown anywhere but
  in its history line and the survey's **Filled in** and **Differs**; if one day it
  should be shown on the part's page, as **Verified** is on a board's, it wants a
  table of its own, read as `surveys.board` is.
- A report carried to the agent by hand from a machine whose packet driver was
  running would mark that network card, though it did not carry the report. tinydiag
  surveys to a floppy only on a machine with no network, so this has not happened.
- The serial boot LAN's network card is a serial port pretending (`SERETH`). Given as
  a part, it would mark the serial card it runs on, which did carry the report.
- A memory card's memory is tested by the RAM test whenever all the memory is, and a
  floppy drive A: is read end to end by the floppy test when it holds a disk. Neither
  is marked: the first needs the RAM test to say which memory was the card's, and the
  second a reading of `DETAIL_FDC`. Each would want a decision of its own.
- A video card's own test covers its text window only. A card whose other planes or
  memory above 32K are bad is marked Working by it, as the board rule accepts a clock
  whose timing went unproved.
