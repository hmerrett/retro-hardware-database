# What the software does

Every heading below is a test file; every line under it is a test the suite runs.
This document is **generated** from `api/tests/` -- it is not written by hand and
must not be edited. A test named for the behaviour it describes becomes a
readable line here, which is the practical reason the naming rule exists.

It describes the software as its tests hold it. It is therefore honest about what
is checked and silent about what is not: a behaviour no test covers does not
appear, however important it is. For the shape of the system rather than its
behaviours, see `architecture.md`.

Regenerate with:

    RHDB_UPDATE_BEHAVIOUR=1 pytest api/tests/test_architecture.py



*3767 behaviours, from 102 files.*


## A barcode takes the room the words leave

*test_a_barcode_takes_the_room_the_words_leave.py — 8 behaviours*

- with nothing on it a barcode runs the labels whole height  
  Nothing ticked, the word up the end included: the code alone, from the foot of the label to its top, inside its margins.
- beside a qr code the bars run the whole height too  
  With both codes, on a label wide enough for the bars to stand beside the QR code rather than under it, nothing ticked leaves them the whole height beside it.
- the bars rise to just under the last line  
  Between the last line's baseline and the top of the bars there is less than that line is tall: no room for another line, and none the bars could have had.
- nothing written reaches into bars that rise to meet it  
  The whole of the last line stands above them, tails and all, and so does the word up the end, which on a label the bars run across stands above them too.
- however much is written the bars keep the height they always had  
  A little over a third of a small label's height, and on a 6x4 sheet 0.9 inches for a barcode alone and as high up the label as they always reached with both codes.
- with both codes the qr code keeps its size  
  The bars have only the height the QR code leaves them: the code is the same size with nothing written as with every detail, and bars running under it stay under it.
- on a 6x4 sheet a barcode alone runs across under the words  
  As wide as the sheet allows inside its margins, under every line written on it, and no QR code.
- a 6x4 label that fills the sheet gives its last lines to a barcode alone  
  Beside a QR code the whole of it fits; with the bars running across under it, the last of its specification goes and so do the details after it -- and the label says so, which is what the settings page puts under its picture.


## A crowded label makes room

*test_a_crowded_label_makes_room.py — 9 behaviours*

- a crowded label brings its type down until every detail fits  
  Code 128 on the 89x36 mm label: at the size it grows its type to, the bars leave room for three lines; with four details ticked -- six lines under the tag -- the type comes down and all of them are printed.
- a label with room to spare keeps the type it grows to
- it comes no further down than the tape and then the last ones go
- on the tape nothing comes down that was not already there  
  The tape's type is the size every other label's grows from, so it has nothing to give back: a crowded tape is set as it always was.
- it says exactly which details it had no room for  
  Left off is nothing of it on the label; part is some of its lines and not others; anything else ticked is there whole.
- a detail a thing does not have is not said to be left off
- nothing ticked is the code alone
- a location follows the list like anything else
- a location has no make or serial and its specifications are on a full label


## A file where text was expected

*test_a_file_where_text_was_expected.py — 2 behaviours*

- an order whose description is a file is an order with no description
- a login whose password is a file is a failed login  
  The one form a stranger can post to.


## A label drawn in the printers dots

*test_a_label_drawn_in_the_printers_dots.py — 15 behaviours*

- every kind of item has a label as a picture
- the picture is one dot deep  
  Not greyscale, and not a palette.
- the stock decides the shape and the printer decides the dots  
  Two questions that used to be one.
- a head narrower than its tape is the registers fact and not the callers  
  A B1 takes a 50mm label on a 48mm head.
- the dots can be asked for  
  A stock has the resolution of the printer it belongs to, and a printer that is not that one says so.
- a stock the register does not know is refused rather than guessed  
  Guessing prints a label of the wrong size, which is discovered by peeling it off something.
- the code is drawn a whole number of dots to the square  
  A code fitted to the space left over has squares a dot wider than their neighbours.
- the picture is behind the login like the pdf  
  A label is an editing action: it is printed by whoever owns the collection.
- every stock the register knows can be drawn  
  Including the 6x4in sheet: a raster is not only for the small labels, and a stock in the list that cannot be rendered is a menu entry that fails when it is chosen.
- both surfaces lay out the same label  
  The point of writing the layout once: a label proofed as a PDF is the label that comes out of the thermal printer, saying the same things in the same order.
- a taller label does not give the code more than its share  
  The code is as big as it can be, because one that will not scan is worth nothing -- but a sticker is read by a person too, and a label saying only "Seaga…" has failed at the half of the job the code cannot do.
- the type grows with the label  
  The sizes on a small label are the tape's, because they are what fits on a tape.
- growing the type does not outgrow the column  
  A 40x30mm label is as tall as a 50x30mm one and a third narrower.
- the words survive the code being made larger  
  The code's share of a small label was settled by printing it, and the number that settled it is the point where the words are still whole.
- the tape is not moved by what a taller label needed  
  Every change made for the Niimbot stock has been one the 51x19mm tape cannot feel: on it the height runs out before any of these shares or proportions do.


## A label for a part of no type

*test_a_label_for_a_part_of_no_type.py — 1 behaviours*

- a part with no type does not stop the label printing


## A label printed somewhere else

*test_a_label_printed_somewhere_else.py — 29 behaviours*

- with no agent named there is no queue  
  Not an empty queue: the feature does not exist until a key has been written down.
- an agent the register does not know is refused
- an item that is not there is refused at the door  
  Rather than queued and discovered to be missing by a Pi in another room.
- a wrong key opens nothing
- an agents key does not open the rest of the api  
  The whole point of a key per agent.
- an agent claims its own jobs and not another agents
- a job another agent holds is not readable or reportable
- a job is claimed once  
  Two agents under one name, or one agent asking twice before it has finished, must not both print it.
- nothing waiting is not an error  
  An agent asks every few seconds forever; an empty queue is its ordinary answer and must not read as a fault in the log.
- the oldest job goes first
- a claim says what to print and how  
  Everything the agent needs in one answer, so it never has to ask the register a second question to know what it is doing.
- the agents own settings are the default  
  What stock is loaded and what the printer would rather be handed are facts about the printer, so they are answered once on the server rather than configured again on the machine in the workshop.
- a job may say otherwise
- a stock the register does not know is refused
- the label is rendered when it is fetched  
  A job is a request to print an item, not a copy of one -- so a label printed two minutes after a correction carries the correction, and the queue does not become a second place the register's data lives.
- the label can be fetched as either a page or dots  
  The job says which the printer would rather have and the claim passes that on, but the URL is what decides: an agent proving a connection wants to ask for the other one without a second job being made for it.
- an item deleted before it prints fails the job rather than the agent  
  The agent must be told that this one is never going to work, not handed a traceback to decide about.
- an agent says how it went
- a failure keeps what went wrong  
  So the answer to "why has nothing come out" is on the screen in the room the label was sent from, rather than in a log on the Pi.
- a job can be taken off the queue before it is claimed
- a claimed job that is never finished comes back  
  An agent takes a lease, not the job.
- a finished job does not come back
- what has finished is swept after a week  
  The queue is a list of what is about to happen, not an archive.
- what is still waiting is never swept  
  An agent switched off for a fortnight is an ordinary state, not a reason to throw its work away.
- every route behind the agent prefix asks for a key  
  The gate lets this prefix through without a login, because which agent is asking is the route's answer and not the gate's (ADR-0025).
- the prefix the gate opens is the one the routes are under  
  Two strings written in two modules that have to agree, and nothing else would notice if they stopped: the gate would send an agent to the login page, or -- the way that matters -- open a door the routes are not behind.
- an agent named with no key is not an agent  
  An empty key must never match anything.
- an entry naming a stock that does not exist is dropped  
  Rather than printing the wrong size on a printer somebody is not watching.
- a key is not a password and a password is not a key  
  The two doors do not open each other: the owner's credentials are not an agent's key, and an agent's key is not the owner's credentials.


## A machine that reports itself

*test_a_machine_that_reports_itself.py — 474 behaviours*


**What it takes**

- with no agent named the register takes no surveys  
  Not an empty list: the feature does not exist until a key has been written down in the environment, as with the print agent.
- a wrong key is refused
- the agents key opens its own door and nothing else  
  Asked by somebody holding only the key: the suite's client is otherwise signed in as an administrator, and everything would answer.
- a tag a survey makes has its label printed on the agents printer  
  So a new machine's label is waiting by the time it is switched off.
- an agent named without a printer prints nothing

**A question before the tests**

- a machine the register recognises is named
- each thing found is given the answer already held
- a card kept on a bench is answered as the benchs
- something left out is answered out
- a question carrying the tag is answered for that machine  
  A thing with no serial number is known only in the machine it was answered in, so the answer for it needs the machine, which the person may have just typed.
- something never seen has no answer
- the answer names each thing the register can name  
  So the machine shows each thing by that name, and asks its make and model only of what nobody can name: a card by its ROM, which comes with the question, a card on the PCI bus by its chip, a disk by its own model.
- what the register can only describe has no name  
  A ROM that names nobody, a chip the PCI table does not know, the ports, and a disk the BIOS knows by its size alone.
- a message a rom prints is not the cards name  
  QEMU's VGA BIOS prints "cirrus mode switch regular", which names a maker and says nothing about the card.
- a machine is named by what its bios says
- a bios that says nothing names nothing
- a question without its roms is still answered  
  As an agent from before ROMs went with the question sends one: what a ROM would have named is unnamed, and the rest is answered as ever.
- a network boot rom the survey could not place is the cards  
  netboot's ROM says neither that it is a network card's nor whose.
- two roms that boot from the network are left to be answered
- no rom is given to a card no packet driver ran
- asking with roms keeps nothing  
  The ROMs are read for what they say, and kept with the survey that sends them, not with the question.
- asking records nothing  
  A question is not a survey.
- the answer to a survey names the machine and what is waiting  
  It comes back to the machine's screen, so whoever is there knows it went and whether anything needs them.
- the answer names a machine with no name by its tag once  
  A machine made at the machine has nothing to be called yet but its tag, and a screen reading "RH-9Q0D RH-9Q0D" looks like a fault.
- the answer says how the tests went in the historys words  
  The tests' own names keep their capitals: RAM, not ram.
- the answer says what the survey corrected
- the answer says what the survey updated

**Labels for what is new**

- the answer offers the printer the small label goes to
- nothing is offered where the small label is a pdf
- an agent with a printer of its own is not asked
- yes queues the small label of everything the survey makes
- without yes nothing is printed
- the receipt says the labels were sent
- yes queues the label of a new board

**Which machine it is**

- the tag typed at the machine files the survey there
- a motherboards tag files the survey against the board  
  A bare board on the bench, tested before it goes back in a case.
- a motherboard fitted in a machine stands for the machine
- n at the machine makes a new computer
- a new machine is named by the make and model typed for it
- what was typed chooses no catalogue model  
  The catalogue names models its own way, and adopting one is a choice a person confirms.
- a new computer has no name until somebody gives it one  
  So it is called by its tag, as any machine with nothing filled in is.
- a machine is recognised by a hard disk fitted in it
- a machine is recognised by its network card
- a machine is recognised by a network chip recorded as part of it
- a machine is recognised by the serial number its bios keeps
- a board serial number recognises the machine the board is fitted in
- with nothing to go on a survey waits for a machine
- a tag that disagrees with what is inside waits and does nothing
- n that disagrees with what is inside waits and makes nothing
- b at the machine makes a new motherboard and no computer  
  A bare board on the bench that the register does not have yet (ADR-0052).
- b that disagrees with what is inside waits and makes nothing
- b for a board the register has waits rather than add it twice  
  With N, a board known by its serial number is going into the new case; with B it is the board itself.
- insides that point at two machines wait
- a tag that is not a machine or a motherboard waits
- a tag the register never issued makes nothing  
  The register issues every tag, so a tag it never issued is a typing mistake, never a new record.
- a card kept on a bench never says which machine this is

**What it does with what it finds**

- what is always part of the machine is never asked about
- a hard disk cannot be part of the machine  
  The register keeps a hard disk as a part of its own, so a disk answered as part of the machine has not been answered.
- a card may be part of the machine
- an answer is remembered for the same thing in the same machine
- a thing with a serial number is known wherever it turns up
- a thing with no serial number is known only in the machine it was answered in  
  A VGA card in one machine says nothing about the VGA card in another.
- two of the same in one machine are counted  
  The survey cannot tell which is which, so the second is the new one.
- the network card is one thing however the survey sees it  
  By its address, and on the PCI bus: the card the survey ran through is asked about once, and a new one is named by its chip where the register knows it.
- a second network card on the pci bus is a card of its own
- an answer that no longer holds is asked again
- what the register expected and did not find is listed and left  
  A disk recorded in the machine that did not answer when the others did.

**Drives**

- each drive is asked about with all three answers
- n makes a floppy drive named by what was typed
- n makes a cd rom drive or a card named by itself
- m writes a row in the machines drives
- a drive its rows already record is part of the machine
- a row stands for as many drives as it counts
- a gotek row stands for a floppy drive
- rows for cd rom drives and cards stand for them
- a drive its rows do not record is asked  
  The BIOS has a 1.44MB drive where the record has a 1.2MB one.
- a drive fitted in it as a part is that part
- a fitted drive with another serial is another drive
- an answer for a floppy drive is remembered
- a cd rom drive is known by its serial and says which machine

**What it could not see**

- the answer names each part on record it did not find
- a part the survey found is not named again
- a part said to be taken out leaves the machine
- only a part in this machine is taken out
- a tag given for anything else fits that part
- n for anything else makes a part named by what was typed
- a sound blaster is found and asked its make  
  A clone answers as a Sound Blaster does, so the card is not named by it.
- n makes a sound card
- an adlib alone is a sound card
- an adlib beside a sound blaster is the sound blasters
- expanded memory on an at is a memory card
- expanded memory on a 386 is not a card
- an answer for a sound card is remembered
- the page says a built in card is on the motherboard

**What the hardware says**

- a plug and play card is named by its maker and its own name
- n makes a part of its maker and model
- its serial number is not written as the parts  
  It is printed on no label, so it is not what the field holds.
- it is known by its serial number wherever it turns up
- one whose serial number says nothing is known per machine
- a plug and play card says which machine it is
- a sound blaster at its ports is that card
- the machine is told so it asks about the card once
- a sound blaster 16s mpu 401 is asked about once
- a plug and play network card is the network card
- a monitor is named by its maker and model
- qemus monitor is named from what it gave
- n makes a display with its serial number
- a monitor is known by its serial number wherever it turns up
- its number serves where it writes none out
- one that gives no serial number is known per machine
- a monitor does not say which machine it is
- the benchs monitor is left on the bench
- the page offers to add a monitor to the bench
- a vga card is named by its chip where nothing else names it
- qemus isa cirrus card is named by its chip
- a later s3 is named by its second id
- a wd chip is named by the digits in its registers
- a chip on the pci bus is named by the bus
- n makes a video card of its chip
- its rom names it before its chip
- an answer given before its chip was read still holds
- a gravis ultrasound is named as itself
- an mpu 401 is asked its make
- a sound blaster 16s mpu 401 is that cards
- the ports say each serial ports chip and each parallel ports mode  
  On lines of their own, beside the ports counted in the form's words.
- a bidirectional parallel port is said in words
- a port whose chip the test did not name is counted and nothing more
- ports answered before are not asked again

**Serial numbers and addresses**

- every serial number and address is recorded whatever its answer
- a number read twice in one survey is recorded once  
  One disk answering at both addresses on its cable.
- a number read twice is recorded once while the machine is not known
- a serial number of question marks is not one  
  What an empty connector read as on a real machine: two disks of noise.
- a disk left out stays left out until its answer is changed
- a part of its own carries its serial number
- a network card carries its address
- an address that is part of the machine makes no part

**Part of the machine**

- the processor is written the way the form asks for it  
  From what a survey program sends: the family it says (80486), the CPUID signature that says which 486 it is, and the speed it measured.
- a chip that answers cpuid is named by what it answers  
  An AMD K6-2 says it is of the Pentium's family, and is written as itself.
- a chip too old to say who made it is written without a maker
- a 486 too early for cpuid is written as the survey says it
- the speed written is the speed measured  
  So a machine surveyed with its turbo switched off is written at its slower speed.
- a topbench score is filled in where none is recorded  
  Nobody is asked: it is part of the machine.
- the newest surveys score is written over the one recorded  
  Whoever recorded it, and by however little it differs: a survey's can be one lower than TopBench's own database gives the same machine, and is written all the same.
- the same score again is neither filled in updated nor a difference
- a survey taken before a newer one that ran topbench leaves the score  
  Filed late: the newer run has already said what the machine scores now.
- a newer survey that did not run topbench holds nothing back
- a survey taken after the newest score is written
- a report with no score leaves the field as it was  
  TopBench was not run, so there is nothing to fill in and nothing to differ from.
- a score the form would refuse is ignored
- the coprocessor goes in the catalogues fpu socket
- without a socket the coprocessor goes on the motherboard
- memory is written as a plain total when nothing is recorded
- above a mebibyte memory is rounded up to whole mebibytes  
  Because an AT's BIOS leaves out the 384 KiB under its ROMs.
- memory already recorded is left alone and the difference shown
- a total an older survey wrote short is corrected  
  The conventional memory alone, as a bare total: what a survey wrote when it could not see above 1 MiB under HIMEM.SYS.
- a total with modules chips or a note is never corrected  
  Somebody's account of what is fitted, even where it comes to the conventional memory alone: shown beside what was found, and left alone.
- a machine with nothing above 1 mib is never corrected  
  An XT at 640 KiB, or a 286 with nothing above 1 MiB: its conventional memory is its total.
- a total that is not the conventional memory is a difference as ever
- the operating system on the first hard disk is written
- what a later pcs bios says fills its maker model and serial number
- a placeholder from the bios says nothing
- the bios goes in the catalogues bios socket
- otherwise the bios goes on the motherboard
- the chipset a later pc names goes on the motherboard
- ports answered as part of the machine go on the motherboard
- ports recorded as the survey counts them get their uart and mode
- a board with no serial or parallel port recorded gets the surveys after the rest
- a different number of ports is shown beside the record and left  
  Compared as like with like: the serial and parallel ports recorded, against the ones found.
- a uart or mode recorded that says something else is shown beside it
- the same chips in another order are no difference
- the form shows and saves the ports a survey wrote as they are  
  A board's Onboard I/O ports and an I/O card's Ports: saving the form untouched changes nothing, the UART and Parallel mode lines included.
- anything else built in gets a line of its own
- with no motherboard on record the answer is kept and nothing written
- a bare motherboard gets what belongs to a board
- a motherboard on its own keeps its score with what it ran with  
  The score is the whole machine's, and a board on the bench runs with whatever processor and memory are to hand, so its line says which.
- a bare boards score is the newest surveys
- a bare board surveyed late keeps the newer score
- a board fitted in a machine leaves the score to the machine

**The motherboard**

- a machine with no board on record is asked about one
- n makes one fitted in the machine and its bios goes on it
- a new machine gets its board the same way
- a board its bios names takes that name
- a placeholder never names a board
- x is remembered
- a board cannot be part of the machine  
  Part of the machine is what the catalogue's sockets are for.
- a machine with a board on record is not asked
- a catalogue machine that keeps its own bios is not asked  
  An IBM 5150's BIOS goes in its BIOS ROM socket.
- a board the register has is joined by its tag
- a board the register has is known by its serial
- a loose board known by its serial goes into a new machine  
  With N typed, a board on a shelf is a board being put in a case.
- with nothing typed a loose board is the board being surveyed  
  A bare board on the bench, known by its serial number.
- a board made by b is named as a new board in a machine is
- a board made by b takes the name of the computer maker whose bios it is
- a board made by b gets what belongs to a board
- a board made by b is its own motherboard and is not asked about one
- a board made by b has no location until it is put away
- b makes a board from a report that says nothing of one  
  B said there is one, which is enough.
- a board made on the surveys page gets the bios too
- the answer names a board its bios names

**A part of its own**

- a new part that names nothing is named by what was typed
- a disk the bios knows only by its size is named by what was typed
- only what was typed is written  
  Enter at the model leaves the name the register would have given it.
- a typed name is never how the thing is known again  
  The next survey of the machine finds the same card by what the card says about itself, and nobody types anything that time.
- a tag answered at the machine joins the part to its serial number  
  How a disk catalogued by hand, before anything had read its serial number, is joined to its own record rather than added twice.
- n makes a new hard disk named as it names itself
- n makes a new card named by its rom
- n makes a new card named by its chip on the pci bus
- n makes a network card named by its driver with its address
- n makes the ports an io card with them on it
- a part fitted in this machine is confirmed and filled in
- a part kept on a shelf is moved into the machine by survey
- a part kept nowhere is moved into the machine
- a part in another machine is never taken out
- a part in another machine is not written to either  
  It waits for you, and changes nothing.
- a part fitted here and known by its serial number is filled in
- a part linked by its tag at the machine is filled in
- a part moved in from a shelf is filled in
- a part known by an answer remembered is filled in  
  A disk with no serial number, known the next time by its size in the same machine, and filled in where its record has lost what the first survey wrote.
- a part joined with link on the surveys page is filled in
- a part on a bench is filled in and left where it is
- nothing a parts record says is changed
- a part with neither maker nor model is named as a new one would be
- a part with a maker or a model keeps its name
- a disk with no model gets the one it gives itself
- the survey says what it filled in on each part
- the parts own history says so dated with the survey
- a part with nothing to fill in has no line
- a disk that cannot say which one it is is known by its size in the same machine  
  An MFM disk seen only through the BIOS, answered like a card.

**What A part says about itself**

- a video card by its chips registers with its type
- a video card on the pci bus with its interface
- a video card on a board with a bridge to a second bus has no interface
- any other card on that board keeps its interface
- a video cards type is the bioss
- a video card the bios cannot name has no type
- a network card on the pci bus with its chip and interface
- a network card off the pci bus says nothing of its chip
- any other card on the pci bus with its chip and interface
- a sound blaster with its address and dsp version
- a sound blaster 16 with its mpu 401s address too
- an adlib with its address
- an ultrasound with its address and memory
- an mpu 401 with its address
- a plug and play sound card with each address it answers at  
  And the Sound Blaster it answers as, found at one of them.
- expanded memory with its size
- a card the register has keeps what it says and gains the rest
- a floppy drive the register has gains its kind bay and size
- an io card the register has gains its ports by the same rules

**Who made it from its bios**

- a new board is named by the maker that wrote its bios
- hp and dell are known by their name in a bios phoenix wrote
- a bios house names nobody
- the copy of the bios is read for its maker  
  With no word from the survey program about who wrote it.
- a clone bios that says compaq names nobody  
  The copy says Phoenix wrote it, and is believed over the survey program, which found COMPAQ first.
- the answer names the board so it is not asked
- smbios names the board before its bios maker
- a board on record with no maker has it filled in
- a new machine is offered its bios maker
- the maker offered is the one smbios gives where it gives one
- a new machine takes its bios maker when nothing was typed
- the badge typed at the machine wins  
  An AT&T 6300 is an Olivetti inside.
- a machine with no maker recorded has it filled in
- the new computer form starts with its bios maker
- a recorded maker is never changed or called a difference
- a new card is made by the company its rom names
- a branded machines own card carries its maker  
  The Compaq 286's video BIOS says only whose it is.
- the answer names a card by its maker and its model
- a rom that names a program gives a model and no maker

**Bench cards**

- a location can be a bench
- a card kept on a bench is never fitted in the machine
- a part mounted on a bench card is the benchs too  
  A boot ROM on the bench's network card goes where the card goes.
- a card in a box on a bench is fitted like a card on a shelf  
  A tray of spare cards beside the machines is stock, not the bench's kit.
- a bench cards address is recorded where it stands
- the survey names the card it came through
- add to bench makes a new card on a bench
- a card made in a machine and moved to a bench is a bench card from then on  
  The first time its address is read, N fits it in the machine being tested; moved to the bench afterwards, it is left alone in every machine after.
- a bench card is left alone whichever machine it is in
- a machine standing on a bench keeps its own cards  
  What is fitted in a machine is the machine's, wherever the machine is.

**Working from the tests**

- a survey whose every test passed marks the machine working
- a test that does not apply does not count against it  
  A clock on an XT, a second interrupt controller on a PC.
- a skipped test does because it has not been run
- a soak counts the same
- a topbench score counts neither for nor against working  
  A measurement, not a test: a machine scoring 4 has passed every test it passed, and one scoring 400 has failed the one it failed.
- a failed test never writes faulty  
  A failure says where to look rather than what the machine is.
- a run that was stopped part way marks nothing
- restored and working are left  
  Restored says more than Working does.
- every survey that passes every test does it  
  Not only the first: somebody may have written Faulty on it in between, and what they wrote stands until the next survey that passes every test.
- a survey filed late marks nothing  
  Older than a survey in which a test failed, it is not the newest to decide.
- one filed late after a newer pass marks nothing either  
  The newer pass decided, and somebody has written Faulty since.
- a failure never takes working away
- a faulty machine it marks is not pointed out  
  It is no longer a difference: the condition has been changed.
- the history says what a condition somebody chose was  
  So that what it said is not lost, as a part's line keeps it (ADR-0061).
- deleting the survey leaves the condition
- a faulty 5150 whose floppy controller was repaired reads working  
  RH-ZN79: an IBM 5150 written Faulty by hand, its board and its floppy controller cards of their own, surveyed after the controller's repair, every test passed.
- a machine whose board is part of its record says so once  
  Its board tests and every test passing both raise it (ADR-0057, ADR-0065).
- a board surveyed on its own needs its own tests to leave faulty  
  Every test passing marks a blank or Untested board Working, as before; from Faulty only its board tests raise it (ADR-0057), and without them it is pointed out.
- the parts in the machine keep their condition  
  The tests are of the machine, and do not say which card each result belongs to.

**Verified from the boards tests**

- a board whose own tests all passed is verified
- so is the board in a machine and the machine shows it  
  The mark is the board's, and the machine says which board it is (ADR-0056).
- a machine stops showing it when its board is taken out
- or when its board stops being verified
- the machines history says nothing of it  
  The board's history says when it was verified; the check is the board's.
- a card or a peripheral that failed does not count  
  A floppy drive that failed, a keyboard that was not plugged in.
- nor does the keyboard controller  
  It is on the board, but it is tested with the keyboard.
- a board test that does not apply does not count against it  
  A coprocessor that is not fitted, a clock on an XT, a BIOS with no checksum.
- a clock that failed on its battery does not count  
  The battery runs down and is changed: it is not a fault in the board (ADR-0056).
- a clock that runs and fails still counts  
  And so does a clock failure the register cannot put down to the battery.
- the battery aside the rest must still pass
- the surveys page says the battery was left out
- the memory always applies
- a board test that failed is not verified
- a board test skipped or never run says nothing
- memory above 1 mib counts when all of it was tested
- the hma may be doss  
  DOS=HIGH: the HMA holds DOS, and is not free to test.
- a later processor with nothing above 1 mib has all of it tested
- memory above 1 mib not all tested says nothing  
  A survey run without HIMEM.SYS, or with a RAM disk or a cache holding some of the memory, cannot verify a board with memory above 1 MiB; nor can a report that does not say how much there is.
- 128k of the memory above 1 mib may go untested  
  A CD-ROM driver keeps 128 KiB of it as a buffer, which the survey program cannot test, so a PC with its CD drive working can still be verified (ADR-0060).
- more than 128k untested says nothing
- the surveys page says how much was not tested  
  The HMA is not counted.
- the surveys page says so with the clocks battery left out too
- a board made by b is verified by its survey
- a machine whose board is part of its record carries it  
  An IBM 5150, whose BIOS ROM is a socket on the machine.
- a machine with no board on record verifies one given on the page
- a machine whose board was left out verifies nothing  
  Its board tests are of no board.
- a survey waiting for its machine verifies nothing until it is filed
- a later failure takes it away
- the next pass gives it back with its own date
- a survey that did not run every board test changes nothing
- a survey filed late does not outvote a newer one
- deleting a survey takes away what it said
- changing the answer for its motherboard moves what it said
- the boards page links the survey for somebody signed in
- a visitor sees it without the survey  
  It is public, as Condition is; the survey is for people signed in.
- a verified board has the blue check by its title
- so has a computer with a verified board fitted
- the gallery and every item mark it  
  The board, and the computer it is fitted in, beside their names: on the front page's cards and in its table, and on Every item.
- a machines list of parts marks it
- a catalogue models page marks it  
  A machine whose board is part of its own record, and one with a verified motherboard fitted in it.
- a board surveyed on its own ends its line saying so
- a board in a machine has a line of its own
- the surveys page says how the boards tests went
- the machine is told

**A verified board is working**

- a survey that verifies a board marks it working
- so does one that verifies the board in a machine
- restored and working are left  
  Restored says more than Working does.
- every survey that verifies it does it  
  Not only the one that first verified it: somebody may have written Faulty on it in between.
- a survey filed late marks nothing  
  Older than the newest survey that decided, it verifies nothing.
- a survey that does not verify it marks nothing
- the computer it is fitted in keeps its own rule  
  A machine whose floppy drive failed is not working because its board is.
- a machine whose board is part of its record is marked  
  An IBM 5150 carries Verified itself, so it is what is marked.
- giving a surveys motherboard later marks the board given
- a later failure leaves the condition  
  It takes Verified away, and a survey never writes Faulty.
- deleting the survey leaves it
- a board surveyed on its own ends its line saying so
- a board in a machine says so on its own line
- a faulty board it verifies is not pointed out  
  It is no longer a difference: the condition has been changed.

**A part its own test shows working**

- a video card whose memory passed is marked working
- one whose memory failed or was not tested is not
- the network card the survey came through is marked working  
  It needs no test: the report reached the register through it.
- so is a bench card
- the card with the ports goes by its serial and parallel tests
- every one of them must pass
- the floppy test counts where the card lists a floppy controller
- a card given for two things needs both to pass  
  A Hercules card, given for the video and for its parallel port.
- video built into the motherboard marks no card  
  It is the board's, and the board goes by its own tests.
- a part no test is of is never marked  
  A sound card is found and named, and nothing tests it.
- a chosen condition below working is raised  
  As a verified board's is: the newest test is the part's newest word.
- restored is left
- every survey that passes it raises it again
- the history says what condition it raised
- a later failure leaves the condition and is pointed out  
  A survey never writes Faulty.
- a survey filed late marks nothing a newer one failed
- one filed late still marks what no newer one decided
- drive a is marked where the floppy test read its disk
- not where the test passed without reading it  
  With no disk in A:, the test shows the controller and nothing of the drive.
- a failure on a counts against it and one of the controller does not
- drive b is marked where the test wrote every track of it
- a failed track on b is held against b alone
- the floppy controller fitted in the machine goes by the floppy test  
  An IBM PC's floppy card, fitted by hand, which the survey only asks about as a part still there.
- the controllers history says what its condition was
- a working controller whose floppy test failed is pointed out
- not where another part in the machine lists one  
  The survey cannot tell which controller answered at 3F0h.
- nor where the card the ports were given as lists one  
  The floppy test is that card's, as it has been (ADR-0061).
- one kept somewhere else is not  
  Only what is fitted in the machine the survey was filed against.
- a memory card is marked where all the memory passed
- not where either memory test did not pass
- nor where the memory above 1 mib was not all tested
- nor a card given for the expanded memory  
  No test reaches expanded memory.
- another part given under anything else is not
- a working memory card whose memory failed is pointed out
- giving the card on the surveys page marks it
- so does making a new part of it
- a part made at the machine is marked
- deleting the survey leaves it
- the parts history says so dated with the survey
- the machines line names the parts it marked
- without too where the machine was not marked
- the receipt at the machine says so

**The blue check**

- a part whose own test passed has it
- so has every other part a test is of  
  The network card has no test of its own: the survey came through it.
- a computer whose every test passed has one of its own  
  With no motherboard on record, so its board gives it nothing.
- whatever its board says
- its details say its own where it has one and else its boards
- its own stays when its board is taken out
- a board surveyed on its own goes by its board tests  
  Which ask more of its memory than every test passing does.
- nothing a survey has not tested has one
- nor a hard disk  
  It is read, not tested.
- nor a part recorded working that no survey tested  
  Its machine's check is the machine's.
- a later failure takes it away and leaves the condition
- the next survey that passes it gives it back with its own date
- a survey that skipped its test changes nothing
- one filed late does not outvote a newer one
- a computers check goes by its newest survey to decide
- a survey with a test skipped or stopped part way changes nothing for a computer
- deleting a survey takes away what it said
- giving another part on the surveys page moves it  
  And writes nothing in the history of the part it leaves.
- the check is not the condition  
  Faulty written by hand stands beside it until a survey fails the part.
