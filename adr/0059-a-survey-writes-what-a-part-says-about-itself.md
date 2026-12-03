# 0059 — A survey writes what a part says about itself, in the form's own words

**Status:** Accepted
**Date:** 2026-12-03
**Amends:** [ADR-0043](0043-a-survey-gives-everything-it-finds-one-of-three-answers.md) and [ADR-0051](0051-a-survey-asks-the-hardware-what-it-is.md)

## Context

ADR-0043 has a survey fill in what a part's record is missing, "such as a disk's
capacity and geometry". What it built was narrower than that. A disk or a drive was
filled in only when the survey knew it by its serial number and it was not on a
bench; a part linked by its tag at the machine, known by an answer remembered (a disk
with no serial number), joined with **Link** on the survey's page, or kept on a bench
got nothing. A card got nothing at all, made new or known: a video card's chip, a
network card's chip and the bus it was on, a Sound Blaster's address and DSP version
were read, shown on the survey's page, and written nowhere.

ADR-0051 put what the survey reads of the ports into the ports' entries: `2× Serial
(16550A), Parallel (ECP)`. Neither form that shows those ports can read that. An I/O
card's **Ports** box reads anything that is not a list of port names as letter
codes, one letter to a port, so saving the form turned the line into the ports its
letters spell (`IDE, SCSI, 4× SATA, 2× RLL, Serial, 2× Parallel`). A
motherboard's **Onboard I/O ports** is a grid of the port names, so a board the
survey wrote showed no ports there, and saving its form dropped them. The manual
promises that editing a part does not corrupt what is already there.

The owner asked for a survey to fill in everything it can about the things it
surveys, naming a drive's geometry and a board's onboard ports, and chose the parts a
survey settles, the cards' specifications and fuller ports lines. A monitor's
specifications from its EDID were left for later.

## Decision

**A part the register has is filled in however it was answered**: by its serial
number or address, by its tag typed at the machine, by an answer remembered, or by
**Link** on the survey's page; fitted in the machine, moved into it, or on a bench.
Wherever its record has nothing for something the part says about itself, the survey
writes it. A part in another machine waits for its owner, as it always has, and is
not written to either. A new part is made with the same.

**What a part says about itself**, by kind:

- a hard disk, a CD-ROM drive or a CompactFlash card: its **Kind**, **Interface**,
  **Protocol**, **Capacity** and **CHS**, as far as it says them, and its model where
  none is recorded;
- a floppy drive: **Kind**, **Media** and **Size**;
- a video card: **Chip**, **Interface** where it is on the PCI bus (but see below),
  and **Type** as the BIOS sees it (`VGA`, `EGA`, `CGA`, `MDA`, `Hercules`);
- a network card, or any other card on the PCI bus: **Chip** and **Interface**;
- a sound card: **Address**, a Sound Blaster's **DSP** version, and an UltraSound's
  **Memory**;
- expanded memory: **Size**;
- the ports: **Ports**, **UART** and **Parallel mode** (below).

**Interface** only where the card is on the PCI bus, because that is the one bus the
survey can see a card on. A card it finds at an address could be on an 8-bit or a
16-bit slot, and the register does not guess which. Nor does it guess for a video card
on a board with a bridge to a second bus. An AGP slot is behind one, and a card in it
looks to the survey like a card on the PCI bus, so a video card there is written with
no Interface. Any other card on that board keeps its own, since nothing else goes in an
AGP slot. **Address** is a line of its
own on a sound card, because a sound card's **Ports** is the connectors on its
bracket.

**A part with neither a maker nor a model recorded is named as a new one would be**,
and a disk with no model gets the one it gives itself. A part with either is named
already, by whoever named it.

**Nothing recorded is changed.** A part's record is filled where it is empty, and
nothing else. A difference is shown on the survey's page for the ports, as one
already is for a board's BIOS and chipset, and for nothing else on a part: a disk
whose capacity was typed from its label (`20MB`) would otherwise differ from its
geometry on every survey, saying nothing new each time.

**The ports are counted in the form's own words.** **Ports** on an I/O card, and
**Onboard I/O ports** on a board, list the ports by the names the forms use (`2×
Serial, Parallel`), so the form shows them and saves them unchanged. What the survey
read of each goes on a line of its own: **UART**, the chip of each serial port it
could name (`2× 16550A`, `16550A, 8250`), and **Parallel mode** (`ECP`, or
`bidirectional`). Those are lines the form does not ask about, which it keeps when it
is saved. Ports already recorded are kept: where the serial and parallel ports
recorded are as many as the survey found, the two lines are added where missing;
where none are recorded, the survey's are added after the rest; where the numbers
differ, or a line recorded says something else, the survey's page shows the two.

**What it filled in is said, part by part.** The survey's page and its history line
name each part and what was filled in on it (`RH-K7Q2's capacity and geometry`), and
the part's own history has a line dated with the survey (`Filled in capacity and
geometry in a survey of RH-F792.`), so a part's page says where its details came
from.

## Consequences

- Migration 0054 rewrites the ports written in ADR-0051's form, on every board and
  I/O card: entries of one name are counted together, and the chips and modes move
  onto **UART** and **Parallel mode** lines. Nothing is lost, so its downgrade
  leaves them as they are; each part it rewrites is named in the start-up log.
- A part on a bench is filled in now, where before it was left alone entirely. It is
  still never moved, which is what "leaves it where it is" was for.
- The survey program decides what can be filled. A video card's memory and the bus
  of a card that is not on the PCI bus are not in its report, and are not filled;
  that is work on the program. A monitor's specifications are in the report (its
  EDID) and are left alone until the owner decides otherwise.
- A part's specifications are written through the same path as the form's, so the
  typed tables and the line on its page stay in step, and a line the survey adds is
  searchable as any other is.
