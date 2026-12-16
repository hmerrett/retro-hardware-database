# 0063 — The floppy test is the machine's one floppy controller's

**Status:** Accepted
**Date:** 2026-12-16
**Amends:** [ADR-0061](0061-a-part-its-own-test-shows-working-is-marked-working.md)

## Context

ADR-0061 gave each of a survey's tests to the part a finding names. The floppy test
(`FDC`) went to drives A: and B: (`FLOPPY1`, `FLOPPY2`) and to the card the ports were
given as (`PORTS`), where that card's typed **Ports** list a floppy controller. No
finding is a floppy controller of its own: the survey finds serial and parallel ports,
not the controller at 3F0h.

So a card that is only a floppy controller was given the test by no survey. An IBM PC
5150 or XT has one: the board has no ports, the parallel port is on the display card,
and the floppy controller is a card of its own. The owner surveyed the 5150 RH-ZN79 on
16 December 2026 after repairing its floppy controller, RH-1JNK (a bad 74LS161 in its
data separator), and every test passed, the floppy test reading all 40 cylinders. The
board, the video card, the network card and the computer got the check. The controller
kept its **Faulty** and got no check. It was fitted in the machine by hand, so the
survey only listed it among the parts on record that nothing found (`KEPT2`), and the
ports were answered as the motherboard's.

The owner: "it did not mark the floppy controller working despite passing a floppy
test."

## Decision

**Where no finding gives the floppy test to a part, it is the part's fitted directly in
the machine whose Ports list a floppy controller, if it is the only one.**

- **The one controller in the machine.** The survey was filed against a computer, and
  exactly one part fitted directly in it, not disposed of, lists `Floppy` in its typed
  **Ports**. Its motherboard counts among them: a board with a controller of its own
  makes two, and the survey cannot tell which one answered at 3F0h, so neither is
  judged. Where the one that lists a controller is the motherboard, the board goes by
  its own tests (ADR-0055), which leave the floppy test out on purpose.
- **Only where no finding took it.** A card the ports were given as, whose Ports list a
  floppy controller, has the floppy test as before (ADR-0061), wherever it is kept, and
  then no other part has it.
- **Judged as ADR-0061 judges a part's own test.** A pass passes it, the test with no
  disk in A: (`IRQ6 ok; no disk in A: to read`) included, since the controller reset
  and interrupted. A failure fails it, whatever failed, since a failure on A: can be
  the controller's (RH-1JNK's earlier `A: CRC error at cyl 30 head 1` was its data
  separator). A test that did not apply (no drive) or was skipped decides nothing. It is
  marked **Working** over any condition below that, has the blue check (ADR-0062), and
  a Working one whose test failed is pointed out, as for every part ADR-0061 names.
- **Where it is fitted now.** The survey cannot name the controller, so what is fitted
  in the machine when the survey is filed, or answered on its page, is what it tested.
  The migration that reads the surveys already taken passes over any taken before the
  controller was last moved into the machine.
- A survey of a bare motherboard has no machine for a controller to be fitted in, and
  judges none.

## Consequences

- An IBM PC, an XT or any clone with a floppy card and nothing else listing a
  controller gets the card marked and checked by its survey, as RH-1JNK is.
- A card added to a machine that already has a controller, on the board or on another
  card, makes the floppy test nobody's until one of them is taken out or its Ports are
  corrected. A card whose Ports leave out its floppy controller is not judged at all.
- Migration `0058_floppy_controller` keeps each survey's verdict on the controller of
  the machine it was filed against, beside 0057's, and marks Working any controller
  whose newest verdict passed, from below Working, writing no history, as 0056 did.
- The 0056 migration test runs to 0056 alone, since its machine's one floppy card is
  now also judged by 0058.