- a visitor sees it without the survey
- the gallery every item and a machines parts mark it  
  Beside the tested card's name, and not beside the one nothing tested.
- a part working already is told it was verified
- a survey that takes it away says why
- one that changes nothing says nothing  
  Verified already, and Working already.
- a computers line needs no words of its own  
  Every test passed is what gives it its check.

**RO ms**

- a rom is kept as a private file with a note saying what it is
- the bios is linked to the machine
- the bios is linked to the motherboard when there is one
- a cards rom is linked to the card
- a cards rom is linked to the machine when the card is part of it
- the rom of something left out is not kept
- the same rom is one file linked to one more thing
- roms start private whatever new files are public says  
  A BIOS is somebody's copyright, and publishing one should be a decision.
- a network cards boot rom goes with the card  
  So a bench card's boot ROM is the bench card's in every machine, and is never asked about.
- a later boards bios is the bios wherever it starts  
  It runs to the top of the first megabyte.
- its maker and version are read wherever it starts
- an option rom below the bios is still a card
- a network boot rom is the cards in the report too  
  Where the machine did not hear which ROM it is (the register was not reached, or an agent from before ROMs went with the question), the report's ROMs say it.
- the text in each rom is kept with the survey
- the same text is on the roms own page as a file  
  Under the name tinydiag gives its copy: the first three digits of the segment it was read from as the extension.
- the bioss maker version and date are read from its text
- a bios date is written month first  
  As the BIOS writes it, because that is how it is known and looked up.

**In the history**

- each survey writes one line marked survey
- the line is dated when the survey was taken  
  By the agent's clock, since a machine's own is often wrong.
- a machine a survey made was made before it was surveyed  
  Its history reads in the order it happened: made, then surveyed.
- a board a survey made was made before it was surveyed
- the line says every test passed and what was filled in
- a topbench score filled in is named with the rest  
  Named, as everything filled in is, and not given: the score is on the machine's own page.
- an updated score is said to be one  
  Not a fill, and not a correction either: the score recorded was not wrong when it was written.
- a part filled in is named by its tag with what was filled in
- a correction is said to be one  
  Not a fill: the total was there, and the survey changed it.
- the line says how many tests failed and which
- the line says how many tests were skipped  
  A skipped test has not been run, so the line never says every test passed.
- the counts are of the tests that apply  
  A clock test on an XT is no test at all, so it is not one of the total.
- so are the failures
- a test that does not apply still lets it say every test passed
- a soaks line says how long it ran
- the line says nothing a visitor is not shown  
  No serial number, no address, nowhere anything is kept: the history is public.
- an ethernet address is never written into a parts history

**What A survey never does**

- it never changes something already recorded
- it never makes anything nobody asked for
- it never moves the machine it is surveying

**What A report says**

- a report without an rhdb section is refused
- an rhdb section with nothing in it is refused
- a file with several reports in it is several surveys
- a key the register does not know is ignored
- the report is kept as the program wrote it
- the machines own clock is kept beside the real one  
  A machine whose clock thinks it is 1980 has a flat battery.

**A report as tinydiag writes it**

- n at the machine makes a computer of what it found
- its receipt says three tests were skipped
- left alone it waits to be told which machine it is
- with its ram tests skipped it verifies nothing

**A report as tinydiag writes it with topbench**

- n at the machine gives the new machine the score topbench gave
- its seventeen passes mark the new machine working  
  TopBench is run after the tests and is not one of them.
- its board tests verify the board it makes  
  Eleven of the seventeen are the board's, and all of its memory above 1 MiB was reached through HIMEM.SYS: 15156 KiB of XMS and the HMA.
- its memory counted with himem loaded rounds up to 16 mib  
  639 KiB below 1 MiB and 15220 KiB above it: rounded up to whole MiB, since the 384 KiB between them is in neither.
- its page says how its memory was worked out
- its receipt says all it filled in the score among it  
  In lines a DOS screen can show.


## A rom read again

*test_a_rom_read_again.py — 30 behaviours*


**The rule**

- the same bytes are the same rom
- what the bus floated below the rom is not rom  
  A stray here, another byte altogether there: the ROM above it is the same.
- a gap inside a rom is rom  
  IBM filled the gaps in its PS/2 BIOS with CCh.
- erased space below the rom is rom  
  FF is what an erased chip holds, and a module written into it is a change.
- a copy the firmware wrote into is the same rom
- a rom burnt again is another rom  
  A disk table patched, and the checksum put right so the BIOS starts.
- another revision of the chip is another rom  
  Two 5150s, their BIOSes one byte of a part number and the checksum apart, the empty sockets below each floating as they please.
- more than the firmware writes is another rom
- another size is another rom
- a copy of nothing but the bus is no rom
- the copy as it was read comes back from the file and its delta
- a delta for a file of another size is refused

**A survey sending it again**

- a bios read again is the one file whatever the bus floated
- one the bios wrote into is the one file too
- a rom burnt again is a file of its own
- another machine of the same model reads the one file too
- its page says it was read again
- a copy that is the file says nothing of the sort
- the copy as it was read is handed over byte for byte
- a rom it kept no file of is not there
- a visitor is handed no copy
- its delta stays out of the api

**Folding what an older register kept**

- it finds each copy and the file it is a read of
- on its own it only reports
- folding leaves one file that every survey of it names
- the file takes the links the copies had
- what it folds is kept in its folder first
- undo puts back every file link and survey
- a file put back already is left as it is
- nothing to fold is said so


## A second of a model

*test_a_second_of_a_model.py — 15 behaviours*


**The offer**

- the new form knows each model held by maker and model
- case and spacing make no difference
- a catalogue model is known by its key
- one still in the collection is offered before one that has gone
- a machine with no maker or no model is not a model to offer
- the line is under the identity and said aloud when it appears
- an existing machines form makes no offer
- the script follows the catalogue picker as well as typing  
  Picking a catalogue model fills the maker and model in by script, which fires no input event: the offer has to listen to the picker too.

**Starting from it**

- the form is filled in with what duplicate copies
- nothing of the one machine comes with it
- the catalogue model comes and the board issue and chips do not
- it is a new machines form and says where it was copied from
- nothing is saved until save
- saving it makes a second machine and leaves the first alone
- a tag that is not a machine opens the plain form


## Accent

*test_accent.py — 21 behaviours*

- the accent setting offers the preset and eight by name  
  The preset's own accent and eight named colours, and the first is what a fresh install gets: the accent a preset brings is part of the look it is.
- every offered accent is a colour the register can derive from  
  A name in the picker with no colour behind it is a face that paints nothing.
- your own takes a hex colour and nothing else  
  The box takes any colour written as `#rrggbb`.
- your own wins over the eight and giving it back is emptying it  
  Two settings, one answer: the box wins while it has something in it, and the named choice is still there underneath when it is emptied.
- a stored accent the register does not know falls back to the preset  
  The value is spent on a colour written into a stylesheet.
- every offered accent holds every pair in every preset and mode  
  The eight, in the fourteen: 112 derivations, eleven pairs each.
- the button keeps the chosen colour exactly wherever it can  
  The manual's promise, and the one that matters: the button is where an accent is recognised.
- the hue is never changed  
  Lighter or darker, and only that.
- the writing on the button is white or near black  
  Two answers, and the better of the two.
- the track is the fill at a sixth over the page  
  A bar's track is the fill, faint.
- the sweep is the whole colour space  
  A sweep that had quietly become 40 colours would pass every day and mean nothing, so its own shape is asserted before it is trusted.
- any colour at all derives a set that passes  
  Why the box may take a free-for-all: the derivation is a pure function and every colour in the space comes out of it holding all eleven pairs.
- as the preset writes no colours of its own  
  The default answer leaves the preset's own accent where it is.
- the chosen accent is stated for the preset and for both ways of asking for dark  
  The same three blocks every preset file is written in: the light one, the one for a reader who has chosen dark, and the one for a reader whose device chose it for them.
- the accent stylesheet declares nothing but the five tokens  
  An accent is a colour, not a look.
- every face in the accent picker is drawn in its own colour  
  Nine faces, each a real button and a real link in the accent it is offering, derived for the preset in force -- so the owner is choosing the thing rather than a word for it.
- the preset face shows the preset and not the chosen accent  
  The first face has to go on meaning "as the preset" once an accent has been chosen.

**The accent on the page**

- the picker offers nine faces each drawn in what it offers  
  The thing rather than a word for it: a face carries its own value, and `accent.css` is what paints that face in that colour.
- the stylesheet is linked by a stamp of what it serves  
  A colour that can change while the site is up, cached for a year: the two are only compatible if changing it changes the URL.
- choosing one changes what is served and what is asked for  
  The whole of the feature, end to end: an answer on the form, a different stylesheet, and a page that asks for the new one rather than the old.
- a visitor is served the accent but is offered no say in it  
  It is the installation's look, like the preset: a reader chooses light or dark and that is all.


## Account pages

*test_account_pages.py — 34 behaviours*


**The accounts page**

- it lists every account with its role and state
- each name links to its own page
- it is an administrators
- it is reached from the settings page
- its table says which way it runs

**Adding somebody**

- the box makes an account
- the two passwords must agree
- a refusal is said on the page and keeps the name
- a name already taken is refused
- a viewer cannot add anybody

**An accounts own page**

- its role can be changed
- the last administrator is not made a viewer and the page says why
- it can be switched off and on
- the last administrator is not switched off
- a forgotten password is replaced
- its tokens are listed and revoked one at a time
- an account nobody has is not found

**Your account**

- a viewer may open it
- a visitor is sent to log in
- it is in the menu for anybody signed in

**Changing your password**

- it asks for the one you have now
- the two new ones must agree
- it changes and this browser stays signed in
- every other browser is signed out
- a viewer changes their own

**Where you are signed in**

- each session is listed and this one is marked
- signing out everywhere else leaves this browser in

**Your tokens**

- a new token is shown once
- it needs a name
- the api docs are linked beside the tokens  
  The interactive console is what a token is for, and this is the page every account that may open `/docs` reaches -- a viewer's included, who has no Settings page to find it on.
- a viewer makes one of their own
- your own is revoked
- somebody elses is not yours to revoke
- the pages carry the v0 2 components


## Accounts

*test_accounts.py — 65 behaviours*


**Roles are lists of permissions**

- a visitor may do nothing beyond the public pages
- a viewer reads what is kept back and changes nothing
- an administrator may do everything
- a role on one site grants nothing on another

**What A viewer sees**

- an unpublished file
- a private project
- where a thing is kept
- what an order cost
- a viewer may read the api docs and a visitor may not  
  Moving the link changed nobody's access to `/docs`: an account of either role opens it, and a visitor is asked for a password by the browser.
- the for sale shortlist
- no editing controls
- a way to log out

**What A viewer is refused**

- an administrators page
- an edit form
- any write
- a visitor is still sent to log in

**There is always an administrator**

- the last one cannot be made a viewer
- the last one cannot be switched off
- with a second the first can step down

**Usernames and passwords**

- a username is matched without regard to case
- two accounts cannot differ only by case
- an email address will do as a username
- a username with a space is refused
- a password is at least ten characters
- a password is kept as an argon2 hash
- a wrong username and a wrong password look the same

**Signing in and out**

- signing in gives a session cookie for 30 days
- the database keeps a digest and never the key
- logging out ends the session on the server
- an expired session opens nothing
- switching an account off signs it out everywhere
- an account switched off cannot sign in
- switching it back on restores it
- a new password signs the account out everywhere else
- http basic does not open a browser page

**Two requests on one session at once**

- both are signed in when the other notes the time first
- a note refused as changed since read still says who they are
- any other database error is still raised  
  A lock wait timeout and a deadlock say to try again too, and are no sign that somebody else has done the work.

**Api tokens**

- a token opens the api
- it starts rhdb
- only a digest of it is kept
- a viewers token reads and does not write
- a revoked token opens nothing
- a token stops when its account is switched off
- its last use is recorded
- wrong tokens count against the login limit
- http basic with an accounts password still works

**A closed site**

- a visitor is shown the login and nothing else
- an item page goes to the login and comes back
- the photographs are behind it too
- what has to stay open does
- the print agents door stays open
- the sitemap is withdrawn
- a viewer reads it as before
- it is off by default
- it is on the settings page

**An agents key is not A wrong guess**

- collecting labels does not count against the limit  
  The agent's bearer is its own key, checked by its route; read at the gate as an account's token it would be a wrong guess every time a label came.

**The accounts command**

- add and list
- the password is read from standard input not the command line
- a refusal is said and is not zero
- role disable and enable
- it will not remove the last administrator
- password resets a lost one
- a token is printed once and listed without its key
- revoke


## Adding photographs

*test_adding_photographs.py — 48 behaviours*


**The panel**

- add photos is a tile after the last thumbnail
- the picker is inside the tile hidden but focusable
- with no photograph the tile sits under the drawing
- with one photograph the tile is the first thumbnail
- the tile is where photographs are dropped
- take photo opens the camera
- choose photos takes several at once
- a touchscreen gets take photo and choose photos and a desktop add photos
- no picker is required
- a browser without script still has upload
- the rows are read out as they change
- only the state is read out not every percent  
  A polite region reads every change inside it, and a percentage changes a hundred times: the figure is for the eye.
- try again follows the button text setting
- a visitor gets no picker
- every picker is named by what you press  
  The input is hidden and the label is what is seen, so the label is its name.

**The code for A phone**

- the code is in the photographs panel under the rows
- the code on the page says take photo
- it still points at the upload
- it stays hidden on a phone

**The route**

- one photograph sent by the script is answered in json
- a form post still goes back to the page
- upload with nothing chosen goes back to the page  
  No picker is required, so a browser running no script can press Upload with nothing chosen -- and it sends both pickers all the same, each a file of no name.
- a form post from a tab goes back to that tab
- a file that is not a photograph is refused in the rows words
- a kind of image not kept says which are
- a bmp wearing a png name is refused as a kind not kept
- three added one at a time read as one line
- several in one form post are one line
- a photograph on a new item is worded the same
- a signed out upload is not answered as added
- with no script a refused photograph is named on the page
- the names are said to the owner and nobody else  
  The names ride in the address, and an address can be sent to anybody: a visitor's page does not print words a stranger put in a link.

**The stylesheet**

- the button shows where the keyboard is
- the tile is outlined in accent while something is dragged over it  
  And everything on it turns `text`, as on any hovered row: the accent ink on the hover ground is not a pair the design uses.
- the tile is the cards shape in accent ink on a dashed edge
- on a touchscreen take photo runs the width of the panel
- the old panel is gone

**The script**

- the page waits for its own uploads before reloading
- the page reloads once every photograph is added
- if one is not added the page asks rather than reloads
- photographs go one at a time
- progress comes from xmlhttprequest  
  `fetch` reports nothing about an upload's progress.
- it asks the route for json
- try again is offered where it could help and not for a refusal
- a signed out answer says to log in
- each row draws its picture on a canvas
- no preview is drawn from a blob url  
  The policy is `img-src 'self'`, which a blob: URL in an <img> is not.
- the bar is set through the cssom


## Api

*test_api.py — 551 behaviours*


**Typed columns**

- year and date come back typed
- a year that is not a number is refused
- a year that is not a year in full is refused
- a part is held to the same
- a patch is held to the same
- a topbench score the column cannot hold is refused
- null still means not recorded
- an item with a short year on file still reads back
- a patch that leaves the year out leaves a short one alone
- a patch can correct it
- a patch that re sends an unchanged short year is refused  
  Accepted, not guarded: a PATCH sends only what it names, so a caller leaves the year out to leave it alone.
- a date that is not a date is refused
- not recorded is null not zero
- creating from the form with both blank  
  These were String columns; when they became SMALLINT and DATE the create path still passed "" straight through, and the form 500'd.
- the form accepts a day first date
- clearing a typed field from the form

**Condition**

- a value outside the vocabulary survives an edit  
  The select had no option for such a value, so saving the form posted an empty string and the value was lost without a word.
- the current value is offered once
- a new thing claims nothing about its condition  
  It used to open on "Working", so anything added and not thought about was recorded as working when nobody had checked.
- a condition can be taken back off

**Disposal**

- disposing records a flag a date and a note
- disposing with nothing typed still records the day
- restoring clears all three
- a disposal without a date still reads as disposed  
  Every disposal in the collection predates the date field, which is why the flag is its own column rather than being inferred from the date.

**Disposing A machine takes its parts with it**

- the parts installed in it are disposed too
- a part mounted on a card in it goes too  
  A disk on a controller carries the controller's id, not the machine's, so the walk has to follow the whole tree rather than one column.
- a part outside the machine is left alone
- a part already disposed keeps its own record
- restoring the machine brings those parts back
- restoring leaves a part that went separately  
  Only what went out with the machine comes back with it.
- the json api cascades the same way  
  The rule belongs to the data, not to the GUI: the MCP server and the command-line tools go through PATCH and must not leave a machine disposed with its parts still reading as held.
- editing a disposed machine does not re dispose  
  The cascade fires on the change, not on the state, so a later edit cannot overwrite a part that was restored on its own.

**Deleting is only for what is already disposed**

- the item page offers it once disposed
- the confirmation refuses an item still held
- and so does the delete itself  
  Not only the page that leads to it: a form posted at a restored item must not go through on the strength of having once been offered.

**The delete confirmation**

- the right url deletes it
- anything else deletes nothing
- the bare path is enough  
  Pasting from the address bar is the expected act, but the host is not the part that identifies anything -- the asset id is.
- and so is a paste that travelled  
  Another host, a trailing slash, a query the gallery added, whitespace a copy picked up: all the same act of fetching the thing's identity.
- the page shows the url to paste

**A delete takes everything with it**

- the rows filed under it go
- the photos go from disk
- a machines drive and memory rows go
- the json api cleans up the same way  
  The MCP server and the command-line tools delete through here, and used to leave the photos behind on disk.

**What is inside goes with it**

- a part in a deleted machine goes with it
- a part mounted on a deleted part goes with it
- it follows the whole tree  
  A disk on a controller is in the machine the controller is in, and the page counts it with the rest before anything goes.
- a part restored on its own came out first and stays
- a deleted part leaves no history behind it  
  The parts deleted alongside the machine take their own history with them, and are not told they came out of something on the way out.

**The confirmation page says what will go**

- it counts the photos and the history
- it counts one of a thing without the s
- it leaves out a line it has no number for  
  A part with no photograph does not get told that no photographs will be deleted; the list is what is going, not a form with blanks.
- it names everything inside that will go  
  Each one, all the way down, and no tick: what is inside goes with it (ADR-0036), and a thing to keep is taken out first.
- a machine with nothing in it lists no parts
- a part restored on its own is not listed  
  It came out of the machine when it came back (ADR-0036), so it is not inside it to go with it.

**The delete confirmation is not public**

- a visitor is sent to the login
- the item page it hangs off is still public  
  Only the confirmation moved behind the login, not the item itself.
- both histories say what happened

**Links**

- a new part stands alone
- blank means standalone on the wire
- the standalone filter finds unlinked parts
- a link to something that does not exist is refused
- deleting a computer still in the collection is refused  
  Deleting takes what is inside, so the API asks what the page asks: dispose of it first (ADR-0036).
- deleting a disposed host part deletes what was mounted on it
- deleting a disposed computer deletes its parts

**A part is never mounted on itself**

- the api refuses a part mounted on itself
- or on anything mounted on it however far down
- a part can still go further up its own stack
- a save that leaves the mounting alone is not refused  
  Only a change is checked, so a pair an older version let mount each on the other can still be saved, and taken apart, rather than being stuck.
- mount refuses the card it is pressed on
- mount refuses what the card is mounted on and the page says why
- the menu beside mount leaves out what the card is on
- an edit cannot mount a card on its own drive  
  A part's form does not say what it is mounted on (ADR-0036), so a post naming a host -- a page left open while things were moved, or one made by hand -- saves the rest and moves nothing.

**Installed ram**

- the module grid becomes a total and a string
- a plain amount over the wire becomes a number
- setting a total does not wipe a breakdown
- replacing a total with a note does not leave the old figure  
  Passing None once meant "leave the total alone", so the stale number stayed and the string read '16 MiB; 16MB (2 banks)'.
- clearing the grid clears the memory
- parity reaches the stored total

**Drives**

- a typed field becomes rows and renders back
- the row editor replaces the drives
- an emptied row removes that drive
- routing a floppy to a machine survives the next save  
  The routing path used to append text to the rendered string, which the next save re-rendered away.
- the form records both halves of a bezel
- a shade with no yellowing is a clean drive
- both come back into the form  
  Each menu has to hold what was saved, or the next save would quietly drop it -- the same trap a select with no option for its value always is.
- a row with only a bezel is still a drive  
  Nothing else known about it yet, but the bezel was looked at.
- the edit form carries the chart  
  The chart is next to the menus because that is where the choice is made: a bezel is held up to the screen and the nearest one taken.
- a bezel is searchable  
  It rides on the drives string, which the search index reads, so "which machines have a yellowed floppy" is a question the box can answer.
- routing a drive reads its bezel
- routing a drive takes the bezel from its menus  
  Adding a drive from the part form is where most of them get added, so the menus are there too rather than only in the machine's own form.
- the menu wins over the same thing typed
- a blank menu leaves what was typed
- the history names the bezel that was picked
- the routed form offers the menus and the chart
- a routed drive with no machine keeps its bezel  
  No machine to route to, so it becomes a storage part after all -- and the bezel picked on the way in comes with it.
- routing a floppy creates no part

**A drive kept as A part**

- the description is kept
- the form opens on it again
- a no op save does not drop it
- editing it is not ignored
- duplicating carries it across
- a second one started from it opens on it  
  The duplicate-then-edit route: /parts/new?from= fills the form in from an existing part, and the description is part of what it describes.
- a machine to route to still wins

**Picking A floppy S capacity**

- the pick lands on the machines drive row
- the picker wins over the description  
  The same rule the bezel menus follow: a pick is a deliberate answer, so it beats the same thing said in passing in the prose.
- picking nothing leaves what the description said
- a drive kept as a part records it too
- a designation is not turned into a byte count  
  1.44MB is 1475 KiB only by convention.
- a ram size still normalises  
  The other half of that guard: only storage is exempt, and a memory amount still lands in the KiB column that makes it sort and compare.
- a floppys size is no column at all  
  It is not a quantity, so it is not one of storage_spec's typed columns: it rides as a plain attribute, the way an unmanaged key does.
- custom records what was typed
- custom with nothing typed records nothing
- a kind that takes no such disk ignores a stale pick  
  Choosing 1.44MB and then changing the kind leaves the radio checked and off-screen.
- a hard disk ignores it as well
- the form opens on the pick again
- a custom one opens on the box
- a capacity alone still describes a floppy  
  Picking a capacity and typing no description is an ordinary gesture now the picker exists; the kind's menu label must not land in the model.
- editing a kept drive changes it

**Picking the bay A drive fits**

- the pick lands on the machines drive row
- the picker wins over the description
- picking nothing leaves what the description said
- an optical drive gets one too  
  The capacity picker is a floppy's alone; this one is not.
- a hard disk is asked its bay as well  
  It used to be a routed drive's question alone.
- custom records a bay the list does not name  
  An Amstrad CF-2 is a 3" disk, and drivedb's parser reads a typed 3" as 3.5" -- the shorthand it has always meant.
- a description that names no kind gets one from the menu  
  drivedb infers "floppy" from a size only a floppy has -- but it infers while reading the text, and "Sony MPF920" names neither a kind nor a size.
- an optical drive is not called a floppy  
  Which is why the menu answers rather than the 5.25" being taken as proof: early CD-ROM drives are 5.25" too.
- a kind the description does name is left alone
- a routed drive takes its make and model from identity  
  A routed drive never becomes a Part, so what was typed under Identity used to be dropped on the floor -- survivable while the description was always on screen and could carry the name, not now that it is not.
- what the description still says is not written over  
  What is left of a description once the pickers have taken their share is the words they could not say.
- the form reopens on the pick
- the typed box cannot outgrow the column it lands in  
  The drive row's form_factor is a String(16); a picker that let you type more than that would fail on save rather than on the form.

**Picking what an optical drive takes**

- both picks land on the machines drive row
- a drive kept as a part records them
- the rating is stored as a number of its own  
  Not in the rpm column: 48× and 5400 rpm are different quantities, and one column could not sort or compare both.
- a hard disks speed is still its spindles  
  The same key, from a group of its own: a disk is asked its rpm and a reader its × rating, and one list must never offer both.
- a kind that takes no disc ignores a stale pick  
  Choosing CD-RW and then changing the kind leaves the radio checked and off-screen.
- the picker wins over the description
- picking nothing leaves what the description said
- custom records what was typed
- a rating the list does not name is kept as it was typed  
  It is no kind of number, so it lands where every unparseable quantity does -- kept verbatim rather than dropped on the floor.
- the form opens on the picks again
- a pick can be taken back off  
  Choosing "not recorded" has to clear it, rather than the hidden text box below quietly putting it back.
- a medium alone still describes the drive  
  Picking a medium and typing no description is an ordinary gesture now the picker exists; the kind's menu label must not land in the model.
- the typed boxes cannot outgrow the columns they land in
- an optical drive says what it takes on its label

**A storage part S interface**

- it is recorded
- a part with none is refused
- an edit that drops it is refused too
- another type is not asked  
  Only storage attaches by a bus worth naming this way; a sound card's interface is its own free-text field and must not start being required.
- a drive routed to a machine is not asked  
  It becomes a row on that machine rather than a part, and has no interface column of its own to fill.
- custom records a bus the list does not name
- custom with nothing typed is refused
- the form opens on the pick again
- a bus outside the list opens on the box  
  The one disk on file recorded as 'ATA' has to survive being edited: a radio group with no room for it would retag it as whatever was ticked.
- a spare of a routed kind is asked on screen  
  The bug: no machine to route to, so it becomes a part -- and the field it has to fill was hidden by the kind alone.
- editing a routed kind is asked on screen too
- building a drive into a machine still routes
- a spare optical drive records its discs and its bus together  
  The two questions are independent: what the drive is, from the pickers the kind brings, and how it attaches, from the part's own field.
- the blocks the script toggles are all still there  
  Which of these is on screen is decided in the script, so it is not something this suite can see.
- a slimline drive and a sound card bus are on offer  
  A 26-pin flex cable is not the 34-pin header of a desktop drive, and the early CD-ROMs hung off a sound card rather than a disk controller.

**Reopening A drive on what it saved**

- one answer is checked per group
- saving it untouched changes nothing
- a group for another kind is sitting on nothing  
  Not even on "not recorded", which is an answer too and would post a blank over the real one for exactly the same reason.

**The maker league table**

- best record first worst last
- a maker with too few parts does not qualify  
  One working card is not a record, and on a sample of one it would top the table.
- a tie goes to the bigger sample  
  Equal records; the one who earned it over more parts has the better case for it.
- unknown is not a maker  
  "Unknown" and "Generic" stand for "we do not know" and "nobody in particular"; neither belongs in a league table of manufacturers.
- restored does not count as working  
  A part that had to be restored is evidence of the opposite.
- a part no longer here is not counted  
  It may have been sold in perfect order; the register is what is here.
- the bars are drawn against a hundred  
  A percentage scaled to its own best row would draw 92% as a full bar and read as "all of them".

**A picker opens on nothing**

- the install menu opens on nothing
- it says nothing about where the part is  
  The machine's name must not be the chosen option -- that is the misreading.
- choosing one still installs it
- posting a blank does nothing rather than 404  
  The menus will not submit empty, so this only arrives from something posting straight at the endpoint -- where the empty string used to be looked up as an asset id.
- the board menu on a machine opens on nothing too

**Remembering how you left it**

- the cookie the page writes is the one the server names  
  The name is a template global rather than a string in two places, because a cookie written under one name and read under another is not remembered.
- a sort that no longer exists is not trusted  
  A stale or hand-edited cookie naming a sort the page dropped would otherwise leave the grid sorted by nothing.
- it is written when the sort is chosen and not when a link names one  
  Opening a link somebody sent, with a sort in it, is not choosing one.
- the helpers are defined before the page uses them  
  The gallery's script lives in the content block, so anything it calls has to be defined above it in the document.

**The cookie notice**

- it is offered on a first visit
- dismissing it takes it out of the markup  
  Not hidden by a script on every page thereafter -- the server knows from the cookie and leaves it out.
- it is on every page not just the gallery
- it does not block the page  
  A notice, not a gate: no overlay, and the cards are reachable behind it.

**The gallery opens shuffled**

- random is the first option and so the default
- the shuffle is dealt once and held  
  The hand is in the link, so reloading, turning the page or sending it to somebody shows the same shuffle rather than a fresh one.

**What is gone is not counted**

- a binned part leaves the totals
- the count of disposals does count them
- a disposed year does not stretch the range
- a disposed machine is not the best equipped

**The shuffled figures**

- every figure in the pool leads somewhere real  
  The page's own sweep only sees the handful it drew, and some of these lead to an item page rather than to /browse, so neither is covered there.
- the fixture reaches every group of figures  
  The sweep above proves the links work; this proves the sweep saw them.
- a figure about the register itself need not link  
  Most tiles are links; the ones counting history entries are not, because an entry in a history is not an item the gallery can show.
- a binned board is not a board the collection has  
  The themed groups read the spec tables, and a spec row has no disposed flag of its own -- so each of them joins back to the part that owns it.
- a tile with no link still renders as a tile  
  The figures about the register carry no href, which is a shape the tile markup has to answer for: not a link with an empty destination, but a plain tile.
- every condition beyond the two above gets a figure  
  Four of the six values in entry.CONDITIONS have a figure naming them, and they name it as a string.
- no figure is offered with nothing to say  
  An empty register answers none of them rather than answering them blank.
- only a handful is shown
- no two tiles show the same number  
  The storage total and the hard disks that are nearly all of it both read the same figure on the real register.
- a different draw each time  
  Seeded rather than looked at twice and hoped over: two draws from the same pool can legitimately coincide, and a test that fails once a fortnight is worse than no test.
- the share link says the collection not the draw  
  Whichever eight came up is not what a crawler or a chat window should quote back.

**Reading the inch mark as typed**

- every inch mark reads the same
- the number no longer lands in the model
- a quote that is not an inch mark is left alone  
  Only a number in front of it makes it a measurement.

**A floppy S small label**

- the bay and the disk share one line  
  They are read as one thing -- "a 3.5-inch 1.44MB" -- and joined they cannot be split by the squeeze that drops the last line, which would otherwise leave the less useful half behind.
- either alone still says what it knows
- a drive with neither holds no line open
- a hard disk reads as it always did  
  One table serves both because the keys do not overlap.
- it reaches the printed label

**Specs**

- writing specs canonicalises the string
- a spec the columns cannot hold is still shown
- the typed rows are the read path for the page
- saving a part keeps a spec the form does not manage  
  The form has no field for an unrecognised key, so it is read back from part_attribute and re-appended rather than being dropped on save.

**A storage parts bezel**

- the form records both
- they come back into the form
- editing keeps them
- the part page shows the swatch for the pair  
  One piece of plastic, so both rows carry the swatch of the two together rather than a shade beside a separate stage.
- a drive with no bezel recorded shows no swatch

**The build walk**

- a pc is walked through building it out
- a catalogue machine is not  
  A Spectrum is a sealed thing described by what it was built as.
- the banner is only for whoever is signed in  
  It is an instruction to do the next thing, and a reader has nothing to do.

**A serial number**

- a machine records and shows one
- a part does too
- both forms ask for one
- the form can take a serial back off
- a duplicate does not carry the serial across  
  The whole point of the field: no two objects ever wore the same number, so a copy that inherited one would be asserting something false about the second thing -- and the copy is made to be filled in, not to be believed.
- an item is found by its serial  
  A machine can be looked up by the number on its own back, which is the question a serial is written down to answer.

**Notes keep their lines**

- a parts notes are shown in the lines they were typed in
- a machines notes are too

**A link in what was typed is A link**

- a url in a parts notes
- a url in a machines summary
- a url in the source it came from
- a url in a history note
- a part number is not a hostname
- the note around the link is still text

**A display part**

- the form records what a screen is  
  Every answer picked from the group it is offered in, and the sockets ticked rather than chosen between.
- an answer that is not offered is typed beside custom
- a socket the list does not name joins the ticked ones
- an answer never offered is refused rather than kept  
  A group's answer is checked against the list it was offered from, the same way a drive's is: something posted straight at the endpoint that was never on the form is not an answer to the question that was asked.
- the groups are built from the one table  
  The form and the server read the same list, so a question cannot appear on screen that the server passes over.
- a screen records every refresh rate it does  
  The 50 Hz is the point: a tube that meets a television-rate mode and also does 85 Hz at its best VGA one is two useful screens, and recording only the higher figure would answer the question nobody driving an Archimedes asks.
