# 0061 — A part its own test shows working is marked Working

**Status:** Accepted — amended by [ADR-0062](0062-whatever-a-surveys-tests-show-working-has-the-blue-check.md), [ADR-0063](0063-the-floppy-test-is-the-machines-one-floppy-controllers.md) and [ADR-0065](0065-a-computer-whose-every-test-passed-is-marked-working.md)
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
working in the database". Some of tinydiag's tests are of one part, and the survey
knows which part, because the thing they test is a finding with an answer:

- `VRAM` tests the video memory of the adapter the BIOS shows, which is the `VIDEO`
  finding.
- `COM` and `LPT` test the serial and parallel ports the survey found, which are the
  `PORTS` finding, and `FDC` tests the floppy controller at 3F0h.
- `FDC` also reads every track of the disk in drive A:, times A:'s speed and writes a
  sector of its free space, and with `/WRITEB` writes every track of a scratch disk in
  B:. Drives A: and B: are the `FLOPPY1` and `FLOPPY2` findings (CMOS 10h, or INT 13h
  function 08h for drives 0 and 1).
- `RAM` and `RAMSYS` together test all the memory the PC counts: the free area and the
  memory in use below the INT 12h top, and the memory above 1 MiB through the XMS
  driver (tinydiag `docs/tests.md`, the memory map). A memory card's memory is among
  that, and a memory card is given at the machine under **Anything else** (`EXTRA<n>`).
- The `NIC` finding is the card whose packet driver the survey ran through (MANUAL §23,
  `NIC_MAC`). The report reached the register through it, and that shows it sends and
  receives better than any register test the survey program could run.

Nothing else a survey finds has a test of its own. Hard disks are read, not tested;
sound cards, cards known by their ROM or on the PCI bus, and a monitor are found and
named; expanded memory (`EMS`) is counted and not tested; and anything but memory given
under **Anything else** is a tag with nothing tested behind it.

A first draft of this decision raised a part from blank or **Untested** only, and left
memory cards and floppy drives out. The owner settled all three: "all three should be
marked as pass and override previous results".

## Decision

**A part whose own tests passed in a survey is marked Working, over any condition below
Working, as a verified board is.**

- **The evidence**, for a finding answered as a part of its own (fitted, or on a
  bench):

  | The finding | Its tests |
  |---|---|
  | `VIDEO`, the video card | `VRAM` |
  | `NIC`, the network card | none: the survey came through it, so it always passes |
  | `PORTS`, the card with the ports | `COM` where the survey found a serial port, `LPT` where it found a parallel port, and `FDC` where the card's **Ports** lists a floppy controller |
  | `FLOPPY1`, drive A: | `FDC`, as `DETAIL_FDC` tells it went for A: |
  | `FLOPPY2`, drive B: | `FDC`, as `DETAIL_FDC` tells it went for B: |
  | `EXTRA<n>`, a part of the part form's **Memory** type | `RAM` and `RAMSYS`, with all the memory tested |

  A finding built into the motherboard (**On the motherboard**) or left out names no
  part. Onboard video and ports are the board's, and the board goes by its own tests
  (ADR-0055), which leave them out on purpose.
- **Every test of the part must pass.** One that failed fails the part. One that was
  skipped, not run, missing or `NA` decides nothing: the board takes `NA` as "this
  board has none" (no coprocessor), but here the part is there, so a test that did not
  apply to it did not try it. That is the floppy test on a card whose controller has
  no drive. A part given for two findings (a Hercules card given for the video and for
  its parallel port) is judged on all of their tests together.
- **`FDC` counts for a card only where the card's record says it has a floppy
  controller**, in the typed **Ports** of an I/O card. The survey cannot tell whose
  controller answered at 3F0h: most ports cards have none, and a board with one of its
  own would otherwise fail a serial card every time a floppy disk was unreadable.
- **A floppy drive goes by what the floppy test did to it**, which only its detail
  says, since one result covers the controller and both drives:
  - A: passes where the test read every track of its disk: the detail starts with the
    geometry it read (`80 cyl x 2 sides, write ok, 300.1 rpm`). The test also passes
    with no disk in A: (`IRQ6 ok; no disk in A: to read`), with no memory to read into,
    and having read only the boot sector of a disk with no BPB. None of those shows the
    drive, so none decides anything about it.
  - A: fails where the test failed on A:: the detail starts `A:` (its boot sector, a
    track, `A: drive speed`, `A: write`). A controller that did not reset or interrupt
    (`no IRQ6 after controller reset`, `controller not ready after reset`) never got as
    far as a drive, so it decides nothing about either.
  - B: is tested only with `/WRITEB`. It passes where the detail ends `, B: ok`, and
    fails where a track of it would not write or read back (`B:` with ` at cyl ` in the
    detail). A refusal to start (`/WRITEB: there is no drive B:`), or a scratch disk in
    B: that could not be read or had no DOS format, is about the disk or the switch,
    not the drive.
