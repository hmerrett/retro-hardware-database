# 0057 — A board a survey verifies is marked Working

**Status:** Accepted — amended by [ADR-0065](0065-a-computer-whose-every-test-passed-is-marked-working.md)
**Date:** 2026-11-29
**Amends:** [ADR-0043](0043-a-survey-gives-everything-it-finds-one-of-three-answers.md) and [ADR-0055](0055-a-motherboard-whose-own-tests-pass-is-verified.md)

## Context

ADR-0043 let a survey write **Working** in one case: every test passed, on the thing
the survey was filed against, over a condition that was blank or **Untested**. It never
changed a condition somebody chose, and it left the parts' conditions alone, because
the tests were of the machine and did not say which card each result belonged to.

ADR-0055 then gave a motherboard a verdict of its own. Its tests are the board's and
nothing else's, and a board that passes them all is **Verified**. So a board could
carry the blue check and still read **Untested**, or **Faulty** from before it was
repaired, or **For parts/repair**: two answers to one question, the newer one tested
and the older one not. The owner asked for a verified board to be **Working** whenever
its condition is below that, and never to lose **Restored**, which says more than
**Working** does.

## Decision

- **A survey that verifies a board marks it Working**, over a condition that is blank,
  **Untested**, **Partially working**, **Faulty** or **For parts/repair**. **Working**
  and **Restored** are left as they are. So is a condition outside the list, typed
  before the list existed: it is somebody's words, and nothing ranks it.
- **"Verifies" is ADR-0055's**: the survey's board tests passed, and it is the newest of
  the board's surveys to decide. A board already verified is marked again by the next
  survey that passes it, since somebody may have written **Faulty** on it in between;
  a survey filed late, older than one that decided, marks nothing.
- **What is marked is what carries Verified**: the motherboard, or a machine whose
  board is part of its own record (an IBM 5150). The computer a verified board is
  fitted in is not, because a computer whose floppy drive failed is not working
  because its board is. Its own rule, every test passed over blank or **Untested**,
  stands.
- **Answering a survey's motherboard later** marks the board given, where the survey
  verifies it, as being verified at the machine would have.
- **Nothing takes it back.** A later survey that fails the board takes **Verified**
  away and leaves the condition, as a failed test always has: a survey still never
  writes **Faulty**. Deleting a survey leaves it too, as everything a survey filled in
  is left.
- **The board's history says so**: `Marked Working.` at the end of the line that says
  it was verified, or a line of its own where it already was
  (`Marked Working in a survey of RH-F792.`).
- **Boards verified on the day this runs are caught up** by migration 0053, from the
  surveys themselves, by the rule above. As 0051 and 0052 did, it writes nothing in
  their histories; the upgrade's log names each board it marked and what it was.

## Consequences

- ADR-0043's "never changes a condition somebody chose" and "leaves the parts'
  conditions alone" now each have this one exception. A survey writes no condition
  but **Working**, as before.
- A board recorded **Faulty** that a survey verifies is no longer pointed out on the
  survey's page as a difference, since it is no longer one. A computer recorded
  **Faulty** that passes every test still is.
- The owner who writes **Faulty** on a verified board keeps it until the next survey
  that passes the board, which is the evidence the condition was written against.
- 0053's downgrade leaves the conditions it raised: what they were is not kept
  anywhere.