- a screen with two rates records both  
  The reason the rates are ticked rather than chosen between: a tube that locks to 15 kHz and to 31 kHz does both, and made to choose, its record would have to leave out the half that makes it worth owning.
- a multiscan records the range it claims  
  An Acorn AKF18 is 15-38 kHz by its user guide -- a range, not a set -- and ticking every figure inside it would be recording rates nobody stated.
- the numbers land in typed columns  
  Not in the string.
- a trinitron is still found by asking for crts
- the form reopens on what it saved  
  The answers come back checked, in the units a person writes: the group sits on 21", not on 210.
- a saved answer from outside the list reopens on custom  
  Somebody else's record, or one typed before the list said otherwise, is not lost by being reopened: the group chooses custom and the box holds it.
- editing a screen keeps its numbers
- a screen records a bezel like a drive
- the page shows the swatch for the pair
- a screen with no photograph gets a monitor  
  Rather than the box every unrecognised type falls back to.
- the small label leads with the size and the tube  
  What identifies a monitor across a room.
- it reaches the printed label
- the type menu offers it

**Pages and discovery**

- the index lists what exists
- an item page titles itself by name  
  The title used to be the asset id alone, which told a search result nothing about the machine.
- an unnamed item does not repeat its id
- the sitemap lists every item
- the sitemap omits pages it does not want indexed
- robots points at the sitemap
- an item url redirects to the right kind
- a label renders as a pdf

**How big the drive is on its label**

- a drive says how big it is
- a drive with no capacity recorded just says what it is  
  Half the drives on file have no capacity against them; none of them should get a blank line held open for one.
- capacity worked out from the geometry counts too  
  A drive recorded by its cylinders/heads/sectors has its capacity derived rather than stated, and the label carries that just the same.
- other kinds of part are left alone  
  Only the types whose name does not say the thing you want off the label.
- a machine is left alone
- the full label still lists it among the specs
- the drive s own label still renders

**A label S code can actually be read**

- a code is never a micro qr  
  Left to itself segno reaches for a Micro QR whenever the data will fit in one, and most readers cannot decode those.
- the url on a label is a full size code too
- the code holds the url that resolves to either kind  
  /items/<tag> is what the scanner navigates to and what the printed code says, so it has to keep working for a machine and for a part alike.

**The capacity gets A line of its own**

- the capacity is the last line
- the longest name on file still leaves room  
  It takes three lines of its own; the capacity gets a fourth, and on a 51x19mm label all four fit without the type having to give.
- where the height does run short the type gives first  
  Squeezed, it shrinks the name to buy the capacity its line rather than dropping the line.
- nothing is held open when there is no capacity
- the capacity survives a name that cannot fit at all  
  Past the point where shrinking helps, the name is clipped and the capacity is kept -- on a drive it is the thing being looked for.
- a label with barely any room still says something  
  Rather than dividing by a line count of zero, or drawing off the label.
- the geometry gets a line under the capacity  
  An old BIOS wants cylinders/heads/sectors before it will talk to the drive, so it goes on the label with them -- prefixed, because three numbers with no word in front of them could be anything.
- the capacity outranks the geometry when only one fits  
  Squeezed past shrinking the type, the last line is the one to go.

**Where A figure is rounded and where it is not**

- the page says it the way a person would
- the form is given it to the kilobyte
- saving that form back untouched does not move the number  
  The corruption the split exists to prevent.
- the stored string is exact too  
  It is the wire format for the REST API and the MCP tools, and it is parsed back by the next write, so it holds the figure rather than a rounding.
- memory is said in megabytes where that is the word for it  
  Not only drives: a 2 MiB SIMM read '2048 KiB' on every page it appeared on.

**The brand on the page**

- the header carries the logo and the name
- a page with no photo shares as the site card  
  It used to share as bare text.
- a photographed item still shares its own photo  
  The card is the fallback, not a replacement: a photograph of the thing itself is a better preview than a logo.

**Leaving an item**

- a swipe across the page is left to the browser  
  A sideways swipe is how a phone goes back, and the page taking it over left no way to leave an item.

**Sorting the gallery**

- year reads machines and parts alike
- what is not recorded goes last
- machines lead the category order  
  Category sorts by the vocabulary's own order, not the label's spelling, and a computer is not one of the part types.
- the menu offers each of them

**History**

- creating an item is recorded
- a change is recorded field by field
- deleting an item takes its history with it

**The clock shows only when signed in**

- the history gives the minute to whoever can edit it
- a visitor gets the day alone
- a machine history is the same
- the gallery page publishes no timestamp  
  The recency sorts are done on the server now, so their keys are not in the page source at all -- where a timestamp would be published all the same, on show or not.
- recently updated is newest change first  
  Dates alone are all the sort keys a visitor gets, and the sort is stable, so the order the rows arrive in is what still settles a run of edits made on the same day.

**Photo lookup**

- the bare asset id is the primary
- numbered extras sort numerically not as text
- a named suffix comes after the numbered ones
- another asset is not picked up
- an asset whose id is a prefix of another  
  RH-0001 must not swallow RH-00019's photo, and the hyphen is what separates an id from a suffix.
- the index shows a photo it finds on disk

**Duplication**

- a duplicated part is not in the same machine
- a duplicated part is not mounted on the same host
- a duplicated part keeps what describes the model
- a duplicated part drops what belongs to the original
- a computer can be duplicated
- a duplicated computer has none of the original s parts
- a duplicated computer keeps its memory and drives
- a duplicated computer s memory survives editing it  
  The copy needs its own child rows, not just the rendered strings, or the first save would render them away.
- both sides record the duplication

**The code that puts A phone on the item**

- a machine page carries a code for its own url
- a part page carries one too  
  Not only machines: a card or a drive is photographed off the bench as often as the machine it came out of.
- the code lands on something that is really there  
  The fragment is the upload form's own id, and the code sits in the same column as that form -- a desktop being scanned from across the bench.
- the code rides in the photo column
- it is a standard symbol not a micro one  
  Same reason as the labels: most readers, the gallery's own scanner included, decode standard QR only.
- a visitor is not offered one  
  A code leading to a page with no upload button on it is a promise the site will not keep.
- a phone that arrives logged out is sent back to the item  
  Scanning is most of the way to the picture; being handed the gallery after logging in and told to find the thing in your hands again is not.

**Logging out stays where you are**

- it goes back to the page it was done from
- a search is part of where you were  
  The gallery with a search in the address is not the gallery.
- an edit form lands on the item it was editing  
  The form is behind the login, so going back to it would bounce straight to the login just left.
- anything else is the gallery
- the form carries the page it is on
- the way in carries it the same way

**Photographs on A create form**

- a machine is photographed as it is created
- a part is photographed as it is created
- several arrive together and the first is the primary
- a file that is not an image creates nothing at all  
  Checked before the machine is written rather than after.
- a drive folded into a machine photographs the machine  
  A floppy becomes a row on the machine rather than an asset of its own, so it has no tag of its own to file a photograph under: the machine it went into is the only place they can go.
- the form offers the picker and can carry a file
- an edit form does not offer it  
  The item already has a page, where a photograph uploads the moment it is picked; a second, slower way to do the same thing on the edit form would only be a way of doing it worse.
- the picker is not the one that uploads on selection  
  That script is bound by id to the item page's form.

**The icon set**

- the background stays transparent
- the apple icon is deliberately not  
  iOS composites transparency on black, so this one is flattened on white.
- each slot is the square it claims
- the logo keeps its own shape  
  The header and the photo watermark are not square slots, so they get the tight crop: letterboxing the mark would shrink it on the photo, and the header would carry a logo with air above and below it.
- the share card is opaque and the shape those slots want  
  Several of the sites that show a card composite a transparent PNG onto black, so this one brings its own background.
- the master is cropped to its artwork  
  No transparent margin left on the master, so every icon made from it uses the whole slot.

**Watermark**

- our own photo comes back marked
- the mark grows with the photo  
  It is a proportion of the short edge, not a fixed number of pixels, so it stays legible on a 5712px photo and unobtrusive on a small one.
- a reference photo is left alone  
  Someone else's picture of the same model is not ours to sign.
- the cache directory is not served
- the cache is keyed on the mark s parameters  
  A cached copy is otherwise only rebuilt when its source photo changes, so changing the size used to leave every existing watermark at the old one.
- the cache is keyed on the compositing too  
  Changing how the copy is made, rather than the numbers it is made with, also has to miss the old cache -- baking in the orientation did.

**A photo lying on its side**

- it arrives the way up it should be seen
- a crop keeps the region it was dragged over  
  The box arrives as fractions of the photo as displayed, so it has to land on the same way up that the serving path produced.
- a preview is told the size that will arrive  
  The og:image dimensions let a link preview lay the image out without fetching it, so they have to describe the copy that is actually served.

**Starting from an existing part**

- the form offers the makers already recorded
- the models already recorded are offered too
- a make and model pair is matchable with its asset id
- starting from a part fills in what describes the model
- the prefilled form creates rather than edits  
  The source must not be overwritten: the form posts to /parts/new.
- it says where the values came from
- nothing of the original object is offered  
  The boxes, specifically, and not the whole page.
- opening the prefilled form changes nothing
- the type follows the part it started from
- a stale link gives a blank form rather than an error
- it keeps the machine the part is being added to

**The numbers page**

- it is public
- it renders with nothing in the register  
  A fresh install is a real state, and several figures are ratios: the page must not divide by zero on day one.
- the headline counts everything
- the top maker is the one with most parts
- bars are scaled to the largest value
- memory totals come from the typed column
- the traffic report is still private
- until the first report is built the traffic page says so  
  In a page of the site's own, drawn in its chrome like any other.
- it is offered to search engines

**Following A figure to its items**

- every figure on the page leads somewhere real  
  A sweep of the whole page.
- a maker leads to that maker s parts
- a category leads to the parts in it
- the best equipped machine leads to the parts in it
- the disposed count shows the disposed items  
  The gallery hides disposed items unless asked; a page reached from the figure that counted them must not, or it contradicts the number clicked.
- the gallery itself still hides them
- an unknown view is a 404
- a view of a machine that is gone is a 404
- it is public like the figures it came from
- it is kept out of the search index  
  Filtered slices of the gallery are not pages worth indexing; the items in them already have their own.

**Every object has its portrait**

- the figure is on the page every visit  
  The tiles are eight drawn from a pool of dozens, so a figure in there is on the page perhaps a quarter of the time.
- it is not dealt into the shuffle as well  
  Promoted out, not copied out.
- the figure and the queue are the same answer  
  The whole point of the stage.
- what has gone is not waiting for a camera  
  A disposed item is a record of something that has left, and nobody can go and photograph it.
- a photograph of what happened is not a portrait  
  Six pictures of a recap say what happened to a machine.
- a photograph named for the side it shows still counts  
  RH-0001-back-left is the part's photograph the same way RH-0001-2 is, and the gallery has always thought so.
- a photograph in the wrong folder is nobody s portrait  
  A picture in parts/ is a picture of a part.
- a register that is all photographed says so  
  The end of the job is a state worth rendering, not a blank.
- an empty register claims nothing  
  "Every one of them has had its portrait taken" is true of nothing and reads as a boast on a fresh install.

**The catalogue page**

- every model in the catalogue is on it
- it says which of them are actually here  
  The other view of the catalogue: not what was made, but how much of it is on the shelf.
- a model nothing is filed as says nothing  
  Most of the catalogue is machines this collection has not got, which is the ordinary state and reads as a catalogue rather than as a gap.
- the count leads to the machines behind it  
  A board files as a model the same way a whole machine does, so both turn up here -- that is what the catalogue's board side is for.
- a model the catalogue never had is a 404
- it is public  
  The whole point of the page.
- the rest of the api is still not
- it is offered to search engines

**Search terms**

- words are separate terms
- case and spacing do not matter
- a quoted run is one term
- quoted and bare terms mix
- an empty query asks for nothing

**Searching every field**

- no query shows everything
- a word only in the notes
- a word only in the summary
- a word only in the history
- a word only in the specs
- every term must appear somewhere  
  The words may be in different fields -- maker in one, condition in another -- which is what makes it a search rather than a phrase match.
- a quoted phrase must be contiguous
- nothing matching says so
- it reports what it searched
- a match on a field the card does not show is still shown  
  The card says nothing about the notes, and the search found it there.
- searching is public

**The first few matches while you type**

- it offers the matches and says how many there are
- nothing is offered for nothing typed
- an asset tag typed in full comes first  
  Typing a tag off a label is aiming at one item, whatever else mentions it -- and other items do mention it, because a part records the machine it is installed in.
- a name that starts with it beats one that merely contains it
- a hit only in the history is offered but sorts below a named one
- a disposed item is offered last and says so
- each row carries what the list draws
- a part wears its own category and icon
- a floppy drive is not drawn as a hard disk  
  The gallery tells a floppy from a disc from a disk by its Kind spec; a list of ten under the search box has the same job and the same answer.
- suggesting is public
- it is not offered to crawlers

**The big photo view**

- each photo says where it lives  
  One toolbar in the overlay serves every photo, so each carries its own item and filename.
- the zoom is not shut inside the photo shape  
  A tall photo opens with a black band either side of it, and zooming in used to magnify within that same tall rectangle -- the band stayed black and most of the screen went unused.
- a mac trackpad is answered in both of the ways it is reported  
  A pinch on a trackpad reaches the page as ctrl+wheel in Chrome and in Firefox, and as Safari's own gesture events, which are non-standard and the only report Safari sends -- so both are listened for.
- a photograph on a phone is flicked away to close it  
  A photograph at its own size on a phone is not on a page you can leave, and the close button is a small target in a corner.
- a trip home cut short still puts the overlay away  
  The overlay closes by sending the photo back into its thumbnail, and while that is running the photo is uninterruptible -- which is the flag every way out of the big view checks before doing anything.
- the double click that comes back out of a zoom is heard  
  Double click to go in, double click to come back out -- except the way back out was never heard.
- a click on a zoomed photo is not a click on the black  
  The same pointer capture makes a click on a zoomed photo arrive looking exactly like a click on the backdrop, which is the one click that means close -- so a zoomed photo dismissed itself at a touch.
- the whole overlay takes the gesture not just the photo  
  On a phone most of what is on screen is the black around the photo, so a flick that starts there is still a flick -- and left to itself the phone scrolls the page underneath while the photo sits there doing nothing.
- the movement is dropped for anyone who asked for less of it  
  The glide, the spring at the edges and the eased zoom are all feel, and feel is exactly what a reader who has asked their system for less movement does not want.
- the editing tools are only for the logged in
- the old editor page opens the big view instead  
  It was its own page; keeping the link working means one crop implementation rather than two.
- rotating from the view returns to the same photo
- cropping from the view returns to the same photo
- a nonsense crop box is refused
- an edit is recorded in the history
- one mode of the toolbar at a time  
  crop swaps its button for an apply/cancel form using the hidden attribute, and author rules that set display outrank the browser's `[hidden] { display: none }` -- which showed every control at once whatever mode it was in, and later left the upload button on screen too.
- the row offers a delete  
  Beside crop and the rotates, so a photograph that turned out badly goes from where you are looking at it rather than from the column behind.
- it asks first  
  The one tool in the row that cannot be undone, so it is the one that asks -- the same question the column's own delete asks.
- it is only for the logged in
- it carries no next because there is nowhere to return to  
  Its neighbours come back to the same photograph still open.
- deleting from the view lands back on the item  
  Not on the photograph, which is the whole difference from a rotate.
- there is no separate button to open the view  
  The photo is the way in: a button beside it did nothing that clicking it does not.

**A photograph is never half written**

- a reader never sees a fragment  
  The regression itself, read where the bug was: on disk.
- nothing half written is left lying in the folder  
  The photograph is written beside itself first.
- the crop still actually crops  
  Writing it somewhere else first must not change what comes out.
- a copy is dated by what it was made from  
  A cached copy carries the mtime of the photograph it was made from, not the clock.

**Changing A parts type**

- the form can be built for another type
- looking does not change the record  
  Nothing is saved until the form is submitted.
- a type the register does not know is ignored  
  It would render the free-text box and then become the part's type on save, which is a way to file a SIMM as a gizmo by editing a URL.
- a power supply stays one  
  A type the form does not offer is a type the form quietly changes: the select has no option to match it, so the browser sends the first one and a Delta 300W becomes a motherboard on the next save.
- what the old type recorded comes across  
  The bug behind the question.
- a key both types ask about is left to the form  
  It is the answer somebody has just given to a question they were shown.
- an ordinary edit still carries only its attributes  
  Saving without retyping behaves exactly as it did.
- the menu asks before it throws away what you typed

**Deleting A history entry**

- one entry goes
- a folded run goes as the one line it reads as  
  A run of the same thing done in one sitting reads as a single line, so it has to delete as one: "deleted 3 photographs" that removed one of them and came back saying two would not be doing what it says.
- it cannot reach another items history  
  An id on its own would let one machine's history be deleted from another machine's page.
- nothing is written about the deleting  
  The rule an entry losing a photograph already follows: editing the record is not something that happened to the machine, and a history that logged its own editing would grow a line for every line it lost.
- the photographs on it go with it  
  A photograph hung on an entry means nothing without the entry, and the file behind it is the one thing here that cannot be rolled back.
- it is only for the logged in

**A page notices it has changed**

- the page carries the token it was built with
- a change moves it
- a photograph moves it too  
  The case this is really for: the phone adds a picture, the desktop is still showing the page without it.
- deleting or cropping a photograph moves it as well  
  Every edit to a photograph is a change to the record, and the phone is not the only place they happen.
- linking a file to it moves it  
  Linking a file writes no history -- a file is not one item's alone -- so the item's links are counted beside its history, and an open page notices a file arriving or leaving.
- reading the page does not move it  
  Or every page would reload itself for ever.
- an item that is gone still answers  
  A page whose item has been deleted asks this too.
- it is asked only of an item page  
  The gallery has no one item to ask about, so it is not given the script.
- it waits rather than reloading under your hands  
  A page that reloaded itself mid-crop or mid-sentence would be worse than one that is out of date.
- it only asks while it is being looked at

**A top bench score**

- it comes back typed
- a machine it has not been run on has no score  
  Not zero: a machine nobody has benchmarked has no score, and zero is a result -- the one a machine that could not finish the run would get.
- a score that is not a number is refused
- the form takes one and gives it back
- the form can take it back off
- the page shows it
- and says nothing about a machine that has no score
- the change is recorded in the history
- the box is marked for the script that hides it  
  TopBench is a DOS program, so the box is on screen for a PC and off it for a catalogue machine -- which the machine picker's script decides, since the model is chosen without reloading the page.
- a score survives the machine being filed as a catalogue one

**The parts and what they are made of**

- the specs are not a column of a table
- each part is one card  
  Everything about a part inside one border: the tag and the kind on the strip, the name under it, the specs beneath that.
- they are shown as labelled pairs below the part
- a part with nothing recorded gets no second line
- a card s mounted parts are listed the same way  
  One list, two places: a machine's parts and a card's mounted parts are the same thing and have to read alike.
- the board above them is drawn as one too  
  A section that said a board's specs a second way would be two designs for one thing, and the board has the longest set of them on the page.

**A history that reads as one sitting**

- ten deleted photos are one line
- one of a thing is still written as one
- the same thing a week later is its own line
- a long tidying session is still one line  
  Chained, not windowed from the first: twenty photographs deleted a couple of minutes apart is one sitting however long it ran.
- two different things are not folded together
- a message naming no single thing takes a count
- a note is never folded  
  A note is a person's own words about the machine and stands as written, however like the last one it reads.
- the record behind it is untouched  
  The page reads the history this way; it does not rewrite it.
- a parts history folds the same way

**Photographs on the history**

- a note and its photographs arrive together  
  One gesture: the sentence and the pictures of what it describes.
- several photographs go on the one entry
- a part carries them the same way
- it is not one of the item s own photographs  
  The whole reason for a folder of its own.
- the count of photographs in the register does not absorb it  
  A picture of a recap is not a picture of the machine, and the figure that says how many photographs the collection has means the second thing.
- photographs with no words are an entry of their own  
  A photograph of the thing is a thing said about it.
- it gets a line and a time of its own  
  Separate entries, so the log says when the photograph was taken rather than when the sentence above it happened to be written.
- neither half needs the other  
  Words alone, photographs alone, and both together in one gesture -- three entries, and the one with words keeps its photographs as its caption.
- nothing at all still writes nothing at all  
  An empty box and no photographs is somebody pressing the button by accident, not an entry about nothing.
- the last photograph off a photograph entry takes the entry  
  The photographs are what it said.
- a worded entry keeps its line when its photograph goes
- a file that is not an image writes no entry either  
  Checked before the entry is written, as a create form's are: a refused upload should not leave a note behind saying something was photographed.
- the page shows them under the line they belong to
- it hangs in the entry s own column and not the date s  
  A row across the entry, under whatever it says.
- a photograph has no delete of its own  
  One button a line, at the right, where a line of words has it.
- one can be hung on an entry already written  
  The swap the register logged last week, photographed when the lid next came off.
- a part s entry redirects back to the part
- an entry of another asset is not somewhere to put it  
  The id in the URL is checked against the entry's.
- removing one takes the row and the file
- a photograph on another entry is not this one s to delete
- the removal is not itself written into the history  
  An entry gaining or losing a photograph is an edit to the record, not something that happened to the machine.
- an entry carrying photographs is never folded  
  Folding rewrites several entries as one sentence.
- the api lists what an entry carries
- deleting the machine takes them off the disk  
  They go the way every other photograph of a deleted record goes: the rows first, because a file cannot be rolled back.
- deleting a part takes its own with it
- the confirmation page counts them among what goes  
  The page can only promise what the delete actually does, and the delete takes these off the disk too.
- an entry s photographs cannot be claimed by a longer id  
  Entry 12's photographs are 12.jpg and 12-2.jpg; entry 120's are 120.jpg.
- they are marked like any other photograph of the collection  
  The watermark is about where a photograph goes, not which panel of the site it was shown on.
- the note bar offers the picker

**Where the files sit**

- they come before the history  
  Files are part of what the item is -- the driver disk it needs, the manual for it.

**Every section is A panel**

- the machine page says where each section starts
- and so does a part page
- a section of cards is one panel and not a box each  
  The panel draws the box, so the cards in it give theirs up and keep their bands -- a border round each inside a border round all of them is what makes a page look busy.
- the specs of a part are their own panel

**Files read like the parts do**

- a file is a row with its name on it
- it says how big it is before you click it
- there is nothing on the row to type into

**Pages are not kept by browsers**

- a page is asked for every time
- but a stamped photograph is still kept for a year  
  The opposite rule, on purpose: those URLs carry the version in them, so they can never go stale and never need asking about.

**Photographs are served at the size asked**

- a width is smaller than the original
- the same copy is served the second time
- a width nobody asked for is not made  
  The width comes out of a URL, so a stranger could otherwise fill the disk with nine hundred copies of one photograph.
- a photograph smaller than the width is served as it is
- a stamped url may be kept and an unstamped one may not  
  ?v= names which version of the photograph the URL wants, so it can never go stale and can be cached for a year.
- the gallery asks for card sized copies and keeps the original
- the static files may be kept when the url says which version

**A serial that was never recorded**

- an unrecorded serial reads back blank
- listing survives a machine with no serial
- listing survives a part with no serial
- a null from an older database still reads as blank  
  The belt to 0034's braces, and not reachable end-to-end once the column is NOT NULL -- which is the point.


## Architecture

*test_architecture.py — 2 behaviours*

- the map lists every module and no others  
  A map that has quietly stopped matching the code is worse than none: it is read by whoever knows the code least.
- the behaviour catalogue is the one the suite would write  
  The catalogue is generated, so the only way it can be wrong is by being stale.


## Attach single item jobs

*test_attach_single_item_jobs.py — 6 behaviours*

- a single item projects loose jobs are picked
- a project about two things is left alone  
  Which of them is 'strip and clean' about?
- a job that already names something is left alone  
  So a choice made by hand survives, and a second run changes nothing.
- a project with no items is left alone  
  A project need own nothing -- the idea comes before the hardware.
- a project with no loose jobs is left alone
- only the loose ones are taken from a mixed project


## Autocomplete

*test_autocomplete.py — 16 behaviours*


**What is offered**

- an answer already given is offered
- the commonest comes first  
  A datalist is offered in the order it is written, and the answer given twenty times is the likelier one.
- the same answer typed two ways is one answer  
  Case and stray spaces are how one answer becomes two.
- the minority spelling does not win by being stored first  
  The one the database would have picked.
- nothing is offered for a field left blank
- machines and parts share one list  
  A job lot arrives as a machine and a box of cards together, and that is one provenance however many records it becomes.

**The forms offer them**

- the machine form offers a source
- the part form offers the same sources
- a machine is offered the makes it knows  
  Parts had this and machines did not, though a Compaq is a Compaq whether it is the box or the board out of it.
- a part is offered a make only a machine has used
- a machines model list is machines only  
  A list of every card and drive model as well would bury "PC1512" among a thousand answers to a different question.
- the three a machine is asked and a part is not
- an edit form offers them as well  
  The same boxes, and the same drift: an edit is where a spelling gets changed into a second one.

**Elsewhere**

- a project offers who things were bought from
- the files panel offers what files have been called
- a visitor is offered nothing  
  The pick lists are on the forms, and the forms are behind the login -- so a public page cannot leak the list of everybody the collection has ever bought from.


## Backup roundtrip

*test_backup_roundtrip.py — 1 behaviours*

- dump and restore roundtrip


## Barcode labels

*test_barcode_labels.py — 31 behaviours*


**The table**

- it is the standard one  
  Held to ReportLab's own, which is a second implementation written by somebody else from the same specification.
- the browsers reader carries the same table
- a tag is the symbols it should be  
  Start B, the seven characters, the checksum, the stop.

**The reader reads what A scanner would**

- a start a character and its check with no stop is not a barcode
- the same with its stop is read
- nor is one with no quiet zone before it

**The codes setting**

- each label has it on the labels tab with four answers
- qr is the default
- the default label has a qr code and no barcode
- code 128 puts the tag in bars and no qr code
- both puts both on the label
- on the tape both is the barcode alone  
  The 51x19mm tape is too short for both at sizes worth scanning: with the bars as wide as they need, a QR code would be under 12mm beside them.
- a label with room for both carries both
- the full label follows it too
- every bar is a whole number of dots  
  For the reason the QR code's squares are: a bar a dot wider than its neighbour is a different bar to a scanner.
- in the pdf too a bar is a whole number of the printers dots  
  A PDF bar scaled to whatever the box left is 3.8 of the DYMO's dots, which it prints as three or four depending on where the bar falls.
- no bar is narrower than a quarter of a millimetre
- across the tape a bar is four of the dymos dots  
  The white a scanner needs either side of the bars stands in the margin at the tape's ends, which prints nothing, and the bars get the room it saves.
- the bars themselves keep out of the tapes end margin
- nothing is printed under the bars  
  The tag is already the largest line on an item's label, so under the bars it was the same seven characters again, in room the bars could use.
- no word reaches down into the bars  
  The words stand above the bars: the whole of each line, not its baseline.

**A locations label**

- set up for boxes it carries the name large its path and its tag  
  With every code: under the bars was the one place a location's label had its tag in words when there was a barcode, and nothing is printed there now.
- the word up the end says location
- the small one is the default

**Labels for everything inside**

- one to a page for a label printer  
  The shelf's own, the box's, and the twenty-one things.
- or on a4 sheets three across and seven down

**The type setting**

- it is on the labels tab with the label face first
- the label face is audiowide
- as the look is the looks interface face
- a monospaced look sets the label monospaced

**The print queue**

- a location can be sent to a printer somewhere else


## Branding

*test_branding.py — 8 behaviours*


**Choosing the artwork**

- the shipped one is used when there is no other
- an installations own wins
- overriding one leaves the rest shipped  
  The point of resolving name by name rather than directory by directory: replacing the header logo does not mean supplying every icon size.

**Serving it**

- a static file falls through to what ships
- a static file is replaced by the installations own
- the favicon is replaced too  
  Asked for at the domain root by browsers that never read the markup, so it is a route of its own rather than part of the static mount -- and it has to obey the same rule, or the tab keeps somebody else's mark.
- and the home screen icon
- nothing outside the two directories is reachable  
  The branding directory goes in front of the shipped one in the static mount's own search list, so the traversal checks are the ones it already makes -- this says so out loud, because a directory that can be written to from outside the image sitting in the serving path is worth a test.


## Content security policy

*test_content_security_policy.py — 13 behaviours*

- every response carries the policy  
  Including the ones nobody thinks of as pages.
- a response the gate makes itself carries it too  
  The middleware is registered last, so it wraps the auth gate rather than sitting inside it.
- the policy is the one recorded  
  ADR-0021 states the directives; this is that statement as an assertion.
- a pdf shown in the browser carries a policy of its own  
  The one response that says its own (ADR-0030).
- the traffic report carries a policy of its own  
  The second response that says its own (ADR-0033).
- the traffic report runs in a sandbox of its own  
  Its scripts are GoAccess's and the strings they draw are strangers', on an administrator's page.
- every page is sent the site policy  
  Two responses say a policy of their own -- a PDF shown in the browser and GoAccess's report -- and no page does, so the report's `'unsafe-eval'` is on the report and nowhere else.
- the directives that do not fall back are stated  
  `form-action`, `frame-ancestors` and `base-uri` ignore `default-src`.
- no page carries a script the policy would block  
  A <script> with no `src` is code in the page, which is what the policy is for.
- no page carries an inline event handler  
  `onclick="..."` is script in an attribute, and the policy blocks it as surely as a script tag.
- no link runs script instead of going somewhere  
  `href="javascript:history.back()"` is a control that does nothing at all under the policy, and says nothing about it.
- nothing is loaded from another origin  
  Every directive is `'self'`, which is a description and not a wish: the photographs are served from the images volume, reference pictures are fetched into it server-side rather than hot-linked, and the QR decoder is vendored.
- no page carries a style attribute  
  The policy allows none (ADR-0022), so one written into a template would not be applied -- silent in the browser and easy to miss in review, because the markup looks right and the page merely comes out wrong.


## Dependency names

*test_dependency_names.py — 1 behaviours*

- every dependency is named as pypi normalises it  
  That is the name Dependabot looks for, and a line it cannot find is a pin it never moves.


## Deployment

*test_deployment.py — 24 behaviours*


**The api trusts its proxy**

- the proxy headers are read
- they are read from the proxy rather than from localhost
- the schema is brought up before the app serves  
  The other half of the entrypoint, and the reason a deploy needs no migration step of its own.

**The app does not run as root**

- the image ends as appuser
- the app owns where it writes and not its own code  
  The data directories are chowned by name, never /app as a whole: code the app can rewrite is code a compromise can rewrite.
- an older install gets its volumes back before the app starts  
  An install from before this has root-owned volumes.
- the fix reaches the two volumes and nothing else  
  It runs as root, so what it may touch is spelled out and kept small.
- it looks before it changes anything  
  A chown -R over every photograph on every start would be slow on a large collection and would churn the backup's view of what changed.

**The mcp server does not run as root**

- the image ends as a user that is not root
- the user has a fixed uid  
  A fixed uid means the same thing from one build to the next, as api's does.
- it owns none of its own code  
  It writes nothing, so nothing in the image is given to it.

**A build sends only what it needs**

- every build context has a dockerignore
- a small context sends only what its image copies  
  Each names what it sends, rather than what it leaves out, because what lands beside it is not known.

**The development override**

- it goes through the entrypoint  
  So a development run migrates first and reads the proxy headers exactly as production does, rather than carrying its own copy of the uvicorn line that drifts from the real one.
- it watches the code and not the photographs  
  uvicorn watches its whole working directory unless told otherwise, and the photograph volume is inside it: every upload would restart the server.

**Every setting reaches the container**

- every documented variable is passed to a service

**The traffic report is written by one release**

- the image is pinned to a release

**The database is one minor release**

- the image is pinned to a minor release
- ci runs the suite on the same one

**The site offers only what it serves**

- http3 is not offered
- http3 is offered only where its port is published  
  The fault itself was an offer nothing answered.
- a browser is told to forget an offer made before  
  A browser keeps an offer for as long as it was told to, a month here, and `clear` is how it is told to drop it sooner.
- a deploy reloads caddy after the stack is up  
  The Caddyfile is mounted rather than built in, so a change to it reaches nothing until Caddy reads it again, and `up` does not make it.
- the reload reads the caddyfile that is there now  
  Through its directory, not as a file of its own.


## Downloading the photographs

*test_downloading_the_photographs.py — 14 behaviours*

