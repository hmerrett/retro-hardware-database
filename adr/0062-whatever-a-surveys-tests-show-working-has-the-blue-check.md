# 0062 — Whatever a survey's tests show working has the blue check

**Status:** Accepted
**Date:** 2026-12-16
**Amends:** [ADR-0056](0056-verified-leaves-out-the-clocks-battery-and-is-a-blue-check.md) and [ADR-0061](0061-a-part-its-own-test-shows-working-is-marked-working.md)

## Context

ADR-0056 made **Verified** a blue check, on a motherboard whose own tests passed
(ADR-0055) and on a computer with such a board fitted. ADR-0061 then marked a part
**Working** where its own tests passed: the video card, the network card the survey came
through, the card with the ports, a floppy drive and a memory card. It kept no verdict,
and said what showing one would need: "it wants a table of its own, read as
`surveys.board` is."

The owner asked: "anything that the survey marks as working should get a blue tick",
and then "for the avoidance of doubt, anything not tested by the survey should not
include a blue tick". Two things sat between those. The network card is marked Working
without a test of its own, on the strength of the report having come through it. A
computer is marked Working where every test passed (ADR-0043), which can happen without
a verified board: a machine with no board on record, or one surveyed without HIMEM.SYS.
Asked, the owner chose to give the network card the check, and to give a computer whose
every test passed a check of its own, whatever its board says.

## Decision

**The blue check is on whatever a survey's own tests have shown working, and on nothing
a survey has not tested.**

- **Three things carry it.** A motherboard verified by its board tests (ADR-0055, as
  before), and a machine whose board is part of its own record. A part whose own tests
  passed, by ADR-0061's rules, the network card among them. And a computer whose every
  test passed, ADR-0043's full pass, alongside the check a computer already shows for a
  verified motherboard fitted in it.
- **Nothing else.** A hard disk, a CD drive, a sound card, a card known by its ROM or on
  the PCI bus, a monitor and anything but memory given under **Anything else** are found
  and named, never tested, and never checked. A finding built into the motherboard is
  the board's, and goes by the board's tests.
- **The newest survey that decided counts**, by when it was taken and then the order it
  arrived, as ADR-0055 orders them. For a part, that is a survey whose tests of it all
  passed or one of them failed (ADR-0061's verdict). For a computer, a survey filed
  against it in which every test passed, or one failed. A test skipped with none failed,
  and a run stopped part way, decide nothing.
- **The check is not the condition.** A failure takes the check away and leaves the
  condition, since a survey never writes **Faulty**. A part somebody marks **Faulty** by
  hand keeps its check until a survey fails it, as a board does (ADR-0057), and one
  recorded **Working** that no survey has tested has none.
- **It is kept in a table of its own**, `survey_verdicts`: a row for each thing a
  survey decided about by anything but its board tests, its tag and `PASS` or `FAIL`.
  A survey's rows are written when it is filed, and written again when an answer is
  given on its page, so giving another part in place of one moves what the survey said
  to the part given. Deleting a survey deletes its rows. A board's own verdict stays in
  `surveys.board` and `board_result`, and the table holds no motherboard.
- **A verdict is the one the register worked out when the survey was filed or
  answered**, as `board_result` is. ADR-0061 worked it out again from the survey's keys
  each time it was wanted, so a card whose record gained a floppy controller afterwards
  would have been judged on the new record. It is now judged on the record the survey
  met. Whether a newer survey has decided about a part, which ADR-0061 found by working
  out each newer survey's verdict again, is read from the table.
- **A board surveyed on its own still goes by its board tests**, not by a full pass.
  ADR-0060 settled how much of a board's memory may go untested, and a full pass does
  not ask.
- **Details** says when the thing was verified and with what, and links the survey for
  somebody signed in. A computer whose own tests all passed shows its own; one showing
  its motherboard's check says which board, as ADR-0056 had it.
- **The history says when the check comes and goes.** A part keeps ADR-0061's line where
  the survey raised its condition (`Marked Working in a survey of RH-F792: its video
  memory test passed.`). Where it was **Working** or **Restored** already, so nothing
  was marked, the survey that gives it the check says `Verified in a survey of RH-F792:
  its video memory test passed.` A survey that takes the check away says `No longer
  verified: its video memory test failed in a survey of RH-F792.` Giving a survey's
  answer to another part on its page writes nothing for the part it leaves, as ADR-0055
  has it for a board. A computer's line needs no words of its own: `every test passed`
  is its check.
- **It is public**, as the board's check and **Condition** are. A part's condition and
  its history line already say what the survey found.
- **The surveys already taken are read again** by migration 0057, which makes the table
  and fills it by the rule. As 0051 to 0056 do, it copies the rule rather than importing
  it, writes nothing in any history and changes no condition.

## Consequences

- A computer surveyed without HIMEM.SYS whose every test passed has the check, though
  its memory above 1 MiB went untested, and its board does not (ADR-0060). The owner
  chose that: on a computer, the check says every test the survey ran passed.
- A computer's own check stays when its motherboard is taken out, and a board's check
  shown on a computer still goes with the board (ADR-0056).
- The check is on many more things, so the lists read one more small table. `marked`
  and `verified` read both kinds of verdict together.
- A part whose record changes after a survey (a type changed to memory, a floppy
  controller added to a card's ports) is not judged again by the surveys already taken.
  The next survey judges it as it then is.
- Marking a part no longer reads every newer survey's findings and keys: the rows say
  which surveys decided about it.