- **A memory card goes by both memory tests, with all the memory tested.** Which
  memory was the card's is not something the survey records: a card may fill
  conventional memory above the board's (most XT cards), or be extended memory above
  1 MiB (most AT cards), and the BIOS counts it with the rest. What the survey does
  record is how much the PC counts (`RAMKB`, `EXTKB`) and how much of it the tests
  reached (`DETAIL_RAM`). So the card is shown working where all of that passed, which
  includes the card's, wherever it sits:
  - `RAM` and `RAMSYS` both passed;
  - no more than 128 KiB of the memory above 1 MiB went untested, by ADR-0060's count
    (`surveys.untested_kb`), as for a verified board. Before the 286 there is none. A
    286 or later surveyed without an XMS driver has had none of it tested, and a report
    without `EXTKB` has not said how much there is, so neither decides anything.

  A memory test that failed fails the card: the survey cannot say whose memory failed,
  so it cannot clear the card, and the newest survey decides (below). A card given for
  the `EMS` finding decides nothing, however its other findings went, since no test
  reaches expanded memory. A part of another type given under **Anything else** (an
  I/O card, a hard card) has nothing tested behind it and is not marked.
- **The newest survey decides**, by when it was taken, then the order it arrived, as
  ADR-0055 orders them. A survey marks a part only where no newer survey has decided
  about it, so one filed late, older than a survey that failed the part, marks
  nothing. The verdicts are not kept: they are worked out from each survey's findings
  and keys when they are needed. Only a survey filed or answered late has newer surveys
  to look through, and those are few.
- **Over any condition below Working**, as ADR-0057 raises a verified board, and with
  the same set (`surveys.BELOW_WORKING`): blank, **Untested**, **Partially working**,
  **Faulty** and **For parts/repair**. **Restored** says more than Working and is left,
  as is any word the register does not know. Every survey that passes the part, as the
  newest to decide about it, raises it again, so a **Faulty** written by hand stands
  until the next survey that passes it. A part raised from **Faulty** is not pointed
  out as a difference, as ADR-0057 stopped pointing out a Faulty board it verified.
- **A later failure leaves the condition.** A survey never writes **Faulty**
  (ADR-0043). Where the part is recorded as **Working** or **Restored** and its test
  failed, the survey's page points the failure out as a difference instead.
- **An answer given on the survey's page** (a tag, **New part** or **Add to bench**)
  marks the part given where its test passed, as answering at the machine would have,
  and as ADR-0057 does for a board.
- **The history says so.** The part gets a line of its own, dated with the survey:
  `Marked Working in a survey of RH-F792: its video memory test passed.` Where the
  condition it raised was one somebody chose, the line ends with it (`It was
  Faulty.`), so that what it said is not lost. The machine's line names the parts
  (`Marked RH-K7Q2 Working.`), as it names what a survey filled in on a part
  (ADR-0059), and so does the receipt at the machine. The survey keeps each as
  `RH-K7Q2's condition` in what it filled in.
- **Deleting a survey leaves the condition**, as it leaves everything else it filled
  in.
- **The surveys already taken are caught up** by migration 0056, by the rule above,
  without a line in any history. As 0051 to 0055 do, it copies the rule rather than
  importing it, and its log names each part it marked and what its condition was.

## Consequences

- ADR-0043's "leaves the parts' conditions alone" now has two exceptions, the board
  (ADR-0057) and these parts, and both raise from the same conditions.
- A card's own test covers less than a board's eleven do: the video memory test sees
  the text window only (a card whose other planes or memory above 32K are bad is
  marked Working by it), the serial and parallel tests stop at the chip without a
  loopback plug, and a floppy drive is shown with the one disk that was in it. The
  owner chose to let a passing test overrule what somebody wrote anyway, so a card
  somebody knows is faulty in a way the test cannot see will be marked Working by the
  next survey that names it. Answering it as left out (`OUT`) at the machine is the
  way to keep a survey from raising it.
- Memory the PC does not count is not tested at all, and the survey cannot tell. A
  memory card whose switches the board is set below, or one set to give only expanded
  memory but not given for the `EMS` finding, would be marked Working on the strength
  of the rest. Giving the card at the machine is taken to say it is in use.
- Nothing is added to the schema. A part's own test result is not shown anywhere but
  in its history line and the survey's **Filled in** and **Differs**; if one day it
  should be shown on the part's page, as **Verified** is on a board's, it wants a
  table of its own, read as `surveys.board` is.
- A report carried to the agent by hand from a machine whose packet driver was
  running would mark that network card, though it did not carry the report. tinydiag
  surveys to a floppy only on a machine with no network, so this has not happened.
- The serial boot LAN's network card is a serial port pretending (`SERETH`). Given as
  a part, it would mark the serial card it runs on, which did carry the report.
- The floppy rule reads tinydiag's words in `DETAIL_FDC`, as ADR-0056 reads
  `DETAIL_RTC` and ADR-0060 reads `DETAIL_RAM`. A tinydiag that words its floppy
  detail differently will leave drives unmarked until this rule learns the new words.
  It will not mark one wrongly, since a drive passes only on the geometry it read.