- an administrator gets the photographs in a zip named for the tag
- the photographs are the files the register keeps without the watermark
- a crop or a rotation made on the site is in them
- each keeps its name so the default photo is named for the tag alone
- reference images are left out
- the history photographs are in a folder named for the day of their entry
- the photographs go uncompressed since a jpeg would not get smaller
- nothing in between keeps a copy
- an administrator has download all in the photographs panel
- an item with no photographs has no button
- an item with only reference images has no button
- an item photographed only in its history has one too
- a visitor is not shown the button and is sent to log in
- a viewer is not shown the button and is refused


## Drivedb

*test_drivedb.py — 47 behaviours*


**Parsing real values**

- a segment reads as recorded
- semicolons separate drives
- a stray semicolon does not make an empty drive
- three drives of different kinds

**Inference**

- a floppy size implies a floppy  
  '2 x 5.25" 360K' names no kind, but nothing else comes in 360K.
- an emulator is a gotek even beside the word floppy
- a card capacity implies nothing  
  A bare '4GB' could be SD or CF, so neither is asserted.
- unrecognised words become the model
- descriptive noise is dropped
- form factors are written several ways
- sizes canonicalise

**Rendering**

- a count of one is not written
- a count is written when there is more than one
- the model leads
- drives are joined with semicolons
- a note comes last
- rendering a parse is stable

**The bezel**

- both are read from what was typed
- a two word shade is one shade  
  'off-white' is not 'white' with a stray word, and 'light grey' is not 'grey' after one -- either mistake would leave half of it in the model.
- a two word level is one level
- the looser words land on a label
- browning is a level not a shade  
  'brown' describes what has happened to a bezel, not what it was made in -- there is no brown in the shade list to mistake it for.
- every label answers to itself
- a bezel alone is a drive worth recording  
  Half a drive is still a drive: the bezel is beige even if nobody has written down what kind it is yet.
- neither is taken from inside a word
- it renders in brackets at the end
- either alone renders too
- a count still leads
- rendering a bezel reads back the same  
  The string is a cache of the rows, so it has to parse back into them -- a bezel that renders one way and reads another would drift on every save.

**Optical drives**

- the ways a medium is written
- every medium answers to itself
- a medium makes it an optical drive  
  Nothing but an optical drive takes a CD-RW, so the kind need not be said as well -- and the word "cd" the kind list knows has been taken out of the text by the medium on its way past.
- a medium is one designation not a kind and a stray word
- a model that begins with one keeps it  
  A drive modelled "CD-120" is an optical drive, but those two letters are its model's -- taking them would leave a bare "120" behind.
- the ways a rating is written
- every rating answers to itself
- a lone rating is the speed not a count  
  The one "N×" beside a medium is what the drive is being described by -- a 2× CD-ROM is a real drive, and two of them is not what someone writing "2x CD-ROM" means.
- a writers three figures are one rating  
  What it writes, rewrites and reads.
- a bay standing after a rating is not another figure
- a count of unrated drives is written without the mark  
  Which is how render() writes it, so that it reads back as a count.
- a rating is only read where a drive could have one  
  '2 x 5.25" 360K' is two floppies, and always was: nothing but an optical drive is rated in ×, so nothing else goes looking for one.
- a rating is not taken from inside a word  
  A model number ending in a digit beside an x is not a speed.
- it renders as it is said out loud
- the model still leads and the bezel still trails
- rendering reads back the same  
  The string is a cache of the rows, so it has to parse back into them.

**Empties**

- nothing in nothing out
- a segment of punctuation yields no drive


## Edit forms

*test_edit_forms.py — 22 behaviours*


**The layout**

- every form is on the v2 components
- the machine form is in its sections
- photographs are only a section on a new machine
- there is one heading
- editing a machine the heading names it and its tag
- editing a part the heading names it and its tag
- a new form says what it makes

**Hints**

- a line under a field is tied to it
- a field with nothing to explain carries no description
- the project forms explanations are tied too

**The action bar**

- save and cancel close the form
- cancel on a new form goes back to the list
- cancel when editing goes back to the thing
- cancel on a part being added to a machine goes back to the machine
- cancel on a part being added to a card goes back to the card

**Drives and bezels**

- the drives table scrolls in its own box
- nothing recorded is one hatched swatch
- a yellowing with no shade is one swatch of pale plastic
- a chosen shade is a ladder with its stage outlined
- the ladder is decoration beside the words
- the colour chart is shades down and stages across
- the chart keeps what each shade and stage looks like


## Enrich ssrf

*test_enrich_ssrf.py — 2 behaviours*

- blocks internal and non http
- allows public http


## Entry

*test_entry.py — 72 behaviours*


**Amounts**

- to kb
- to kb refuses what it cannot read
- fmt kb

**Which unit A figure is said in**

- a figure that can be said exactly is said that way everywhere  
  No split to make here: the same words serve the page and the form.
- a whole number of megabytes stays in megabytes  
  2096128 KiB is the 2047 MiB BIOS limit, and calling it '2 GiB' would lose the one thing about it worth knowing.
- a figure that cannot is rounded only where it is read  
  Rounding cannot be undone, so it is offered to a page and a label and withheld from the form and the specs string, which are parsed back.
- rounding never reaches for scientific notation  
  Three significant figures via '%g' would render 1000 as '1e+03'.
- under a megabyte stays in kilobytes
- nothing is nothing rather than zero  
  A machine with no memory recorded has no memory string, not '0 KiB'.
- memory spec amounts normalise to kb

**Bezel swatches**

- a shade on its own is its own hex
- nothing recorded draws nothing
- yellowing darkens and warms the shade  
  Each step has to move the same way, or the ladder would not read as one.
- the same level reads differently on a different shade
- uneven yellowing is drawn as two tones  
  One shade in two states is the only honest way to draw a patchy bezel.
- yellowing with no shade recorded still draws  
  An unrestored find often shows only how yellow it is; it is drawn on some pale plastic, which is what almost every yellowed bezel started as.
- the swatch map covers every pair
- every entry carries what the chart needs
- no shade is also a yellowing level  
  They are separate fields; a word that meant both would make a typed drive ambiguous.

**Installed ram**

- modules render with a total
- module totals add up across types
- parity chips of a different type are not capacity  
  An Amstrad PC1640 carries 4x 4464 for data with 2x 4164 alongside for their parity.
- a bank is made of chips of the same depth  
  64K-deep and 256K-deep chips cannot share a bank, so they are counted as separate ones: 18 bits at each depth is 16 data bits at each.
- two wide chips make one byte wide bank
- a bank without parity is all data
- the ninth chip adds no capacity
- no chips is no capacity
- nine by one chips are eight of data plus parity  
  A byte-wide bank of x1 chips is 8 data chips plus a 9th for parity, so nine 32KiB chips are 256 KiB usable, not 288.
- eight chips are a plain bank
- eighteen chips are two parity banks
- a wide chip can carry parity too  
  The old rule only looked for parity among ×1 chips, so nine ×4 chips counted as 1152 KiB -- 36 data bits, four and a half bytes wide, which no byte-organised machine is.
- a bare total renders when there is no breakdown
- a breakdown hides the bare total
- a note is appended not swallowed
- empty everywhere renders empty
- zero counts are ignored

**Ports and slots**

- port letter codes expand
- an already expanded list is left alone
- a port list parses back into counts
- slot shorthand expands
- slot shorthand is order independent
- an unknown slot token is ignored
- counts render without a one

**Spec strings**

- parse specs splits on pipes and colons
- a keyless chunk keeps an empty key
- merge spec replaces a key in place
- merge spec appends a new key
- build specs drops blanks

**Names**

- deshout lowers shouted words
- deshout leaves known acronyms
- deshout leaves short words
- display name prefers an explicit name
- display name falls back to maker and model
- display name falls back to the asset id
- every vocabulary type has a written label  
  These three were missing, so type_label fell back to .title() and gave back "Psu".
- an unknown type still gets something readable

**What each kind of drive is asked**

- each kind is asked what the chart says
- every kind in the menu is in the table  
  A kind the table says nothing about would arrive with no fields at all.
- a shared question offers each kind its own answers
- only the interface is required  
  Everything else may honestly be unknown on a drive still in its box.
- a floppy is asked a designation and never a measured capacity  
  720K is what the disk is called; it is 737 KiB only by convention, and normalising it would put a number on the label nobody uses.

**Links in what people wrote**

- what becomes a link
- what does not
- where the url stops and the sentence carries on
- the rest of the sentence is kept
- a link opens in a tab of its own and an address does not
- the lines a note was typed in are left alone
- nothing out of a text box arrives as markup
- an address under other words follows the same list
- the words an address sits under are escaped
- a url cannot break out of its own href
- what is not a string at all  
  The details tables hand this whole rows at a time -- a year, a date, the None of a column nobody filled in.


## Error pages

*test_error_pages.py — 21 behaviours*

- a missing page is a page
- a missing page arrives in the site chrome  
  The search box above it is the way on from a dead end, so the page is the site's and not a bare sheet of its own.
- a missing page says what happened and offers the gallery
- an asset tag nothing is filed under gets the same page  
  The label way in: RH-9999 is somebody else's tag, or a typo of yours.
- a page that is not open says so
- a fault at this end says so
- a fault says nothing about itself  
  What went wrong goes to the log.
- a fault page carries the content policy  
  The 500 is answered outside the middleware that sends the policy -- the exception has passed it by the time it is caught -- so the page sends its own.
- an error page is not offered to a search engine
- the json api answers an error as it always has  
  Asked for in a browser or by a script alike: /api is a program's surface.
- a client that did not ask for html keeps the json
- a fault outside a page is the plain answer it was
- an address a button uses goes to the buttons page  
  Rotate posts to /parts/<tag>/photo-rotate, and a browser's address bar can offer that back later, or a link to it be copied and opened (MANUAL section 2).
- a program that opens a buttons address is still refused

**Error pages are drawn off the event loop**

- a missing page
- a page that is not open
- a refusal the gate makes itself  
  A viewer at an administrator's page is answered by the gate, before any route, and the gate is async too.
- a fault at this end

**A fault page asks the database nothing**

- its rail leaves out the figures
- nothing in its rail asks the database  
  Recent included: the fixture's reader is the owner, who is shown it.
- a missing page keeps its figures  
  A 404 is no sign of a database in trouble.


## Every item on one page

*test_every_item_on_one_page.py — 16 behaviours*


**The list**

- it lists every computer and every part
- it is in alphabetical order of name  
  Whatever the case a name was typed in.
- each line is the tag the name and the kind
- the tag and the name both lead to the item s page
- a disposed item is listed and says so
- there are no pages to turn  
  However many pages the gallery would spread them across.
- it names no project and no location  
  The register's one pool of tags holds both, and each has rules of its own about who is told it exists: a private project, Show locations.
- the gallery leads to it

**Who may read it**

- a visitor may
- a site closed to visitors keeps it behind the login

**The way in for search engines**

- it is named in the sitemap
- it lists every item the sitemap names  
  The two lists of what a crawler may read are one list.
- it is the same on every visit
- it is its own canonical
- a crawler is let in to it and to everything on it
- a crawler is asked to leave the shuffle alone  
  Every link the gallery makes back into itself carries the hand, and that is what robots.txt names.


## File public switch

*test_file_public_switch.py — 18 behaviours*


**On every list**

- each row carries public
- pressed while the file is published and not otherwise
- its name starts with its word and says which file  
  A list of them is a list of buttons all called the same thing otherwise; and the words on show begin the name, so speaking them finds it.
- it follows button text
- the owner is given the switch in place of the private mark
- it is the only form on a row  
  Everything else done to a file is still done on its own page (ADR-0028).

**Pressing it**

- it publishes a private file and takes a public one back
- without script it comes back to the same row
- the list it comes back to keeps its filter
- on a tabbed item page it comes back to the files tab
- an items list comes back without a one off message  
  An item page's address can carry an answer to the last thing sent; the switch comes back to the page and its tab, as every form on it does, and not to that answer again.
- with script it answers in place  
  The list does not move: the script asks for the answer rather than a page.
- the script sends it and turns the button  
  What no rendered page can show, read off the script the page links.
- taking it back hides it from a visitor at once  
  ADR-0009 unchanged: an unpublished file is not found at its address.

**Nobody else has it**

- a viewer sees private and no switch
- a visitor sees neither
- a visitor cannot press one
- the decision is written down


## Files

*test_files.py — 134 behaviours*


**Linking one**

- an upload is linked to the item it started on
- and to nothing else  
  Another card of the same model is not offered it by being one: that is the difference between a link and the model links it replaced.
- one file can be linked to several things and is on each page
- renaming an item or correcting its model moves nothing  
  A link names an asset tag, and a tag never changes.

**The other units of the model**

- the upload box offers them
- ticking it links the file to them as well
- left alone it links the file to this one
- a unit that has been disposed of is not counted
- case and spacing make no difference
- a machine the catalogue names is the model however it was typed
- the tick is the models and nothing else  
  Which units it means is worked out when the upload arrives, not read from the form: a list of ids posted from a page would be a way to link a file to anything at all.
- a card with no other units is not offered a tick

**When another of the same model arrives**

- a new unit is offered its siblings files
- a file it already has is not offered
- nothing reaches it until it is linked
- a visitor is not shown the offer

**A files page**

- it says what the file is and what it is for
- the note is changed there
- it is linked to one more by asset tag
- a tag not in the register is refused with a line saying so
- a project can have it too
- unlinking takes it off and keeps the file
- a file linked to nothing is unlinked and found under that name
- delete removes it and every link
- a visitor sees a published files page without the controls
- its one heading is the filename  
  Every page leads with one h1, and a file's page with the name the file was uploaded as.
- a visitor is told an unpublished files page is not there

**The files page**

- it is headed files in its one h1
- it lists every file newest first with what it is linked to
- nothing on a row changes anything but public  
  A row used to carry six forms.
- a row opens the files page and its button downloads it
- units of one model are one chip and all of them on its page
- it can be narrowed to one kind
- a kind is offered only when there is another to tell it from
- unlinked and private are the owners alone
- the search finds a file by its name its note or what it is linked to
- the list shows the owner which are private  
  By the Public switch, not pressed, rather than by a mark (ADR-0042).

**What kind of file it is**

- it is read from the end of its name
- a floppy image says which floppy it is
- the other names for a raw image are read the same way
- an image of any other size is a floppy under 3 mib and a hard disk over
- an amiga disk is 880k
- a bin is a rom under 4 mib and a cd image over
- a rom a survey copied is named for where it was read from  
  The first three digits of its segment as the extension, as tinydiag names the copies it makes, in either case.
- the name of one runs from c00 to ff8 and ends in 0 or 8  
  A ROM starts on a 2K boundary between C000 and the top of the first megabyte, so a dBASE table is not taken for one.
- it is no bigger than the room from there to the top of the first megabyte  
  64 KiB for a .F00, 128 KiB for a .E00 and 256 KiB for a .C00.
- the list draws each file as its kind with its extension
- the kind decides nothing about who sees it
- a size is said the way it would be said

**Who can see A file**

- a new upload is not public
- ticking public as it is uploaded publishes it
- ticking the box on its page publishes it
- unticking it takes it back everywhere
- an unpublished file is missing rather than forbidden  
  404 and not 401: there is no account a visitor could log in to, so an invitation to authenticate would say only that the file is there.
- the owner is shown both
- only the owner may publish
- an unpublished file is not cached anywhere
- the wire format says which
- a visitor is never told a file is linked to a private project

**Reading A pdf**

- a pdf is shown in the browser rather than saved
- its page offers view before download
- and anything else is only downloaded
- its row views it and any other row downloads
- a file called a pdf that is not one is downloaded instead  
  A file is whatever somebody uploaded, and an HTML page shown by the browser would run as this site.
- nor is a real pdf under another name
- a visitor is told an unpublished pdf is not there
- it is kept as its download is

**Reading A text file**

- a markdown file is a page of the register  
  Under the banner, in the site's stylesheet, rather than handed to the browser as a file.
- under the site s own content policy  
  The page is the site's, so it is sent the site's policy and not the PDF's: a text file is never a document of its own.
- its headings lists tables quotes code and rules are set as the site sets them
- the file s name heads the page and its own headings sit under it  
  One heading for the page, which is the file; the file's sections are in it.
- a link to a heading further down goes there
- a table says which way it runs and aligns without a style  
  Every `<th>` the register draws carries scope (accessibility-standards), and the content policy refuses a style attribute (ADR-0022), which is how the parser would have aligned a column.
- view comes before download on its page and on its row
- the page offers the download and the file s own page
- a plain text file is shown as it was typed  
  Line for line and space for space, in the fixed-width face, in a box that scrolls rather than wraps: a table of jumpers is laid out by its spaces.
- these are read as text
- a driver ending sys is not  
  CONFIG.SYS is text by its whole name; HIMEM.SYS is a driver.
- addresses in a plain text file can be followed
- a file that is not utf8 is read as dos text  
  Code page 437: the box drawing and the accents of a readme off a driver disk come out as they did on its screen.
- a file that draws boxes is set in a face that has them  
  The register's fixed-width face has no box drawing, so a box drawn in it would take its lines from whatever face the browser finds and its letters from this one -- Consolas is narrower, and the corners miss.
- and so is a block of code in markdown that draws them
- utf8 is read as utf8 and its mark is dropped
- the end of file mark and other controls are not shown
- html in markdown is shown and not obeyed
- nor is html in a plain text file
- a picture is shown as its description  
  Nothing is fetched from anywhere else, and a picture in the file's folder is not in the register.
- a link to a file beside it is shown as its words
- a link to another site opens in a new tab
- a link that would run script is not a link
- a heading cannot take an id the page already has  
  A README with a section called Main: the skip link lands on `main`.
- a file over 1 mib is downloaded rather than shown
- but 1 mib itself is shown
- a file named as text that is not is downloaded instead  
  The zero bytes a program has: a name is what the uploader chose.
- a visitor is told an unpublished text file is not there
- a visitor reads a published one
- an unpublished one is not kept  
  As its download is not.

**The text in A rom**

- a rom images page shows the words in it
- a rom image ends rom or is a bin under 4 mib
- so is a rom a survey copied named for where it was read from
- a short run or one with hardly a letter in it is left out  
  Six readable characters at the least, and four letters among them.
- each line once in the order it comes
- a gap of several spaces is closed up to one
- a line is cut at 160 characters
- the panel stops at 300 lines
- a rom with no words in it says so
- a rom saved as hex has no panel  
  It is text already, written as the digits of its bytes.
- a bin of 4 mib is a cd image and has no panel
- a rom over 4 mib has no panel
- a file that is not a rom has no panel
- what a rom says is shown as words and never obeyed
- a visitor reads the text of a published rom
- a visitor is shown neither until the file is published
- an unpublished files page is not kept  
  A ROM's page shows what is in it, so an unpublished file's page is kept no more than its download is.

**New files are public**

- it is off so the box starts unticked
- on the box starts ticked
- but never on a private projects page
- the upload sends what the box says

**The button text**

- the file pages follow the button text setting
- so does the files panel on an item s page

**Projects have files**

- an upload on a project is linked to it
- a project is offered no other units
- deleting a project takes its links and not its files

**Deleting an item**

- deleting an item takes the link and not the bytes  
  Unlinked is a state, not a reason to bin something (ADR-0006).

**The bytes**

- what was uploaded comes back byte for byte
- it is handed over as a download and never as a page  
  An upload is whatever somebody sent, and some of what people send is HTML.
- the name it was sent under is never a path  
  The one part of an upload chosen entirely by whoever sent it.
- two files of the same name do not land on each other
- an empty upload is not a file
- one over the limit is refused and leaves nothing behind
- an upload with nothing to be linked to is kept unlinked  
  Nothing is lost for want of a page to have started on: the file is kept, and the files page lists it as unlinked.

**Who may do what**

- a visitor may download but not change anything
- a visitor is not shown the upload box

**The api**

- it lists each file with what it is linked to


## First run

*test_first_run.py — 30 behaviours*


**A new installation**

- every page opens on set up
- nothing can be written before it
- the api says the site is not set up
- the health check answers before it
- the setup page is drawn with its stylesheet
- set up asks for the code a username and the password twice

**The setup code**

- it is written to the log at startup
- it is three groups of four
- a new one is written every start
- capitals and dashes do not matter
- a wrong code is refused
- wrong codes count against the login limit

**Setting up**

- it makes an administrator and signs them in
- the two passwords must agree
- a short password is refused
- the username is kept when the form comes back
- it is gone once there is an account
- it is gone on a site that already has accounts
- a viewer alone does not set a site up  
  A viewer made from the command line on a new install is an account, and one that can change nothing: the site is still waiting for somebody to run it.
- an administrator made from the command line does

**Upgrading from the single login**

- the old pair becomes the first administrator
- it says so
- set up is skipped
- it is read only when there are no accounts
- a reminder is logged while the pair is still set
- a username the accounts cannot hold opens on set up instead

**What the log says**

- a site with accounts and nothing left over says nothing
- no accounts is a warning
- rhdb open is said to do nothing
- nothing logged carries a password


## For sale

*test_for_sale.py — 20 behaviours*


**Flagging an item**

- an item starts unflagged  
  A fresh install has never thought about selling anything.
- might sell sets it and in the collection takes it back
- it comes back to the item
- flagging something that is not there is a 404

**The shortlist**

- it lists what is flagged and nothing else
- it holds machines and parts together
- an empty shortlist says so rather than erroring
- it is kept out of the index  
  A private page is not one a crawler should be told about, and the card a link to it previews as is the site's own -- there is nothing to advertise.

**Nobody else sees it**

- the shortlist asks a visitor to log in
- a visitor cannot flag one
- the item page shows a visitor neither control nor marker
- a visitors search does not match on it  
  The one that would have gone unnoticed.
- the owners search does match on it  
  The other direction, so the fix is a rule about who is asking rather than a column quietly dropped from the search for everybody.
- the flag is not in the json api  
  It is set where the decision is made, so nothing carries it to a caller -- which also leaves the pinned contract (ADR-0010) alone.
- the gallery card does not carry it  
  The cards hold a condensed blob for the type-ahead filter.

**The named set rather than A habit**

- the haystack leaves out every owner only column for a visitor
- for sale is in the set
- an unflagged item reads identically for both  
  The owner-only columns are blanked, not dropped, so who is asking changes what the haystack says and never how many fields it has.

**It survives the rest of the site**

- disposing a flagged item takes it off the shortlist  
  One status or the other (MANUAL section 16): something that has gone is not something you might sell.
- the decision is written down


## Form sections

*test_form_sections.py — 7 behaviours*

- the form lists its sections at the top
- each entry is a link to its section
- without script every section shows
- a section with something to fix is marked in the list
- a part s own section is marked too
- every link in the summary lands on a box that can take the focus
- an entry is a thumb s height on a touch screen


## Gallery pages

*test_gallery_pages.py — 39 behaviours*


**Pages**

- a page holds 48 cards
- more than a page draws the pager
- one page draws no pager
- the pages together hold every item once
- a page past the end shows the last
- a page that is not a number is the first
- the figures count everything not just the page
- the pager carries the whole view
- a browse page keeps its own view through the pager

**The toolbar**

- it is a form that submits with get
- apply is there for a browser running no script
- the view in the link is the view the menus show
- a search is kept when the menus change
- a browse view keeps its figure when the menus change
- the shortlist submits to itself

**Filters**

- a category keeps to its kind
- a category the page does not offer is ignored
- disposed items are hidden on the gallery by default
- the box shows them
- a submitted form without the box hides them on a browse page
- held back items are counted as a fraction
- nothing held back says nothing
- no match says so

**Sorts**

- name is a to z ignoring case
- recently updated puts photographs first
- recently updated is newest first and keeps the order of a tie
- undated items go last both ways round
- maker is a to z with the name settling a tie
- category follows the catalogue order
- asset number
- random puts photographs first
- the same deal is the same shuffle
- a different deal is a different shuffle
- filtering keeps each item where the hand put it

**The deal**

- arriving on random deals a hand and the pager carries it
- the hand is kept when the menus change
- another sort carries no hand

**The sort cookie**

- a link with no sort opens in the one last chosen
- the link outranks the cookie


## Gallery table

*test_gallery_table.py — 12 behaviours*

- the switch offers tiles and a table as links carrying the view
- the table holds the same items in the same order
- a table page holds a hundred rows
- a row leads to the item by its tag and its name
- a row s picture is decoration beside its name
- a disposed item says so in its row
- where it is is the owner s and a fitted part says whose
- a visitor is shown where only while show locations is on
- the choice is remembered and a link outranks it
- nothing is stored until the choice is made
- every page that is browse offers the table
- the notice names every choice the site keeps


## Healthz

*test_healthz.py — 3 behaviours*

- healthz ok when db reachable
- healthz reports 503 when db unreachable  
  A liveness check that returns 200 while the database is down is worse than useless -- it would let a broken deploy pass the smoke check.
- healthz is public even when auth is enabled  
  The deploy smoke check has no credentials -- it runs before any exist for that box.


## History without a message

*test_history_without_a_message.py — 1 behaviours*

- two entries with no message do not stop the page opening


## Image writes

*test_image_writes.py — 7 behaviours*

- two writers do not share a temporary file
- the photograph left behind is one of them whole  
  Not a mixture of the two.
- neither writer is left holding nothing  
  The loser used to fail on the rename, because the winner had already moved the temporary file they were both using.
- a temporary file is never left behind
- the sized copies follow the same rule  
  thumbs makes its own copies and had its own `.part`, so it had the same race on the same reload -- two widths of one photograph are two destinations, but a browser asking for one width twice is one.
- a photograph asked for by several requests at once is whole  
  The whole gesture, through the app: a photograph uploaded, then asked for by several requests together the way a reloaded page asks for it.
- two edits in the same second get different urls  
  A photograph's URL carries a stamp so it can be kept for a year and still never be stale: editing it changes the stamp, so the browser asks again.


## Item page controls

*test_item_page_controls.py — 18 behaviours*


**Every box is labelled above it**

- every box is the design systems box with a label
- each box is named for what it takes
- a spare offers the machines under a label
- files has a note box of its own
- a box beside a button takes the room it is given  
  The 34em measure is for prose; a box in a row of them is not prose.

**The words follow button text**

- every button and mark follows the setting
- a history line is marked note photo or moved

**Nothing pressed is small on A touchscreen**

- a button sized under 36px is restated for a coarse pointer
- an icon button is 44 or 36 a side
- the photo history and card buttons are the design systems

**An empty panel says so**

- a bare machine
- a card with nothing mounted
- details with something in it says nothing of the sort

**Notes are in the summarys type**

- notes are set in the display face

**Take out is A bin**

- a fitted part has a bin at the cards right
- the part page takes it out with the same bin

**The history on A phone**

- the date sits above the entry under 560px
- the buttons keep their column  
  The line inside the entry is still a row, buttons at its right end.


## Item page names

*test_item_page_names.py — 21 behaviours*


**A photograph is named for what it shows**

- each says the item and where it falls among them
- one on a history entry is named by the entry
- or by the item where the entry is only photographs
- pressing one still opens it  
  The name is what it shows; that it opens is its role.

**A button on A line says which line**

