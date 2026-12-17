# 0065 — A computer whose every test passed is marked Working

**Status:** Accepted
**Date:** 2026-12-16
**Amends:** [ADR-0043](0043-a-survey-gives-everything-it-finds-one-of-three-answers.md), [ADR-0057](0057-a-board-a-survey-verifies-is-marked-working.md) and [ADR-0061](0061-a-part-its-own-test-shows-working-is-marked-working.md)

## Context

ADR-0043 let a survey write **Working** on the computer it was filed against where
every test passed, and only over a condition that was blank or **Untested**. A
condition somebody chose was never changed: a computer recorded **Faulty** that passed
every test was pointed out on the survey's page as a difference instead.

Since then the register has raised everything else a survey tests from any condition
below Working. A board its own tests verify is marked Working from **Faulty** or **For
parts/repair** (ADR-0057), and so is a part whose own tests passed (ADR-0061), where the
owner settled it as "all three should be marked as pass and override previous results".
So a computer was the one thing a survey tested whose chosen condition a pass could
not move.

The case that showed it is the IBM 5150 RH-ZN79. Its condition was **Faulty**, written
by hand. Its floppy controller was repaired, and survey 71 (16 December 2026, 21:35)
passed every test. The board, the controller and the computer got the blue check
(ADR-0062, ADR-0063), and the computer still read **Faulty**, with a `condition`
difference on the survey's page. Asked whether a full pass should mark a Faulty
computer Working, as it already does boards and parts, the owner answered "Change the
rule". Told that the rule still left Restored and any word outside the list alone, and
that the catch-up wrote no history, the owner went further: "a passing test should
override any other condition, mark it in the log and update it". Asked about
**Restored**, which says more than Working, the owner chose to leave it.

## Decision

**A survey in which every test passed marks the computer it was filed against Working,
over any condition but Restored, as a verified board and a part whose own tests passed
are, and says what the condition was.**

- **Over every condition but Working and Restored** (`surveys.below_working`): blank,
  **Untested**, **Partially working**, **Faulty**, **For parts/repair**, and a word
  somebody typed outside the list (`RAM fault`, on one computer), compared without
  regard to case or the spaces around them. A passing test is the newest word on the
  thing. **Restored** says more than Working, and is left. The same holds for a board
  its board tests verify (ADR-0057) and a part whose own tests passed (ADR-0061), which
  until now left a word outside the list alone.
- **"Every test passed" is ADR-0043's full pass**, unchanged: every test passed or did
  not apply, at least one passed, and the run passed. A skipped test counts against
  it, and so does a run stopped part way.
- **The newest survey that decided about the computer counts**, as ADR-0062 orders
  them: by when it was taken, then the order it arrived, among the surveys of it whose
  verdict is kept (every test passed, or one failed). A survey that passes the computer
  marks it only where it is that newest one, so one filed late, older than a survey
  that failed a test, marks nothing. Every such pass raises it again, not only the
  first, so a **Faulty** written by hand stands until the next survey that passes
  every test.
- **A failure still never writes Faulty, and never takes Working away.** A survey with
  a test failed leaves the condition as it is, and takes the blue check away (ADR-0062).
- **The condition difference goes.** A computer's condition is no longer pointed out
  on the survey's page, since a pass that is the newest marks it, and one that is not
  the newest is not the evidence the condition was written against.
- **The history says so.** The survey's line on the computer says `Marked Working.`,
  as it did. Where the condition it raised was one somebody chose, it says what that
  was, in brackets, so that what it said is not lost, as a part's line does
  (ADR-0061): `Marked Working (it was Faulty).` A machine whose board is part of its
  own record that its board tests raise from a chosen condition (ADR-0057) says it
  too, since that is the same line on the same computer. A board's own line ends the
  same way, as a part's does (`Marked Working in a survey of RH-ZN79. It was Faulty.`).
- **A machine whose board is part of its own record** (an IBM 5150 with no board of
  its own on record) is marked by either rule. Its board tests verifying it raise it
  (ADR-0057), and so does every test passing. Each rule asks its own newest survey,
  and a survey with a board test failed fails both, so the two do not pull against
  each other. Where both raise it, the line says `Marked Working` once.
- **A motherboard surveyed on its own keeps ADR-0043's rule** for a full pass: blank or
  **Untested** to Working, and a **Faulty** one pointed out, unless its board tests
  verify it and mark it (ADR-0057). Its verdict is the board tests', kept in
  `surveys.board_result`, and `survey_verdicts` holds no motherboard to order a full
  pass by (ADR-0062).
- **Deleting a survey leaves the condition**, as it leaves everything else it filled
  in.
- **The surveys already taken are caught up** by migration `0059_computers_shown_working`.
  A computer, not disposed of, whose newest kept verdict passed and whose condition is
  below Working is marked Working, unless its history records a change to its condition
  made after that survey was taken: that change is the owner's latest word, and would
  have stood against the survey had this rule been in force when it was filed. The survey that marked it keeps
  `condition` among what it filled in, and loses its `condition` difference. As 0051
  to 0058 do, the rule is copied rather than imported. Unlike them it writes the
  history, as the owner asked: the survey's line on the computer gets the words filing
  it now would write (`Surveyed: every test passed. Marked Working (it was Faulty).`),
  or a line of its own dated with the survey where that line is not there. The
  upgrade's log names each computer it marked and what its condition was.

## Consequences

- ADR-0043's "never changes a condition somebody chose" is left holding only for a
  board surveyed on its own that its board tests do not verify. What a survey still
  never does is write **Faulty**, or any condition but **Working**.
- A computer somebody knows is faulty in a way the tests cannot see (a sound card that
  hums, a sticking key) is marked Working by the next survey that passes every test.
  The owner chose that, as for parts (ADR-0061). The history keeps what the condition
  said, and writing it again holds until the next full pass.
- On the register as it stood on 16 December 2026, the migration marks RH-ZN79, from
  **Faulty**, and any computer with a word outside the list whose newest survey passed
  every test. No board or part on record had such a word, so nothing else needs
  catching up.
- 0059's downgrade leaves the conditions it raised, as 0053, 0056 and 0058 do: what
  they were is kept only in the upgrade's log, and Working is what the surveys showed.
