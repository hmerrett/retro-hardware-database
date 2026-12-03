# 0058 — A survey's TopBench score is the machine's

**Status:** Accepted
**Date:** 2026-12-03
**Amends:** [ADR-0043](0043-a-survey-gives-everything-it-finds-one-of-three-answers.md) and [ADR-0052](0052-a-survey-can-make-a-motherboard-on-its-own.md)

## Context

ADR-0043 has a survey fill what is empty and change nothing else, because a record
somebody typed is the authority on the machine. The TopBench score was filled that
way when surveys began to send it (#227): written while the field was blank, and
shown beside the recorded one where they differed.

A TopBench score is not like the rest of what a survey fills in. A serial number or a
BIOS date typed from the label is as good as the survey's reading of it, and often
better. A score is a measurement, of the machine as it is now: a faster processor, a
cache board, the turbo switched on, and the score that was right is wrong. A
recorded score is either an earlier run of the same benchmark or somebody's copy of
one. Neither has a claim over a run that has just happened. The owner found surveys
running TopBench and the score staying where it was, shown only on the survey's page,
and asked for the survey to write it.

A bare board was left without one (ADR-0052): a score is the whole machine's, and a
board on the bench runs with whatever processor and memory are to hand. The owner
asked for the board to keep the score as well, saying what it ran with.

## Decision

**The newest survey's TopBench score is the machine's.** A survey that ran TopBench
writes its score over whatever is recorded, whoever recorded it. A difference of one
is written like any other: TopBench run by a program can come out one lower than its
database's average for the same machine, and the owner chose one rule over an
allowance that would need explaining.

**Newest means taken latest.** A survey filed late, taken before another survey of
the same machine that ran TopBench, leaves the score alone: the later run already
said what the machine scores now. Surveys are ordered as ADR-0055 orders them, by
when they were taken and then by the order they arrived.

**A change is said as one.** Writing a score where there was none is a fill, as
before (`Filled in ... TopBench score`). Writing over a different one is kept with
what the survey corrected (ADR-0054), as an update rather than a correction, because
the old score was not wrong when it was written: the history line says `Updated
TopBench score from 1049 to 1083.`, and the survey's page and receipt say the same.
A score equal to the one recorded is neither.

**A bare board keeps its score in its specification**, as a line that names what it
ran with: `TopBench: 1051 (Intel Pentium MMX-233, 64 MiB)`, the processor as the
survey writes a machine's CPU and the memory as it writes a machine's total. It is a
line of the board's own rather than a column, because a board has no score of its
own to give; the score belongs to the board with that processor and that memory, and
the line says so. The same rule holds: the newest survey's line replaces the last.

## Consequences

- The manual's "it never changes something already recorded" has a second exception
  beside ADR-0054's memory total, written where the score is described.
- What a survey corrected (`surveys.corrected`) now holds updates too, each marked
  as one, so a page that lists what a survey changed reads one list. Nothing about
  the column's shape changes.
- A score typed by hand from TopBench's own database (the average of forty runs) is
  replaced by the next survey's single run, which may be one lower. That was weighed
  and accepted: the history keeps the old score in the line that replaced it.
- A board's line is written in its specification like any other line the form does
  not manage, so it is kept when the board's form is saved and it is searchable as
  the rest of the specification is.