- no two things an owner presses share a name  
  The buttons on each photograph are left out: they move into the full-size view, where they act on the one photograph open (#129).
- a history entrys delete says its date and its words
- and so does its attach
- a parts bin says which part

**The reference badge says what it means**

- on the item page
- on its card in the gallery
- the words are for the ear alone
- a site icon is decoration beside the same words  
  The source site's favicon is the badge's look, not its meaning.

**The code under the photographs**

- is a picture named for what it is for

**What happens without you is read out**

- an item page has somewhere to say it
- uploading is said as the upload goes
- a changed record is said when the bar appears

**The banners are different kinds of news**

- disposed is a warning
- with delete at its right  
  Restore went to the Status panel (MANUAL section 16); Delete… stays, as the one thing nothing else on the page does.
- build walk is plain
- every banner is one of the design systems  
  A tone the stylesheet does not draw is drawn as plain, which is how `warn` came to be a refusal with nothing to mark it as one.
- a fetch that found nothing is a warning at the top of the panel


## Item pages

*test_item_pages.py — 71 behaviours*


**The head**

- the page opens on the name the tag and the summary
- there is one heading at the top
- the owner has edit and duplicate in the control row  
  One row above the name, after the way back, and out of the navigation landmark, since Duplicate is a form that posts (MANUAL §4).
- the name has its line to itself with the tag under it  
  So the tag stays with the name at every width, rather than falling below the buttons on a phone -- it is what a scanned label is checked against.
- a visitor has neither
- the way back goes to browse until the browser knows better  
  What the server draws is where somebody with nothing behind them goes -- a scanned label, a link sent to them, a browser running no script (MANUAL §2, "The way back").
- the way back is a small button  
  Level with the rest of the row, rather than a text link beside buttons.
- there is no previous or next  
  Nobody used them, and they cost a row; the position went with them.

**The display face**

- an item page preloads the face its name is set in
- the gallery does not

**The side column**

- the photographs come before the details  
  In the source, so that one column on a phone reads summary, photograph, details: a visitor from a label wants to see they have the right thing.
- the label panel prints both labels
- a visitor has no label panel

**A parts specification**

- the specs are a panel of their own
- a part with no specs has no panel

**Fitted in**

- a part in a machine names it and offers take out
- a part on a card names the card and offers take out
- taking it out makes it a spare
- a spare says so and offers fit in
- a visitor sees where it is and nothing to press

**Take out on the lists**

- a machines parts each offer take out
- a cards mounted parts each offer take out
- a visitor is offered neither

**One way back**

- a part in a machine has the one way back
- a part on another part has it too

**Each page names itself for the way back**

- the gallery is browse
- might sell is might sell
- a machine or a part is its tag with its name to hover over
- a project and a location are their tags
- the lists are their names
- a model s page is the model
- a file s page is the file
- a form is not somewhere to go back to

**The way back is the way you came**

- it goes back to the page it was opened from
- it is kept in the tab and not in a cookie  
  Which page you opened something from is this tab's business: it goes when the tab closes and is never sent anywhere (MANUAL §2, "What is kept in your browser").
- the page reloading itself keeps it  
  After a note or an edit the page comes back with itself as the referrer; a page under its own address is not where it was opened from.
- climbing back up does not turn it round  
  Back on the machine from its part, the part's own way back leads here, and the machine keeps the way back it had.
- the gallery no longer hands over its order  
  It was for Previous and Next.

**The wide page**

- a machine s page and a part s are wide
- a project s page is still read in a column
- the paragraph at the top runs the details column s width  
  Rather than the seventy-character measure, so the top of the page and the body under it share an edge: the details column is 1.9 parts of 2.9, less the gap between the columns.
- and the panels width in one column
- the main photograph asks for the wider column  
  At its widest the side column is (1440 - 2 x 24 - 24) / 2.9 = 472px, and the photograph sits inside the panel's 12px padding and 1px border: 446px.

**The models paragraph**

- it is printed muted
- the item s own summary is not

**The top of the page**

- the navigation landmark holds the way back alone
- the control row wraps in source order  
  On a phone the way back comes first and the actions after it, never pushed onto a line of their own while there is room beside it.
- a visitor sees no actions
- the page reads head photographs details then the rest
- nothing is moved out of its place in the source  
  The Tab key follows the source; an `order` would draw a panel somewhere the Tab key does not go.
- the side column starts level with the details
- on a phone a name s line puts its actions under the name  
  A project and a location still keep their actions on the name's line.
- a disposed item says so under its name
- a project s actions are on its name s line too

**The photographs sit inside the panel**

- the photographs and the buttons share the panel s margin
- so does the drawing of an item nobody has photographed
- a visitor sees them inside it too

**The thumbnails sit two to A row**

- the thumbnails are cells sized to the column
- each is the card s 4 3 shape
- two fit across beside the details

**The two ways to add A photo stand side by side**

- fetch from reference is in the row with the upload
- the row runs across and wraps only when it must

**The history lines up its buttons**

- the entry takes the rest of its row
- the buttons sit beside the middle of a wrapped entry
- the words come first and the buttons last

**The arrows stay in the group they were opened from**

- the gallery is one group and each entry is one of its own
- the walk and the count are of the group  
  Nothing in the big view walks or counts the whole page any more: the page's photographs are read once, to find the ones the opened one goes with.

**The reference is A link only when it is one**

- a web address is a link in a tab of its own
- the www shorthand is given its scheme
- an apostrophe in the address is part of it
- anything else is shown as words


## Item tabs

*test_item_tabs.py — 31 behaviours*


**The switch**

- one page or tabs sits in the top row before edit
- a visitor has it too
- one page is what anybody gets until they choose
- choosing tabs is remembered in a cookie
- and holds on every machine and part
- until one page is chosen again
- reading a page stores nothing
- the cookie notice names the choice

**One page**

- every panel is down the page
- a tab s address still shows it all  
  A link to a tab sent to somebody reading one page is still a link to the item: they get the whole page.

**Tabs**

- a row of four tabs with the counts
- each is a link with its own address
- a page opens on details
- the row ends the head
- details on a machine
- details on a part
- each other tab holds its panel
- the head and the side column stay put
- an unknown tab opens details
- work is not there for a visitor when there is none to see
- the switch keeps the tab it leaves from  
  Going back to one page from a tab is going back to the item.

**On A phone**

- the photographs come with details only
- the stylesheet hides them on the others

**Sending brings you back to the tab**

- every form on a tab says which  
  In the address it posts to, or in the `next` it carries back.
- one page s forms say nothing of tabs
- a note from history
- a photograph from files
- what else the answer says travels with it  
  A fetch that finds nothing still says so, on the tab it was sent from.
- a file from files
- a job ticked on work
- a tab that is not one is not carried


## Keyboard and motion

*test_keyboard_and_motion.py — 17 behaviours*

- the first thing tab reaches skips to the content  
  A keyboard user tabs the whole header -- brand, the sections, search box, menus -- before reaching the page, on every page, unless the first stop is a link past it.
- an item page skips to the content too  
  The page a printed label opens is the one most often reached cold.
- the skip link has somewhere to land  
  A skip link whose target is not an id on the page moves focus nowhere and fails silently, which is the failure this whole invariant is about.
- every heading cell says which way its table runs  
  A screen reader announces a cell with the heading it sits under only when the heading says whether it runs across the top or down the side.
- no movement starts without asking whether motion is wanted  
  The register's one piece of motion of its own -- Find, scrolling a phone back to the search box -- asks for it in JavaScript, where the CSS cannot reach: a `behavior: 'smooth'` passed to scrollTo outranks `scroll-behavior` in the stylesheet, so the media query alone would leave it moving.
- the stylesheet answers a request to reduce motion  
  Nothing in the stylesheet animates today, which is exactly when the block is cheap to add: it covers the transition somebody writes next, rather than being remembered at the moment it is needed.
- a bar fixed across the bottom does not swallow the focus ring  
  Reaching a control below the fold, the browser scrolls it into view and stops it at the edge of the viewport -- which on a phone is exactly where the tab bar is fixed, so the control arrives underneath it.
- the cookie notice does not swallow it either  
  The notice is fixed above the bar and is taller than it -- 167px on a 320px screen, where the text wraps to five lines.
- nor does it cover the foot of the rail  
  With Navigation at Side the rail runs the height of the window and its foot sits at the bottom, which is where the notice is fixed until it is answered: Collapse was entirely under it at every height, and on a long page tabbing to it left it hidden, because the rail is sticky and the page's scroll moves nothing.
- the login boxes say what they are for  
  A password manager fills a form it can read: `autocomplete="username"` and `current-password` are what tell it which entry this is and which box the password goes in.
- a tooltip is not a name  
  A `title` is not shown on a touchscreen, not reached by the Tab key and not read out by every screen reader, so a control it alone names is unnamed (interface-text).
- a glyph is not a buttons words  
  Read out, `⟲` is a character's name or nothing.
- what a button sends is not what it says  
  A `<button>`'s `value` is what the form sends when it is pressed, and is never read out: the words on it are.
- every control says what it is  
  A control with no name is read out as "edit text, blank" and nothing else, which on the drives grid was eight of them to a row.
- every image says what it is or says it is decoration  
  `alt=""` is an answer -- it tells a screen reader to pass over a swatch or a rule.
- nothing hides where the keyboard is  
  The browser's own focus ring is what most of this site relies on, and one line of CSS anywhere would take it away everywhere it applies.
- a file button shows where the keyboard is  
  The picker is an invisible input over its label, so its own ring would be drawn round nothing anybody can see.


## Level controls

*test_level_controls.py — 7 behaviours*


**A row of controls is one height**

- a box and the buttons beside it take the control height
- on a touch screen both take the tap height
- the view switch is a small button s height
- and on a touch screen too

**The small things**

- a card grid shares its width among the cards it has
- the files public tick is a tap target on a phone
- a file s date and time stay together


## Locations

*test_locations.py — 43 behaviours*


**Recording where something is**

- a machine records one and shows it
- a part does too
- an item starts with nowhere recorded  
  Nothing is inferred.
- the machine form saves one
- the part form saves one
- the form can take it back off  
  Things move out of a crate as well as into one, and a place that is no longer true is worse than none.
- a duplicate does not carry it across  
  A duplicate copies what describes the model, not where this one sits.
- a part fitted in a machine is in one place  
  A thing is in one place (ADR-0036): a request naming a machine and a location fits the part, and its page reads where the machine is.

**A part is where what it is fitted in is**

- a part in a machine is shown the machines location
- the page says whose answer it is showing  
  Otherwise it reads as something somebody chose for this part, and the first thing anybody would do about a wrong one is edit the part -- which is the one record that cannot fix it.
- a chip on a board in a machine is in the machine  
  The chain runs as far as it has to.
- a chip on a board on the bench is on the bench  
  A board out on the bench has its own parts on the bench with it.
- giving a fitted part a location takes it out of its machine  
  A card in a drawer is in the drawer, and not in its machine (ADR-0036).
- a standalone part is shown nothing
- a part in a machine nobody has placed is shown nothing  
  A chain that runs out yields nothing rather than an empty row.
- moving the machine moves everything in it  
  One edit, because nothing was written against the parts to go stale.
- an inherited answer is not written to the part  
  Derived, and the column is the evidence: nothing stored means nothing to correct when the machine moves.
- a part mounted on itself does not hang the page  
  Nothing in the register can build one -- the forms do not offer it -- but a walk that trusts that is a page that never finishes loading if one ever exists.

**Who is told where things are**

- a site keeps locations to itself by default
- a visitor is shown no location row
- a visitors search does not match on it  
  The half that is easy to miss.
- the owners search does match on it  
  The other direction, so what is private is a rule about who is asking rather than a column quietly dropped from the search for everybody.
- the gallery carries it to nobody  
  A card says where nothing is kept, owner included: the tiles are a wall of photographs, and the table is where the owner looks for that.
- a thing made while it is on shows a visitor the row  
  It is the tick a new thing starts with (ADR-0036).
- and lets a visitor search on it
- turning it on shows a visitor nothing already there  
  Changing the switch changes no item already in the register: it is how a new thing starts, and nothing more.
- a visitor is shown no inherited location either  
  The gate is on the answer and not on the column, or a part would publish what its machine keeps back.
- a visitors search does not match on an inherited one
- a ticked machine shows and finds its parts too
- the owner is shown it either way
- the pick list is never offered to a visitor  
  Whichever way the switch is set.

**Finding what is in there**

- an installed part is found by its machines location
- the suggestion list agrees with the search  
  The two are meant to be one answer seen twice, so a part findable in one and not the other is the pair disagreeing.
- a chip deep in a machine is found too
- a part taken out of its machine is not found by its location  
  It is not there any more: taken out, it is nowhere until it is put somewhere (ADR-0036).
- no card carries the inherited answer either  
  The inherited answer is findable by searching for it, which the tests above hold; what it is not is written into the gallery's markup.

**The hidden columns are asked for rather than assumed**

- the tick itself is searched by nobody
- the switch does not change what is hidden
- an item with nowhere recorded reads identically for both  
  Hidden columns are blanked and not dropped, so who is asking changes what the haystack says and never how many fields it has -- otherwise the seams a quoted phrase must not match across move depending on the reader.

**The page says what this is**

- the switch is on the settings page with its reason  
  A control says what it is and the reason is behind it (interface-text).
- it is a server option
- the remembered list and its switch are gone  
  A location is a record that stays when it is emptied, so there is nothing left to remember (ADR-0034).

**The decisions are written down**

- the adrs are there and indexed


## Login and confirm pages

*test_login_and_confirm_pages.py — 24 behaviours*


**The login page**

- it says that browsing needs no login  
  The page is where somebody lands who followed a link they did not mean to, and the useful thing to tell them is that they never needed it.
- on a closed site it does not say browsing needs no login  
  On a site closed to visitors, browsing is what the login is for.
- it says that signing in keeps one cookie
- a wrong name and a wrong password are answered the same  
  Which half was wrong would tell a stranger whether a guessed name exists.
- the refusal is a danger banner a screen reader announces
- being turned away for trying too often says so  
  Not "incorrect": nothing was read.
- the password manager is told which box is which
- the refusal stands between the boxes and the button  
  Read in the order it is met: what went wrong, then the thing to press.
- it is the v0 2 login box

**Confirming A delete**

- it counts what will go
- the destructive button is the danger one  
  Never `primary`.
- cancel stands beside it at the same size  
  The same size, because an escape made small is an escape made hard.
- it asks for the item s own url
- a paste that went wrong comes back as a danger banner
- there is one way back and it is the cancel button  
  A crumb above the heading and a Cancel below it are two ways to the same place; the way out belongs with the decision.
- it is the v0 2 confirm page
- a part s page asks the same way

**Confirming A detach**

- it is the same page with a warning banner  
  Nothing is destroyed: the machine keeps its tag, its history and its photographs, and one more thing gets a tag of its own.
- its button is primary because nothing is lost
- it still says what moves and what stays
- the portrait can still be taken here  
  The board is out and on the bench, which is the one moment it can be photographed.
- there is one way back and it is the cancel button

**What the stylesheet no longer carries**

- the rule these pages were the last users of is gone  
  0.1's app.css shrank by what each migrated group stopped using, and is gone; none of them came back in the design system's files.
- the catalogue still names the spectrum  
  The detach page reads the catalogue, so these tests assume it is there.


## Machines

*test_machines.py — 174 behaviours*


**Catalogue consistency**

- every model key is unique
- every key resolves
- an unknown key is none rather than an error
- a model says what it is  
  The window runs from the Altair that started it to the last machine anybody here would call retro, and its job is not to police what belongs in the catalogue -- that is the documented-model rule, and it is a judgement rather than an arithmetic.
- every memory size is a figure the register can read  
  The labels are offered on the memory box, which reads them with entry.to_kb -- so '48K' has to come back as the 48 KB the catalogue says it is, or picking a standard size would record the wrong machine.
- each socket is asked once and has something to offer
- nothing offered is longer than the column that holds it  
  A suggestion the database could not store would fail on save rather than at the keyboard.
- the machines asked for are all there  
  The list this was built for, by the names they are known by -- which is the maker and the model together, since the catalogue holds them apart.
- no model repeats its maker  
  The model field fills the machine's model box and the manufacturer fills its own, so a model named "Commodore 64" filed a C64 as "Commodore Commodore 64".
- a name its maker is inside of is said once
- a model inherits its family sockets
- a model can replace one of them  
  The +2A has Amstrad's gate array where the family has a Ferranti ULA.
- a model can say it has no such socket  
  A VIC-20 is a Commodore 8-bit but has no SID, and its sound is the VIC's.
- sockets are asked in the order a board is read in  
  A model's own additions follow the family's, rather than jumping the queue: a Spectrum +3 is asked for its CPU and ULA before its floppy controller.
- the machines a person asked for are all there  
  The second round: the 8- and 16-bit machines of Europe, America and Japan, by the names they are known by.
- the picker is in an order a person can guess  
  Seventy-odd makers and three hundred machines is only usable if you can guess where to look, so both lists are alphabetical -- worked out on load, so neither depends on the file staying tidy.
- a number in a name sorts as a number  
  Alphabetical by characters would file the Amiga 1000 before the 500 and the 1040ST before the 520ST, which is not what anyone means by it.
- the catalogue for the form covers every model
- prefill only offers what is true of every one of them
- a model offers the sizes it was sold with and no others

**Rendering**

- a machine reads as the machine it is
- the model is the subject rather than an attribute  
  It comes first and without a key, the way parse_specs keeps a keyless segment -- so a label can name it and nothing has to strip a prefix.
- what is not known is not said
- chips are said in board order whatever order they arrive in
- a chip from a socket the catalogue dropped still says what it is  
  What was seen on the board is not wrong for having gone out of the catalogue, so the role slug names itself: short ones read as the acronyms they are, longer ones as words.
- a model key the catalogue lost is still named

**Storage**

- a machine with nothing recorded reads blank
- what goes in comes back
- how a chip is held survives the chips being rewritten  
  write() replaces the chip rows wholesale, so a later call that names only the variants must not lose what was said about their sockets.
- the sockets can be answered on their own
- the cache is written from the rows
- a field not named is left as it was  
  The convention ramdb and drivedb already follow: a caller that knows one thing must not wipe the others.
- a blank chip clears that socket and leaves the others
- filing a machine out of the catalogue forgets all of it
- changing model keeps the chips the new one also has
- changing model drops the chips it has no socket for  
  A machine refiled as a Spectrum has no SID, and a record saying it has one describes a machine nobody owns.
- reading many takes two queries and gets the same answers
- deleting a machine takes its catalogue rows with it

**Api**

- the catalogue is readable over the wire
- a machine can be created as one
- sockets ride over the wire beside the chips
- a mounting can be changed without saying the chips again  
  The web form always sends the two together, so nothing had tried this: sockets alone, on a machine that already has a chip recorded.
- a socket for a chip the model has not got is refused
- a machine that is not one says so
- it comes back on get and on the list
- a patch changes only what it names
- a patch that says nothing about it leaves it alone
- null forgets the catalogue
- a model the catalogue does not have is refused
- a socket the model does not have is refused
- a chip is checked against the model already on file
- the rendered line is read only  
  It is written from the rows, so sending one has no effect -- the rule installed_ram and drives already follow.
- a change of machine is in the history

**Form**

- the form offers every model
- a machine can be filed from the form
- the edit form comes back with what was picked
- a socket the model does not have is ignored  
  Fields left over from another model in the same tab cannot put a ULA in a Commodore 64.
- the tickbox says which chips are in a socket  
  A socketed chip can be swapped to test a fault; a soldered one is forty pins and a desoldering station.
- a socket nobody named a chip for is not answered either  
  The box is off for every socket on the form, including the ones left at "not recorded".
- unticking it says soldered rather than forgetting
- a save that could not draw the fields does not erase them  
  Without the marker the script sets, only the model choice is read: a browser that ran no JavaScript submits no variation fields, and a blank field it never drew must not read as an answer of "nothing".
- choosing not a catalogue model files it out
- a form that never asked leaves a machine alone  
  Another form posting to the same handler -- one with no machine picker on it at all -- must not clear what this one recorded.
- the machine page says what it is
- a machine outside the catalogue has no such section
- the label carries the board and the chips  
  On a sealed machine nothing inside has a tag of its own, so the label is the only place the board issue and the ULA can be printed.
- a label for a machine outside the catalogue is unchanged
- a duplicate is the same model and not the same board  
  Another one of these is another one of these; which board issue and which ULA are in it are found by opening it.
- a machine is searchable by the chip in it  
  What the rendered cache is for: the register is searched over every text column, so a part number recorded in a socket is a way back to the machine.

**Where the board and parts are asked for**

- a bare catalogue machine is not asked about either
- its edit form carries them instead
- fitting something brings them back to the page
- a pc keeps them on its page and off its form
- parts are added from one button  
  "Add part -- one button for every kind; the form it opens asks the type first." A row of them was the same menu said twice.
- the form it opens claims no type yet
- how a chip is held rides on the socket  
  Six sockets each ending in "— soldered to the board" is a paragraph; a tick and a cross are read at a glance.
- a socket nobody has looked in says nothing  
  Neither answer is not the same as soldered.

**A catalogue that grows**

- a chip the catalogue never heard of is offered
- the curated order is kept and discoveries follow  
  What was written down deliberately is what a person reads down first.
- one already offered is not offered twice
- a difference of case or spacing is not a different chip
- what one model teaches is not told about another  
  A ULA found in a Spectrum says nothing about a Commodore 64.
- a socket the catalogue dropped is not brought back
- the other variations grow the same way
- what machines say is read back by model
- a machine outside the catalogue teaches nothing
- a chip typed once is offered on the next machine  
  The whole point, end to end: the custom box on one machine puts the chip into the list the next machine's form is built from.
- the custom box is what gets stored
- custom with nothing typed records nothing

**A board is filed like the machine it came out of**

- what goes in comes back
- the rendered line lands on the part  
  parts.variant is the same cache computers.variant is, over the same rows -- which is why refresh() does not have to know which it has been handed.
- a bare board is created from the pickers  
  The point of the whole thing: a shelf spare is filed as "Amiga 500 board, Rev 6A, these chips" from a menu, not as a sentence in the notes.
- the form offers the catalogue to a board and to nothing else
- only a board is filed however the form arrives  
  The pickers are on no other type's form, so this can only be a hand-made post -- and it is refused there too rather than in the markup alone.
- a board is not asked the two questions a case answers  
  The script that draws the variation fields is the machine form's own, told which form it is on, and it draws neither of them for a board.
- the edit form comes back with what was picked
- the part page says which machine it is out of
- an ordinary part has no such section
- the label carries the board and its chips  
  A bare board in a box says nothing about itself; the label is the only place its revision is written where a person can read it.
- retyping it out of being a board forgets the catalogue  
  A record saying this RAM stick is an Amiga 500 board describes nothing anybody owns -- the same rule as filing a machine out of the catalogue.
- a duplicate is the same model and not the same board  
  Another one of these is another one of these; which revision it is and what is in its sockets are read off the board in your hand.
- deleting a board takes its catalogue rows with it  
  There is no foreign key to cascade any more -- an asset id is the whole register's, not one table's -- so the delete path clears them by hand.
- a board teaches the catalogue what a machine would  
  A Rev nobody had written up is the same evidence about Amiga 500 boards wherever it was read off: it is the same board either way, and which object it was found on is exactly what does not matter about it.
- a machine and its board share one pair of tables  
  Which is the whole of what keying them by asset id buys: one row each, in the same two tables, read and written by the same code.
- the line is searchable the way a machine s is

**The boards door on the api**

- a board can be created as one
- a part that is not one says so
- it comes back on get and on the list
- only a motherboard may have one  
  A card or a SIMM filed as a Commodore 64 is a mistake worth hearing about, and one the register would have nowhere to show.
- a board is not asked about a case  
  The two a machine answers are not in the shape at all, so sending one is the same mistake as sending any other field the register has not got.
- a socket the model does not have is refused
- a patch changes only what it names
- null forgets the catalogue
- anything may be asked to forget one it has not got  
  Null asks for nothing to be there, which is a request a SIMM can answer as well as a board can.
- retyping it out of being a board forgets the catalogue
- the rendered line is read only  
  Written from the rows, so sending one has no effect -- the rule installed_ram and drives already follow.

**Detaching the board**

- the board becomes an object holding the board s own answers
- the machine keeps being the machine on the shelf  
  Its id, its model, its case and its market are untouched -- what it has stopped being able to answer is which board is in it, because the board is answering for itself now.
- the rendered lines follow the rows on both  
  Two caches over one pair of tables, so the machine's line loses the board issue in the same write that puts it on the board's.
- the board is linked back into the machine it came out of  
  Detaching is about the object, not about where it is: the board is out of the case and still fitted to that machine.
- both histories name the other  
  One event, written down on both sides of it -- the register's answer to "where did this board come from" and "what happened to that machine".
- the board s history opens with where it came from  
  A detached board was not created out of nothing, and its first line says so rather than saying "created" -- the birth and the separation are one event.
- the maker and the model come across and nothing else does  
  Enough that the board has a name in a list; not so much that the register claims to know the condition of a board nobody has looked at.
- the photograph taken while it is out becomes its portrait  
  The point of the form.
- it goes through without one  
  A separation that really happened is recorded even with no camera to hand: an object with no portrait is a gap to be chased later, not a reason to write down the wrong thing now.
- a machine the catalogue does not name has nothing to move  
  A PC's board is already an object described by its chipset and its slots, and is entered as a part in the ordinary way.
- a machine has one board  
  The scope guard: one object per real separation event.
- the action is offered where the answers it moves are read
- the page says what will move before it moves
- a board lifted out and unlinked can be refitted like any part  
  One way only.
- a detached board is asked the catalogue s questions on its own form  
  It arrives filed, so its edit form comes back with what moved -- and it is the board's form, which does not ask the two a case answers.
- the memory rows stay on the machine  
  Left where they are on purpose, and noted as an open question rather than guessed at: those rows count chips rather than identify them, and they are half of how a machine's installed RAM is rendered.

**Resync**

- a board that has drifted is reported and rewritten  
  A board goes stale for the reason a machine does, and against the same catalogue: renaming a model has to reach both.
- a line that has drifted is reported and rewritten  
  The catalogue's words are not stored, so correcting one leaves every machine filed under it rendering the old wording until it is edited.

**Reading A typed record against the catalogue**

- the same name written the same way is the top match
- a trailing space is not a different manufacturer  
  Two records in the live register carry one -- "IBM " and "Amstrad " -- and a space is not a maker.
- a number is not a near miss  
  The one that made this need a scorer of its own.
- a model that says more than the catalogue does still matches  
  "Olivetti Personal Computer M21" is what is on the badge, in full.
- an aside in the model box does not hide the match  
  "GRiDCASE 2 (Philips PC200)" is somebody recording a second opinion beside the name rather than naming the machine that.
- the same name beats a name it is inside of  
  A machine typed as "BBC Micro Model B" is as wholly inside "BBC Micro Model B+" as it is inside itself, and only one of those is what somebody wrote down.
- a fuller model beats the line it belongs to  
  "Compaq Portable" is a real machine and a real prefix of the one on the record, so both are offered -- but the record carries a number and the model that shares it is the better reading.
- a machine is found under its other name  
  Half the styles in the catalogue are second names: an Olivetti M24 is an AT&T 6300 in America, a Victor 9000 is a Sirius 1 here, a VTech Laser 3000 is a Dick Smith Cat in Australia, and a Tandon PCX has TM 6001A on the plate.
- a style is only read against the whole name  
  The other half of the styles are configurations, not names -- "386SX-20", "two drives", "mono".
- a name beats the same score reached through a style  
  A style is the second answer to what a machine is called, so where a model's own name is as good a match it wins.
- a machine the catalogue does not know gets no answer  
  The point of the floor.
- nothing typed suggests nothing
- every score is a fraction
- where the record and the catalogue disagree is reported  
  Shown so a person can see it, and never acted on.
- a blank field is not a disagreement  
  A record that says nothing about its CPU is not contradicting the catalogue about it.
- an unknown model has nothing to disagree about

**The branded pcs are in the catalogue**

- a machine this collection holds can be filed
- ibms keys are its own machine types  
  Keys are forever, so they are built from the maker's own stable designation rather than from a marketing name that moved: IBM's four-digit machine type is on the plate and was never reused.
- the line is the model and not the era  
  A PC in the catalogue is not a contradiction of what the catalogue is for.

**The list of what is in it**

- it is in step with the catalogue

**The tool that adopts A machine**

- a machine with no model is what it is for
- a machine already filed is left alone  
  Not "proposed again and skipped" -- not shown at all.
- what has gone is not worth cataloguing
- one machine can be asked about on its own
- the report carries the disagreements with it  
  What the person deciding needs in front of them: the proposal, and every way the record already contradicts it.
- a machine the catalogue cannot place reports nothing

**The file the catalogue is written in**

- a good file reads
- a shared list can be named wherever a list is expected
- a misspelled field says what was meant
- a field that is no kind of typo lists the ones there are
- a memory size nothing can read is refused  
  The labels are offered on the memory box and read back with entry.to_kb, so one it cannot read would file the machine with no memory at all.
- two models cannot share a key
- a year that is not a year is refused
- a model with no name is refused
- a shared list that is not there is refused
- one socket cannot be asked twice
- an answer too long for its column is refused at the file  
  Rather than on save, in front of whoever was recording the machine.
- a file that is not yaml at all says so
- a missing file says where it looked
- the file the register ships is the one it loads


## Migrations

*test_migrations.py — 63 behaviours*

- upgrade head on empty database  
  A fresh database migrates cleanly to head.
- serials left null before 0034 are backfilled  
  0034 settles an unrecorded serial on "" for rows that predate it.
- the serial backfill can be downgraded  
  0034's downgrade puts the column back as 0028 left it.
- files already on file stay public across 0035  
  0035 keeps what is already there published, and starts everything after it private.
- the public flag can be downgraded  
  Going back drops the column, which is the state where every file is public again -- honest rather than safe, and the reason the migration says so.
- what the matcher found survives 0039  
  0039 stops a file being matched to an item by name and starts it being attached to one, and runs the old matcher once to write down what it found.
- a file the matcher reached nothing with is left unfiled  
  Unfiled is a state and not a loss: the bytes are untouched and the files page says so.
- 0044 links every item a model link reached  
  ADR-0028.
- 0044 keeps in the note a tag that said more than the links  
  A tag that only repeated what the file was linked to -- inside a model link's label, the way the name matcher read tags, or equal to a linked asset id -- is dropped.
- 0044 moves nothing on a register with no files
- 0044 can be downgraded  
  The two tables come back empty, which is the shape 0043 expects, and the links stay: a downgraded register offers each file on the items it is linked to.
- 0045 makes the account tables empty  
  Nothing is seeded by the migration: the old single login is read by the app at startup, because a migration must not assume what the environment holds any more than what the data does (ADR-0002, ADR-0032).
- 0045 can be downgraded and upgraded again
- 0046 makes a location of every spelling typed  
  Each one named as it was typed, of kind other, at the top level: the upgrade cannot know that one crate is inside another, so it does not guess.
- 0046 folds spellings that differ only in capitals  
  `Loft`, `loft` and `Loft ` were one crate to the old suggestion list, which folded case and trimmed, so they are one location here -- under the spelling most things were filed with.
- 0046 puts each thing in the location it named
- 0046 draws the new tags from the registers pool  
  A location is in the register, so its tag is one nothing else holds, in the form every other new tag takes (ADR-0007, ADR-0034).
- 0046 takes the text and the remembered list away  
  Nothing is kept twice: the text is now the location, and an emptied crate is a location that stays, so the list that remembered it has nothing left to do.
- 0046 on a register with no locations makes none
- 0046 can be downgraded and upgraded again  
  Down, each thing gets back the words of where it is -- the path, which for a location the upgrade made is the name it was typed as -- and the remembered list gets every location's name.
- 0047 puts every thing in the register
- 0047 gives each thing the one link it had  
  Mounted on before installed in before kept in: the order the old columns were read in.
- 0047 says which location a fitted part no longer claims
- 0047 disposes of what was left inside a disposed machine  
  On the machine's date and for its reason, so restoring it brings both back.
- 0047 points a scans move at the machine it took a part out of
- 0047 ticks every thing as the switch says that day
- 0047 refuses a tag held twice before it writes anything
- 0047 can be downgraded and upgraded again  
  Down, each thing gets back the column that says what it is in, by what holds it; up again, the same tree.
- 0048 gives each label what the two shared and the first its destination
- 0048 writes nothing where nothing was chosen  
  A key never saved is the default, and the defaults are the labels as they always were, so there is nothing to copy.
- 0048 makes every job already queued the first labels
- 0048 can be downgraded and upgraded again  
  Down, both labels share the first one's code and face again, and the first's destination is the destination; a code the older version never had goes back to its default.
- 0051 says what every survey already taken said of its board  
  From what each one kept: its report's keys and the answer it gave for its motherboard.
- 0051 can be downgraded and upgraded again
- 0052 takes a clock that failed on its battery as not applying  
  A Tulip TC16 whose clock had stopped and an Amstrad PC2086 whose battery was flat are verified from the day it runs (ADR-0056).
- 0052 can be downgraded and upgraded again  
  Down, the battery counts again, as 0051 counted it.
- 0053 marks every board verified that day working  
  From the surveys themselves, by ADR-0057's rule: whatever carries Verified, from any condition below Working.
- 0053 leaves restored working and a word outside the list
- 0053 can be downgraded and upgraded again  
  Down, the conditions it raised are left: what they were is kept nowhere.
- 0054 counts the ports in the forms words and moves chips and modes to lines  
  ADR-0059: what each port said goes on a UART or a Parallel mode line, after the lines the part already had, and the ports of one name are counted together.
- 0054 leaves ports already in the forms words
- 0054 can be downgraded and upgraded again  
  Down, the ports stay in the form's words: nothing was lost in writing them so.
- 0055 judges every survey already taken again  
  With 128 KiB of the memory above 1 MiB allowed untested (ADR-0060), HenryBox's board is verified from the day it runs.
- 0055 marks a board it verifies working and no other  
  As 0053 did on its day (ADR-0057), from below Working.
- 0055 leaves restored working and a word outside the list
- 0055 can be downgraded and upgraded again  
  Down, all of the memory but the HMA is wanted again, as 0052 wanted it, and the conditions it raised are left: what they were is kept nowhere.
- 0056 marks each part its own test showed working  
  From the surveys already taken, by ADR-0061's rule: the video card by its video memory, the network card the survey came through, the card with the ports by the tests of the ports it has, floppy drive A: where the floppy test read its disk, and a memory card given under Anything else by both memory tests, as the newest survey to decide said.
- 0056 raises what is below working and leaves the rest
- 0056 can be downgraded and upgraded again  
  Down, the conditions it raised are left: what they were is kept nowhere.
- 0057 keeps what every survey already taken said of what it tested  
  By ADR-0062's rule: each part a survey's own tests passed or failed, by ADR-0061's rules, and the computer it was filed against where every test passed or one failed.
- 0057 can be downgraded and upgraded again
- 0058 keeps what the floppy test said of the machines controller  
  By ADR-0063's rule, from the surveys already taken: the one part fitted in the machine whose ports list a floppy controller, where no finding gave the test to a part, which the survey only asked about as a part still there.
- 0058 leaves a machine whose controller is not one card  
  The survey cannot tell which controller answered, and a motherboard goes by its own tests (ADR-0055).
- 0058 leaves a survey that gave the test to the card with the ports  
  The floppy test was that card's (ADR-0061), wherever it is kept.
- 0058 passes over a survey taken before the controller was fitted
- 0058 can be downgraded and upgraded again
- 0059 marks a computer whose newest survey passed every test working  
  RH-ZN79's case, by ADR-0065's rule: Faulty, written by hand, and the newest survey of it passed every test.
- 0059 writes a line of its own where the surveys is not there
- 0059 leaves a computer whose newest survey failed a test  
  An older pass is not the newest survey to decide, and a failure never writes Faulty or takes Working away.
- 0059 raises every condition but working and restored
- 0059 leaves a condition changed since the survey  
  Changed by hand after the survey, it is the owner's latest word, which a survey filed then would have left standing.
- 0059 leaves a computer disposed of
- 0059 can be downgraded and upgraded again  
  Down, the conditions it raised are left: what they were is kept nowhere.


## Model pages

*test_model_pages.py — 21 behaviours*


**The list**

- every name leads to its own page
- a units page leads to its models page  
  The other way to reach one: a machine and a bare board filed as the model both name it in their Machine panel, and the name is a link.
- a model the catalogue has dropped is named and not linked  
  What was recorded still shows, under the key it was filed as, but a link would lead to a page that is not found.
- a model held is set heavier with its count
- a model nothing is filed as carries no count
- the paragraph is no longer folded into the list

**A models page**

- it is public
- a key the catalogue does not have is not found
- it is named in the sitemap
- the way back is to every model until the browser knows better  
  Where somebody with nothing behind them goes (MANUAL §2, "The way back").
- the name heads it with its family and year under
- the paragraph is printed in ordinary ink
- as catalogued says what the catalogue records
- what the catalogue does not say is left out
- a model without a paragraph prints none
- each socket is a cell with the chips seen in it
- a model with no sockets has no chips panel

**In this collection**

- nothing filed says so
- machines and boards filed as it are listed
- a disposed one is listed and says so

**Its files**

- a model has no files panel of its own  
  A file is linked to items and not to models, so a manual uploaded from a unit's page is on that unit's page -- and the model's page, which would have been a second place to find it, draws no Files panel at all rather than an empty one that implies a model could hold one.


## Models match migrations

*test_models_match_migrations.py — 2 behaviours*

- autogenerate against the migrated schema finds nothing to do
- a column that changes nullability is caught  
  The check above is only worth having if it can fail.


## Moves

*test_moves.py — 10 behaviours*


**A move is written down**

- an edit records where it was and where it went
- it says who and that it was by edit
- one made through the api says so
- saving without a change records nothing
- the history shows it with a link at each end

**A moving box**

- records one move on the box
- its page shows the move

**The api reads them back**

- newest first
- a location has them too
- the log carries the move as words


## Navigation

*test_navigation.py — 39 behaviours*


**Which layout**

- a new installation gets the rail  
  Decided when the design was signed off: the rail spends the margin beside the column rather than the column, and the section you are in stays in sight while you work.
- the top banner is the other answer  
  Chosen, the page is what 0.1 was: no rail in the markup at all, rather than one hidden by a stylesheet.
- an answer nobody offered falls back to the rail  
  The value is written into a class on every page, so it is checked on the way out rather than trusted.
- the rail is on every page and not only the front one  
  Navigation that is on some pages is a page you get lost on.
- the search stays in the banner  
  The one thing wanted from every page is in the same place whichever layout is chosen; the stylesheet puts the rest of the banner away.
- the banner keeps its scan for a window with no rail  
  Below 1100px there is no rail whatever the setting says, so the banner's Scan is still drawn, and the stylesheet decides which of the two a width gets.

**What the rail holds**

- the sections are the banner s sections  
  The same places, laid down instead of across -- not a second list to fall out of step with the first.
- a section says how much is in it
- locations says how many locations there are
- the numbers page carries no count  
  It is figures about the collection; a count of those is a fact about the software rather than about what is on the shelf.
- the current section is marked
- the owner can add any kind of thing in one press  
  In a rail there is room to unfold the + New menu, and a menu costs the same press twice.
- the owner sees what they last worked on  
  The rail's own argument: at a bench you go back to the same machine all afternoon.
- scan is under the sections  
  Somewhere you go, as it is beside Browse and Find in a phone's bar, rather than alone at the far end of a banner that holds nothing else.
- the foot holds the theme settings and the way out
- on a short window the rail scrolls on its own  
  It is held to the window's height beside a page that scrolls, so whatever does not fit stays under the bottom edge until the page's own end -- and the owner's rail, open, is taller than a 1366 by 768 laptop leaves a page.
- the rule above add keeps its line when the rail scrolls  
  An empty box one pixel high is the one thing in a column too short for its contents that the browser can take height from, and it takes all of it.
- the rail offers every page the menu does  
  With the rail showing, the banner's ⋯ menu is put away (components.css), so a page the menu offers and the rail does not is a page that cannot be reached from this one at all.
- the rail offers what new does to whoever new offers it  
  + New is put away beside the rail as well, so a kind of thing it offers and the rail does not is one that cannot be added from this page at all -- which is where a project and a location were left while the rail named two.
- every item is named in words as well as drawn  
  Collapsed the words are hidden and the icon is all that is left, and an icon names nothing (accessibility-standards).

**What A visitor sees**

- a visitor is offered nothing that is not theirs
- a viewer is offered might sell and not traffic  
  A viewer reads the shortlist and cannot change it; the site's traffic and its settings are an administrator's (ADR-0032).
- a visitor still sees the counts  
  The size of a collection is part of what a catalogue is for.
- a private project is not counted for a visitor  
  Hiding the row and publishing its number is half a decision (ADR-0004).
- an unpublished file is not counted for a visitor  
  A file is published by hand (ADR-0009), and a count that included the rest would announce exactly what the tick keeps back.

**When the database cannot answer**

- the counts come back empty rather than raising
- the recent list comes back empty rather than raising
- the page is still drawn  
  A rail with no figures beside its sections is still a rail; a rail that raises is a second error on top of the first.

**Folding it away**

- it folds with a link and no script  
  A plain link, so it works on a browser running nothing at all.
- following it folds the rail and comes back
- a folded rail offers to open again
- opening it again stores nothing  
  Open is the state a browser that has never been asked is already in, so there is nothing to keep.
- the choice is the device s and not the installation s  
  A cookie and not a row: the workshop screen holds it open while the laptop folds it away.
- it will not be sent anywhere off this site  
  A redirect that follows whatever it is handed is an open redirect, whatever it was built for.
- a state it does not know is a 404
- a visitor may fold it too

**How it is painted**

- the rail and the tab bar stand on the navigation s ground  
  The navigation has a ground of its own, which every look states in light and in dark.
- a rule stands between the navigation and the page  
  Where a look stands its navigation on the page's own colour -- Default light's white, the 128K screen's grey, the desktop's grey, the paper -- the rule is all that tells the rail from the page beside it and the bar from the page scrolling under it.
- a row under the pointer is written in text  
  The hover ground is one only `text` is written on: the design turns everything on a hovered row to it, as the search suggestions do.


## One status

*test_one_status.py — 30 behaviours*


**The panel**

- the owner has one status with three answers
- the answers are one named group  
  Three radio buttons with no name for the question they answer are three loose words to a screen reader.
- it is sent by save and nothing else  
  Nothing changes until Save is pressed (Jonathan, 2026-10-13): unlike the tick it replaces, it is not a data-ticksend form.
- it is in the side column under the label
- a new item is in the collection
- a flagged item opens on might sell
- a disposed item opens on disposed with what was written
- why and when are labelled and shown without script  
  With JavaScript switched off they are always there: the markup never hides them, the script does.
- the script opens why and when only with disposed  
  What no rendered page can show: read off the script the page links.
- what disposing a machine does to its parts is in the tooltip
- the tick and the disposal box are gone
- the banner keeps delete and loses restore  
  Putting it back is choosing In the collection; the banner is left with the one thing nothing else on the page does.

**Nobody else sees it**

- a visitor is shown no panel and no might sell
- a visitor is shown the disposed banner
- a viewer account is shown no panel  
  A viewer reads the shortlist and changes nothing on it (ADR-0018).
- a visitor cannot set one

**Choosing**

- might sell puts it on the shortlist and in the collection takes it off
- disposed records why and when
- disposed with no date went today
- why and when are ignored by any other answer  
  Without script they are on the page whatever is chosen, and sent with it.
- disposing takes it off the shortlist  
  One status or the other: something gone is not something you might sell.
- in the collection restores a machine and the parts that went with it
- might sell on something disposed restores it and flags it
- saving disposed again corrects it and the parts that went with it
- a corrected disposal still brings its parts back  
  The reason the correction reaches the parts: a restore finds what went with a machine by its date and why.
- a part disposed of separately is left out of the correction
- saving the same answer again writes nothing
- an answer it does not offer is refused
- something that is not there is a 404
- it comes back to the page and the tab it was sent from


## Openapi contract

*test_openapi_contract.py — 1 behaviours*

- the published api is the one on file  
  Every route and model the API offers, against the copy in the repository.


## Page width

*test_page_width.py — 17 behaviours*

- every page is drawn in the page column  
  Every page's `<main>` is the design's page column -- one class attribute, and it names `page`.
- no stylesheet gives the page a width or gutter of its own  
  The width of a page and its gutters are `.page`'s alone.
- the banner s flash is placed by the page under it  
  The rule under the banner is not inside the page, so it cannot ask the page where its column ends: `.stripe` puts the banner's flash above the panels' by arithmetic.
- each page s width is decided not defaulted
- the lists and forms use a wide screen
- the pages you read keep the column
- the small pages stay small
- the page widths are tokens in the design data
- four cards across at the column and six at the wide width
- a form row holds five boxes at most
- what you read keeps a measure
- no box on a page grows past the measure
- the banner stands on the wide page s edges
- the models list runs to three columns
- a drive s bezel menus share its row
- a card asks for the width it is drawn at  
  The browser picks a card's picture before layout, from `sizes`: too small a figure and a 2x screen gets the 300px copy of a 244px card.
- a section of short questions lays them across  
  On a wide page the short questions of a part's own section stand side by side, as Identity's and Tracking's do, rather than one under another down the form.


## Photo content

*test_photo_content.py — 5 behaviours*

- a png that is not really an image is refused and stores nothing
- a real png is accepted
- a photograph from a phone is accepted
- a phone photograph uploaded to an item is accepted  
  The other door: the photo column on an item that already exists, which is where most photographs are actually added.
- a phone photograph can still be rotated  
  The write path, which re-encodes in the format the file was opened as.


## Photo frames

*test_photo_frames.py — 7 behaviours*


**The photograph is framed4 by3**

- the frame is the cards shape the width of the panel
- a photograph of another shape is shown whole on a shaded ground
- nothing caps its height  
  340px high was the old cap: a frame of no fixed shape, so the panels under it moved with every photograph's proportions.

**No photograph has the same frame**

- the same shape on the same ground
- holding the cards drawing at the cards size  
  The design system's card draws its picture at 46% of the frame.
- and the words
- the page draws the photograph in the frame


## Photo tuneup

*test_photo_tuneup.py — 19 behaviours*

- a flat photograph gains contrast
- a dark photograph is lifted
- a well exposed photograph keeps its brightness  
  The fix is for the contrast, not the exposure.
- a bright photograph is not dragged down to a middle grey  
  A pale machine on a pale bench: nothing in the frame is dark, and reading that as a fault to be stretched away is what took such a photograph from an average of 192 to 127 and made a clean shot look underexposed.
- the size and mode survive
- it copes with the other modes a stored image can be in  
  Not every photograph in the collection is a plain RGB JPEG: there are greyscale scans and PNGs with an alpha channel.
- a stronger stretch setting gives more contrast not less  
  A guard on the direction of the knob, which was once backwards.
- an already colourful photograph gets less of the colour boost  
  Pushed hard, a strong single colour clips to a flat block and loses its detail -- which shows up as the measured saturation going *down*.
- the fix makes colours more saturated not less  
  The point of the whole last stage.
- tuning a photo changes it and keeps the original
- the history records it
- reverting puts the photograph back exactly
- pressing tuneup twice does not tune it twice  
  Each edit re-encodes the file, so a second press would cost another generation of JPEG for a photograph that has already had the fix.
- a later edit withdraws the offer to revert  
  Reverting after a crop would quietly undo the crop as well, which is not what the button says it does.
- making it the default withdraws undo tune up  
  Made the default, the photograph moves to the name the item's default has, and the original kept for the undo is no longer the truth about it.
- deleting the photograph takes the kept original with it
- the kept original cannot be fetched  
  It lives under a dotted directory precisely so it cannot: it is an unwatermarked copy of a photograph the site only ever serves watermarked.
- a photo belonging to another item is refused
- a part can be tuned too


## Presets

*test_presets.py — 11 behaviours*

- the filter you are on is written in a pair every look holds  
  Above the files list, the filter you are on was told by the band a panel's title sits on, with `text` on it -- a pair no look is held to, and 1.06:1 in Rubber Key's light mode.
- the filter you are on is told by its weight as well as its ground  
  The ground under the filter you are on is a shade off the page's, and in some looks barely one: enough to see, and not enough to be the only telling for anybody who cannot tell two pale greys apart.
- the stylesheets are the ones the design data writes  
  tokens.css and the preset files are generated.
- every font is served from the site with its licence  
  The faces are ours to serve, not a font service's: the CSP allows no other origin, and a face that is named but missing falls back without a word, so the page looks right to whoever has the font installed and wrong to everyone else.
- every preset states every colour in both modes  
  A token a preset leaves out is inherited from the default preset underneath, which is a colour chosen for a different page -- a black band's text left white-on-white, say.
- every pair holds in every preset and mode  
  630 pairs: the 45 the design uses, in fourteen themes.
- a preset names no component  
  A preset is token values and nothing else (ADR-0031).
- every face in the picker is drawn in its own colours  
  The settings page shows each preset as a miniature, and a miniature painted in the colours of the preset already in force would show seven of the same thing.
- the flash has no hard edge between its bands  
  The flash is slanted, and the line between two of its bands is not the edge of a shape but a change of colour inside one gradient.
- the banner s flash and a panel s are slanted alike  
  The design draws one flash -- four bands slanted 25 degrees, at the end of the banner's rule and of every panel's title band, all on one vertical line.
- native controls are drawn for the theme  
  A select's list, a checkbox and the scrollbars are the browser's to draw, in the scheme it is told: both, for the system to choose, and the one a reader picked.


## Project form items

*test_project_form_items.py — 22 behaviours*


**The list**

- a new project has an empty list and the box
- editing lists what it is about with remove
- save is the forms default button  
  Enter in any box submits with the first submit button in the form.
- the box offers suggestions as a combobox
- the items box offers computers and parts only  
  It reads the banner's list, which offers projects among what it matched and catalogue models beside them.

**Adding before saving**

- add item by tag lists it and saves nothing
- add item by the whole name of one thing
- a name nothing has is refused under the box
- a name two things share asks for the tag
- a project is not something to add
- adding what is already listed lists it once
- remove takes it off the list and saves nothing
- a thing on another project says which

**Saving**

- a new project is made with its items
- a tag left in the box is added on save
- a name left in the box that is nothing stops the save
- saving an edit adds and removes the difference
- saving untouched changes no membership
- saving moves a thing from another project
- an edit posted without the list leaves the membership alone  
  A post that never carried the list -- an older page, a script -- says nothing about what the project is about, and is not read as "about nothing".
- the form says it carries the list
- cancel leaves the list as it was  
  Cancel is a link: nothing is posted, so the membership is what it was.


## Project of the day

*test_project_of_the_day.py — 28 behaviours*


**Whether there is one**

- nothing is suggested when there is nothing in hand
- a project in hand is suggested
- a finished one is not  
  What to do today is not a list of what was done.
- a search puts it away  
  The page is answering a question that was asked, and a suggestion above the answer is an interruption.
- a mistyped tag puts it away too

**Which one**

- a visitor is never offered a private one  
  The same rule the list below it follows.
- the owner can be offered their own private one
- the quiet one comes up more often  
  The weighting, which is the whole of what makes this a nudge rather than a shuffle.
- being stalled counts for something  
  Stalled is the state somebody chose to record -- waiting on a part, the weather or the will -- and those are the ones that never come up again on their own.
- the one worked on today is still in the draw  
  Weighted down, not excluded: what was worked on this morning is still a reasonable answer to what to do this afternoon.

**What it shows**

- it names the things the project is about
- it lists what is left to do
- a ticked job is not something to do
- it shows a photograph of the thing  
  A project has no photographs of its own -- it is a piece of work, and what can be photographed is the hardware it is about.
- it says how long it has been quiet  
  The reason this one was drawn and not another, said plainly.
- a project with nothing written down says so
- one waiting on a part says that instead

**Shuffle**

- the panel has a shuffle that is a link  
  A link and not a button, so it works with no script at all: following it is the reload, and the reload is the draw.
- it never hands back the one on screen  
  Weighted, the same project could come up twice running, and a Shuffle that changes nothing reads as a Shuffle that is broken.
- it stands in the title band not under the project  
  Under the project it moved with every draw -- across with the number of photographs, down with the number of jobs -- so it had to be found again before it could be pressed again.
- its focus ring is drawn in the bands own ink  
  The ring is --focus everywhere else, and on a band it can all but vanish: #0000cd on rubberkey's black, #40318d on breadbin's brown.
- with only one in hand it comes back  
  Nothing else to offer is not a reason to offer nothing.
- a visitor has it too
- a visitor shuffling is still never offered a private one
- naming one that is not there changes nothing  
  A stale link, or a private tag a visitor has been handed: the draw goes ahead as though it had not been named, and the page says nothing about it.
- it follows the button text setting
- with script it swaps the panel in place  
  The page loads the script that fetches the next draw and puts it where the last one was, so the list below does not move and the place on the page is kept.
- with script shuffle is handed the next draw to send away  
  Shuffle is not swapped with the body, being outside it, so its address is taken from the page that was fetched: otherwise the second press would ask to leave out the first project rather than the one on screen.


## Project pages

*test_project_pages.py — 22 behaviours*


**The list**

- what is over is said by its status not faded
- what is still coming keeps its column
- on a phone each value says what it is  
  Stacked, the row has lost its headings.
- it opens on a heading and the count

**The page head**

- the way back first then the owner s actions on the name s line  
  As an item's page has it (MANUAL §12): the way back in the top row, and Mark done, Edit and Delete at the end of the name's line, out of the navigation landmark since two of them post.
- a visitor gets the way back and nothing else
- then the name its status and its tag

**The panels**

- a panel each in the order the manual gives
- the label panel has the two print buttons
- a visitor gets no label panel
- the details are the status the dates and the notes

**A tick**

- each job is a tick that sends itself
- a done job is ticked and struck through
- a tick sets what the box shows rather than flipping  
  Sent twice -- a second tab, a double press -- it is still ticked.
- a visitor sees the tick and cannot send it
- the item pages work panel ticks the same way

**What A job is about**

- the owner chooses it from a menu that sends itself
- a visitor reads the tag of the thing

**An orders link**

- a web address makes what it is a link
- the www shorthand is given its scheme
- an apostrophe in the address is part of it
- anything else leaves it as words


## Projects

*test_projects.py — 132 behaviours*


**A register asset**

- the allocator will not reuse a projects id
- items resolves a project
- items still resolves the two asset kinds
- an id that is nothing is still a 404

**Its history**

- a new project says it was created
- a note lands on it
- a photograph alone is an entry  
  The note bar's other half, which a project gets for the same free.
- each entry s photographs are a group of their own  
  The big view's arrows walk the group the photograph was opened from, and a project has no gallery: each entry's photographs are the whole walk (MANUAL §14).
- an edit is recorded as a diff

**What it is about**

- a project can be about nothing
- a computer goes in and shows on both pages
- a part goes in the same way
- the note says why it is there
- adding it twice leaves it in once
- an id that is nothing is refused  
  A project is about things that exist.
- a project is not an item of another project  
  Members are computers and parts.
- taking it out says so on both
- deleting the computer forgets the membership  
  project_asset.asset_id has no foreign key behind it, so nothing in the database will do this.
- deleting a part forgets it too

**Tasks**

- one is added and shown
- a blank one is not a task
- ticking it dates it
- putting it back clears the date  
  A job that is not done has no day it was done on.
- it can be dropped
- another projects task cannot be ticked from here  
  A bare row id would otherwise reach across projects, the way a bare log entry id would reach across machines.

**Orders**

- one is added with what it cost
- it is dated today unless told otherwise
- a blank description is not an order
- marking it in dates it and back again clears it
- nothing becomes a part by arriving  
  An order is a note about a purchase, not a half-made asset.
- it can be cancelled
- another projects order cannot be ticked from here
- the total says how much of it is a total  
  A figure quietly missing the unpriced lines would look exactly as authoritative as one that was not.

**Money**

- what gets typed into a cost box
- nothing and nonsense are both not recorded
- not recorded is not zero  
  The distinction the total depends on: a line with no price is unknown, and counting it as free would make the total smaller than the truth.
- it is written back the way it is read

**The form**

- a project needs a name  
  The only thing it can be found by: a machine falls back to its manufacturer and model and then to its id, and a project has neither.
- what was typed survives the refusal
- an unknown status falls back rather than being stored
- the three dates are independent  
  A project can be finished without ever having been started -- the part turned up and it took an evening.

**Marking one done**

- one click finishes it
- the finish date is today where none was recorded
- a finish date already recorded is kept  
  It says when the work actually stopped.
- it is written into the history
- the button is there while there is something to finish
- there is no button once it is over  
  Done and abandoned both.
- a visitor is not offered it
- a visitor cannot finish one
- a project that is nothing cannot be finished
- a finished project leaves the menu of projects going  
  The picker on the entry forms asks what a thing arriving today could be joining, and a finished project is not an answer to that.

**The list**

- what is in hand comes before what is over
- it counts what is still coming
- an empty register says so

**The list on A phone**

- a count of nothing is an empty cell not a dash  
  A dash written into the cell would be content, and content is not something `:empty` can see past -- so the phone rule that drops the cell would never match and the row would carry three columns of nothing across the narrowest screen.
- a count that exists is written in
- the columns are labelled for the stacked view  
  Stacked, a bare "0/1" under a name says nothing.

**The rest of the site knows**

- the sitemap carries the projects
- a projects lastmod comes from its own history  
  Its history is log_entry keyed by its own register id, so it reads out of the same query the machines do rather than needing one of its own.
- the new project form is kept out of the index

**Deleting**

- it takes its own history with it  
  log_entry is keyed by a plain register id with nothing to cascade from, so the route clears it by hand.
- it takes its tasks and orders
- it leaves the hardware alone  
  Deleting the plan is not disposing of the machine.
- there is no disposal step in front of it  
  Unlike a machine.

**Who sees what**

- a visitor may read the list
- a visitor is sent to the login to edit
- a visitor cannot write
- what it cost is not shown to a visitor  
  The projects are public because what is being built is worth reading about.
- a visitor sees whether it has arrived  
  The rest of the row is as public as the machine it is destined for.

**Being found**

- the suggestion list offers a project
- a suggested project links to its page
- a project is found by something on order  
  The question somebody stood in front of a parcel actually asks.
- a project is found by a job on its list
- a project is found by its status in words  
  'active' is what the column holds; 'in progress' is what a person types.
- the projects page sifts itself
- sifting reaches the orders too
- a search matching nothing says so  
  Read off the page itself.
- the gallery says when projects match as well  
  A search bar that says 'anything' and quietly means 'the shelf' would be a search bar that lies.
- the gallery stays a gallery  
  The project matched, and did not become a card.
- a project does not leak into a machines search text  
  Both are keyed by a register id, so a history read for the wrong one would put a project's notes in a machine's haystack.

**The figures**

- the projects show up among the facts
- an empty register contributes no project figures  
  A figure is omitted rather than shown as a zero, the rule the whole pool follows.
- no figure says what anything cost  
  /stats is public and the cost column on a project page is not.
- the longest note tile survives it being on a project  
  log_entry is keyed by a register id, so the longest note can perfectly well be on a project.

**The api**

- a project is created and read back
- the status reads back in words as well  
  A caller should not have to hold this module's vocabulary to know that 'active' reads 'in progress'.
- an unknown status is stored as planned
- a project needs a name
- a patch changes only what it names
- a patch cannot take the name away
- a patch is written into the history
- the list can be narrowed to what is open
- the list can be narrowed to one status
- deleting takes the history and leaves the hardware

**The api lists**

- an item goes in and reads back with its kind
- a part reads back under its own kind  
  So a caller can build a link without knowing which table holds it.
- an asset that is nothing is refused
- adding the same one twice is not an error  
  A caller retrying a request wants the state it asked for, not a row about how it got there.
- an item comes out again
- a task is added ticked and dropped
- a blank task is refused
- another projects task is not reachable
- an order carries its cost in pence  
  Pence as an integer, because that is what the column holds and what it holds is exact.
- an order with no price reads back as null not zero
- an order is marked in and back out
- marking it in writes the history
- a blank order is refused
- an order is cancelled
- another projects order is not reachable
- the whole api is private  
  Unlike the pages.

**Its label**

- a project has one
- it comes small by default  
  A machine's is the 6x4 by default because it is read across a room.
- the full one is offered too
- the page offers both
- the code on it is the register address  
  Not /projects/<id>.
- scanning it reaches the project
- a label is not public  
  Printing is an owner's action, and the label carries the summary.
- no such project has no label
- the small one carries the state  
  What you want to know with the parcel in your hand, months later.
- the full one carries the dates it has

**The word up the end**

- each kind has its own word
- the word is on both sizes of every kind  
  Rendered rather than asserted on a string: the word is drawn as glyphs, so what this checks is that a label with one differs from the same label without, at both sizes and for all three kinds.
- a computer no longer says its type twice  
  The bullet went when the word arrived: it was saying the same thing in the most valuable line on the label.
- the word is centred by measurement not by eye  
  The glyphs stand to one side of the baseline, so the offset that centres them changes with the type size.
- the word is black  
  Not grey, which was the first attempt.
- the word keeps a wider margin than the body  
  A line of words can afford to lose a hair off a descender at the edge of the tape.
- the code still scans with the word beside it  
  The strip is taken out of the text column and not out of the QR: a code below the size a phone can see is worth less than a name that wraps.

**A small label stays on the label**

- a monitors specs all fit inside the label  
  RH-MN11's own label, which is what showed this up: the resolution line ran off the end and through the word at the other end on the way.
- the refresh gets a line of its own  
  Joined to the resolution it wrapped mid-figure -- "320x200 (CGA) 50" and then "Hz, 60 Hz" -- which reads as a fault rather than as two facts.
- a drives specs are unchanged  
  The joining that does hold: a floppy is "a 3.5-inch 1.44MB", one thing said and not two.
- a run with nowhere to break is cut and says so  
  A resolution or a part number has no space in it to wrap at.
- every kind of part stays inside


## Rate limit

*test_rate_limit.py — 6 behaviours*

- allows up to the limit then blocks
- the window slides
- keys are independent
- reset clears a key
- login blocks after too many failures
- a good login clears the count


## Reading the history

*test_reading_the_history.py — 33 behaviours*


**How long it has been here**

- the line says when it was acquired where from and how long held
- a visitor reads the line too
- for something disposed of the time held runs to the day it went
- with no date of disposal there is no figure
- with no acquired date the line says only where it came from
- with an acquired date and no source the line leaves the source out
- with neither the line is not there
- a project and a location have no such line

**Held for**

- years and months as a person would say them
- a date after the end gives no figure

**Notes first**

- the panel opens on notes and the photographs added as entries
- changes are what the register wrote
- all is both newest first
- with no notes yet it opens on all
- pressing notes there says no notes yet
- an address naming no view opens as the bare one does
- each view is a link of its own
- a visitor has the same three
- on a tabbed page the links stay on the history tab
- the history tab counts every line whichever view is open

**Coming back to the view you were reading**

- the note box sends the view and comes back to it
- a tabbed page keeps both the tab and the view
- deleting a line comes back to the view it was deleted from
- attaching a photograph sends the view too
- an address cannot be made to carry anything else back
- a project and a location come back to the view as well

**The latest twenty**

- a long history shows twenty lines and show all
- show all shows them all
- twenty or fewer has no show all
- a folded run counts as one line
- the twenty are counted in the view being read
- on a tabbed page show all stays on the tab
- a project and a location show twenty too


## Reflow

*test_reflow.py — 5 behaviours*

- no list is wider than the phone it is read on  
  The invariant, stated once over every page that has a table on it: more columns than fit means the table has been given one of the two answers.
- the files list is rows and not a table  
  The files list was the widest table on the site, six columns when logged in, and it pushed a phone 683px sideways.
- the box you type into asks for a width rather than demanding one  
  A `min-width` on a control is a floor the row around it cannot go below: 200px of it on the old re-file box held the files list open.
- a long filename cannot hold the list open  
  `overflow-wrap: break-word` on a cell breaks a word that has already been given its column, but leaves the column's minimum width at the whole word -- so the longest filename on the page decided how narrow the table could be.
- a link in what somebody wrote breaks anywhere  
  A URL in a note is one unbreakable word to a browser, and would set the width of whatever it sits in.


## Refused saves

*test_refused_saves.py — 47 behaviours*


**The shapes A computer is held to**

- a year that is not four digits is refused  
  Superscript digits are among them because Python calls them digits and int() does not; 99999 because it is more than the column holds; and five thousand nines because int() will not read that many.
- a topbench score that is not a whole number is refused
- a topbench score too big to keep is refused  
  A whole number, but past what the column holds, which was a server error rather than a refusal.
- an acquired date that is not a date is refused
- blank is always accepted
- answers in the right shape are saved
- a refused edit saves nothing and keeps the date on file

**The computer form comes back as typed**

- the summary counts what to fix and links each to its box
- the message sits under its box tied to it
- the refused answer is shown as it was typed
- everything else typed is kept
- the project picked for the work is still picked
- a new machine is still a new machine
- an edit still posts to its own machine
- a refused new machine raises no project
- photographs chosen are asked for again
- a form nobody got wrong says nothing of it

**A part is held to the same shapes**

- a year or date in the wrong shape is refused
- a refused edit saves nothing
- photographs chosen for a new part are asked for again
- a storage part without an interface comes back as the form
- the interface link has somewhere to land

**A refused new part keeps its place**

- a refused new drive for a machine still goes to its drives
- so does a part started from another for a machine
- an edit is never routed
- the type menu is told the form was refused
- the type menu asks on a refused form and keeps the machine  
  The rest is the script's, read from it as the stylesheet tests read CSS: a refused form counts as typed in, and the form fetched again takes the machine or part from the form's own boxes when the address has none.

**A part comes back as typed**

- a refused edit comes back with everything as typed
- so does a refused new part
- putting the refusal right keeps the specs

**What is on file is never the reason**

- its form shows the year as it is
- a machine with a short year on file saves a change to something else
- so does a part
- changing a short year to another is refused
- changing it to the year in full saves it and the history says so
- a topbench score on file is let off the same way  
  The API takes any whole number, a negative one included, and the box is hidden on a catalogue machine but still posts: a score like that on file blocked every save with a message under a box nobody could see.
- a part started from one with a short year is asked for the year in full  
  A new part has nothing on file, whatever it was started from.
- a year padded to four digits is refused
- the year box says when the year on file is short
- a year in full says nothing under the box
- a refused form names the year on file not the one typed  
  The refused form is drawn from the row the save has just written, which by then holds the 86.

**A project is refused the same way**

- one with no name is told so under the name box
- a date that is not a date is refused
- the refused date is shown as it was typed
- a refused edit saves nothing and keeps the date on file
- an item it cannot find left in the box on save is a thing to fix
- add item says so under the box and nothing else  
  Adding to the list saves nothing, so there is nothing yet to refuse -- not even a name that has not been typed yet.


## Restore script

*test_restore_script.py — 7 behaviours*


**It does nothing until the backup is whole**

- every archive is read through before the database is loaded
- it asks before replacing the database

**Its checks cannot pass by accident**

- the query in the table loop cannot read the loop s input  
  `docker compose exec` reads standard input.
- it counts the tables it checked against the dump
- a problem makes it exit non zero  
  So a cron job or a CI step that restores to prove a backup fails loudly.

**It leaves the site working not just loaded**

- it counts against the dump then migrates then checks the pages  
  In that order.
- it checks the pages the home page hid a fault behind


## Search suggestions

*test_search_suggestions.py — 39 behaviours*


**The match is marked**

- what was typed is marked in the name
- the runs put the name back together  
  Marking cuts the name up; it must not change a letter of it.
- the mark keeps the names own capitals
- every word typed is marked
- every place a word appears is marked
- a quoted phrase is marked whole  
  Quoted, it is one term and matched as one, so it is marked as one: the space inside it is part of what was asked for.
- words that overlap are marked once
- the tag is marked when it is what was typed
- a match somewhere else marks nothing  
  Found by its year, which the row does not print in the name: the row is offered, and nothing in its name pretends to be what matched.
- a project is marked the same way

**The way to every result**

- the last row counts every result
- it is there when every result already fits
- a single result is not called all
- it says the query as it was typed  
  Less the spaces either side, which nobody meant.
- it goes where enter goes  
  Enter with nothing lit submits the banner's form: a GET to / with the box as q.
- it follows the button text setting  
  It is a control, so it speaks in the installation's voice.
- nothing in either says so  
  A word neither the collection nor the catalogue holds: no rows, no last row, and the words the list shows instead.

**Models from the catalogue**

- a model nobody owns is offered and opens its page
- its row says none in this collection
- a model you own says how many are here  
  The count its page lists: machines and bare boards, disposed ones too.
- a model has no asset tag
- what was typed is marked in a models name
- a model is found by one of its styles  
  The name on the badge of the machine in front of you: the M24 was sold in the US as the AT&T 6300.
- a model is found by the name of its family  
  Printed under its name on its page, and often on the badge as well: the CD32 is catalogued as Commodore's, among the Amigas, and every MSX machine carries the name of the standard whoever made it built it to.
- a model is not found by its cpu or its paragraph  
  Neither is what the model is called, and either would offer the catalogue wholesale: dozens of its models were built round a 6502.
- a name that starts with what was typed comes first  
  The Osborne 1 is found by a style, the one in a tan case; the Tandons, the Tandys and the Tano Dragon are found by their names, and come before it.
- models come after everything in the collection  
  Into the room the collection leaves, and drawn below it.
- a model never takes the place of something owned
- the last row counts the collection alone
- only the catalogue matching says nothing in the collection does  
  And offers no last row: it would read "All 0 results", and open a page with nothing on it.
- a visitor is offered models too  
  The catalogue is public, and so is how many of each are here.

**How many rows**

- ten are offered
- a phone is offered four
- no more than ten are offered whatever is asked  
  The whole answer is the results page's to give, not this list's.
- a nonsense count is refused

**On A phone**

- the banners list is dressed as a suggestion list  
  It was the one listbox without the class, so it wore 0.1's rules -- anchored to the box's right edge at 380px, which on a phone put its left half off the screen.
- no rule is left for the old list
- the list spans the width under the banner  
  On a phone the list hangs from the banner rather than from the box, and runs from one side of the screen to the other.
- every row is tall enough for a thumb


## Seeing a label as it is set up

*test_seeing_a_label_as_it_is_set_up.py — 24 behaviours*

- each label has a picture of it among its settings
- the picture says what it is a picture of
- it is the label itself drawn for an example with nothing in the collection  
  Drawn by the code that draws the label, so it is the label and not a likeness of it; for an example, so a register with nothing in it yet has a picture.
- it is drawn from the settings on the page and drawing it keeps nothing
- before it is saved the picture is the label save keeps
- the example s tag is one the register never issues
- the example has every detail its sort of thing can have  
  Each detail alone, against none at all: a detail the example carries puts something on the label, whatever room the others would have left it.
- a location s label follows the list and its word tick
- each sort of example is drawn as that sort of thing
- a menu under the picture says what sort of thing the example is
- the first label starts on a part and the second on a machine
- it is drawn on the stock the label goes to
- a line under the picture names the stock
- the page hands the script every stock and where each agent prints  
  So the line under the picture can name the stock as the settings change, and the picture be given its size before it arrives.
- on a phone it is at the top and on a wide screen it stays in view beside  
  At the top of the group in the page's own order, so a phone has it there with nothing moved; beside the settings on a wide screen, and held in view while the list under them is worked down.
- with no script it is the label as saved and save draws it again
- the picture is behind the login like the page it is on
- a viewer is not shown it either
- a label or an example there is not is not found
- a setting the page could not have sent is drawn as saved
- a line under the picture says what the label has no room for
- with room for everything the line says nothing
- the line is asked again with the picture from the settings on the page  
  Before anything is saved, as the picture is.
- the line is behind the login and asks only of a label and an example there are


## Settings

*test_settings.py — 67 behaviours*


**Reaching the page**

- the page is behind the login  
  It changes the site rather than reads it, so it goes where the new and edit forms go: nowhere a visitor can reach.
- saving is behind the login too  
  The gate is on the method as much as the path: a page nobody can open is still a page somebody can post to.
- the menu offers it to the owner
- the menu does not offer it to a visitor  
  A link to a page that answers with the login is an invitation to a door that is not yours, and it is how the traffic link and the shortlist are already handled.
- a phone is offered it as well  
  A control the desktop menu has and the phone's More sheet does not is a control that does not exist on half the devices the register is used from, and the sheet is where a phone looks for all of this.

**What the site is called**

- it starts as the name the software ships with
- the name reaches the banner the rail and the tab  
  The page says whose collection it is in whichever of the two the width draws, so both carry it: a Side installation has the banner and the rail in its markup at once.
- a collapsed rail keeps the name in the tooltip on its logo  
  Collapsed, the rail has room for the logo and not the words beside it, so the logo's link carries the name as its title, the way every other item in the rail keeps its name when its words are put away.
- a screen reader hears the logo in the banner as the name once  
  The banner writes the name beside its logo wherever it shows the logo, a phone's included, so the words name the link and the picture's alt is empty: with the name in both, the name was read out twice.
- a screen reader hears the logo on the rail as the name once  
  The logo's alt stays the name, because collapsed the rail puts away the words beside it; so the words are the ones kept from a screen reader, which heard the name from the picture and then again from them while the rail was open.
- the name reaches a shared link  
  What a link unfolds into in a chat window is the site introducing itself to somebody who has never seen it.
- an empty name goes back to the shipped one  
  Blank is not a name, and a site with no name in its banner is a site that looks broken rather than one that looks unnamed.
- the api documentation keeps the software s name  
  The installation is renamed; the software is not.

**The look**

- the looks offered are the ones there is a stylesheet for  
  The page reads the design data rather than a list of its own, so it cannot come to offer a look nobody generated a stylesheet for -- which would be a face that paints the site in the default and says nothing.
- a site wears the default look and says nothing  
  No attribute, and no second stylesheet fetched to say what the tokens already say: the default preset is what tokens.css declares on :root.
- a chosen look is on the page before it is painted  
  Server-rendered like the theme beside it, and for the same reason: a look applied after paint is the wrong colours flashing on every page.
- the look and the theme are two answers and not one  
  The preset says which pair of looks; the theme says which of the two.
- a face shows both a light and a dark half  
  A preset is two sets of colours and the reader's device picks between them, so a face showing one of them is a promise about half the site.
- the chosen face says so in words  
  An outline is a colour, and somebody who cannot see the outline is left guessing which of seven is on -- so the answer is also written down.
- the faces are one group of radios  
  Radios and not buttons: it posts with no script, it is one stop for the Tab key, and the arrow keys move the choice, all of which come free from the control the browser already has (accessibility-standards).
- the input is hidden without being taken off the page  
  `display: none` would take the radios out of the tab order and leave the picker reachable by the mouse alone.
- a visitor is not offered the look at all  
  It is the installation's, not the device's.
- a query string cannot dress the site  
  The look comes from the setting and from nowhere a stranger can type.
- a name the register does not know comes up in the default  
  The value is spent on a stylesheet's path, so it is checked against what exists rather than trusted: a row edited by hand or a variable with a typo in it leaves the site in the default look, not in none at all.
- a pinned look is shown and refuses an answer  
  Like any other pinned setting: the environment is the deployment speaking, and the faces grey rather than take a click that a restart would forget.

**Search engines**

- a site is listed by default  
  A catalogue meant to be found wants to be found, so the box that would stop it is the one you have to tick.
- blocking tells every page not to be filed
- a page that was already private stays that way  
  The login page has said noindex on its own since long before this setting, and leaving the setting on must not publish it.
- the crawler is still let in  
  A crawler refused entry in robots.txt never reads the page, never sees the instruction not to list it, and files the address anyway from whatever links to it -- so asking to be left out means letting the crawler in.
- the sitemap stops being advertised  
  Asking not to be listed while handing over a list of everything to list is two answers to one question.

**Photographs**

- photographs are watermarked by default
- turning it off serves the photograph unmarked  
  The original on disk was never touched, so there is nothing to undo: the mark stops being composited in and what is served is the file.
- a reference photograph is never watermarked either way  
  Marking somebody else's picture would be claiming it.
- the montage is rebuilt rather than kept as it was  
  A share card made of four photographs has the mark composited into it too, and it is cached by content -- so the flag has to be part of what names the file, or turning it off leaves every card as it was.

**The theme**

- a site follows the reader s system by default  
  No attribute on the document element is what lets the stylesheet's prefers-color-scheme block decide, which is the rule it is guarded by.
- a chosen default is on the page before it is painted  
  Server-rendered rather than left to the script, because the script that reads the browser's own choice runs before paint for exactly this reason: a theme applied afterwards is a white flash on every page.
- the default is chosen from a menu  
  A menu and not a row of buttons, because the list is expected to grow and a fourth choice should cost a line rather than a redesign.
- the menu button is still there  
  The device's own choice is made where it always was, on any page, and goes on overruling the default.

**Set in the environment**

- the environment wins  
  A deployment that set the variable has said something deliberate, and a click that was forgotten at the next restart would be worse than one that never happened.
- saving cannot overrule it
- the pinned control shows the value and refuses to be changed  
  The pinned value is off, so the box is unticked -- and cannot be ticked.
- the page says once what greyed means  
  A control that will not take an answer has to say why, or it is a bug report -- the same rule ADR-0019 applies to the open site.
- nothing pinned says nothing  
  There is no such thing as a greyed option on this installation, so an explanation of what one would mean is noise.
- unsetting it hands the setting back  
  Which is the way out the manual promises: change it where it is set, or unset it and the page has it again.
- an empty variable is not a pin  
  Compose passes `${RHDB_WATERMARK:-}`, so an unset variable arrives as an empty string rather than as nothing at all -- which is how a whole stack would otherwise come up pinned to a value nobody chose.

**The type**

- the pairings offered are the ones there are rules for
- a fresh install wears the preset s own faces  
  No attribute, and no stylesheet fetched to say what the preset already says.
- a chosen pairing is on the page before it is painted  
  Server-rendered like the preset and the theme beside it: faces swapped after paint are a page that reflows while it is being read.
- the pairing is linked after the preset that named the faces  
  Both selectors are a root and an attribute, so the order of the links is what decides -- and an owner who asked for Ledger has asked to overrule Phosphor's own monospace, not to be overruled by it.
- a pairing nobody offered leaves the preset s faces standing  
  Saved through the form it cannot happen; in a row somebody edited by hand it can, and the page is what has to answer for it.

**The button text**

- a new installation capitalises its controls
- lower case lowers the first word of a control  
  The same button, the other voice.
- a label a legend and a heading keep their capitals  
  They name a thing rather than ask for an action, and a page that lower-cased them would read as a page with a fault.
- an acronym keeps its capitals either way  
  `API docs` and `OK` are spelt that way on purpose.
- the case is chosen from a menu of two
- the filter asks the setting on every page  
  Not read once at import: the page saved a moment ago is the page the next render is written in, the way the site's name already is.
- so do the words a template writes out itself  
  `{{ 'Add item' | ui }}` names its words in the template rather than handing them over in a variable, and Jinja works a filter over a constant out once, when it compiles the page.

**How the page reads**

- a control says what it is and the reason is behind it  
  The rule the whole page is built on: the label is a few words and the paragraph that used to sit under it is a tooltip on the row.
- the settings are grouped into named sections  
  A flat list of four is a list; a flat list of fifteen is a search.
- a setting written out of place joins its own section  
  Rather than opening a second fieldset with the same legend, which is what filtering per section would do and nothing would have caught.
- the short menus stand two abreast  
  Four menus of four words each, stacked, push the switch under them and the save button off a laptop screen.
- every row carries its reason  
  One tooltip per setting, so none of them is the one that was forgotten and left a control with nothing behind it.

**Saving**

- a saved setting survives the page  
  It is in the database and not in the process, which is the difference between a preference and a mood.
- saving says so
- a setting is written once rather than row upon row  
  A key and a value, not a log.
- an unknown field in the form is ignored  
  The form is read through the definitions rather than written from, so a posted name that is not one of them cannot make a row.
- a choice outside its list is refused  
  Every choice on the page comes back as one of the words it was offered, and anything else is a form that did not come from the page.


## Settings tabs

*test_settings_tabs.py — 9 behaviours*

- settings is a row of tabs with the one you are on marked
- each section is a page of its own
- each page saves to itself
- saving one section leaves the others alone
- a viewer sees no row of tabs
- an administrator s menus offer settings and mark it on every tab
- a viewer s menus offer account and mark it
- the tab you are on is bold and underlined not coloured alone
- the row wraps and each tab is a thumb s height on a touch screen


## Share cards

*test_share_cards.py — 28 behaviours*


**What A grid page shares as**

- the gallery shares a montage of the photographs on it  
  It shared as the logo, so the front page of a collection of photographs looked like every other link to the site.
- a search shares the photographs of its own results  
  Not the gallery's: the card describes the answer that was shared, which is the whole reason a search is worth previewing.
- a browse slice shares the photographs on it
- the projects list shares its projects photographs  
  A project's own page already previews as the machine it is about; the list of them previewed as the logo.
- a page with nothing photographed still shares the site card  
  The fallback SITE_CARD was added for is untouched: a page with no photographs on it has no montage to make.
- the pages with no photographs on them keep the site card  
  Even with a photographed collection behind them.

**What goes on the montage**

- a card is the 1200 by 630 every preview slot wants
- one photograph fills the whole frame  
  Three corners and the middle.
- two sit side by side with the card between them
- three go as one large and two stacked
- four go as a grid read left to right
- at most four photographs go on one card  
  A fifth stops being a photograph at the width a chat client renders a preview.
- a tile is filled rather than letterboxed  
  A tall photograph in a wide tile is cropped to it, and a wide one in a tall tile likewise.
- the card carries the sites mark once and not per tile  
  Four watermarked tiles would put four marks on one picture, each cropped to wherever its tile's corner fell.
- a placeholder drawing is never tiled onto a card  
  The same rule a project's card already holds to: an outline of a computer reads as a broken image, which is worse than the site's own card.

**The card is made once and kept**

- two searches landing on the same items share one card
- changing a photograph makes the card again  
  The key carries each photograph's modification time, so a crop is a new URL rather than something needing to be invalidated -- the bargain img_url's ?v= stamp already makes, and what lets the card be cached for a year.
- a card is served as immutable for a year
- the card route opens a file by hash and reads nothing else  
  It never searches and never writes, so there is nothing a stranger can ask it to do.
- a card is fetchable without logging in  
  The one that makes the feature exist at all, and it was wrong first time.
- a query on the card route changes nothing
- the cache is capped  
  A query string is an unbounded key space even when the photographs behind it are not, and this route is anonymous.
- cards from an older build are missed rather than served  
  The lesson the watermark cache learned twice: name the directory after what went into it, so a change to how these are made misses the old ones.

**Only public photographs go on A card**

- a private project puts no photograph on the list card
- a visitors card is made of a visitors rows  
  The whole rule, and the one that matters.
- the owners own card may show more and that is not a leak  
  The owner's page names a card built from the owner's rows, so it can carry a photograph of something on a private project.
- the photographs on a card are ones the site already serves  
  Stated as a test because it is the reason the montage needs no gate of its own: it is made of pictures anybody may already fetch one at a time.

**The map and the manual say so**

- the decision is written down


## Site chrome

*test_site_chrome.py — 30 behaviours*


**The banner**

- the sections are written in sentence case
- the section you are in is the one marked
- the section you are in is said in weight not colour alone
- the menu is named for a screen reader
- new is offered only to the owner

**The menu**

- it offers the owner might sell traffic and log out
- it offers a visitor log in
- it holds the sections folded away at its top
- a visitor is not offered the api docs  
  `/docs` is behind the login, and what it answers a visitor is the browser's own password box rather than the site's login page.
- the phone sheet offers everything the menu does  
  One list, two renderings: a row added to one and not the other is a thing a phone or a desktop cannot reach.

**The foot of the page**

- no page carries a footer  
  The name is in the banner or the rail, and the API docs are beside the tokens they are for, so there is nothing left for a footer to hold.

**The browsers tab**

- every page is titled with the installations name  
  The tab is one of the places the Name setting reaches, so every page ends its title with this collection's name -- a model's page and the page for an address that leads nowhere included, which ended theirs with the software's.

**Where you are**

- one place is current at a time  
  Your account's address begins with Settings', so both entries could claim it; two marked is a screen reader told it is on two pages at once.
- the other settings pages still mark settings  
  Account takes the mark on its own page and nowhere else.
- the shortlist marks might sell  
  It is drawn in the site's chrome like any other page, so it says where you are like any other.

**Scan is offered only where there is A camera**

- the browser is asked for a camera and not only for the means to open one  
  getUserMedia is there in every desktop browser on an https page, camera or not, so asking only for that offered Scan to a desk with no camera at all, and pressing it opened a box that could only say so.
- and asked again when one is plugged in or taken away

**How it folds with the width**

- on a tablet the sections leave the banner  
  At 1000px rather than 900: a sixth section is about 80px more banner, and at 900 the room for it would have come out of the collection's name.
- and are found in the menu instead
- on a phone the banner keeps the name  
  With no footer, the banner is the only place on a phone's page that says whose collection a scanned label has opened.
- on a phone the bar takes over and scan goes with it
- beside the rail the banner puts its scan away  
  Scan is in the rail there, under the sections (MANUAL, "Where the sections sit"), and nothing is in both.
- the bars scan is drawn as the others are  
  No puck behind its icon and no rule of its own: the accent on the bar says where you are, and a second button in it said Scan was where you were.
- the bar is nowhere but a phone
- the bar sits above the home indicator

**The banner stays one row**

- the banner never wraps
- the search box gives way first down to a floor
- then a long name is cut short and the logo stays

**The scanner**

- it is drawn on the scrim as the full size view is
- its close follows the button text setting


## Specstruct

*test_specstruct.py — 55 behaviours*


**Scalars**

- keys map to columns
- aliases collapse
- unknown key is kept as an attribute
- keyless value is kept verbatim
- free form type keeps everything as attributes

**Numbers**

- memory amounts become kb
- a bare capacity is megabytes
- a bare cache is kilobytes
- speeds become khz and survive fractions
- capacity renders in the unit a person would type
- whole megabytes do not become fractional gigabytes
- a value that is not a number is kept not dropped
- zero is a value not an absence

**Count lists**

- slots parse into counts
- a single item renders without a count
- ports and ram slots are separate lists

**Storage geometry**

- chs splits into three numbers
- a malformed chs is kept as text

**Canonical order**

- keys come out in display order
- formatting is idempotent
- attributes come after the known keys

**The two sorts of drive speed**

- a spindle speed is still rpm
- a rating goes to its own column
- each renders in the unit it was read in
- a speed that is neither is still not lost  
  The same fallback every unparseable quantity has: kept verbatim rather than dropped on the floor.
- a medium says what the discs are
- an optical drive renders in the canonical order
- it reads back as it renders

**A bezel**

- the two keys map to their own columns
- they come last in the canonical order
- either alone survives
- a display records the same two  
  A monitor's front is plastic that was made in a shade and has yellowed since, exactly as a drive's bezel is, so it answers in the same words.
- a type with no bezel keeps the keys verbatim  
  A card has no plastic to describe, so on a type that is not asked the keys stay attributes rather than being quietly adopted.

**Drive capacity from geometry**

- the arithmetic is sectors of 512 bytes
- a geometry alone gives a capacity
- a stated capacity is never overwritten
- a stated capacity the columns cannot read still wins  
  It is the reader's figure either way; it stays verbatim and no number is invented to replace it.
- no geometry derives nothing
- a malformed geometry derives nothing
- only drives are measured this way
- a derived capacity survives being saved again  
  The rendered figure must re-read as the same number, or it would drift every time the part was saved.

**A display**

- the technology and the tube are separate columns
- a trinitron still counts as a crt  
  The whole reason for two columns: asking for every CRT finds this one.
- a screen size is tenths of an inch
- a whole size does not render a fraction  
  A 14" monitor is a 14-inch monitor, not a 14.0-inch one.
- a fractional size survives the round trip
- a refresh rate is kept as written  
  It stopped being one whole number when a screen was allowed to say it does several: 50 Hz for a television-rate mode and 85 for its best VGA one are both true of the same tube, and an integer could hold one of them.
- a refresh range is kept as written
- a dot pitch is micrometres however it is written
- a dot pitch reads back in millimetres  
  Which is how it is written on the box and how anyone would type it.
- a resolution is kept as written  
  A multisync tube does 640x480 through 1280x1024, and picking one of those to store as two numbers would be recording a fact nobody stated.
- a size that is not a number is kept not dropped
- the canonical order runs picture size signal plastic
- it reads back as it renders
- a screen is not measured like a drive  
  Only a display has a screen size, so the key stays an attribute on anything else rather than being read as inches.


## Stats page

*test_stats_page.py — 7 behaviours*


**The numbers page**

- it is on the v2 layout with a heading of its own
- the headline figure leads to everything it counted
- the tiles are stat tiles and one with a page is its link
- each ranked chart is headed and its names lead to what they count
- no 0 1 markup is left

**What the page does not say**

- a chart with nothing to count is left out  
  MANUAL.md: "A chart with nothing to count yet is left out ...
- one of a unit is said in the singular  
  A register started today is one day old, and an average item made last year is one year old: "1 days" and "1 years" are what the page used to say.


## Storage locations

*test_storage_locations.py — 75 behaviours*


**A location**

- it takes a tag from the registers pool
- its label address opens its page  
  /items/<tag> is the address every label carries, whatever the tag is.
- new location makes one and opens its page
- the form offers the eight kinds
- a kind it does not offer is refused
- a name is required
- inside says which location it is in
- inside left blank is the top of a tree
- a location cannot be put inside itself
- or inside anything that is inside it
- an empty box stays on the register  
  An empty crate keeps its name and its label for the next time it is filled.

**Deleting A location**

- a thing in it is kept and left nowhere
- so is a location in it with its contents
- an empty one is deleted
- empty into the location above puts its contents where it was
- merge into puts one spelling of a crate into the other  
  What the upgrade leaves behind when a crate was typed two ways: everything in the one moves into the other, which keeps its tag, and the first goes.
- merging a location into its own contents is refused

**A locations page**

- it shows the path each step a link
- it shows its name tag kind and notes
- it lists the locations inside with what each holds all the way down
- it lists the things kept in it
- a part fitted in a machine here is not listed again  
  It goes where the machine goes, and the machine is listed.
- something disposed of is not kept anywhere
- an empty location says so
- its label panel prints its labels
- its history says when it was made
- its path starts from the list of locations

**Every location**

- each location is listed under the one it is inside
- each says its kind its tag and what it holds all the way down
- the locations in one place are in order of name numbers as numbers
- each name opens its page
- an empty location is listed too
- an administrator can add one from the top of the list
- a viewer reads the list and is not offered to add to it
- a register with no locations yet says so

**Where A thing is**

- the row shows the whole path each step a link
- the locations notes are under it
- also here leads to the rest of the box
- nothing else there is no also here
- a fitted part shows its machines location and says so
- moving the box moves what is in it  
  One edit, to the box: the thing inside is somewhere new at that moment.

**The location box**

- it offers every location by its path
- the part form offers the same
- choosing a path puts it there
- a tag will do
- a name that matches no location makes one at the top
- a name two locations share is refused rather than guessed
- the tag of something that is not a location is refused
- blank is nowhere recorded
- the form shows the path it holds
- a new machine can be put away as it is entered

**Searching by where things are**

- a search for the top finds what is at the bottom
- a search for a locations name finds what is in it
- a part in a machine in a box is found by the box
- a thing that has left is not found by where it was  
  Its history says it was in the loft; the search is for what is there now.
- the suggestions offer locations with their paths

**A tag in the search box**

- enter on a tag opens the thing
- and a location
- a scanned label url does the same
- a tag nothing has is an ordinary search
- a visitor is not taken to a private project
- nor to a location while locations are not shown

**The api**

- a thing reads back its locations tag and path
- nowhere recorded reads back blank
- a name matching one location means that one
- a name matching none makes one at the top
- a name matching several is refused with the tags
- location path is ignored if sent
- the list gives each location with its path
- one location comes with what is in it
- a patch renames and refiles
- a parent inside itself is refused
- an unknown kind is refused
- delete leaves what was in it nowhere  
  A box is where things are, not what they are made of (ADR-0036).
- delete of an empty one goes through


## Storage mode

*test_storage_mode.py — 58 behaviours*


**Scanning A location**

- it opens and says what is expected there
- an empty one says empty
- a tag in any case will do
- so will the url a qr code holds

**Scanning A thing**

- one already here is found
- one recorded elsewhere is moved in there and then
- one recorded nowhere is moved in too
- the move is recorded as by scan
- undo puts it back and says so in the history
- scanned twice it changes nothing

**A part scanned with nothing open**

- says where it is and moves nothing
- and a location scanned after it takes nothing with it

**Next**

- until then a location scanned goes inside the open one
- a location already inside the open one is found
- undo puts the box back
- a box into its own contents is refused
- next closes what is open so the next scan opens
- without a script next comes back to the page
- a location closed is still in the report

**Fitting parts in A machine**

- a machine scanned with nothing open opens
- a part scanned into it is fitted and taken off its shelf
- one already in it however far down is found
- a machine or a location scanned into it is refused
- a machine scanned onto a shelf is put there with what is in it
- the report says what was fitted

**A fitted part**

- scanned into a location it is taken out of its machine
- undo puts it back in its machine as well
- undo is refused when its machine has since been deleted  
  There is nothing to put it back in, and saying so beats a server error (ADR-0036): the part stays where the scan put it.
- undo is refused where it would mount a part on its own host  
  Taken off its card by a scan, and the card mounted on it since: putting it back would mount each on the other (MANUAL §1, "Two tables"), so nothing moves and the panel says why.
- scanned where its machine is it is found and stays fitted

**What is refused**

- a code that is not a tag here
- a tag nothing has
- a project
- something disposed of

**A round is kept**

- storage mode opened again carries on where it was
- without a script a scan comes back to the page

**The report**

- it says what was found
- and what moved in from where
- and what was not scanned
- and what was not recognised
- what was not scanned stays where the register has it
- record as missing writes it on each things history
- recording twice writes each line once
- finishing closes the round

**The page**

- a round starts by asking how you are scanning
- a round already going is not asked again
- with nothing open it says scan a location or a machine
- with a location open it says what to scan into and where that is
- each answer carries what the prompt says  
  The script redraws the prompt from the answer, as a reload would draw it.
- next is offered only while something is open
- the scan box listens without an on screen keyboard
- without a script it is a box and scan it  
  The box is put away by the script, so with none running it is there.
- it says whether it is ready for a scan
- a whole code is taken without waiting for enter  
  The script's own pattern, asked what the manual promises: the seven characters a barcode holds, or the whole address a QR code holds -- the one the labels print, slash and all, so a scanner slow between characters has not finished until it has typed the slash.
- its controls are there
- its buttons are the sites own size  
  A size of its own made the audit look like another site, for thumbs that a scanner's trigger had already taken the work from.
- the camera scan is offered
- there is no switch for moving boxes  
  A box scanned while a shelf is open goes onto it, so moving one needs no switch -- and a switch was a special case nobody could predict mid-loft.


## Storage visibility

*test_storage_visibility.py — 21 behaviours*


**With show locations off**

- it is off by default
- a visitor gets nothing here for a locations page
- the same answer as for a tag nothing has  
  Not a login prompt, which would say there is something to log in for.
- its label address is not followed for a visitor  
  /items/<tag> answers 404 itself, rather than redirecting to a path that would say the tag is a location.
- its labels answer nothing here
- its photographs are not served to a visitor
- a visitor is not shown where a thing moved  
  The history is public, and a move says where something is kept.
- a visitors search does not match on a location
- a visitor is not offered a location by the suggestions
- a signed in viewer sees them all the same
- a visitor gets nothing here for the list of locations
- and is not offered the section  
  Not in the banner, the rail, the ⋯ menu or the phone's More, which are all in the page whatever its width: a section that answers 404 is a section saying there is something being kept back.
- a signed in viewer is offered the section

**With show locations on**

- a locations page is as public as an item page
- so are its photographs
- and the moves on an items history
- and a visitors search finds by them
- and the list of locations with its section

**The audit is for administrators**

- a viewer is turned away
- a visitor is asked to log in
- a viewer cannot scan


## Stylesheet

*test_stylesheet.py — 8 behaviours*

- every control given its own size is listed for touch  
  iOS zooms the page when it focuses a control whose text is under 16px, and does not zoom back out.
- a bare box is 16px on a phone too  
  Every box the templates write today carries `.input` or `.select`, which the list above covers.
- a primary button reads against its own fill  
  The dark theme's accent is a light blue, chosen to carry on a dark page.
- a danger control reads against the page  
  The register's warning colour is a brown picked for a white page; on the dark one it fell to 3.7:1 against the background it sits on.
- the two dark theme blocks agree  
  Dark is declared twice: for the system preference and for the explicit toggle.
- an accent fill states the text colour on it  
  A rule that fills something with the accent and leaves the foreground to be inherited gets whatever the surrounding rule set, which in the lightbox was a fixed white -- unreadable once the dark theme made the accent a pale blue.
- every wordless fill is still there  
  An exception nothing needs any more is a hole left open for the next one.
- a warning banner can be read  
  A banner carries the words of a disposal, a rejected form or a refused login in the page's own foreground colour.


## Stylesheet lint

*test_stylesheet_lint.py — 9 behaviours*

- no colour is stated outside the token files  
  A colour written into a component is one no preset can change and no contrast test reads.
- the spacing is on the scale  
  Every gap, padding, corner and rule is a token, 0, 1px, or a named exception with its reason.
- every exception to the scale is still used  
  An exception nothing needs any more is a hole left open for the next one.
- a utility carries layout only  
  utilities.css is for one-off arrangement.
- a rule that fills with the band says what is written on it  
  A v0.2 band may be dark -- black in Rubber Key, brown in Breadbin -- and only `band-text` and `band-muted` are held to it.
- the one wordless band is still there  
  An exception nothing needs any more is a hole left open for the next one.
- the design system is the whole of the styling  
  The look is the token files, components.css, utilities.css and the generated /style/data.css: one vocabulary, and no second stylesheet outranking it.
- every class a template writes is drawn or is a hook  
  A class nothing draws is a promise the page makes and the stylesheet does not keep: `.flex` and `.srow` were written into the file pages and drew nothing, because the rules they named had been 0.1's and gone with its stylesheet.
- every hook is still written  
  A hook nothing writes any more is a hole left open for the next one.


## The agent on the other machine

*test_the_agent_on_the_other_machine.py — 26 behaviours*

- it claims prints and reports in one pass  
  The whole of what it does, done once.
- it prints everything waiting not just the first
- it asks for as many copies as the job says
- one copy does not ask for a number  
  `lp -n 1` is the same as `lp`, and a command line that says only what it means is one somebody can read in a log.
- it tells cups what roll is loaded  
  The label is rendered at exactly the size of the stock, so the page has to be that size too.
- saying nothing about the roll leaves the printer to it  
  Somebody who has set the default on the printer itself, which is the other right answer, should not have it overruled by a blank.
- it fetches the format the job asked for
- nothing waiting is a quiet no  
  An agent asks for ever; an empty queue must not print, must not report and must not read as a fault.
- a printer that refuses is reported back in its own words  
  So the answer to "why has nothing come out" is on the screen in the room the label was sent from, rather than in a log on a Pi under a bench.
- a wrong key stops rather than retrying for ever  
  A key the register does not know will not start working.
- the unit does not restart a wrongly set up agent  
  The other half of it, and the half that actually stops the storm: the agent can exit as deliberately as it likes if systemd starts it straight back up.
- being rate limited is reported rather than raised  
  What a restart loop earns itself.
- the right key is never rate limited  
  Only a wrong secret is counted, so an agent whose key is put right works at once rather than serving out somebody else's five minutes.
- an item deleted before it prints is let go  
  The register has already failed the job by the time it answers, so there is nothing for the agent to print and nothing for it to report.
- a dry run prints nothing and leaves the label to look at  
  For proving the connection on a machine that has no printer attached yet, which is the state this was written in.
- check says the key works and puts back what it took  
  A claim is a state change, so a check that finds a job has taken somebody's label off the queue.
- check shows enough of the key to compare but not the key  
  The fault it was written for is a key that differs from the server's in a way neither machine can see.
- check says when a key is too short to be one  
  Rather than printing most of a short key while claiming to hide it.
- check on a wrong key says what to look at  
  Including the one that had cost the most: an edited unit file is not read until daemon-reload, so a key somebody has just fixed can sit unused.
- check notices whitespace round a key  
  A key pasted with a trailing space is a key that looks right in every place somebody would look at it.
- it needs to be told where the register is  
  Rather than defaulting to something and failing somewhere less obvious -- and as the same "I am set up wrongly" exit the unit refuses to restart on, because an address nobody gave it will not arrive by trying again.
- the label is not left lying about after it prints  
  A register behind a login does not leave its labels in /tmp on a machine other people use.
- the service file matches the script it starts  
  The unit file is what actually gets installed, and a wrong path in it is a fault discovered over ssh on a machine in another room.
- the unit sets nothing the script does not read  
  A variable in the unit that the script ignores is worse than no variable at all: somebody sets it, nothing happens, and there is nothing to say why.
- the script reads nothing the unit leaves out  
  And the other direction: a variable the agent needs and the unit does not mention is a service that starts and immediately gives up.
- it says what it did  
  The journal on the Pi is the only place anybody can look when the register says a job failed but not why.


## The database url is required

*test_the_database_url_is_required.py — 4 behaviours*

- uses the configured url when present
- refuses to start without one
- says how to set it rather than only that it is missing
- the message carries no password anybody could paste


## The dymo labelwriter s larger labels

*test_the_dymo_labelwriter_s_larger_labels.py — 8 behaviours*

- each is a stock the register knows at its own size
- either label can be set up on it
- neither is offered as the bluetooth printer s size  
  Bluetooth is a Niimbot's, and a LabelWriter is not one.
- a print agent can be loaded with either
- each is laid out as a small label  
  Smaller than a 6x4 sheet, so the small label's shape: the code at one end and the words beside it (MANUAL §13, "The stock decides the shape").
- its picture is the label in the labelwriter s dots
- its pdf is turned the way the labelwriter feeds it  
  Short side first, as the tape's is: the label goes through the printer across the head and then along the roll.
- the manual names every stock an agent can be loaded with  
  The list an agent's stock is chosen from, which every new stock has to join.


## The label panel shows the label

*test_the_label_panel_shows_the_label.py — 10 behaviours*

- every label panel shows the small label above its buttons
- the picture is named for what it shows  
  It is content, not decoration: a screen reader is told what it is a picture of rather than reading out a filename.
- a visitor is shown no picture  
  The panel is the owner's, and so is the picture.
- without a script the picture is of the pdf  
  The markup's button is a link to the PDF, so the markup's picture is the PDF's label -- on the 51x19mm tape -- whatever the site sends a label to.
- the picture is the size its markup says  
  So the panel keeps its shape while the picture is on its way, rather than jumping when it lands.
- the picture for a pdf is the small label the pdf carries  
  The same label drawn as the printer's dots rather than as a page: same stock, same layout, the small one.
- there is a picture for every place the small button can send it  
  The same list the button and the settings page are given, from the same place: a printer with no picture would be a printer the panel cannot show.
- over bluetooth the picture is drawn on the roll the printer has  
  The size Settings → Labels says the Bluetooth printer is loaded with, and the very file the script fetches to send it: the picture is not a likeness of the label but the label.
- sent to a print agent the picture is what the agent prints dot for dot  
  Compared with the bytes the agent is handed for the same label, so a line the printer will cut short is cut short on the screen first.
- anything going to a 6x4 printer is pictured as the full layout it gets  
  The stock decides the shape (ADR-0037): a 6x4 sheet has room for the full layout, so a label sent to one is laid out as a full label -- a part's as well as a machine's, which is the one change the rule makes -- and the picture is that, not the small layout stretched over a sheet.


## The niimbot packets

*test_the_niimbot_packets.py — 15 behaviours*

- the checksum rule matches what a real printer sends  
  Command, length and every byte of the data, exclusive-ored together.
- every packet is wrapped the way the driver wraps one
- the driver sends the commands it means to  
  The numbers are the protocol's, and a keystroke's difference between 0x83 and 0x85 is a printer that does nothing and says nothing about why.
- the driver waits for the answers those commands have  
  Every one of them is the command plus one, except the four that are not -- which is exactly why they are written down rather than worked out.
- it says which printers it is for  
  Other models differ in the print sequence rather than in the framing, so a driver that quietly claimed to be general would fail on a D11 in a way nobody could read.
- it says where it came from  
  It is a reimplementation of somebody else's reverse engineering, and the licence it was read under asks for the notice that honesty would ask for anyway.
- the chooser looks for the name as well as the service  
  A NIIMBOT serves that service and does not necessarily advertise it -- an advertisement has 31 bytes and these printers spend them on their name.
- there is a way past a chooser that shows nothing  
  Filters behave differently in Bluefy, which is the only browser that reaches Bluetooth on iOS, and differently enough that the Web Bluetooth group has an open report about it with no answer in it.
- picking the wrong thing from the wide chooser says so  
  In a list of every radio in the room it is entirely possible to pick a pair of headphones, and "no suitable characteristic" is not a sentence about that.
- a refused connection says what to do about it  
  A BLE printer talks to one thing at a time, and the thing holding it is almost always the vendor's own app.
- a row of a few dots is a list of where they are  
  Not an optimisation, and not optional.
- the driver sends that packet for a row of a few dots
- the driver uses the numbers the protocol uses  
  `SINGLE_COLOUR = 1` cost a day of looking at labels.
- a status reply is read for what it says not that it came  
  page is two bytes, then how far through printing and feeding, then -- in the long form only -- the error.
- the driver waits for the page rather than for an answer


## The numbers page whatever the counts hold

*test_the_numbers_page_whatever_the_counts_hold.py — 4 behaviours*

- slots sockets and ports with no count are left out of the figures
- a socket of no type is counted but never named
- a machine whose chips have no count has no figure for them
- a spare of no type is looked for among the others


## The photo editor

*test_the_photo_editor.py — 37 behaviours*


**The markup**

- the big view is a dialog
- it is named for what it shows  
  The photograph's own name -- "Controller, photograph 2 of 3" -- on the view and on the photograph in it.
- the crop box has a handle at each corner
- the crop box is reached by the keyboard and says what it is
- how to crop is written on the toolbar  
  In the markup, where it is read, and not in a tooltip.
- a tuned photograph is marked and offers undo
- the tools read in three groups
- every tool is named in words
- a visitor sees the count and none of the tools
- the count is under the photograph where the tools join it

**The photographs on the page**

- carry no buttons of their own  
  Their tools are in the full-size view (decision 27).
- each says whether it is the default and a reference
- a location s are not offered reference

**The routes**

- default photo from the big view comes back to it still open  
  Under its new name: the default is the file named for the item.
- default photo from anywhere else still goes to the page
- and on the tab it came from
- reference from the big view comes back to it still open

**The stylesheet**

- each handle is a 24px target
- apply crop is the primary on the scrim without a fill
- apply and cancel are wide on a phone
- delete reads as the destructive one  
  Colour is what says this tool is not like its neighbours, in the scrim's own danger shade: the page's is unreadable on the dark.
- on a phone the photograph is edge to edge
- on a phone the rows part the groups rather than the rules  
  Wrapped, a rule is left hanging at the end of a line with nothing after it.
- the scrim outside the box stops at the photograph
- the dialog fills the window and shows only when open

**The script**

- the view takes the focus and gives it back
- esc cancels a crop before it closes the view
- crop gives the box the focus
- the box starts at the whole photograph less a margin
- the arrow keys move the box while it has focus
- shift and an arrow resize it
- enter on the box applies the crop
- its size is said after each key
- the arrows stay on the photograph while cropping
- the rest of the toolbar steps out while cropping
- any corner resizes it
- the page still sees an open big view


## The port letters are on the form

*test_the_port_letters_are_on_the_form.py — 3 behaviours*

- every letter the box reads is printed under it
- the box is described by them  
  For a screen reader too: the key is the box's description, not a paragraph that happens to sit near it.
- they are there when a card is edited as well


## The published images

*test_the_published_images.py — 15 behaviours*


**Compose names the published images**

- each service built here names the image a release publishes  
  api-init runs the app's image before the app starts, so the two name one image and one pull serves both.
- unless told otherwise the tag is the release this checkout is  
  So a checkout of a release's tag pulls that release's images.
- an installation that builds rather than pulls still can  
  deploy.sh builds from the checkout, under the same names, so to `docker compose up` a build and a pull are the same image.
- a new env leaves the release to the checkout  
  A number copied into .env would stay behind when the checkout moved on, and the next pull would fetch the old release's images for the new code.

**A release publishes them**

- a release tag starts it
- both images are built for both architectures
- each architecture is built on its own  
  Not one runner pretending to be the other: under emulation, the arm64 half of a build takes far longer than the amd64 half.
- the tags are the release and nothing that floats  
  0.2.0 and 0.2, and never latest: like every other image in the compose file, it changes when an installation says so.
- a tag that is not the release the code names publishes nothing  
  The Settings page names the release from __version__, so an image published under another number would tell its administrator the wrong version.
- a pull request builds them and pushes nothing  
  A lockfile or a Dockerfile meets arm64 in review, not on release day.
- every action is pinned to a commit  
  This workflow can publish under the project's name, and a tag can be moved under it.

**The tool server is built from its lockfile**

- its dependencies are pinned
- the tree behind them is locked
- its image installs the lock and nothing else
- dependabot keeps it current as it does the apps


## The survey agent

*test_the_survey_agent.py — 30 behaviours*

- a question is answered beside it  
  The machine asks before it tests anything, so that a machine the register knows is named on its screen and nothing is asked of whoever is there.
- a question is not a survey  
  Asking writes nothing: the serial number in a question is recorded when the survey that carries it arrives, and not before.
- a question goes with the roms it names  
  So the register can say what a card is by its ROM before the tests.
- a question sends no rom from outside its own folder
- a report is sent and its receipt written beside it
- a report is sent once  
  SENT is a folder inside the one it watches, and what is in it has gone.
- a report still being written is left alone  
  A report is sent once it has been left alone for ten seconds.
- the receipt is lines a dos screen can show  
  The survey program shows it as it is: short lines, in the machine's own character set, ending the way DOS ends a line.
- its roms go into sent with it
- reports in folders inside it are sent too  
  A boot network may give each machine a folder of its own.
- a file with no rhdb section is not a report  
  Notes, a README, a soak's log: the folder is a shared drive, and the agent sends only what a survey program wrote for it.
- a report copied in from a floppy is sent like any other  
  A machine with no network carries its report on a floppy, and the file keeps the date it was written.
- a soak still running is left alone  
  A soak rewrites its report after every pass.
- a soak that stopped is sent
- a soak left alone for an hour is sent as it stands  
  Because the machine was switched off part-way, which is how most soaks end.
- a report the register refuses moves into refused with the reason
- a refused report says so where the machine is waiting  
  The machine waits for a receipt; one that never came would leave whoever is at it watching a screen that will not change.
- a report it could not deliver stays and is tried again  
  An agent with no register to talk to is not an error: the report waits in its folder until it can be sent.
- a report the register fails on holds nothing else up
- a report the register fails on is tried again less and less often
- every name it writes fits eight characters and three  
  So a DOS machine can read every file the agent writes.
- a wrong key stops rather than retrying for ever  
  A key the register does not know will not start working, and asking again for ever would hide the one fault a person has to fix.
- check says the key works
- check on a wrong key says so in the code the unit stops on
- it needs to be told where the register is
- it needs to be told which folder to watch
- the service file matches the script it starts
- the unit and the script agree on what is set  
  A variable in the unit that the script ignores, or one the script needs and the unit leaves out, is a service that does nothing and says nothing.
- the unit lets it write in the folder it watches and nowhere else  
  It moves what the machines left and writes beside it.
- the unit names what the manual names


## The surveys page

*test_the_surveys_page.py — 46 behaviours*


**Reading it**

- anybody signed in can read the surveys
- a visitor is shown none of it
- only an administrator can act on a survey
- waiting comes first and then newest first
- the page shows waiting above the rest
- a survey with a failed test is marked

**Filing A survey that waits**

- file does what the tag typed at the machine would have done
- filing that would take a part out of another machine says so first
- new computer opens the form with what the survey found
- new computer starts with the topbench score the survey read
- saving the new computer files the survey against it
- new motherboard opens the part form with what the survey found
- saving the new motherboard files the survey against it

**Answering on the page**

- a survey waiting on an answer has done everything else
- new part makes it as n at the machine would
- link joins a part the register has
- leave out leaves it out
- part of the machine is an answer a card may be given
- an answer can be changed afterwards

**The row the answers stand in**

- the answers stand in a row of their own under the thing
- a box stands with the button that sends it  
  The tag box means nothing a line away from Link, so a box and its button are one flex item -- the row wraps between answers, never inside one.
- a box is named for the ear and sized for what it takes  
  The button beside a box is its visible meaning, so the box's label is there for the screen reader alone (`.sr-only`); a caption floating over every box was much of the clutter.

**A surveys page**

- it shows the report as the program wrote it
- it shows the machines own clock beside the real one
- it shows how the machines memory was worked out  
  The total, the two figures it came from, and how the survey program found the memory above 1 MiB where it says.
- it shows the machines topbench score where topbench ran  
  Beside the machine's clock, and nothing where the survey program did not run it.
- it shows the text in each rom
- it shows what was read that differs from the record
- it shows what the survey corrected
- it shows a topbench score it changed
- it shows what it filled in on each part
- it shows what was expected and not found
- delete removes a survey and keeps what it filled in
- delete keeps what it corrected

**Seen**

- seen lists each serial number and address with what it belongs to
- seen says a plug and play card or a monitor is one
- seen says where and when each was last seen
- each opens the last survey that read it
- signed in a search finds a serial number a survey has seen  
  So the number on a drive's label says where that drive has been, even if it was never made a part.

**Who sees what**

- a visitor is never shown an ethernet address
- a visitors search never finds an ethernet address
- an ethernet address is never printed on a label
- a hard disks serial number is public once it is a part
- a serial number that belongs to nothing is kept from a visitors search
- a visitor sees the survey line and not the link to it
- the survey pages are walked with every other page  
  So they are held to the content policy and the accessibility rules like the rest (ADR-0021, ADR-0014): those tests walk this list.


## The three steps

*test_the_three_steps.py — 8 behaviours*


**An empty register**

- the owner is given the three steps  
  Numbered, because they are an order and not a menu: name the collection, add the first machine, print its label.
- naming the collection ticks its own step  
  The one step the screen can see the answer to.
- there is nothing to print yet  
  The third step waits on the second.
- the way to the first machine is on the screen  
  A step somebody has to go and find the control for is an instruction rather than a step.
- a visitor is told it is empty and no more  
  The steps are things only the owner can do, and a list of them is a list of what has not been done yet -- which is nobody else's business.

**Once there is something in it**

- the gallery comes back the moment there is an item  
  It goes as soon as there is one item and does not come back: not a tour, and nothing to dismiss.
- a search that finds nothing is not an empty register  
  Two different states that both draw no cards.
- the steps are the front page and not every empty grid  
  /for-sale draws the same grid from a narrowed list, and an empty one of those is a filter that matched nothing rather than a new installation.


## The version that is running

*test_the_version_that_is_running.py — 11 behaviours*


**The server tab says which version**

- it names the release and the commit
- a build not told its commit names the release alone  
  It has no way to find out, and a guess would be worse than nothing.
- it is on the server tab and not the others

**Only an administrator sees it**

- a visitor does not
- a viewer does not

**What counts as A commit**

- a commit hash is shortened and anything else is dropped  
  Seven characters is what git shows and what a reader compares by eye.

**The build is told its commit**

- the image takes it as a build argument and keeps it
- it comes after everything it would invalidate  
  An argument that changes on every build invalidates every layer after it, so it is the last thing the image is given: before it, the dependency tree and the code are cached as they always were.
- compose passes it to both builds of the api  
  api-init builds the same image; told something different, it would be a second build of it.
- deploy sh tells it
- the images a release publishes are told it  
  An installation that pulls has no repository to ask either, so the image arrives knowing: the commit the release was tagged on (ADR-0041).


## Tree

*test_tree.py — 50 behaviours*


**A thing is in one place**

- fitting a part takes it off its shelf
- putting a fitted part on a shelf takes it out of its machine
- a request naming a machine and a location fits the part
- one naming a machine and a part mounts it on the part
- a blank link takes it out and leaves it nowhere
- a fitted parts form has no location box
- saving that form leaves it in its machine

**Moving something moves what is in it**

- a drive on a card in a machine is where the machine is
- moving the box moves everything in it
- and writes one move on the box only

**Fitting is A move**

- fitting a card writes a move from its shelf to the machine
- taking it out writes one and leaves it nowhere
- the machine says what went in and what came out
- a cards moves say which machines it has been in

**Nothing goes inside itself**

- a part cannot be mounted on itself
- or on anything mounted on it however far down
- a location cannot go inside one inside it
- the mount button refuses and the page says why

**Nothing goes inside something disposed of**

- the api refuses to fit a part in a disposed machine
- and so does the page

**What is inside share its fate**

- disposing of a card disposes of the drive on it
- restoring the card brings the drive back
- a part restored on its own comes out of a disposed machine
- the delete page lists everything inside all the way down
- deleting a machine deletes everything in it
- the api refuses to delete a machine still in the collection
- or a part
- once disposed the api deletes it and everything in it

**Deleting A location deletes nothing in it**

- what was in it is left nowhere
- each says so with a move
- a location inside it keeps what is in it
- the api does the same

**A tag is never issued twice**

- a deleted things tag is kept
- and is never handed out again
- its label finds nothing
- the database refuses a second thing with a tag taken

**In A machine means anywhere in it**

- its page lists the drive under its card
- browsing what is in it includes the drive
- its label says which machine the drive is in

**Who is told where A thing is kept**

- a new item starts unticked out of the box
- with show locations on a new item starts ticked
- turning the switch changes no item already there
- a visitor sees the row only when the tick is on
- a fitted part follows its machines tick
- and is told when the machine is
- while location pages are private the path is names
- a visitors search finds a ticked thing by where it is
- a public location page shows a visitor only ticked things
- the form saves the tick
- the tick is not something a search matches


## Two labels each set up for its job

*test_two_labels_each_set_up_for_its_job.py — 45 behaviours*

- the labels tab has a group for each label
- an installation that changes nothing has the labels it always had  
  QR codes, the tag, the name and the specifications with the word up the end, the label face, a PDF -- on the tape for the first and a 6x4 sheet for the second.
- a labels print button says its name
- a name left empty is the name it started with
- each label carries its own code
- none is a label of words alone
- none gives the words the room the code had  
  With no code at the end of the label, the words start where the code was.
- none is offered last
- each label is set in its own face
- a labels stock is what its pdf is drawn on
- the stock menu offers every stock there is
- over bluetooth either label is drawn on the roll the printer has  
  Not on the label's own stock: the size Bluetooth label size gives, which is the picture the script fetches and sends, for either label.
- sent to an agent a label is drawn on the agents stock  
  The full label's own stock is the 6x4 sheet; the bench printer has a 50x30 roll in it, and that is what comes out.
- the stock decides the shape  
  A 6x4 sheet has room for the full layout, framed with the details listed down it; anything smaller is laid out as a small label, whichever label it is.
- the full label sent to a niimbot carries the full labels settings
- the first detail is printed largest  
  A name put first that will not fit on one line at more than the size of the words under it takes two, and stays the largest thing on the label.
- the details follow in the order given
- a detail not ticked is not printed
- the serial number is printed when it is ticked
- make and model is for a thing with a name of its own
- where its kept is the path it is in on the day
- where its kept is printed whatever the visible tick says  
  The tick is about who reads the item's page; a label is read by whoever is holding the thing, and the owner chose to print it.
- a thing kept nowhere has no line for it
- a detail a thing does not have is not there  
  A project has no serial number and is kept nowhere: no blank lines for them.
- the word up the end has a tick of its own
- where there is no room the last details go
- on a full label a name is set in bold and the rest listed
- a locations label follows the list  
  Its tag, its name and where it is kept are details like any other's: what is ticked is printed, the first largest, and the word up the end only if it is ticked.
- the list is kept in the order it was posted
- up moves a detail up one and down moves it down  
  Without a script each press is a post of its own, kept as it is made; with one, the row moves in the page and Save keeps it, as any other change is kept.
- moving comes back to the list it moved in
- a move off either end or of nothing changes nothing
- the moves are not buttons of the settings form  
  Enter in a box presses the form's first button.
- a detail that was not offered is dropped
- a form without the list leaves it alone  
  A tab posted without the list -- a script, a form from an older page -- has said nothing about it, and silence is not unticking everything.
- every control in the list is named
- labels for everything inside are the first labels
- each print button says which label it is
- each label has its own destination
- this browser has a menu for each label
- a print job says which label it is
- a label that is not one of the two is refused
- the agent is handed the label the job is for
- the panels picture is the first labels pdf on its own stock
- a visitor sees none of it


## Type checking

*test_type_checking.py — 4 behaviours*

- mypy is strict with the ways round it closed
- no module is excused from strict  
  One override stands, and what it relaxes is not a strictness flag: pydantic's own constructor takes ``**data: Any``, and mypy reports every model for it.
- a typed module may not call into an untyped one  
  ``untyped_calls_exclude`` was how a typed module was allowed to call one that was not there yet.
- a type ignore says why on the line above it


## Typefaces

*test_typefaces.py — 9 behaviours*


**What is offered**

- four answers beginning with the preset s own  
  The list is the data's and in the data's order, so the menu cannot come to offer a pairing nothing was generated for.
- the preset s own is the default  
  A fresh install wears the look it was given, faces included.
- an answer nobody offered falls back to the preset s own  
  The value can arrive from a row this page never wrote.

**What A pairing changes**

- a pairing declares nothing but the three families  
  A size or a weight here would make the Type setting move the page, which is the one thing no look in the register is allowed to do.
- catalogue is the three roles at their most distinct
- plain drops the serif and keeps the monospace
- ledger is monospaced throughout
- the preset s own has no block at all  
  It is the answer that changes nothing: no rules, and no attribute on the page for rules to hang from.
- every family named is one the site serves  
  The three faces ship with the register and are served from it: a pairing that named a fourth would be asking for a file that is not there, or worse, for one from somewhere else (ADR-0021).


## Ui macros

*test_ui_macros.py — 78 behaviours*


**The ui filter**

- lower case takes the capital off the first word
- an acronym keeps its capitals
- a first word in mixed case is a name and is left alone
- only the first word changes
- capitalised leaves the words as written
- the filter follows the installation default of capitalised
- markup stays markup

**Button**

- a button is a button of type button by default
- kind and size become classes
- an href makes it a link drawn the same
- an icon beside a word is hidden from a screen reader
- an icon only button names itself from its label
- a name and value are posted with the form
- disabled is said to the browser
- a disabled link goes nowhere and says so
- a pressed toggle says it is pressed and is drawn on
- an unpressed toggle says so too
- the label is escaped

**Field**

- a text field labels its control
- a note goes in a title on the row
- an area is a textarea holding its value
- a choice marks the current value selected
- a choice can show words other than the value
- a switch is a tick with its label beside it
- a pinned field is disabled and says it is
- an error marks the field and prints the message under it
- a hint is printed under the control and tied to it
- a hint and an error both describe the control
- a switch ties its hint to the tick
- any other attribute reaches the control
- no error leaves no trace
- an error on a choice is tied to the select

**Error summary**

- nothing when there is nothing to fix
- it counts the errors and links each to its field
- one is one thing

**Chip**

- a plain chip
- a tone is a class
- a chip with an href is a link

**Table**

- every heading carries scope
- stacked every cell after the first says what it is
- a column class reaches its heading and its cells
- the heading row is the tables first row
- scroll wraps the table in its own box
- plain is just a table
- a cell of markup is kept and a cell of text is escaped

**Banner**

- a warning is a status with its lead word first
- danger interrupts
- a toast is the same banner with a class
- no text leaves no empty span

**Stats**

- a stat tile has its label value and note
- a stat tile with somewhere to go is the link
- a bar names what it counted when given a field
- bars against a ceiling are drawn against it not the largest
- bars are sized by class against the largest
- bars of nothing do not divide by zero
- every bar width has a rule to paint it

**Navigation**

- itemnav is the way back in a row of controls
- it has no previous next or position
- what it is called with goes after the landmark  
  The owner's actions: Duplicate is a form that posts, and a form is not navigation.
- the arrow is not read out
- pager links the pages either side
- pager leaves out what is not there
- one page needs no pager

**Card**

- the whole card is one link to the item
- a part links to the parts page
- it reads tag name and chips
- a part in a machine says which
- disposed fades the photograph and says so in a chip
- a photograph is described by the item name
- no photograph draws the placeholder named for its kind
- a reference photograph is marked

**Bezel**

- a recorded bezel takes its generated class
- no shade is hatched
- small is a class

**Icons**

- an account has an icon of its own  
  The menu's Account row, beside Log out (ADR-0032).
- locations has an icon of its own  
  The section's, in the rail and the phone's More (MANUAL §14, "Every location"): an icon `ico` does not know is drawn as nothing at all.
- the nine new icons are drawn
- every icon is hidden from a screen reader


## Wanting work

*test_wanting_work.py — 119 behaviours*


**Noting something down**

- a job alone makes a project  
  A project need own nothing -- the idea comes before the hardware -- so the asset tag is the optional half of this box, not the required one.
- the item goes on it
- it is named after the item when you do not name it  
  One name for the gesture, whichever box it was typed in -- and the item's own name, not its tag.
- a name you give it wins
- with no item and no name the job names it
- it lands on the project it just made
- a mistyped tag comes back to the box  
  A 404 page would lose what was typed, and a mistyped tag is the ordinary way to get this wrong.
- the projects own history records what it took on
- the items history says what it is wanted for  
  A project made this way is public now, and an item's history names a project exactly while that project is public -- so the line goes in at the moment the project takes the item on.
- a private one leaves it quiet  
  An item page is public and so is its history, and the history is the part of the register nothing rewrites.
- the box is on the page for whoever is logged in
- a visitor is not offered it

**It is private**

- what the quick box makes is public  
  The register is a public catalogue of old machines, and what is wrong with one is a good part of what is interesting about it.
- what the form makes is too
- a visitor does not see it on the list
- its own page answers a visitor with a 404  
  Not a 403 and not the login: somebody who guessed the tag should not be told there is something there to guess at.
- a public project still opens
- a visitors search does not match it
- the same search finds it for whoever is logged in
- the gallery does not count it for a visitor  
  The line above the gallery results says how many projects also matched.
- it is not in the sitemap  
  The one of the five read by machines rather than people, where a tag is an invitation.
- it is not named on the page of the machine it is about  
  An item page is public.
- publishing one shows it everywhere at once  
  Clearing the tick is the act of publishing, and it has to reach all five doors -- otherwise it half-publishes, which is worse than either.

**Publishing and withdrawing**

- publishing writes the line that was held back
- withdrawing takes it back out  
  The one place the register rewrites its own log, and the whole point: a name taken out of publication cannot be left behind in the one public place it was written.
- the api does the same

**The api carries it**

- it reads and writes like any other column  
  The API is behind the login entire, so there is nothing to hide from it; what `private` governs is what the public pages show.
- the api lists private ones

**The migration did not announce them**

- no public history names a private project
- a private projects tag is not on the item page  
  The tag alone is a disclosure: it says there is something there, and it is the one thing needed to try the door.

**The box on an items own page**

- a line is a job here too
- the jobs can go on a project already going  
  The question this page is the right one to ask: you are looking at the board, and whether it is spoken for is a fact about the board.
- the picker offers the projects in hand
- a visitor is not asked  
  The panel is a form, and the picker would name every open project -- including the private ones -- on a public page.

**Noting work while checking in**

- a machine arrives with its faults written down
- the project is named after the item  
  The form has no name box: what is being described is the work, and the only thing known about it at that moment is which item it is for.
- a thing with no name yet falls back to its tag  
  A machine entered with nothing filled in but a fault has no name to be called after.
- two of the same machine are told apart by their own tags  
  Two projects can come out with the same name, where the collection holds two of the same model.
- it is public  
  The same rule the quick box follows, and the register is a public catalogue: what a machine needs doing is a fact about it worth reading, and the tick on the project's own form is there for the one that is not.
- it starts planned  
  Nothing has been done to it yet -- it has only just come through the door -- and calling that 'in progress' would make the in-hand list a lie.
- a line is a job  
  What somebody types while looking at a machine is a list, because faults arrive as a list.
- an empty box makes nothing  
  Most machines are checked in with nothing wrong with them, and a project per arrival would make the projects page useless.
- a part is checked in the same way
- the machine is saved either way  
  The note is a second thing the form does, not a condition of the first.

**Checking in onto A project already going**

- the item joins the project that was named
- no second project is made
- the jobs go on that project
- a project can be named with no job at all  
  "This is for that" is a complete thought.
- a public project says so on the item  
  Membership writes the item's side of the history exactly as adding it from the project's own page does -- and only for a project anybody may read, which is the invariant _member_log keeps.
- a private project stays quiet
- a tag that names no project still keeps the note  
  The picker cannot produce this; a hand-made post can.
- the form offers the projects in hand  
  A closed project is not something a machine arriving today is joining, and a picker of every project ever finished is a picker nobody reads.

**Noting work on an item that exists**

- the edit form notes work too
- saving again does not write it twice  
  The box is write-only: it is never filled in with what is already on the project, so an ordinary save leaves the jobs alone.
- a part edit notes work too

**Noting work through the api**

- a computer arrives with its faults
- a part does too
- an existing project can be named
- a project that does not exist is refused  
  Unlike the form, which cannot mistype one.
- nothing is created when it is refused  
  The refusal comes before the machine is written, so a typo'd project tag does not leave a half-entered computer behind.
- the item reads back with its project  
  What the note did, said in the reply -- otherwise a caller that has just raised a project has no way to reach it but a search.
- the list reads back with it as well

**Renaming the ones already written**

- it says what the thing is
- a name somebody chose is left alone  
  The rule is narrow on purpose: only the exact old form, built from the tag of an item the project is actually about.
- a project naming another items tag is left alone  
  Named after one thing and about another is not a project this migration knows anything about.
- a thing with no name keeps its tag  
  There is nothing else to call it, and a rename to the same thing is not a rename.
- running it twice changes nothing the second time
- it goes back  
  A downgrade reads the tag off the membership, because the name no longer holds one to read -- which is the whole of what changed.
- an empty database is left alone  
  A fresh install has none of these, and a migration that assumes rows exist is the bug ADR-0002 is about.

**Dropping the prefix from the ones already written**

- it says what the thing is called and nothing else
- a name somebody chose is left alone  
  The same narrow rule 0033 used: only the exact generated form for the item the project is actually about.
- a thing with no name comes out as its tag  
  display_name falls back to the tag, so the prefixed form for a nameless item held its tag -- and what it should say now is that tag alone.
- a project about two things is left alone  
  A project with two items on it was never named this way.
- running it twice changes nothing the second time
- it goes back
- an empty database is left alone  
  ADR-0002: a migration that assumes rows exist is the fresh-install bug.

**One project to A thing**

- the database refuses a second one  
  The rule is a unique constraint and not only a habit in the code, so a path nobody thought of cannot quietly put a thing in two places.
- putting it on another project moves it  
  Picking a project for a thing already on one can only mean moving it.
- its jobs move with it  
  A job naming a thing that is not on its own project would show on the item's page under work it has no part in.
- a second note lands on the project it already has  
  The box on an item's page asks for no project, and the thing already answers the question: a second project about the same thing is the one answer that cannot be right.
- a note on a thing with no project raises one
- a job typed on an item names that item  
  Which is what lets the item's own page list it.
- a job with no item names none

**A job may name A thing**

- it may name one the project holds
- it may name nothing  
  Most of a project's list is about the project -- 'order the caps', 'find a service manual' -- and a column that insisted would make those lie.
- it may not name something the project is not about  
  That row would surface on the item's page under work it has no part in, which is worse than no link at all.
- an item lists its own jobs and not the projects others

**When the thing goes away**

- its jobs are kept but lose the name  
  'Recap the PSU' was work somebody planned and may have done, and it belongs to the project's record of itself.

**Keeping the earliest membership**

- a thing on one project is left alone
- the earliest is kept and the rest dropped
- things do not interfere with each other
- nothing at all is nothing to do

**A private projects jobs are not on the item page**

- a visitor sees neither the name nor the jobs
- the owner sees them
- a public project is shown to a visitor  
  The filter is about privacy and not about hiding work in general.

**Saying what an existing job is about**

- the api attaches it
- it keeps the tick and the day  
  Which is the whole reason this is not delete-and-retype.
- null detaches it
- leaving it out changes nothing  
  exclude_unset: a PATCH that only rewords must not quietly detach.
- it may not name something the project is not about
- the form on the project page does it too
- the form can detach it as well
- the add form can name one on the way in

**The projects own jobs show on its things**

- they show beneath the things own
- they are marked as the projects and not the things  
  Run together they would attribute to a machine something nobody said about it.
- a job naming another thing does not show  
  Inheriting the project's own jobs is not inheriting everybody's.
- they show on every thing the project is about
- a private projects are not inherited by a visitor  
  project_for withholds the project, so there is none to take jobs from.

**Ticking A job off from the item page**

- the things own job ticks off
- it comes back to the item page  
  Not to the project's.
- the projects own job ticks off from here too  
  A job you can read and not tick is one you have to go elsewhere to finish, which is the trip this panel exists to save.
- the item page offers a tick for both kinds
- without a next it still goes to the project  
  The project's own page posts no next, and must keep working.
- it will not be sent off the site  
  _safe_next: the field is on a page, so it is a field somebody can edit.
- a visitor gets no tick

**What A projects shared link shows**

- with no items it falls back to the site card
- an item with no photograph does not supply one  
  detect_images hands back a placeholder for a thing never photographed, and a generic outline of a computer reads as a broken image in a share preview -- worse than the site's own card.
- an items photograph becomes the card
- a placeholder is skipped for a real photograph behind it  
  The first thing with a real photo, not the first thing.


## Where a label goes

*test_where_a_label_goes.py — 13 behaviours*

- the destinations are a pdf bluetooth and every printer configured  
  The list is worked out rather than written down: the printers come from the environment, so a list in the template could only ever be out of date.
- a printer that is not configured is not offered
- a printer says what stock is in it  
  So a menu of printers is a menu of what will actually come out, rather than a list of names somebody has to remember the tape sizes for.
- the bluetooth stock is offered from the stocks that exist  
  And only the Niimbot ones: a Bluetooth printer is not going to be handed a 6x4 inch sheet.
- each labels default can be set to a configured printer
- a destination that is not on offer is refused  
  The same reading `clean` takes of every other menu: an answer that was not offered did not come from this page.
- a fresh install hands out a pdf  
  Which is what the buttons did before there was anywhere else for them to go, so an installation that upgrades and changes nothing notices nothing.
- every item page says what its button is for  
  The button is a link to a PDF in the markup.
- the page is told where labels go
- the settings page and an item page are told the same thing  
  One answer, read twice.
- the button still links to a pdf  
  With no script, or on a device that has chosen nothing, pressing it gets the file it has always got.
- the device menu is hidden until the script fills it  
  A menu that is nothing but script says nothing useful before the script has run, and a menu that forgets what you tell it is worse than no menu.
- nothing about the destination is written inline  
  The content policy is `self` throughout and the suite holds the markup to it (ADR-0021).
