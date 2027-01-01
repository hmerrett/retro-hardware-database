# Changelog

What changed, newest first, written for somebody who runs this rather than
somebody reading the diff. A line goes in when an installation would notice it: a
new feature, a change to how something already works, a fix, or a step an upgrade
has to take by hand. Work with no outward face — a router extraction, a lockfile,
a test — stays in the git history, which is where it is useful.

Versions are [semantic](https://semver.org), and the version has one home,
`api/app/__init__.py`. `docker-compose.yml` names the published images by it, and
the suite fails until the two agree. An installation on a release upgrades by
checking out the next one and pulling its images; one that follows the code as it
is written upgrades with `./deploy.sh` (INSTALL.md §8). Either way migrations run
as the app starts, so a schema change needs no step of its own. Anything that does
need a hand is written under the release that needs it.

## Unreleased

**A survey that read the same serial number twice is filed.** The register failed on
one, with a server error each time it was sent, so the survey never arrived. It
happened with a machine whose empty disk connector was read as two disks, both with a
serial number of `????????????????????`. A serial number or a model of nothing but
question marks now counts as none, and any other number read twice is recorded once.

**One survey the register fails on no longer holds up the rest.** The survey agent
stopped at the first report that failed, so every report behind it waited and a
machine's question could take two minutes to be answered. It now leaves that one to be
tried again and carries on. To get this, copy the new `tools/survey_agent.py` to
where the agent runs and restart it.

**An item's photographs download in one ZIP, without the watermark.** Logged in as an
administrator, the Photographs panel of a computer, a part or a location has **Download
all** at the right of its title. It gives you `RH-0001-photos.zip`, holding the
photographs as the register keeps them (your crops, rotations and tune-ups included, the
watermark not). Reference images are left out, and the photographs on the item's history
are in a `history` folder, named for the day of their entry. Nobody else is shown the
button, and its address sends a visitor to log in and refuses a viewer.

**A ROM a survey sends again is the file already kept.** A copy of a BIOS holds more
than the ROM: what the bus floated where nothing is fitted below it, and what a BIOS
run from shadow RAM wrote into its own copy as it started. Those change from one start
to the next, so each re-survey kept another file of the same BIOS. Now a copy that
differs from a kept ROM only there is that ROM read again: the survey names the file,
says how many bytes its copy differs in, and hands over the copy as it was read. A ROM
burnt again, whose checksum was put right, is still a file of its own. The copies an
older register kept are left as they are until `python -m app.rommerge --write` folds
them (DEPLOY.md, "Copies of a ROM read again"); it reports first, and `--undo`
puts back what it folded.

**A computer whose every test passed is marked Working, whatever it was.** A survey
used to mark a computer Working only where its condition was blank or Untested, and
pointed out a Faulty one on the survey's page instead, so a machine repaired and
surveyed clean still read Faulty. It is now raised over every condition but Restored
(Partially working, Faulty, For parts/repair, and a word typed outside the list such as
`RAM fault`), and so are a verified board and a part whose own test passed, which used
to leave a word outside the list alone. The newest survey decides, so one
filed late marks nothing a newer one failed, and every survey that passes every test
raises it again, so a Faulty written by hand stands until the next. A failure still
never writes Faulty. The history says what a chosen condition was (`Marked Working (it
was Faulty).` on a machine, `It was Faulty.` on a board or a part). A motherboard surveyed on its own still needs its own tests
to leave Faulty. Machines whose newest survey had already passed every test are marked
the same way as the app starts, with the same words on that survey's line in their
history, unless their condition was changed by hand since (ADR-0065).

**A floppy controller card is marked by the floppy test.** A card that is only a
floppy controller, as an IBM PC's or an XT's is, was never given the floppy test, so a
survey that passed it left the card as it was, with no check. The test now goes to the
one part fitted in the machine whose Ports list a floppy controller, where nothing else
in it does (its motherboard included) and the card the ports were given as has none. It
is marked Working and checked as any part whose own test passed is. The surveys already
taken are read again as the app starts, without a line in any history.

**The blue check is on whatever a survey's tests showed working.** Until now only a
verified motherboard, and the computer it is fitted in, had it. Now a part whose own
test passed has it too (the video card, the network card the survey came through, the
card with the ports, a floppy drive and a memory card), and so does a computer whose
every test passed, whatever its board says. Nothing a survey has not tested is ever
checked: a hard disk, a sound card or a monitor is found and named, never tested. As a
board's does, the check goes by the newest survey that decided, so a later failure
takes it away and leaves the condition as it is, and deleting a survey takes away what
it said. A part's history says when a survey gives it the check without marking it
Working (`Verified in a survey of RH-F792: its video memory test passed.`) and when one
takes it away (`No longer verified: its video memory test failed in a survey of
RH-F792.`). The surveys already taken are read again as the app starts, without a line
in any history (ADR-0062).

**A survey marks the parts its tests showed working.** The video card whose memory
passed, the network card the survey came through, the card with the serial and
parallel ports whose ports passed (and its floppy controller, where its record lists
one), floppy drive A: where the floppy test read every track of its disk (and B:,
with `/WRITEB`), and a memory card given under Anything else where all the memory
passed are marked Working. As a verified board is, a part is raised over any condition
below Working, Faulty and Partially working too, and its history says what it was.
Restored is left. A part recorded Working whose test failed is pointed out on the
survey's page, never marked Faulty. The newest survey decides, so one filed late marks
nothing a newer one failed. The part's history says so (`Marked Working in a survey of
RH-F792: its video memory test passed.`), and the machine's line and the receipt name
the parts marked. Surveys already taken are read as the app starts, and the parts they
show working are marked the same way (ADR-0061).

**A PC with its CD drive working can be verified.** A CD-ROM driver (UDVD2, for an
IDE CD drive) keeps 128 KiB of the memory above 1 MiB as its buffer, which the
survey's RAM test cannot reach, so a survey of a PC with a CD drive never verified
its board, however well it did. Up to 128 KiB may now go untested, besides the HMA.
The survey's page says how much was not tested: `Passed (128K of the memory above 1
MiB was not tested)`, or `3008K of the memory above 1 MiB was not tested` where it
was too much to verify the board. Surveys already taken are judged again as the app
starts, and a board one of them now verifies is marked Working from below that, as
the survey would have marked it (ADR-0060).

**A survey writes its TopBench score.** A survey that ran TopBench now writes its
score over the one recorded, so a machine's score is always its newest survey's, and
its history says what the score was before (`Updated TopBench score from 1049 to
1083.`). A survey filed late, taken before a newer one that ran TopBench, leaves the
score alone. A motherboard surveyed on its own keeps its score as a line in its
specification, saying what it ran with: `TopBench: 1051 (Intel Pentium MMX-233, 64
MiB)` (ADR-0058).

**A survey fills in the parts it finds.** A part is filled in with what it says about
itself however it was answered (by its serial number, by its tag at the machine, by
an answer remembered, or by **Link** on the survey's page) and wherever it is kept,
on a bench included: a disk's model, capacity and geometry, a floppy drive's size, a
video card's chip and type, a network card's chip, a sound card's address and DSP
version. Before, only a disk known by its serial number was, and a card got nothing.
Nothing already recorded is changed. The survey's page says what it filled in on
each part, and so does the part's own history (ADR-0059).

**Ports a survey wrote can be edited.** A survey wrote a board's or an I/O card's
ports with each port's chip or mode in brackets (`2× Serial (16550A), Parallel
(ECP)`). Saving the I/O card's form read that as letter codes and gave the card
ports it does not have, and a board's **Onboard I/O ports** showed none of them and
lost them when the form was saved. Ports are now written the way the form writes them
(`2× Serial, Parallel`), with the serial ports' chips on a line called **UART** and
the parallel port's mode on one called **Parallel mode**, which the form keeps.

**Upgrading:** nothing to do. As the app starts, every board and I/O card whose ports
were written in brackets is rewritten the new way, and the start-up log names each
one. An I/O card whose form was saved after its survey already has the wrong ports,
which cannot be told from ports somebody typed: the next survey of its machine shows
the two side by side.

**A verified board is Working.** A survey that verifies a motherboard now marks it
**Working** when its condition is below that: blank, **Untested**, **Partially
working**, **Faulty** or **For parts/repair**. **Restored** is left alone, since it
says more than **Working** does. Every survey that verifies the board does it, so a
board somebody marked **Faulty** since it was last verified goes back to **Working**
when it passes again. The computer the board is fitted in keeps its own rule (every
test passed), because a machine whose floppy drive failed is not working because its
board is. The board's history says `Marked Working.` (ADR-0057).

**Upgrading:** nothing to do. As the app starts, every board already verified is
marked the same way, without a line in its history; the start-up log names each one
it marked and what its condition was.

**The words in a ROM, on its page.** The page of a ROM image (a `.rom`, a `.bin`
under 4 MiB, or a ROM a survey copied) now has a **Text in it** panel: its copyright
lines, its version strings, the identification string a BIOS carries. It is what
`strings` would print, with the noise taken out, and the same text a survey's page
already showed for a ROM the survey copied, so a dump you uploaded yourself reads the
same as one a survey sent. Whoever may see the file sees its text, and a visitor sees
neither until the file is published.

A ROM a survey copied is named for where it was read from (`DIAG01.C00` for the ROM
at C000, `DIAG01.F00` for a BIOS at F000). Files named that way are now drawn as ROMs
and listed under **ROMs** on the files page, where they were under **Other** before.

**Upgrading:** nothing to do.

**A busy moment no longer takes the site down.** When a burst of requests used every
connection to the database, the page that says **Something went wrong** waited for
one as well, and it waited in the one place where that stops every other request
(the ones that would have handed a connection back included). So the site never
recovered by itself: on 22 November 2026 every page timed out for fourteen hours,
until the app was restarted. Error pages are now drawn where a wait holds up nothing
else, and **Something went wrong** no longer reads the database for the rail's
figures, so it arrives at once.

**Upgrading:** nothing to do.

**Every item on one page.** Under the gallery's pages, **Every item** opens the
whole collection as one list at `/items`: every computer and part by name, with its
tag and what kind of thing it is. There are no photographs on it, so the browser's
own find searches all of it at once. It is also how search engines now reach the
items. The gallery deals a new shuffle for every visit, which gave a crawler nothing
it could find twice, and most item pages had never been read by one. `robots.txt`
now asks crawlers to leave shuffled addresses alone, and the sitemap names `/items`.

**Upgrading:** nothing to do. Asking Google to index `/items` (URL inspection in
Search Console) gets it read sooner than waiting for the next crawl.

**Pages open every time, in Safari too.** The site told browsers it spoke HTTP/3,
which it never did: that needs UDP on port 443, and only TCP was ever opened. A
browser that took up the offer stalled, or gave up on the page, before it fell back,
Safari most of all. Now it offers HTTP/2 and HTTP/1.1 only, and tells a browser to
forget the offer it was given before. A change to the Caddyfile now takes effect
with the rest: Caddy is given its whole directory rather than the one file, which a
`git pull` left it reading the old copy of, and `./deploy.sh` reloads it.

**Upgrading:** nothing to do. The next `./deploy.sh`, or `docker compose up -d` after
a pull, recreates Caddy with its directory, and it reads the new Caddyfile then.

**A machine can report itself.** A survey program run on the machine (tinydiag, from
a network drive or a floppy) writes down what it finds: processor, memory, BIOS,
disks, network and video cards, ROMs, and how its tests went. The survey agent, a
small program on the server beside the machines, sends that to the register. The
register works out which machine it is from the tag typed at the machine, a disk's
serial number or a card's Ethernet address. It fills in what the record is missing,
records every serial number and address it is shown, and marks the machine Working
when every test passed. Anything it cannot place waits on the new Surveys page for
an answer: part of the machine, a part of its own, or left out. A card kept on a
bench itself (not in a tray or drawer on it) is never fitted in the machines it
tests. Something new that nobody can name
(an MFM disk, a card with no ROM, a machine whose BIOS does not say what it is) is
asked its make and model at the machine, so it is named when it is made. A machine
with no motherboard on record is asked about one, so its BIOS, chipset and board
serial number have somewhere to go. A BIOS written by the company that made the
machine (Compaq, IBM, Amstrad and others, or one carrying HP's or Dell's name) names
the board and offers the machine its make, and a card's ROM that names who made it
(Tseng Labs, Adaptec, Compaq) gives a new card its manufacturer. Floppy drives,
CD-ROM drives and CompactFlash cards are asked about like any other thing: a tagged
part, part of the machine (a row in its Drives list), or left out. A drive the
machine's rows or fitted parts already record is taken for that, so nothing is
recorded twice. Where the small label goes to a print agent, the machine offers to
print the small label of everything the survey makes, once, and Y queues them.
After the things it found, a survey asks about the parts on record it did not find
(still fitted, or taken out) and for anything else fitted, and it looks for a sound
card and expanded memory itself. It asks the hardware what it is, as DOS diagnostic
programs did: Plug and Play cards give their maker, their own name and a serial
number, a monitor its maker, model and serial number (a new Display part), and a
VGA card its chip (Tseng Labs, Cirrus Logic, S3, Trident and others) where nothing
else names it. A Plug and Play card and a monitor are known by their serial numbers
wherever they turn up, and the bench's monitor stays on the bench. The ports' line
says each serial port's chip and whether a parallel port is ECP or bidirectional,
and a Gravis UltraSound or an MPU-401 is found where the survey's network card is
on the PCI bus. A bare board tested on its own can be added as a motherboard rather
than a whole machine: B at the machine, or New motherboard on the Surveys page. A
survey program that runs TopBench sends the score it got, which fills in a machine's
TopBench score where none is recorded, and is shown beside one that differs. A
survey's page shows how the machine's memory was worked out: the two figures the BIOS
gives, below and above 1 MiB, and how the survey program found the second. A machine
whose memory an older survey wrote short, as its conventional memory alone (tinydiag
before 0.14.0 could not see above 1 MiB under HIMEM.SYS), has it corrected by the next
survey that finds memory above 1 MiB, and its history says so. Nothing else recorded
is changed. A motherboard whose own tests all passed in a survey is marked
**Verified**: the board's chips and all of its memory, whatever its keyboard, floppy
drive, ports or clock battery did, so a bare board tested on the bench can be
verified. A blue check beside its name says so, on its page, in the gallery, on Every
item, in its machine's parts and on its catalogue model's page, and a computer whose
motherboard is verified has one too. The board's page says when and with which survey
program, and a later survey whose board tests fail takes it away. Surveys already
taken count from the upgrade.

**Upgrading:** nothing to do unless you want surveys. Give an agent a key in
`RHDB_SURVEY_AGENTS` in `.env`, run `tools/survey_agent.py` where the machines'
reports are written, and set your bench's location kind to Bench (the manual's
*Surveys* has the whole of it). Ethernet addresses are shown only to people signed
in.

**Each release is published as images, so an installation no longer builds them.**
When a release is made, the app and the tool server are built for x86-64 and 64-bit
ARM and published at `ghcr.io/hmerrett/retro-hardware-database`. Installing one is
now a checkout of its tag, `docker compose pull` and `docker compose up -d`, and
nothing is compiled on your machine. On a NAS or a Raspberry Pi, that build was the
slowest part of setting up. Settings → Server shows a pulled image's release and the
commit it was tagged on. This is the first release with images, and INSTALL.md now
walks through installing from them.

**Upgrading:** nothing to do. `./deploy.sh` builds from the code as before, under the
images' new names, which leaves the images built before this under their old ones;
`docker image rm retro-hardware-database-api retro-hardware-database-api-init
retro-hardware-database-mcp` reclaims the space. To move a box that builds onto the
published images, check out the newest release and pull it (INSTALL.md §8). Do it
when that release is at least as new as the code the box was running, or the app
stops at start on a migration it does not know.

**A barcode takes the room the words leave.** The bars on a label used to be a
fixed band across the bottom, whatever was written above them. Now the words print
at their usual size and the bars rise to just under them. With nothing ticked, they
fill the label's whole height. A crowded label keeps its type and its lines, and
the bars are never shorter than they were. Labels with a QR code alone, or no code,
are unchanged.

**Upgrading:** on a 6×4 sheet, a barcode alone now runs across the bottom of the
label, under the words, rather than sitting where the QR code would. That makes it
much wider and easier to scan. A 6×4 label whose words filled the sheet loses its
last few lines to the bars, and the picture on Settings → Labels names them.

**A location's label follows its list.** What's on it now decides a location's label
as it does a machine's. Tag is its tag, Name its name, and Where it's kept the path
of the locations it is inside. On a full label, Specifications are its kind and
notes. Nothing ticked prints the code alone, and the word up the end prints only
when ticked.

**Upgrading:** a location's label used to print its name largest, its path above
and its tag below, whatever the list said. With the starting ticks it now prints its
tag largest, then its name, and no path. To keep the old look, set up a label for
locations with Name first, then Where it's kept, then Tag.

**A crowded label makes room before it leaves anything off.** When the ticked
details need more lines than a small label has room for, its type comes down until
they fit, as far as the 51×19 mm tape's own size. Only past that are the last ones
left off. Under each label's picture in Settings → Labels, a line now names
anything still left off: *No room for Serial number, and only part of
Specifications*. Labels with room to spare print exactly as before.

**Words no longer run into a label's barcode.** On a small label carrying a
barcode, the tail of a p or a g in the line just over the bars reached into them.
The words now keep clear of the bars, which can cost a crowded label a little type
size or its last line.

**Two more DYMO LabelWriter labels.** A label's Stock, and a print agent's, can
now be the 89×36 mm large address labels (99012) or the 70×54 mm multipurpose labels
(99015), named `dymo-99012` and `dymo-99015`. Both are laid out as small labels.

**Each label is pictured as it is set up.** Beside each label's settings on
Settings → Labels is a picture of it as it prints. It is redrawn as the settings
change, before they are saved: tick a detail, move one, change the code, the stock
or the face, and the picture shows what that does. It is drawn for an example
rather than anything in the collection. A menu under it makes the example a
machine, a part, a project or a location, and the picture is on the stock the
label goes to.

**Each of the two labels is set up for its own job.** Settings → Labels has a
group for each label: its name, which is what its print button says; its code,
now including **None** for a label of words alone; where it goes; the stock its
PDF is drawn on; what is printed on it and in what order; and its face. The full
label can go to a print agent or a Niimbot as the small one could, and *This
browser* chooses for each. The stock decides a label's shape: on a 6×4 sheet it is
laid out as a full label, and on anything smaller as a small one, whichever label
it is. An installation that changes nothing prints exactly the labels it always
has, with one exception: a part, project or location sent to a print agent loaded
with 6×4 sheets now gets the full layout rather than the small one enlarged. The
print queue's API takes an optional `label`, `small` or `full`.

**Upgrading** carries your label settings across: the codes and the face you had
go to both labels, and where the small label went goes to the first. Nothing else
needs doing.

**The Label panel shows the label.** Above an item's two print buttons is a
picture of the small label as it will print, on every machine, part, project and
location. It is drawn for the printer the small button sends to: the 51×19 mm
tape for a PDF, the size the Bluetooth printer is loaded with, or a print agent's
own stock, and a browser that has chosen a printer of its own sees that one's. It
is the label the printer is sent, dot for dot, so a name cut short to fit is seen
on the screen rather than on the sticker.

**A signed-in browser no longer meets an occasional server error.** When a browser
was last seen is written at most every five minutes, by whichever request finds it
out of date. After a quiet spell, requests that arrive together — an item page
checking whether its record has changed asks as its tab comes back into view and
again as the window takes focus — each found it out of date, and on MariaDB 11.8
all but the first to write it were refused and failed with a server error. Writing
the time is bookkeeping, and the first request has done it, so the refusal is now
let go and the request carries on signed in. Any other database error is still an
error.

**The database is pinned to MariaDB 11.8.** `docker-compose.yml` asked for
`mariadb:11`, which is whichever 11 is newest. That became 11.8, which refuses a
write to a record that another request has changed since this one began reading
it, and that refusal is what the error above was. It stays on: when two requests
change one record at the same moment, the second failing is better than its
quietly undoing the first. A newer engine is now taken by changing the tag in
`docker-compose.yml`, once you have read what it changes.

**Upgrading** recreates the database container on the pinned image. Before you
deploy, `docker compose exec db mariadb --version` says which you have. On 11.8
already, nothing else changes. On an older 11, this release moves the database to
11.8: take a backup first (`tools/backup.sh`), and once it is up, bring MariaDB's
own tables up to the new version, once. The register's data needs nothing.

```sh
docker compose exec -e MYSQL_PWD="$DB_ROOT_PASSWORD" db mariadb-upgrade -uroot
```

**A machine is a place things are in, as a box is.** Where everything is, is now
one tree: a part is fitted in a machine, mounted on another part, or kept in a
location — never two at once — and moving anything moves what is inside it. Fitting
a card and taking it out are moves, recorded like any other, so a card's history
says which machines it has been in. A drive on a controller card counts as in the
machine everywhere: its page, the gallery, the search and the figures.

- **Deleting** a machine or a part deletes everything inside it, all the way down,
  and the confirmation page lists it all. Deleting a location deletes nothing in
  it: what was there is left nowhere. A deleted thing's tag is never issued again.
- **Disposing of** a part disposes of what is mounted on it, as a machine always
  has. Nothing can be put inside something disposed of.
- **Visible**, a tick beside each item's Location, decides whether a visitor is
  told where that one is kept. **Show locations** now decides how a new item's tick
  starts, and still whether visitors can open location pages. The upgrade ticks
  every item as the switch is set today, so nothing a visitor sees changes.
- **The audit is simpler.** Scan a location or a machine, then everything in it,
  and press **next** before the next place. Scanning a box onto a shelf moves it, so
  the moving-boxes switch has gone, and so has holding a thing until a location is
  scanned. Scanning parts into a machine fits them.

**Upgrading** settles anything the register held two answers for. A part that was
fitted in a machine and also given a location of its own stays in the machine, and
its history says the location was dropped. A part still in the collection inside a
machine that has been disposed of is disposed of with it, on the same date and for
the same reason, so restoring the machine brings it back. See [Where it is
kept](MANUAL.md#where-it-is-kept) and [Audit](MANUAL.md#audit).

**A part can no longer be mounted on itself.** The API, and the **mount** menu on
a card sitting on a loose drive, would mount a part on itself or on something
mounted on it, and the two pages then each said the other was what it was on. That
is refused now wherever it is asked for, with the reason, and the menu leaves such
parts out. See [Two tables](MANUAL.md#two-tables).

**Read a README without saving it.** A Markdown file and a plain text file have a
**View** button, as a PDF does: `.md`, `.txt`, `.nfo`, `.diz`, `READ.ME`,
`README.1ST`, the `.bat`, `.ini` and `.cfg` files a machine is set up with, and
`CONFIG.SYS`. It opens the file as a page of the register, in the look you have
chosen, light or dark: Markdown's headings, lists, tables and code set the way the
site sets its own, and a plain text file exactly as it was typed, its DOS box
drawing and accents included. Nothing in a file runs or is fetched: HTML in it is
shown as text, and a picture as its description. See [Reading a text
file](MANUAL.md#reading-a-text-file).

**Scan is in the side rail.** With the rail showing, **Scan** sits under the
sections, as it sits among the buttons in a phone's bar, and the banner beside the
rail holds the search box alone. A tablet, a narrower window and the *Top* layout
keep it beside the search box. It now appears only where the browser lists a
camera, so a desktop with none is no longer offered a button that could only say
so. See [Scanning a label](MANUAL.md#scanning-a-label).

**Locations are records, with labels you can scan.** Where a thing is kept is now a
location -- a building, a room, a rack, a shelf, a box, a bag -- with an asset tag
of its own, a page, photographs, notes on how to find it, and a label. Locations sit
inside other locations, and moving a box moves everything in it. The Location box on
a machine or a part offers every location by its path, and a new name makes one.
**Upgrading converts what you typed:** every different spelling becomes a location
of its own at the top level, so give them their places afterwards -- on each
location's page, or by scanning -- and put two spellings of one crate together with
**merge into**. *Remember old locations* has gone: a location stays when it is
emptied, so there is nothing left to remember. See [section 14](MANUAL.md#14-storage).

**Audit.** **☰ → Audit** is a screen for a phone and a handheld barcode
scanner, or the phone's camera: it asks which, then says in large type what to do
next -- *Scan a location*, then *Scan things into Shelf 2* -- and every scan moves
things there and then: found, moved in, or refused, said in words, colour and a
beep. There is no box to type into; a scan goes as soon as a whole tag is in, with
or without Enter. A round ends with a report of what was found, what moved in, what
was not scanned and what was not recognised. Any USB, Bluetooth or OTG scanner
works, as a keyboard.

**Barcodes.** **Settings → Labels → Codes** puts a QR code, a Code 128 barcode
holding the tag alone, or both on every label, and **Type** can set a label's words
in the site's own face. The bars are a whole number of the printer's dots in the
PDF as well as the picture, never narrower than a quarter of a millimetre, with
nothing printed under them; on the 51×19 mm tape they run the label's width, and a
label set to both carries the barcode alone there. Every move is now in the
history, with who made it and how.

**The side rail adds what + New does.** **Project** and **Location** are one press
each there now, under **Computer** and **Part**.

**Locations is a section**, beside Browse and Projects: every location on one page,
each under the one it is inside, with its kind, its tag and how much it holds. It is
where the spellings the upgrade made into locations are found, to be put in their
places. A visitor is offered it only while **Show locations** is on. With six
sections, the banner folds them into **☰** below 1000px rather than 900px.

**The footer has gone.** The collection's name is in the banner, a phone's
included, and at the top of the side rail; the API docs are on **⋯ → Account**,
beside your tokens.

**The logo is read out once.** A screen reader heard the collection's name twice
at the logo — once for the picture and once for the words beside it — and hears
it once now, in the banner and on the rail.

**Accounts: administrators and viewers.** The login is no longer one username and
password in `.env`. Accounts live in the database, each an **administrator** or a
**viewer** — somebody who reads everything a visitor is not shown (unpublished
files, private projects, locations, the for-sale list, what an order cost) and
changes nothing. Accounts and API tokens are managed with
`docker compose exec api python -m app.accounts`. A new installation opens on
**Set up**, which wants a code the app writes to its log.

**Accounts are managed in the browser.** **Settings → Accounts** lists everybody
who may sign in, adds people, and changes a role, a password or whether an account
is switched on. **Account**, in the menu, is where anybody signed in — a viewer
too — changes their own password, signs out their other browsers and makes their
own API tokens. The command line still does all of it.

**A site can be closed to visitors.** **Visitors must log in**, in the settings,
shows anybody not signed in the login page and nothing else. It is off.

**API tokens.** The API takes `Authorization: Bearer rhdb_…`, a token per program
that acts as its account and can be revoked on its own. HTTP Basic with an
account's password still works.

*Upgrading:* nothing to do on the day. The first start makes an administrator
from `RHDB_AUTH_USER` and `RHDB_AUTH_PASSWORD`, so you sign in as before. Then make
the tool server a token (`python -m app.accounts token <you> "tool server"`), put
it in `.env` as `RHDB_API_TOKEN`, restart `mcp`, and delete the old pair along
with `RHDB_SECRET_KEY`, which signs nothing now. `RHDB_OPEN` is gone: an
installation that ran open opens on Set up, and the code is in
`docker compose logs api`.

**The Ports letters are back under the box.** An I/O card's and a sound card's
**Ports** box shows the letters it takes — I IDE, F Floppy, S Serial and the rest —
which went into a tooltip with the other hints and so vanished on a phone.

**A file is linked to the things it is for by their asset tags, and tags are
gone.** A file can be linked to as many machines, parts and projects as it needs,
and each shows the files linked to it. Uploading on a card offers the other cards
of the same model as one tick, and a card that arrives later is offered the files
its siblings have, but nothing is linked by a name any more: renaming a thing or
correcting its model moves no files. Every file has a page of its own, where its
note, its **Public** tick and its links are changed, and the lists are read-only
rows with a drawing of what each file is — a 3½″ floppy for a 1.44M disk image, a
chip for a ROM. The upgrade links each file that was attached to a model to every
item of that model, and keeps any tag that said more than the model's name in the
file's note. `/api/files` no longer returns `tags` or `models`, or takes `tag`.

**A PDF opens in the browser.** Its row and its page have a **view** button that
shows it in the browser's own viewer rather than saving it. Only a file that really
is a PDF is shown; everything else is still a download.

**New files can start public.** **New files are public** in the settings starts
the upload's **Public** tick ticked, for an installation that mostly files drivers
and manuals. It is off, and a private project's uploads start unticked either way.

**Quieter pages: shorter labels, explanations in tooltips.** The sentences that
sat under boxes on the item pages, the forms and the project pages -- what
disposing a machine does to its parts, where an uploaded file will be attached,
what the project menu will do -- are now the tooltip on the box they explain,
following the interface-text rule, and the labels are shorter ("new project"
for "a project of its own", "dispose" for "mark disposed", "add" for "note
it"). A machine's **Parts** panel has one **add part** button in place of one
per kind, since the form it opens asks the type first. The date column of an
item's history is only as wide as the date, which gives the entries back most
of a phone's width.

**The off-site backup now includes the uploaded files.** `backup/pull-backup.sh`
collected the database and the photographs but not the files volume, so the
drivers, manuals and receipts kept beside the register had no copy anywhere but
the server itself. It now rsyncs that volume the way it already did the photos,
`check` proves it is reachable, and a restore hands back `stage/files/` alongside
the rest. An installation running the puller picks this up by rebuilding it on
the machine that holds the backup: `cd backup && docker compose build && docker
compose up -d`.

**Every machine and every part can say where it is kept.** A free-text
**Location** box on both forms — `Loft, blue crate 3`, `Garage shelf B`, `on the
bench` — offering back the places you have already used, so one crate ends up
spelt one way. A part fitted in something need not be answered at all: left blank
it shows where that thing is kept, and follows it when it moves. A duplicate does
not carry a location across.

Two switches on the settings page go with it. **Show locations** is off, so a
visitor is not told where anything is kept — the row is not on their page and
their search does not match on it. **Remember old locations** is on, and keeps a
place on the pick list after the last thing in it has moved out; turning it off
deletes what has been remembered rather than hiding it, and turning it back on
starts again from what is in use.

**Labels can be printed on a printer that is not attached to the machine you are
holding.** Two things arrive together. A label is now also a picture of itself at
`label.png`, drawn at the size and resolution of a particular printer rather than
as a page to be scaled onto one — which is what a small thermal printer takes, and
what keeps a QR code's squares square. And the register keeps a print queue: send
a label to a named printer, and a small agent on the machine that printer is
plugged into picks it up within a few seconds and prints it.

The agent opens every connection, so nothing has to be forwarded to the machine in
the workshop and no port is opened on your home network — the register can be a
server on the internet while the printer is on a desk behind a router. Each agent
holds its own key, which opens that agent's queue and nothing else.

To use it: name your printers in `RHDB_PRINT_AGENTS` in `.env` (the format is in
`.env.example` and the manual), then run `tools/print_agent.py` on the machine the
printer is plugged into — Python 3 and CUPS, nothing to install.
`tools/print-agent.service` is a systemd unit for leaving it running. Nothing has
to be done by an installation that prints from the browser: with no agents named
there is no queue, and the existing buttons are unchanged.

**A settings page**, at ⋯ → Settings, behind the login. Four things to start
with, in two groups. *Appearance*: what this collection is called — which reaches
the banner, the browser's tab and the preview a shared link unfolds into — whether
photographs are watermarked, and which theme the site opens in. *Local server
options*: whether to block search engines. The ⋯ menu's theme button is
unchanged, and still overrules the default for the browser it is pressed in.

Nothing has to be done to get it: every setting has the value the software
already behaved as though it had, so an installation that opens the page and
changes nothing is the installation it was before. `RHDB_WATERMARK` goes on
working, and pins that one setting — the page shows the value, says which
variable holds it, and leaves it alone.

**`DATABASE_URL` is now required, rather than defaulting.** It used to fall back
to `mysql+pymysql://retro:retro@db:3306/retro` when unset. Under Docker Compose
nobody ever met that default — `DB_PASSWORD` is `${VAR:?message}`, so a missing
value stops the stack long before the app starts — but nothing outside Compose
has that guard. Started any other way, an unset variable did not fail: the app
quietly tried a guessable password on a host called `db`. It now refuses to start
and says how to set it.

**If you run the supplied `docker-compose.yml`, this changes nothing for you.**
If you run the app another way — Kubernetes, or by hand — and were relying on the
default, set `DATABASE_URL` explicitly before upgrading.

## 0.1.0 — 2026-09-18

The first release, and so not a list of changes: there is nothing before it to
have changed from. What it is, in one paragraph, is a self-hosted register for a
collection of old computers — every machine, card, drive and chip with an asset
tag, a page, photographs, files and a dated history; a QR label you print and
stick on the thing; browsing public and editing behind one login; a JSON API and
a command-line toolkit beside the web pages. [README.md](README.md) says what it
is for, [MANUAL.md](MANUAL.md) what every part of it does, and
[INSTALL.md](INSTALL.md) how to run your own.

[ROADMAP.md](ROADMAP.md) has what comes after it.

**Installing it for the first time:** follow [INSTALL.md](INSTALL.md) from the
top. Set `RHDB_BASE_URL` before printing any labels — it is what their QR codes
encode — and set `RHDB_AUTH_USER` and `RHDB_AUTH_PASSWORD`, or the site is
world-editable and says so on every page.
