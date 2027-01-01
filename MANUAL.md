# The Retro Hardware Database — manual

Everything the software does, and how to use it.

New here? [README.md](README.md) is the short introduction. Putting it on your
own server is [INSTALL.md](INSTALL.md).

**Contents**

1. [The idea](#1-the-idea)
2. [Getting around](#2-getting-around)
3. [Searching](#3-searching)
4. [An item page](#4-an-item-page)
5. [Adding a computer](#5-adding-a-computer)
6. [Machines the catalogue names](#6-machines-the-catalogue-names)
7. [Memory](#7-memory)
8. [Drives](#8-drives)
9. [Adding a part](#9-adding-a-part)
10. [Photographs](#10-photographs)
11. [Files](#11-files)
12. [Projects](#12-projects)
13. [Labels and QR codes](#13-labels-and-qr-codes)
14. [Storage](#14-storage)
15. [History](#15-history)
16. [Disposing, restoring and deleting](#16-disposing-restoring-and-deleting)
17. [Statistics](#17-statistics)
18. [Logging in](#18-logging-in)
19. [Settings](#19-settings)
20. [The REST API](#20-the-rest-api)
21. [The tool server](#21-the-tool-server)
22. [Command-line tools](#22-command-line-tools)
23. [Surveys](#23-surveys)
24. [Housekeeping](#24-housekeeping)

---

## 1. The idea

### Asset tags

Everything in the register — every machine and every part — has one asset tag,
unique across the whole collection: `RH-` followed by four characters, like
`RH-4K7Q`. The server allocates it; you never choose one. The alphabet leaves out
I, L and O, so nothing is ambiguous when you read a tag off a label and type it
back in. Tags are case-insensitive: `rh-4k7q` finds `RH-4K7Q`. (Early records
were numbered sequentially, `RH-0001` upwards; those tags still work.)

The tag is the thing's identity. It is what the label carries, what the QR code
encodes, what the URL uses, and what a file or a photograph is pinned to.

### Two tables

**Computers** are whole machines. **Parts** are components. Everything is inside
at most one thing: a part is fitted in a machine, mounted on another part, or kept
in a [location](#14-storage), and a machine is kept in a location. So a hard disk
can be mounted on a controller card, fitted in a machine, kept in a box on a
shelf — and moving the box moves all of them.

Pull a card out of a machine and **Take out** on its page, and its record stays
exactly as it was; it is now a spare, and nowhere until you put it somewhere. Put
it in another machine and **Fit in** it there. The card's history records both
moves.

A part cannot be mounted on itself, or on anything mounted on it, however far
down: a controller card cannot go on the drive that is on it. The menu beside
**mount** on a card's page leaves those out, and anything else that asks for one
— a change through the API, an undo in the audit — is refused and says why.

### Two ways of describing a machine

This is the one idea worth understanding before you start typing.

**A PC is described by what is fitted in it.** A 486 tower is a motherboard, a
video card, a sound card, a hard disk, a floppy drive. Each of those is a real
object you can hold, shelve, photograph and swap, so each gets a tag and a page.
The machine's own record says very little — its case, its CPU, its OS — because
everything else is a part.

**A home computer or a console is described by which version of itself it is.** A
ZX Spectrum is a sealed box. What identifies one is its board issue (3B or 6A),
its memory (16K or 48K), the number on its ULA (5C102E or 6C001E-7), its keyboard
(rubber or moulded), and the region it was sold in. None of that is a part to
tag. Nobody shelves a ULA on its own, photographs one, or gives it an asset
number, and a register that made you do so would claim to hold forty more objects
than it does.

**A branded PC is described both ways at once.** An IBM 5170 is a box with cards
in it *and* a machine with a planar type, a BIOS date and a badge — so it gets a
catalogue identity saying which machine it is and tagged parts saying what is
fitted in it, and neither answers the other's question. A clone nobody documented
gets the first description only, because there is no model to name it as.

So a machine can be filed against a **catalogue model** instead, and its
variations recorded as attributes. See [section 6](#6-machines-the-catalogue-names).

A machine can of course be both — a Spectrum with a divIDE fitted has a catalogue
identity *and* a tagged part in it — and the pages adjust to show whichever
sections have something in them.

The two meet at the motherboard. A board lifted out of a sealed machine becomes a
tagged object the moment it is a thing on a shelf, and it is still an Amiga 500
board — so a motherboard can carry a catalogue identity of its own. See [a board
on its own](#a-board-on-its-own).

---

## 2. Getting around

### The gallery

The front page is every item as a photo card. Items with no photograph get a
placeholder icon appropriate to what they are: a board, a chip, a card, a floppy,
a disc, a keyboard. The item's own page draws the same icon where the photograph
would be, so a card and the page it opens show the same picture and the column
keeps its shape whether or not anybody has been round with a camera yet.

The toolbar above the grid gives you:

- **Category** — computers, or one kind of part.
- **Sort** — Random (the default), Recently updated, Recently added, Recently
  acquired, Year newest/oldest first, Name A–Z, Maker A–Z, Category, Asset
  number. Your choice is remembered in a cookie.
- **Show disposed** — items that have left the collection are hidden by default.
- **Tiles** or **Table** — the photo cards, or a row to each item: a small
  picture, its asset tag, its name, what kind of thing it is, its year and where it
  is kept. Your choice is remembered in a cookie, like the sort.

Changing any of them redraws the page. With JavaScript switched off nothing
happens until you press **Apply**, which is also the button a keyboard user can
rely on. Either way the address bar ends up holding the whole view — category,
sort, search, page — so a view is a link: bookmark it, or send it to somebody,
and it opens as you left it.

The grid shows **48 cards a page**, and the table **100 rows a page**, with
**Prev** and **Next** beneath either and the page you are on between them. The figures beside the heading count everything,
not just this page, and when the category or the disposed box is holding
something back they say so as a fraction: *(showing 13 of 14)*.

Under the pages is **Every item**, which opens the whole collection as one list
([every item on one page](#every-item-on-one-page)).

The table is for running an eye down a long list. It holds the same items in the
same order as the cards, and the category, the sort and the disposed box work the
same way; the sort stays in the toolbar rather than on the table's headings. The
tag and the name lead to the item's page, and a disposed item says so in its row.
Whatever a survey's tests have shown working (a motherboard, a computer, a card or a
drive) has a [blue check](#the-blue-check) by its name, in the table and on its card.
**Where it is** is shown to whoever is shown a location on an item's page — you
always, a visitor only for a thing whose [**Visible**](#where-it-is-kept) tick is
on — and a part fitted in a machine shows where the machine is kept, and says
whose answer that is. The choice is part of the link like the rest of the view, so
a table can be bookmarked or sent, and opens as a table. A search's results, the
lists behind the figures on **Numbers** and **Might sell** are the same page and
offer the same choice.

The default is Random on purpose: a shelf is more interesting shuffled than in
the order things were last touched, and a recency sort only ever shows you the
same dozen items. Recency and random sorts both put photographed items first, so
the page does not open on a screenful of placeholder icons.

A shuffle is **dealt once and then held**: turning the page, picking a category
or searching keeps each item where the hand put it, so page 2 carries on from
page 1 rather than being a fresh shuffle with repeats. Choosing Random from
another sort deals a new hand. The hand is part of the link, so somebody you send
it to sees the same shuffle.

### Every item on one page

**Every item** (`/items`) lists every computer and every part in the register on
one page, in alphabetical order of name. Each line is the item's tag, its name and
what kind of thing it is, and the tag and the name both lead to the item's page. A
disposed item is listed and says so, as it does on a model's page, and whatever a
survey's tests have shown working has a [blue check](#the-blue-check) by its name.

There are no photographs and no pages to turn, so the browser's own find (Ctrl-F,
or Find in Page on a phone) looks through the whole collection at once. It is the
page for finding one thing by name, or for checking the register against a shelf.

It is public, like the item pages it leads to, and named in the sitemap. When
[**Visitors must log in**](#visitors-must-log-in) is on, it is behind the login
with everything else.

It is also how a search engine finds its way to every item. The gallery deals a
fresh shuffle for each visit, so a crawler calling at the front page is shown a
different 48 things every time, and the link to the next page carries the hand in
its address, which makes that a new address on every visit too. `robots.txt` asks
crawlers to leave shuffled addresses alone. This page is the same list on every
visit and changes only when the collection does, so it is the way in they are
given instead. A shuffle you send to somebody still opens for them as you left it,
since the request is made to crawlers alone.

### The first screen of a new installation

Until the first thing is in it, the gallery has nothing to be, so the front page
is three steps instead:

1. **Name the collection**, which puts your name in the banner, in the browser's
   tab and on every label. Ticked and struck through once the name is no longer
   the one the software ships with.
2. **Add the first machine** — a computer, or a part on its own.
3. **Print its label.** Stick it on the case and scan it, and you are at the
   item's page, which is the whole idea in one gesture.

They are numbered because they are an order and not a menu, and a step that is
done is ticked as well as struck through — a colour on its own is not an answer
for somebody who cannot see it. The third stays greyed until there is something
to print.

The screen goes as soon as there is one item, and does not come back. It is not
a tour and there is nothing to dismiss.

**A visitor to an empty collection sees none of this** — only *Nothing here yet*.
The steps are things only the owner can do, and a list of them is a list of what
has not been done yet, which is nobody else's business.

If the installation is running with no login set, that warning is on this page
too. A fresh install is exactly when it applies, and it is the one moment the
person reading it is certain to be the person who can fix it.

### The header

On a desktop the banner reads in three bands: where you can go on the left, the
search box in the middle, and what you can do on the right. Its two ends stand on
the edges of the wide pages (see [On a wide screen](#on-a-wide-screen)).

- **Browse**, **Projects**, **Locations**, **Numbers**, **Models**, **Files** — the
  sections. The one you are in is shown in bold. **Models** is the catalogue of
  machines the register knows as models; **Browse** is the machines it actually
  holds; **Projects** is what is being done to them — see
  [section 12](#12-projects). **Projects** sits next to **Browse** because the two
  are a pair: what is owned, and the work in hand. **Locations** is where it is all
  kept ([every location](#every-location)). A visitor is offered it only while
  [**Show locations**](#where-things-are-kept) is on.
- **Search anything…** and **Scan** — see [Finding things](#3-searching).
  The Scan button appears only where there is a camera to use, so a computer
  with none is not offered it. Beside the side rail, Scan is in the rail.
- **+ New** — offers Computer, Part, Project or Location. Logged in only.
- **☰** — the theme, **Audit**, **Surveys**, **Might sell**, **Traffic**,
  **Settings**, **Account** and **Log out**, each where your account reaches
  it, and (in the installed app, where the browser provides neither) share and
  reload.

On a tablet, or a desktop window narrower than about 1000px, the sections move
into the **☰** menu, at its top. The banner stays on one line at every width:
where it is short of room the search box narrows first, and then a long name is
cut short, while the logo stays.

Wherever the places are listed — the banner, the **☰** menu, the phone's **More**
and the rail ([Where the sections sit](#where-the-sections-sit)) — no more than one
is ever marked as where you are: a screen reader announces it as the current page,
and two would be two pages at once. For an administrator, every page under
**Settings** marks **Settings**, **Your account** included; for anybody else signed
in, **Your account** marks **Account**. On the [for-sale
shortlist](#might-go-the-for-sale-shortlist) it is **Might sell**.

### The header on a phone

The banner keeps the name and the search box; everything else moves to a bar
across the bottom of the screen, where your thumb already is.

- **Browse** — the gallery.
- **Find** — scrolls back up and puts the cursor in the search box.
- **Scan** — reads a label's code. Appears only where there is a camera.
- **More** — one list holding the sections (**Projects**, **Locations**,
  **Numbers**, **Models**, **Files**), **+ Computer**, **+ Part**, **+ Project**, **+ Location**,
  the theme, **Audit**, **Might sell**, **Traffic**, **Settings** for an administrator or **Account** for
  anybody else signed in, and **Log out**.

The bar across the bottom stands on one of the look's own colours, as the side
rail does ([where the sections sit](#where-the-sections-sit)). Its four buttons are
drawn alike: **Scan** is not picked out from the others, and the only one in the
accent colour is the one for where you are.

### On a narrow screen

Every page fits the screen it is on, down to a 320px-wide phone and at 200% zoom
on a desktop: nothing is cut off at the right-hand edge and no page scrolls
sideways. A list with more columns than a phone has room for comes down the page
as blocks instead of a row each, with every value under the name of the column it
has lost — the projects list, the orders on a project, the gallery's table and the files list
all do this, and the boxes you type into keep the full width rather than being pushed
off the edge.

One table is left to scroll: the drives on a machine's form, which keeps its
widths and slides inside its own box. Squeezed to fit a phone it would show two
characters of a model and none of the bezel, and it is a table of the kind that
has to be read in two directions. The page around it stays where it is.

### On a wide screen

The pages you look across and the forms you fill in use a wide screen, up to 1440px
across. **Browse**, and **Might sell** and a search's results, which are Browse by
other names, put as many cards across as fit: four on a 1000px page, six at the
widest. The tiles on **Numbers** and the chips on a model's page do the same, and
**Models** runs to three columns. The forms for a computer, a part and a project,
and **Settings**, stand their short questions side by side, up to five abreast. A
machine's page and a part's use the width too: both columns widen with the window,
the details and the photographs beside them.

The pages you read keep to a column 1000px across: a project, a file, and the
**Projects** and **Files** lists, which are read a row at a time. The small pages (logging in, confirming a delete, a page that is not there)
stay small inside it.

However wide the window, what somebody wrote stops at a comfortable line of about
seventy characters: a summary, a model's paragraph, the sentence on **Numbers**, the
line of help under a box, the words of a notice. The one exception is the paragraph
at the top of a machine's or a part's page, which runs as wide as the **Details**
under it, so the top of the page and its body share an edge. A box you type into is never wider
than that either, so a summary is written at the width it will be read at.

The banner's two ends stand on the edges of the wide pages, on every page, so what
is in it stays where it was whichever page you go to: beside the side rail, that is
the search box, on the left. A list or a form lines up beneath them, and a page you
read sits in the middle between them. On a screen narrower than a page's width the
difference goes: every page is as wide as the window, less a margin either side.

### Using it from the keyboard

The first thing the Tab key reaches on any page is **Skip to content**. It is out
of sight until it has focus, then appears at the top left; press Enter and the
rest of the header — the sections, the search box, the menus — is behind you,
with the next Tab landing in the page itself. On a long gallery that is one key
instead of a dozen.

On a phone, tabbing to a control below the fold scrolls it into view above the
bar across the bottom of the screen, never behind it — and the same while the
cookie notice is still up. A control you cannot see is a control you cannot fill
in. On a wide screen with the side rail, the rail's foot keeps clear of the
notice the same way: while it is up, **Log out** and **Collapse** sit above it,
and the rail scrolls to reach them if the window is short.

Tables say which of their cells are headings, so a screen reader can announce a
figure with the heading it sits under. In a table of rows — the orders on a
project, the drives — the headings run along the top. An item's **Details** are a
list of names and values rather than a table, each value read with its name, so
"Notes" is read as the name of the note rather than as a line of its own.

If your system is set to reduce motion — **Reduce Motion** on iOS and macOS,
**Show animations** turned off on Windows, the equivalent switch on a desktop
Linux — the register honours it. The only movement it makes of its own accord is
**Find** on a phone, which scrolls the page back to the top to reach the search
box; with the setting on it arrives there without the travel.

### With a screen reader

What an item page says by how it looks, it also says in words.

- **A photograph is named for what it shows** — the item, and where the
  photograph falls among its others: *Lounge PC, photograph 2 of 3*. One on a
  history entry is named by the entry it belongs to, *Recapped, photograph 1 of
  2*, or by the item where the entry is only photographs. Pressing it opens it
  full size.
- **A button on a line says which line it acts on.** A part's bin is *Take out
  RH-SNYP*. A history entry's delete and its attach say the entry, by its date
  and its words: *Delete history entry 2026-10-12 14:05 Note Recapped*.
- **The badge on a reference image** reads *Ref*, then *reference image, not this
  unit*, which is what the badge means to anybody who can see it. A badge drawn as
  the source site's icon says the same.
- **The code under the photographs** is a picture named *Code for this page, to
  add photographs from a phone*.
- **What happens without you is read out**, without moving you from where you
  are: each photograph's row as it changes (*Uploading*, *Added*, *Not added* and
  why), *Uploading…* as soon as files have been chosen, and *This
  record has changed* when the page is waiting for you to
  [reload it](#when-it-changes-while-you-are-looking-at-it).

### The way back

A machine's page, a part's, a project's, a file's and a model's each open with a
small button at the top left that goes back the way you came, and is named for
where it goes. Open a machine from **Browse** and it reads **← Browse**, and takes
you back to the gallery as you left it: the same search, the same sort, the same
page. Open a part from its machine and it reads **← RH-0NCN**, the machine's tag;
from a project or a location, that one's tag; from **Might sell**, **Projects**,
**Files**, a file's page or a model's page, by that name. Hover over a tag and the
tooltip says what it is.

Climbing back up does not turn it round. Back on the machine, its button still
leads to where you opened the machine from, not down to the part you have just
left. And it holds while the page reloads itself — after a note, a photograph, an
edit — for as long as the tab is open.

Arrive with nothing behind you — a scanned label, a link somebody sent you, an
address typed in — and it goes to the list the page belongs to: **Browse** for a
machine or a part, and **Projects**, **Files** or **Models** for the others. That
is also where it goes in a browser running no script.

There is no previous or next. An item is reached from a list, a machine or a label,
and the way on from it is back to where you were.

### Photographs, full size

Click any photograph to open it as large as the window allows. From there:

| Gesture | Does |
|---|---|
| Double-click, double-tap | Zoom in and out |
| Pinch — two fingers, or a trackpad | Zoom |
| Scroll, two-finger scroll | Zoom in from the whole photograph, and move about it once you are in |
| `⌘` or `ctrl` with a scroll | Zoom, at any point |
| Drag, flick | Move about the enlarged photograph |
| `+` `-` `0` | Zoom in, out, reset |
| ← → , sideways swipe | The other photographs of this item (arrow keys move about the photo instead while zoomed in, and move the crop box while cropping) |
| Flick up or down | Close, on a phone: the photograph comes with your finger and the page shows through behind it. Let go past the mark and it drops back into its thumbnail; short of the mark it springs back out to the window |
| `Esc` | Close |

It opens out of the photograph you clicked, and shuts back into it. The big view
grows from that thumbnail, and however you leave — flicked away, `Esc`, the ×, a
click on the black beside the photograph — it shrinks back into the same one,
cropping to the thumbnail's shape as it goes, so what was on the screen a moment
ago is where your eye already is. Walk on to another photograph with the arrows
and it is that one's thumbnail it returns to, scrolled back into view if it had
gone off the page: the item page is left showing the photograph you were actually
looking at. The thumbnail's own copy stands in behind the big view until the
original has loaded, which is why the first moment of a photograph you have not
opened before is a soft one.

Where the item has more than one photograph, the view says which you are looking
at: **3 of 8**. While it is open it has the keyboard to itself: Tab moves among its
own buttons and nothing behind it, and closing it puts you back on the thumbnail it
shrinks into.

Logged in, the big view is also the editor: a toolbar under the photograph rotates
it, tunes it up, crops it, makes it the default, marks it as a reference image and
deletes it. See [section 10](#10-photographs).

A tall photograph opens on a wide screen with a black band down either side, and
a wide one on a phone with a band above and below. Zooming in spends those bands
rather than magnifying inside them: the photograph spreads into the whole window,
and a double-click or double-tap goes straight to filling it.

It moves like something with weight, on a trackpad as on a phone. A flick carries
on and slows; an edge pulled past resists, and springs back when let go; a pinch
past the last of the zoom stretches a little and is taken back. If your system is
set to reduce motion, none of that happens — the photograph is simply where it
should be, at once.

The zoom belongs to the big view only, so the gallery and item pages still
pinch-zoom the way any web page does.

### Sending somebody a link

Paste a link into a chat, a forum or a message and most places fetch the page and
show a preview card. What lands in that card depends on what the page is a page
of.

- **An item** previews as its own photograph, with its name and the line under it.
  An item nobody has photographed yet shows the site's card instead of a
  placeholder icon, because an outline of a computer reads as a broken image.
- **A project** previews as the first photographed thing on it — usually the
  machine the work is about.
- **The gallery, a browse slice, a search, and the projects list** preview as up
  to four of the photographs actually on the page, tiled into one picture. So a
  link to a search for `sound blaster` arrives looking like sound cards rather
  than like every other link to this site. Fewer than four fill the space instead
  of leaving a hole.
- **Files, numbers, models and the list of every item** show the site's card.
  There are no photographs on those pages to make a picture out of.

Nothing is written on the tiled picture: the page's title and the line saying
what is on it are already in the card, beside the image, wherever these previews
are shown.

The tiled pictures are made once and kept. The first person to share a particular
set of results waits a fraction of a second longer for the page; everybody after
that, including the site fetching the card, gets the copy already made. Change a
photograph and the cards it appears on are made again, so a preview never shows a
picture that has since been cropped or replaced.

### What is kept in your browser

Nothing, until you choose something. The register remembers a choice you make, in
your browser and for this site alone, and nothing else: the sort order and tiles
or table on the gallery, one page or tabs on an item page, that you folded the side rail, and that you have read the
cookie notice — each a cookie — and the dark or light theme and whether storage
mode beeps, kept in the browser's own storage. The one thing kept without being
chosen lives in the tab and goes when it closes: which page you opened each thing
from, so that [the way back](#the-way-back) goes there. It is not a cookie and is
never sent to the server. Signing in adds a session cookie. All of them are first party: no
analytics, no advertising, nothing shared with anyone. The notice at the foot of
the page says so the first time, and goes once you press **Got it**.

### When a page is not there

Not every address leads somewhere, and the likeliest way to one that does not is a
label: a QR code from somebody else's collection scans to an asset tag this
register has never issued, and an address typed by hand is a character away from
being nobody's.

**A missing page is still a page.** It arrives in the same chrome as the rest of
the site — the banner above it, with the search box in it — so the way on from a
dead end is to search for the thing from where you are. Under the number that was
answered it says what happened in a line, and offers the gallery.

Three things can be said there.

- **Nothing here.** Nothing is filed at that address. Check the tag against the
  label, or search for the thing by name.
- **Not for you.** The page is there and is not open to you. The register hands
  out very little this way: what a visitor may not see, it mostly does not
  mention.
- **Something went wrong.** The fault is at this end rather than in what you
  asked for. It is written to the server's log, where it says far more than a page
  shown to a stranger should. With the side rail, this page leaves out the number
  beside each section and **Recent**: both are read from the database, which is the
  likeliest thing to have gone wrong, so the page arrives at once instead of
  waiting on it.

None of the three is offered to a search engine.

**An address a button uses goes to the button's page.** Each button that changes
something (Rotate, Crop, Delete and the rest) sends its form to an address of its
own. A browser's address bar may offer one back later, and a link to one can be
copied and opened. Opened as a page, such an address goes to the page the button is
on, rather than to an error.

**Programs get what programs want.** The JSON API answers an error as it always
has — the status and a `detail` — and so does anything else that did not ask for
a web page. The page is sent only to a client that asked for HTML, so a browser
gets the page and `curl`, the tool server and the command-line tools get the JSON.

---

## 3. Searching

The search box is in the banner, so a search starts from whatever page you are
on.

**Press Enter** and the server searches every field of every item *and* its whole
history — specs, notes, source, condition, disposal reasons, the lot. Search for
`8580R5` and you get the C64 that part number is fitted in. Search for `recapped`
and you get everything whose history says so.

**An asset tag on its own opens what it belongs to.** Enter on `RH-K7Q2`, typed or
scanned, goes straight to that item or location rather than to a page of one
result. That is what a handheld scanner does when it reads a label into the box.
It goes only where the reader may go: a visitor's Enter on the tag of a private
project or a hidden location is an ordinary search, and finds nothing.

**Where a thing is kept is searched along its whole path.** A search for `loft`
finds everything in the loft, however many boxes down, and a search for a
location's name finds what is in it. A visitor's search matches on locations only
while they are shown to visitors ([where things are kept](#where-things-are-kept)).
The suggestions under the box offer locations as well, with their path, and only
to somebody who may see them.

Projects are searched by the same words, and the match reaches their jobs and the
things they have on order as well as their own text — so `Gotek` finds the project
with one in the post. They do not become cards in the gallery, which stays a wall
of photographs of things owned; the line above the results says how many projects
matched and links to them. See [section 12](#12-projects).

**Type two characters** and a dropdown offers the first ten matches — computers,
parts and projects alike. Each row gives the asset tag and the name, with what you
typed marked wherever it appears in them, and under that what kind of thing it is
and its year. The last row is always **All N results for "…"**. Arrow keys and
Enter walk the rows, that one included, and Enter with no row lit goes to the same
place it does. It runs exactly the same search Enter does, so the list is a
preview of the real answer rather than a second, narrower search that disagrees
with it. What it adds is an order: what you typed being an asset tag, or the start
of a name, comes before a hit buried in a spec or a history note. When neither the
collection nor the catalogue matches, the list says so.

**Models from the catalogue** come after them, where the list has room. Type a
machine's name or its family's, or one of the styles the catalogue lists for it —
*Amiga CD32* finds the Commodore CD32, and *AT&T 6300* the Olivetti M24 — and the
model is offered whether or not you own one, and opens
[its own page](#a-models-own-page). Here too, a name that starts with what you
typed comes first. Its row says **Model**, the year it came out and how many
of it are here, or *none in this collection*. A model is not something in the
collection, so it has no asset tag and is not counted in **All N results**, which
counts what Enter shows. If the catalogue has an answer and the collection has
none, the list offers the models and says that nothing in the collection matches.

On a phone the list offers the first four rather than ten, so the last row is
still in sight above the keyboard. It spans the width of the screen under the
banner, and each row is tall enough to take with a thumb.

**Quoting works.** `"sound blaster"` is one term that must appear as a phrase;
`sound blaster` is two terms that must both appear somewhere. Multiple terms are
all-must-match.

### Scanning a label

On a device with a camera there is a **Scan** button: beside the search box, in
the side rail under the sections, or in the bar across the foot of a phone's
screen. A computer with no camera is not offered one. It reads the QR code or the
Code 128 barcode on a printed label and opens that item or location. Labels
printed against an older URL still work, because only the asset tag is taken from
the code.

A handheld barcode scanner needs no button: scan a label into the search box and
it opens, as above. For putting things away and checking shelves, use [the
audit](#audit).

---

## 4. An item page

At the top is one row of controls: [the way back](#the-way-back) on the left, and
on the right **One page | Tabs** ([one page or tabs](#one-page-or-tabs)) and, when
logged in, **Edit** and **Duplicate**. On a phone the row wraps, the way back first.

Under it is the item's name on a line of its own, with its asset tag straight under
it, so the two stay together at every width — the tag is what you check a scanned
label against. Whatever a survey's tests have shown working has a [blue
check](#the-blue-check) beside its name. Then a
banner if it has been disposed of or is being built, and the
summary — the prose description, if one is written, or else the model's paragraph
in muted ink ([Section 6](#a-models-own-page)). It runs as wide as the **Details**
under it.

The two banners are different kinds of news and look it. **Disposed** is a
warning: the date and the reason, and when logged in **Delete…** at its right
([disposal](#disposal)). Putting it back is done from **Status**. **Build walk** is plain, because a machine
being built is not a problem: it says what to add next.

The rest is a stack of panels — each section in a box with its title on a band
across the top.

Down the main column:

- **Details** — the record's own fields, and on anything with the [blue
  check](#the-blue-check), when a survey verified it and with what (on a computer
  showing its motherboard's check, which board as well).
- **Machine** — for a machine or a board filed against the catalogue: its model,
  which leads to [the model's own page](#a-models-own-page), then its board issue,
  style and region, and a card per chip socket. ([Section 6](#6-machines-the-catalogue-names).)
- **Specification** — on a part's page: its spec pairs, a label and a value each.
- **Fitted in** — on a part's page: the machine it is installed in, or the card
  it is mounted on, with a bin button, **Take out**, to make it a spare again. A part taken out
  is nowhere until you put it somewhere: the register does not assume it is on the
  shelf its machine is on. A spare says it is not fitted in anything and, when
  logged in, offers **Fit in** with a list of machines. Fitting a spare takes it
  out of the location it was kept in, because it is in the machine now.
- **Motherboard** and **Parts** — everything fitted in this machine, each as a
  card showing its tag, kind, name (with the [blue check](#the-blue-check) on
  anything a survey has shown working) and
  specs, with a bin button at the right of
  each when logged in: **Take out**, which makes the part a spare and deletes
  nothing. What is mounted on a card is listed under that card, so a drive on
  its controller is in the machine's list too. A part with nothing recorded gets no
  spec pairs at all, so the list also shows at a glance which parts have been
  written up.
- **Mounted parts** — on a part's page: what is mounted on this card, and what is
  mounted on those in turn.
- **Files** — [drivers, manuals, ROM dumps](#11-files) covering this item.
- **History** — [everything that has happened to it](#15-history).

Down the side column, starting level with **Details**: the photographs and the
item's own QR code for adding one from a phone and, when logged in, the **Label**
panel with its two print buttons and the [**Status**](#status) panel. On a narrow screen there is one column, and the
photographs come straight after the summary, before the details: somebody who has
just scanned a label wants to see first that they have the right thing. The label
and Status come last, after everything else. The Tab key goes through the page
in the order you see it, at every width.

A URL written into any of that — a summary, a note, a spec value, where the item
came from, a history entry, the Reference URL — is a link you can follow.
Anything with a scheme in front of it (`http://`, `https://`, `ftp://`,
`mailto:`), anything beginning `www.`, and anything with the shape of an email
address. Off-site links open in a
tab of their own, so following one out of the register does not lose your place in
it. Nothing else is touched, and that is deliberate: `config.sys` and `1.44MB`
have a hostname's shape and neither is one, so a bare hostname stays text. Put the
`www.` or the scheme in front of it and it is a link.

The same list is the whole list, wherever a link is made out of something typed.
A Reference URL or an order's link written any other way — `javascript:`, `data:`,
a bare hostname — is shown as the words it is and never becomes a link, so a page
cannot be made to run anything by what was typed into a box.

### One page or tabs

An item page comes two ways, and which is yours to choose: **One page** or
**Tabs**, in the row at the top. Your choice is remembered in a cookie, like the
gallery's tiles or table, and holds on every machine and part until you change it.
One page is what you get until you choose, and it is what anybody arriving from a
label or a search engine gets.

**One page** is every panel down the page, as described above: everything at a
glance.

**Tabs** is a little at a time. A row of tabs ends the head of the page, across
both columns, and under it the main column holds one tab's panels:

- **Details** — Details and Machine, then Motherboard and Parts on a machine, or
  Specification, Fitted in and Mounted parts on a part. A page opens on it.
- **Work** — the projects it is part of and its jobs, with how many are done.
  Not there for a visitor when the item is part of no project they may see.
- **Files** — with how many.
- **History** — with how many lines, notes and changes together.

The head of the page and the side column — the photographs with the code for a
phone, the label and Status — stay as they are whichever tab is open,
so **Details** and **Photographs** still start level. Each tab is a link with an
address of its own, `?tab=files`, so a tab can be bookmarked or sent, and the tabs
work with JavaScript switched off. Sending anything from the page — a note, a file,
a job, a photograph — brings you back to the tab you sent it from.

On a phone, where the page is one column, the photographs come with **Details**
only, and the other tabs open on what they are for. Details is where a scanned
label lands, so a photograph is still the first thing seen there.

### Its boxes and buttons

Logged in, most of the work on an item is done from its page, and every box on it
says what it is for above it: **Why** and **When** under **Status**, **Note**
in History and in Files, **Link a board** and **Link a part** under Motherboard
and Parts, **Machine** under Fitted in, **Mount storage** under Mounted parts, and
**Jobs** and **Project** in Work. Each box has an edge you can see against the
panel it sits in. What a box does with what you type — which project the jobs go
on, what happens to the parts in a machine you dispose of — is in its tooltip.

The words on its buttons follow [Button text](#button-text), and so do the marks
at the start of a line — *Note*, *Photo* and *Moved* in the history, *Private* on
a file — and so does **Public** on a file's row.

On a touchscreen nothing you press is smaller than 36 pixels a side. The small
buttons on a history line and a part's card grow to 36, and a button
standing on its own — beside a box, or the one that opens a file — grows to 44.

A panel with nothing in it says so in a sentence rather than standing empty: *No
board linked yet.*, *Nothing fitted in it yet.*, *Nothing mounted on it yet.*, *No
files for this one yet.*, *No jobs on it yet.* — and in **Details**, when nothing
about the item has been written down, *Nothing recorded yet.*

**Notes** in Details are set in the type of the summary, because they are what
somebody wrote rather than something recorded about the item.

### When it changes while you are looking at it

The register gets used from two places at once: you scan the label with a phone
and photograph the thing while the desktop still shows its page. The desktop used
to sit there showing a record that was no longer true.

An item page now notices. It asks a small endpoint what the record amounts to now
and compares that with what it was built from — a photograph added, rotated,
cropped or deleted, a field edited, a note written, a file uploaded. It asks every
fifteen seconds, and once immediately whenever the tab is looked at again, which
is the moment that matters: you photograph on the phone, turn back to the desktop,
and the check has already run by the time your eyes arrive. A tab in the
background asks nothing at all.

It reloads on its own only when that takes nothing away from you. If the
full-size view is open, or you are part-way through a note, a search or any other
box, it says **This record has changed** at the foot of the page and waits — a
page that reloaded itself mid-sentence would be worse than one that is out of
date. Clicking **Reload** loads it, and so does simply clicking away from
whatever you were in the middle of.

The gallery is not given this: there is no one record for it to be watching.

### Duplicating

The copy button on an item page creates a second record of the same thing
immediately, with a new tag: same maker, model, specs, condition, and so on, but
none of the things that belong to the particular object — no photographs, no
history, no acquisition date, no serial number, and for a machine, none of its
parts.

If you would rather edit before saving, the new-part form takes a `from`
parameter — the "start from this one" route — which fills the form in and saves
nothing until you submit it.

---

## 5. Adding a computer

**+ Computer** in the header.

The form is in sections — **Identity**, **Memory**, **Drives**, **Tracking**,
**Description**, **Work needed** and, on a new machine, **Photographs** — listed at
the top of the form, where each name takes you to its section, and a line under a
field says what goes in it wherever that is not obvious. On a wide screen the short questions stand side
by side, up to five abreast, each drive keeps its bezel menus on its own row, and
the boxes for the summary and notes stay the width of a paragraph. Editing, the
heading names the machine and its tag, so two tabs open on two machines cannot be
confused. **Save** and **Cancel**
stay at the foot of the screen however far down the form you are, so the way out
is always under the thumb. **Cancel** leaves without saving: back to the machine,
or from a new one back to the gallery. The part and project forms work the same
way.

Field by field:

| Field | What goes in it |
|---|---|
| **Catalogue model** | If the catalogue knows this machine — a home computer, a console, a branded PC — pick it here first — it fills in half of what follows. See [section 6](#6-machines-the-catalogue-names). |
| **Name** | A display name. Overrides maker + model on the page and in lists. Leave blank and the machine is called "Compaq Deskpro 386". |
| **Manufacturer** | Or `Custom build`. |
| **Model** | |
| **Year** | |
| **Serial number** | The number stamped on *this* machine. The one field that is not a fact about the model, and the one that tells two of the same machine apart. Searchable, so a machine can be found by the number on its own back. |
| **Chassis / case** | desktop, tower, mini-tower, breadbin… |
| **Operating system** | |
| **CPU** | An attribute of the machine, not a part — unless you have the chip out on a shelf, in which case it is also a part. Write it as maker model-MHz: `Intel 486DX2-66`, `Intel 80286-6`, `2x Pentium III 500`. |
| **TopBench score** | The DOS benchmark's score for *this* machine. Only shown while the machine is not a catalogue model — there is no TopBench for a Spectrum. A [survey](#part-of-the-machine) that ran TopBench writes its score here, over any score already recorded. See [about TopBench](#about-topbench). |
| **Memory** | Three inputs; see [section 7](#7-memory). |
| **Drives** | A table of rows; see [section 8](#8-drives). |
| **Condition** | Working, Untested, Partially working, Faulty, For parts/repair, Restored. Blank by default — "not recorded" is a real answer and should not be guessed as "Working". A [survey](#working-from-the-tests) whose every test passed writes **Working** on the computer, over anything but **Restored** (a word typed outside the list too), because a test that was run is not a guess, and so does one that [verifies a motherboard](#verified-from-the-boards-tests), on the board. One whose [own test of a part passed](#a-part-its-own-test-shows-working) (the video card, the network card, the card with the ports, a floppy drive, a memory card) writes **Working** on that part, over anything but **Restored**, as on a verified board. |
| **Source** | Where or how you got it. |
| **Acquired date** | |
| **Location** | The location the machine is kept in — a shelf, a box, a room. Chosen from your locations, or a new one named here. See [where it is kept](#where-it-is-kept). |
| **Reference URL** | Wikipedia, The Retro Web, a forum thread. Also what the **Fetch from reference** button reads. |
| **Summary** | The prose shown at the top of the page. |
| **Notes** | Anything else. |
| **Work needed** | What it needs doing, one job to a line — `recap`, `new belt`, `keyboard sticks`. Leave it empty if there is nothing to do. See [checking something in](#checking-something-in). |
| **Project** | Which project those jobs go on. Left at *new project*, they raise a new one about this machine; pick a project already going and the machine joins that instead. |
| **Photographs** | Only on the new-machine form — there is no tag to file them under until it is saved. Afterwards they upload from the machine's own page. |

### A second of a model you already have

On a new machine, a maker and model you already have — typed, or filled in by
picking a catalogue model — puts a line under the Identity section: *RH-K7Q2 is
the same model — start from it*, naming one of the machines you have of it, one
still in the collection where there is one. **The same model** means what it does
for files: the catalogue's model where it names one, and otherwise the same maker
and model as written, case and spacing aside.

Following it opens the form again filled in from that machine, with what
[Duplicate](#duplicating) copies: the name, year, chassis, CPU, operating system,
memory, drives, condition, summary and the rest, and the catalogue model. Nothing
that belongs to the one machine comes with it — no serial number, source, acquired
date, notes, location, photographs, history, board issue, chips or parts. The form
says at its top which machine it was copied from, and nothing is saved until you
press **Save**, so it can be corrected first. That is the difference between this
and Duplicate, which makes the copy at once.

A part's form makes the same offer for a part (see [Adding a part](#9-adding-a-part)).

### When a save is refused

A few boxes take only one shape of answer, and a save with anything else in them
is refused rather than quietly dropping what was typed:

- **Year** — the year in full, like `1988`.
- **TopBench score** — a whole number, like `104`.
- **Acquired date** — a date, like `14/03/1994`. The date picker offers nothing
  else; this catches a date typed by hand where a browser shows a plain box.

Blank is always accepted: it means not recorded.

What is already on file is never the reason a save is refused. The register did
not always ask for four digits, so an older record can hold a year like `85`. Its
form shows the year as it is, and a save that leaves it alone goes through with
everything else you changed; it stays `85` until you change it, and a new answer
is held to four digits like any other. Which century it means is a fact about the
thing — `85` on an Amstrad is 1985, `05` on a floppy emulator is 2005 — so nothing
guesses it for you. Its form says so under the Year box.

A refused save saves nothing, and comes back as the form with everything as you
typed it — memory, drives, a part's specifications, catalogue picks, the work
box. At the top it says how many things there are to fix, each a link to its box,
and each box says under itself what is wrong and what would do instead. The list
of sections at the top of a machine's or a part's form says beside each section how
many things in it there are to fix. Put them right and **Save** again.

Photographs chosen on a new machine or part are the exception. A browser will not
let a page choose files on your behalf, so they have to be picked again, and the
Photographs section says so.

A project's form comes back the same way. A project with no name is refused, and
**Started**, **Wanted by** and **Finished** are held to a date's shape. A tag or a
name in **Add a computer or part** that the register cannot find is said under the
box when **Add item** is pressed, and nothing else is: adding to the list saves
nothing, so there is nothing yet to refuse. Left in the box when **Save** is
pressed, it is one of the things to fix.

### Where it is kept

**Location** is the [location](#14-storage) the object is kept in: a shelf, a
box, a bag, a room. It is chosen rather than typed out. Start typing and the box
offers locations whose name, path or tag has what you typed in it. Each one is
shown with its path, so the two `Box 14`s in different rooms cannot be confused.
Pick one, and the item page shows the whole path to it.

Type a name that matches no location and the box offers **new location "…"**.
Saving then makes it, at the top level and of kind *other*, and puts the item in
it. That keeps putting something away from becoming an errand to another page.
Give the new location its proper place later, on its own page or by scanning it
into another in the [audit](#audit).

**A thing is in one place.** A part is fitted in a machine, mounted on another
part, or kept in a location — never two of those at once. So a part fitted in
something has no Location box on its form: it is wherever that thing is, the
board it is mounted on and then the machine the board is in, as far up as it
goes. A chip on a board in a machine in Box 14 is in Box 14, and in whatever Box
14 is in. Its page says whose answer it is showing. Move the machine, or the box,
and everything in it moves with it, in one edit. A search for the loft finds all
of them.

A card in a drawer is in the drawer, and not in its machine. **Take out** on its
page and give it a location, or scan it into the drawer in the [audit](#audit),
which does both at once.

Changing it is a move, and the history records it: where the item was, where it
went, who moved it and that it was done by editing ([moves](#moves)).

**Duplicate** does not copy it. A duplicate is a second unit of the same model,
and a second card is not in the same slot or the same crate. It is wherever you
have just put it.

**Visible**, the tick beside Location, says whether a visitor is told where this
one is kept. Who else sees it is yours to decide, one thing at a time. A new item
starts ticked or not as [**Show locations**](#where-things-are-kept) on the
settings page says, which out of the box is unticked, so a visitor's page shows no
Location row until you say otherwise. A part fitted in something has no tick of
its own: it follows the outermost thing it is in, since the machine's tick is the
one that says whether anybody may know which shelf it is on. What a part is fitted
in is not where it is kept, and is shown to everybody, as it always has been.

### About TopBench

`topbench` is the one measured number in a record that otherwise only says what a
machine was built as. It is worth having because the parts list does not always
predict it: two 486DX2-66s with the same score are the same machine, and one
scoring half is telling you something — a cache left disabled, a turbo button, a
chipset set up wrong. Blank means it has not been run on that machine, which is
most of them. Nothing infers a score from a CPU; having actually run it is the
whole value of the field.

A [survey](#23-surveys) program can run it for you. One that does sends the score
with its report, and the survey writes it in. That is not a score inferred from a
CPU: TopBench was run, on this machine. The newest survey's score is the machine's
score, so a survey writes over a score already recorded, whoever recorded it, and
its line in the history says so (`Updated TopBench score from 1049 to 1083.`). A
survey filed late, taken before another survey of the machine that ran TopBench,
leaves the score alone ([part of the machine](#part-of-the-machine)).

Now and then a survey changes a score by one. Run by a program (`TOPBENCH -i`),
TopBench counts what it gets through in one short window, where the score in its own
database is the average of forty, so a survey's can come out one lower for the same
machine. A difference of one is the two ways of running it, not the machine.

A motherboard surveyed on its own keeps its score as a line in its specification,
which says what it ran with: `TopBench: 1051 (Intel Pentium MMX-233, 64 MiB)`.

### Building the machine out

Save the machine and its page offers, under **Motherboard** and **Parts**:

- **Add motherboard**, or pick an unlinked board under **Link a board** and press
  **Link**.
- **Add part** — one button for every kind; the form it opens asks the type
  first.
- **Link a part** — type an asset tag or a name, and press **Link**.

Creating a part from here links it to the machine automatically and returns you
to the machine, so building out a PC is a straight run down the list.

---

## 6. Machines the catalogue names

The catalogue holds a little over four hundred machines, from ninety-odd makers,
and for each model its standard memory sizes, board issues, case and keyboard
styles, regions, and chip sockets with the part numbers that turn up in them. It runs from the
1975 Altair and IMSAI 8080 to the machines still being made for this hardware now
— the Book 8088, the Hand 386 and the Pocket 386 out of Shenzhen, and the MiSTer
Multisystem 2 — by way of the console lines that kept going, Sony's as far as the
PlayStation 3. The far end has moved for particular families rather than for the
era in general.

**What is in it, and what is not.** Home computers and consoles, and the branded
PCs that were sold under a model name — an IBM
5170, a Compaq Deskpro 386, an Amstrad PC1640. The line is not "home machine or
PC"; it is whether the thing was sold as a model somebody wrote down. A whitebox
clone was not, and is not in here and never will be: it is described by the parts
in it, which is all there is to say about it.

A branded PC gets both descriptions, and they do not compete. The catalogue
identity says *which machine this is* — the planar type, the BIOS date, the badge
on the front. The parts tagged into it say *what is fitted in it today*. Nothing
about how PC parts are recorded changes; the catalogue is one more thing the
machine can answer.

**The whole list is at [/machines](#the-list-of-what-it-knows)** — see below.

| | |
|---|---|
| **Britain** | Sinclair (ZX80 to the QL), Acorn (Atom, BBC, Electron, Archimedes to the Risc PC), Amstrad (CPC, PCW, GX4000, Notepad), Oric, Dragon, and the independents — Jupiter Cantab, Camputers, Memotech, Tatung, Enterprise, Grundy, MGT, Nascom, Research Machines, Tangerine, Science of Cambridge, Compukit |
| **Europe** | Thomson's MO and TO, Philips, Olivetti, Luxor, Matra, Exelvision, EACA, VTech — and the Eastern bloc: Robotron, Didaktik, Pravetz, Elwro, Videoton, Elektronika |
| **America** | Commodore PET, 8-bit and Amiga; Atari 8-bit, ST and consoles; Apple II, Macintosh and Lisa; Tandy TRS-80 and CoCo; TI-99; the consoles — Intellivision, ColecoVision, Vectrex, Channel F, Odyssey², Astrocade, Arcadia; and the S-100 and CP/M era — MITS, IMSAI, Processor Technology, Exidy, Osborne, Kaypro, Heathkit |
| **Japan** | Sega from the SG-1000 to the Saturn, Nintendo from the Game & Watch to the Virtual Boy, NEC's PC-88, PC-98 and PC Engine, Sharp's MZ, X1 and X68000, Fujitsu's FM line, SNK's Neo Geo, Sord, Casio, Epson, Epoch, Tomy, Toshiba, Sony, Hitachi, and twenty-five MSX machines from all of them |

Families are offered alphabetically by who made them, and each family's machines
alphabetically by name — with numbers read as numbers, so an Amiga 500 comes
before an Amiga 1000. Both orders are worked out when the file is read, so a
machine or a maker added anywhere in it still appears in the right place.

Pick a model from the menu at the top of the machine form and two things happen:

1. **The blanks fill in.** Manufacturer, model, year, CPU, chassis and OS are
   written into whichever of those boxes are still empty — never over the top of
   something you typed. The memory sizes that model was sold with are offered on
   the memory box.
2. **The variations appear underneath** — the board issue, the case or keyboard
   style, the region, and a box per chip socket with the part numbers that turn
   up in it.

A model that has no such socket says so and is not asked: a VIC-20 has no SID, a
ZX80 no ULA. A model can replace its family's chip for a socket with its own — a
Spectrum +2A has Amstrad's gate array where the family has a Ferranti ULA.

### The list of what it knows

`/machines` is the catalogue read rather than picked from: every model it names,
by maker, with the year and the CPU, on one page. It is **public** — there is
nothing of the register on it, since it is a list of what was made rather than of
what is here — and it has no search box, because a list you can search with your
browser's own find is worth more than a list with a filter on it.

Where the register holds something filed as a model, the row says so: the name
is set heavier and the count follows it. Machines and bare boards both, since a
motherboard files against a model the same way a whole machine does.

Every model's name leads to **its own page**.

Two other shapes of the same list: `catalogue.txt` in the repository, and
[`/api/machines`](#20-the-rest-api) for anything that would rather read JSON —
public for the same reason the page is.

### A model's own page

`/machines/<key>` — `/machines/vic20`, say — is what the register knows about one
model in general, and which of it is here. Public, like the list, for the same
reason, and named in the sitemap with it. From the top:

- **the name**, with its family and year under it, and the paragraph on what it
  is: what the machine did that its neighbours did not, and what a collector would
  look for. It is the subject of this page, so it is printed in ordinary ink;
- **As catalogued** — the maker, the CPU, and the memory sizes, board issues,
  case styles, regions, chassis and operating system the catalogue knows it in.
  Whatever the catalogue does not say is left out rather than shown blank;
- **Chips** — one cell to a socket, with the chips that have been seen in it. A
  model with no sockets to ask about has no such panel;
- **In this collection** — every machine and board filed as this model, by tag
  and name, each leading to its page. A disposed one is listed and says so, so the
  count on the list and the rows here agree.

It has no files of its own. A file is linked to the things it is for, one by one
([Files](#11-files)), so a manual for the model is on each unit's page, and a unit
you add later is offered what its siblings have.

A key the catalogue does not have is a page that is not found.

The model's paragraph is also printed in full at the top of an item's own page,
in muted ink, because there it is reference about the model rather than a fact
about the object in front of you.

**Only where the item has no summary of its own.** The two are different kinds of
statement and a page never shows both: whatever you have written about this
particular object wins, and the model's paragraph is what fills the gap until you
write one. Machines and catalogue-filed boards behave identically.

### Why they are boxes and not menus

Every list names what is **commonly seen**, not everything that exists. So each
variation is a set of choices with a **custom** box beside it. A late board nobody
has written up, a chip swapped in during a repair, a Spectrum+ converted from a
rubber-key machine: all of those are recorded by typing them.

And **what is typed once is offered ever after**. Discover a ULA the catalogue has
never heard of, and it is a choice on the next machine of that model — the
curated order first, discoveries after it. Two spellings that differ only in case
or spacing count as one answer, so a chip does not appear twice for having been
typed twice. What one model teaches is not offered on another: a ULA found in a
Spectrum says nothing about a Commodore 64.

That is what lets these lists be the common cases rather than an inventory. The
register completes them as you use it, and anything that turns up often enough to
be worth curating can be written into the catalogue later.

### Changing your mind

Changing the model keeps the chips whose sockets the new model also has, and
drops the rest. Filing a machine out of the catalogue altogether forgets the lot —
a machine that is no longer a Spectrum has no Spectrum ULA.

Memory chips are the exception to all of this. They are counted rather than
identified, so they keep their own grid on the form; see below.

### A board on its own

A bare motherboard out of one of these machines is a real object with a tag of
its own, and it is exactly the thing the questions above were always about: the
board issue is the board's, and so are the chips in its sockets. So a **part of
type motherboard is offered the same pickers** — the model, the board revision,
and a box per chip socket — and the catalogue panel appears on its page just as
it does on a machine's.

That is how a spare on a shelf is filed as *Amiga 500, Rev 6A, these chips*
rather than as a sentence in the notes. Picking the model fills in the maker,
model and year here too.

A board is not asked the two questions a **case** answers — the keyboard style
and the region — because a board out of a rubber-key Spectrum is the same board
as one out of a moulded one, and a PAL machine's board is not a PAL board.

Everything else is shared, including what the register learns: a revision or a
chip typed into a custom box on a board is offered on the next machine of that
model, and the other way round. It is the same board either way, and which object
you read it off is exactly what does not matter about it.

No other kind of part gets this. A SIMM is not a model of machine, and the API
refuses one rather than quietly ignoring it.

### Detaching the board

The two sections above describe the same board twice over — once as an answer a
sealed machine gives about itself, once as an object on a shelf. **Detach the
board** is the moment one becomes the other.

The button is in the Machine panel on the machine's page, which is the panel whose
contents move. It offers itself on a machine the catalogue names that has no
motherboard linked to it yet, and it opens a page that says what will happen
before anything does.

Press it when the board is actually out. That is the whole rule: a part in the
register is a thing that leads a separate life — photographed, tagged, swappable,
sellable on its own — and until the board is out of the case, what it is belongs
to the description of the machine. Nothing detaches a board because the catalogue
says the machine has one.

What happens:

- **A new motherboard part**, filed under the same catalogue model. The machine is
  still a Spectrum and the board is a Spectrum board.
- **The board issue and the chips move onto it.** They were always facts about the
  board; the machine stops claiming to know which board is in it, because the board
  answers for itself now.
- **The style and the region stay behind.** A keyboard style and the market a
  machine was sold into are facts about the assembled computer in its box, and the
  box did not move.
- **The board is linked back into the machine** it came out of, so the machine's
  page shows it where its motherboard goes.
- **A line in both histories**, each naming the other's asset tag.
- The machine keeps its asset tag, its photographs and every line of its history.
  It is still the machine on the shelf; what changed is that one of the things it
  is made of is on the shelf beside it.

**The page asks for the board's photograph**, and this is the only place it asks.
A board is photographable while it is out on the bench and before it goes back in,
and that moment does not come round again — every object in the register is meant
to have one portrait, and this is the one chance to take this one's. It is not
compulsory: a separation that really happened should be recorded even with no
camera to hand.

It goes one way. There is no re-absorb that would fold the object back into a
description, because that would mean deleting a tagged, photographed thing.
**Refitting a board is ordinary linking** — unlink it, link it to this machine or
to another, exactly as with any part — and the board keeps its own answers through
all of it.

Two things it will refuse. A machine the catalogue does not name has no board
issue and no chips to move, so a **PC's board is entered as a part** in the
ordinary way (section 9). And a machine that **already has a board linked** has
one board: without that, the button would be one object per press rather than one
object per separation, which is inventing hardware rather than recording it.

A machine's memory rows stay with the machine. They count chips rather than
identify them, and they are half of how its installed RAM figure is worked out
(section 7).

### Finding a machine by a chip

Every part number recorded this way is searchable, because search reads every
text column. Type `8580R5` in the search box and you get the C64 it is fitted in
— or the loose board it is on.

### Adding a machine to the catalogue

The catalogue is one file — **`api/app/machines.yaml`** — and it is meant to be
edited by hand. No programming: it is an indented list, and the instructions for
adding to it are written at the top of the file itself. Find the family your
machine belongs to, copy the model above it, and correct the values. Restart the
API and it is in the picker.

A few things worth knowing before you start:

- **The `key` is permanent.** It is the only part of the catalogue a real machine's
  record stores. Every other word — a name, a label, a note, a part number — can be
  corrected whenever, and every machine already filed under it picks the correction
  up. Change a key and those machines are orphaned.
- **Get it wrong and the register will not start**, on purpose. The message names
  the family, the model and the field, and suggests the spelling you probably
  meant. A catalogue that half-loaded would quietly offer a Spectrum no ULA.
- **A family's chip sockets are asked of every model in it**, so the Z80 is written
  once for all the Spectrums. A model can name a different part for one socket, or
  give it an empty list to say it has not got that socket at all.
- **`summary:` is optional and is prose, not specification.** Around 75 words on
  what makes the model worth holding — what it did that its neighbours did not.
  Leave it out rather than guess: an invented significance is worse than none,
  and the pages that show it fall back to the specs. It is deliberately kept out
  of the catalogue JSON the edit forms download, which the paragraphs would
  otherwise double in size for no reader.
- After correcting wording that machines are already filed under, run
  `python -m app.resync --write` to bring their rendered lines into step
  (section 22).

---

## 7. Memory

A machine's memory is entered three ways, and all three are combined:

- **Memory modules (SIMMs / SIPPs)** — a grid of how many of each fitted module:
  256KiB/1MiB/4MiB 30-pin, the same in SIPP, and 1MiB through 32MiB 72-pin. The total
  is computed.
- **RAM chips (installed directly)** — for DRAM soldered or socketed on the board
  rather than on modules: 4116, 4164, 41256, 44256, 41464 and so on, each with
  its organisation shown. Enter how many of each.
- **Installed RAM — other / notes** — free text for anything the grids do not
  cover (DIMMs, unusual sizes), or just a plain total like `16MiB`.

### Parity

A count of chips that comes to a multiple of nine bits wide is treated as a bank
with parity, and the parity chips are not counted as capacity. Chips are grouped
by their addressable depth before that arithmetic is done, because a bank's data
and parity chips are often different part numbers — an Amstrad PC1640 carries
four 4464s for data with two 4164s alongside for their parity, and counting those
two as data would overstate the machine by 16 KiB.

### How amounts are stored

Memory amounts are normalised to KiB in the database, so they sort and compare
properly, and rendered back in the unit a person would use. A whole number of MiB
stays in MiB rather than climbing to GiB, because for this hardware the difference
is meaningful: 2096128 KiB is the 2047 MiB BIOS limit, not "2 GiB".

The units are the IEC ones — KiB, MiB, GiB — because the arithmetic behind them
has always been binary here: a K in this register is 1024 bytes and an M is 1024
of those, which is exactly what KiB and MiB mean. Nothing about the figures has
changed, only the word beside them. The older spellings are still read: type
`640KB` or `2MB` and it is understood, and written back as `640 KiB` and `2 MiB`.
A floppy's capacity is the exception, because it is a name rather than a
measurement — see section 8.

Once the units changed, every string already stored still said `KB`. Bring them
into line in one pass with `python -m app.resync --write` (section 22).

---

## 8. Drives

**Which drives are parts and which are fields on the machine?**

- **Hard disks and tape drives** are their own tagged parts. They have serial
  numbers, they get swapped between machines, they are worth photographing.
- **Floppy drives, Goteks, optical drives and SD/CF adapters** are rows on the
  machine's own record. They are a property of how the machine is configured.

The part form knows this. Add a "storage" part from inside a machine, pick
`Floppy/Gotek` or `Optical` or `SD/CF card` as its kind, and it is filed as a
drive row on that machine rather than becoming a part. Pick `Hard disk` or `Tape`
and it becomes a part with its own tag.

(A floppy drive on a shelf, with no machine to fit it to, becomes a part after
all — there is nowhere else to put it.)

A [survey](#23-surveys) asks about every drive it finds instead, so a floppy
drive, a CD-ROM drive or a CompactFlash card it finds can be made a tagged part
there, or answered as part of the machine, which is a row here. The part form
keeps filing those kinds as rows. A drive a machine's rows already describe is
taken for that row by a survey, so it is never recorded twice.

### The drives table

On the machine form, each row has: how many, kind, form factor, size, media,
speed, make/model, and a bezel. Clear a row to remove that drive.

### The pickers

A drive's bay and what it takes are picked rather than typed, as short lists with
a **custom** box each:

| Picked | From | For |
|---|---|---|
| **Bay size** | 5.25", 3.5", 8" — custom for a 3" Amstrad CF-2, a 2.5" | every drive |
| **Capacity** | 160K, 180K, 320K, 360K, 720K, 1.2MB, 1.44MB, 2.88MB — custom for a Floptical or an LS-120 | floppies |
| **Media** | CD-ROM, CD-R, CD-RW, DVD-ROM, DVD/CD-RW combo, DVD±RW, DVD-RAM, Blu-ray | optical |
| **Media** | QIC, Travan, DC6150, DDS/DAT, DLT, LTO | tape |
| **Speed** | 1× through 52× | optical |
| **Speed** | 3600 / 5400 / 7200 / 10000 / 15000 rpm | hard disks |

A floppy's capacity keeps the spelling it was sold under, and is the one figure in
the register that is not converted to KiB. It is a designation rather than a
measurement: nobody has ever called a 1.44MB disk anything else, and it is neither
1.44 million bytes nor 1.44 MiB but 1440 KiB. A hard disk's or a card's capacity
*is* a measurement, goes through the same arithmetic as everything else, and is
said in MiB and GiB.

A capacity is what a floppy takes; a medium is what an optical drive takes. A
CD-ROM drive is not a "650MB anything", it is a drive that takes CDs — which is
why those are separate questions rather than one picker pointed at different
words. Each medium names the *most* the drive does, on the understanding that it
reads everything below it. A writer quoting three figures (48×/24×/48× for write,
rewrite and read) goes in the custom box, because which of the three a single
number would mean is not a question the catalogue should answer on your behalf.

A pick is a deliberate answer, so it beats the same thing said in the drive's
description. Picking nothing leaves the description to say it.

### The description box

With the pickers answered, a drive's description usually has nothing left to say,
so the box is out of the way until it is wanted: when "custom" is chosen and the
thing has to be spelled out, when the kind has no pickers of its own (a card
standing in for a drive), or when it already holds something. What survives in a
description after the pickers have taken their share is the words they could not
say — the `SS/DD` on a Tandon TM100-1.

The description is read as well as stored, so typing `3.5in 1.44MB floppy beige,
lightly yellowed` fills the same fields the pickers would, and renders back as
`3.5" 1.44MB floppy (beige, lightly yellowed)`. Curly quotes (`3.5”`), `″`, `''`,
`in` and `inch` are all understood as the inch mark.

### The bezel

Two separate fields: **the shade it was made in**, and **how far it has
yellowed**. Either can be recorded without the other, because an unrestored find
often shows only how yellow it is and a pristine spare only what shade it is.

The shades run from black through the greys to the beiges (Black, Dark grey,
Grey, Light grey, White, Off-white, Beige, Warm beige, Grey-beige) and the
yellowing levels from Lightly yellowed through Yellowed, Heavily yellowed and
Browned to Unevenly yellowed.

They are separate on purpose: a beige drive that has yellowed is still a beige
drive, which is what makes "did these two start the same colour" an answerable
question. The names are the data; the swatches beside the menus are only there to
choose by, and the same arithmetic draws the chart on the form, the swatch beside
a menu and the swatch on the item page, so none of them can disagree about what
"heavily yellowed beige" looks like.

Beside the two menus is the chosen shade at every stage of yellowing, from as
made to unevenly yellowed, with the stage chosen outlined: the pick can be held
against the plastic without opening anything. Until a shade is chosen there is
a single swatch: hatched while nothing is recorded, which is what "not recorded"
looks like everywhere, and a pale plastic at that stage if only the yellowing
is. The
**colour chart** under the menus is the same thing for every shade at once —
shades down the side, stages across, each with a line on what it looks like —
and on a phone it scrolls sideways inside its own box rather than squeezing.

Storage parts record the same two things as their `Colour` and `Yellowing` specs,
so a drive on the shelf and one fitted in a machine are described alike.

---

## 9. Adding a part

**+ Part** in the header, or one of the "Add" buttons on a machine's page.

Every part, whatever its type, has: **Type**, **Manufacturer**, **Model**,
**Name** (optional; defaults to maker + model), **Year**, **Serial number**,
**Condition**, **Source**, **Acquired date**, **Location** with its **Visible**
tick, **Reference URL**, **Summary** and **Notes** — and, at the foot of the form,
**Work needed** and **Project** ([checking something in](#checking-something-in)).
A part added from a machine's page goes in that machine, and one added from a
card's page goes on that card, so neither has a Location of its own.
The form's sections are listed at its top, as a machine's are, each name taking you
to its section; the section of questions for the kind of part is named for it
(**Storage**, **Motherboard**, **Sound card** and so on).

**Serial number** is the number marked on that particular one — the only field
that is never true of a second object, which is why the **duplicate** button
leaves it behind along with the photographs and the provenance. It is worth the
typing where nothing else tells two things apart: which of two identical SIMMs
came out of which machine, or whether the drive back from a repair is the drive
that went. It is searchable like every other field.

**A second of a part you already have.** On a new part, a maker and model already
recorded on a part puts a line under the Identity section — *RH-PVX8 is the same
make and model — start from it* — and sets the type to that part's. Following it
opens the form filled in from that part, with what the duplicate button copies:
the type, year and the whole of the specifications. Nothing is saved until you
press **Save**. A machine's form makes the same offer for a machine (see
[a second of a model you already have](#a-second-of-a-model-you-already-have)).

**Location** is where the part is kept, with its **Visible** tick beside it. A
part fitted in something has neither: it is wherever that thing is — the board it
is mounted on, or the machine it is installed in — and the form says so in their
place. See [where it is kept](#where-it-is-kept).

The form is laid out like the machine's — sections, a line under a field that
needs one, **Save** and **Cancel** at the foot of the screen. **Cancel** goes back
to the part, or from a new one to the machine or part it was being added to, and
otherwise to the gallery. A save it cannot take comes back the way the machine's
does ([when a save is refused](#when-a-save-is-refused)): **Year** and **Acquired
date** are held to the same shapes, and a storage part is refused without its
**Interface**.

What differs by type is the specification section.

### Motherboard

A motherboard is also the one part that can be filed against the catalogue: a
**Catalogue** section at the top of the form asks which machine the board is out
of, its revision, and what is in its sockets. See [a board on its
own](#a-board-on-its-own). Leave it at *not a catalogue model* for a PC board,
which is what the fields below describe.

- **Chipset** — e.g. Intel 430FX, OPTi 495
- **CPU family** — tick all that fit: 8088-class through Athlon-class, plus Z80
- **Form factor** — AT, Baby-AT, ATX, LPX, NLX, proprietary. *The machine's form
  factor is read from here.*
- **RAM slots** — how many of each: 30-pin SIMM, 72-pin SIMM, 168-pin DIMM,
  184-pin DIMM
- **Expansion slots** — how many of each: 8-bit ISA, 16-bit ISA, EISA, MCA, VLB,
  PCI, AGP, PCIe x16
- **Onboard RAM** — RAM soldered or socketed on the board itself
- **Cache** — e.g. 256 KiB, COAST socket
- **BIOS** — e.g. AMI 1992, Award 4.51
- **Onboard video** — e.g. VGA, or VGA C&T 65545
- **Onboard I/O ports** — how many of each

### CPU

Socket, Speed, FSB, Cores, Cache.

### Memory

Type (e.g. 72-pin FPM, EDO, SDRAM), Size (normalised to KiB), Speed.

### Video / Sound / Network / I/O

All four share **Main chip** and **Interface (bus)**, then:

- **Video** — Connector(s) (comma-separate several), Memory, Type
- **Sound** — FM synthesis, Ports
- **Network** — Connector (e.g. 10BASE-T, BNC, AUI), and the card's own
  Ethernet address (`00:00:C0:12:34:56`), which a
  [survey](#serial-numbers-and-addresses) fills in. Only people signed in are
  shown it.
- **I/O** — Ports

### Storage

See [section 8](#8-drives). A storage part is asked for its Kind first, and the
rest of the form is built from that: Interface (required), Protocol, Bay size,
Media, Capacity, Speed, CHS geometry, Role, bezel, and a disk-image filename for
hard disks.

Interface is required because "every SCSI drive" should stay a question the
collection can answer. The list is IDE, SATA, SCSI, MFM, RLL, ESDI, 34-pin
floppy, 26-pin floppy, CF, SD, USB, Proprietary — with a custom box.

### Display

A monitor, a fitted panel, the tube out of an all-in-one. Everything here is
picked from a list rather than typed, the way a drive's fields are, with **custom**
and a box beside it for the hardware the list does not name.

- **Type** — CRT, LCD, Plasma, OLED, Electroluminescent, VFD, LED matrix, E-paper
- **Tube or panel** — how that technology is built: Shadow mask, Aperture grille
  (Trinitron), Aperture grille (Diamondtron), Aperture grille, Slot mask, TN, IPS,
  VA, DSTN, STN
- **Screen size** — the diagonal, as the thing was sold: 9" through 24", plus the
  small ones. Stored as a number, so "every 14-inch and under" is a query.
- **Aspect ratio** — 4:3, 5:4, 16:10, 16:9, 3:2
- **Resolution** — a panel's native one, or the most a tube will do. A multisync
  monitor that does a range says so in the custom box.
- **Refresh rate** — **tick every rate it will do**, 50 Hz through 120 Hz, with the
  box for a range. A screen that does 50 Hz for a television-rate mode and 85 Hz for
  its best VGA one does both, and the highest on its own is not the useful half:
  whether a machine putting out 50 Hz will be met is the question.
- **Sync rate** — **tick every line rate it will lock to**, 15 kHz through 80 kHz,
  with a box for a monitor that quotes a range instead. This is the field that says
  whether a machine can drive the screen at all rather than how well: a plain VGA
  monitor shows nothing at the 15 kHz of a television however good its tube is,
  where an Acorn AKF18 takes 15–38 kHz and so puts up a BBC mode and a VGA one
  both. Tick the rates a screen lists; type the range a multiscan claims.
- **Dot pitch** — 0.20 mm to 0.39 mm. Also stored as a number, so "anything finer
  than 0.28" is a comparison rather than a text search.
- **Interface** — **tick every socket it has**, not one of them. VGA (HD-15),
  DVI-D/I/A, HDMI, DisplayPort, the 9-pin TTL cables of an MDA/CGA/EGA monitor,
  13W3, BNC, SCART, S-Video, Composite, Component, RGB DIN, RF — plus a box for
  anything else, which joins the ticked ones.
- **Picture** — Colour, or which phosphor a monochrome screen has: Green, Amber,
  White, Paper white, Greyscale
- **Bezel** — the same two menus a drive gets, and the same colour chart. See
  [the bezel](#the-bezel).

Type and Tube are kept apart on purpose. A Trinitron is a CRT — it is a CRT with
an aperture grille where a cheaper tube has a shadow mask — so filing one under a
single field would take it out of the count of CRTs the moment you picked the
trade name. Kept apart, *every CRT* and *every aperture grille* are both
questions the collection can answer.

**Interface, refresh rate and sync rate are ticked rather than chosen** because a
screen genuinely answers all three more than once: a monitor of the DVI years has a
VGA socket beside it, a home-computer monitor takes composite as well as RGB, and a
tube that locks to 15 kHz and to 31 kHz does both and nothing between them. A single
choice would make you decide which of its sockets, or which of its rates, to leave
out.

An answer already on a record that is not in the list — one typed before the list
said otherwise — reopens on **custom** with the box filled in, so nothing is lost
by editing a screen somebody else wrote up.

The two numbers are stored as numbers — tenths of an inch and micrometres — and
read back in the units you would write, so `21"` reopens as `21"` and `0.28` reopens
as `0.28 mm`. The two rates are text, because each holds a set or a range rather
than one figure. See [where specifications are
stored](#where-specifications-are-stored).

### Cooling, Peripheral, Other

A free-text specs box, written as `Key: value | Key: value`.

### Changing a part's type

The **Type** menu at the top of the form rebuilds it with that type's fields —
what a part is asked depends on what it is, so the fields for the new type are not
on the page until the form is fetched again. Nothing is saved by doing it; the
record still says what it always did until you press **Save**. If you have typed
anything since opening the form, it asks first, because fetching the form again
means asking the server and the server cannot know what is in your boxes. On a
form that has come back refused it always asks, since everything in it is what
you typed, and a new part keeps the machine or part it is being added to.

**What was already recorded comes with it.** A value the new type also asks about
is offered back through its own control — a monitor filed as *other* with
`Type: CRT` on it arrives at the Display form with CRT already chosen. A value the
new type has no question for is kept anyway, as an extra spec on the record, so
retyping a video card to a display does not lose the chip it was built round.

### Quick entry

Two fields take shorthand and expand it for you:

- **Ports** takes letters: `IFSSP` becomes `IDE, Floppy, 2× Serial, Parallel`.
  The codes are I=IDE, C=SCSI, A=SATA, M=MFM, R=RLL, F=Floppy, S=Serial,
  P=Parallel, G=Game, K=PS/2 keyboard, O=PS/2 mouse, D=DIN keyboard, U=USB. Order
  does not matter; repeated letters become a count. The letters are printed under
  the box on an I/O card's form and a sound card's, since thirteen of them are not
  something anybody remembers.
- **Expansion slots** takes `8I:2 16I:6 VLB` and gives `2× 8-bit ISA, 6× 16-bit
  ISA, VLB`. Tokens are `key`, `key:n`, `key*n` or `keyxn`.

Both fields also accept, and correctly re-read, the expanded form — so editing a
part does not corrupt what is already there.

### Where specifications are stored

Not in one text field. Each part type has a table of typed columns —
`motherboard_spec`, `cpu_spec`, `ram_spec`, `video_spec`, `sound_spec`,
`network_spec`, `io_spec`, `storage_spec`, `display_spec` — with child tables for
the things that are naturally lists (slots, RAM slots, ports) and key/value rows
for anything free-form.

That is what makes "every board with a VLB slot" a query rather than a text
search, and what makes the [statistics page](#17-statistics) count things rather
than guess at them.

The `Key: value | ...` string you see on the page is a rendering of those
columns, refreshed on every write. It drives the search index and the label text.
Nothing writes to it directly.

### Small conveniences

Manufacturer and model are de-shouted as they are saved: a purely uppercase word
of five letters or more that is not a known acronym is capitalised normally, so
`CREATIVE LABS` becomes `Creative Labs` while `SCSI`, `BIOS` and part numbers are
left alone.

---

## 10. Photographs

This section is about an item's own photographs: the ones in the Photographs
panel, which answer *which one is this?* A photograph of something that happened
to it — a recap, a repair, damage found on arrival — belongs on the history entry
that says what happened, and is described in [section 15](#15-history).

**In the panel**, the default photograph is the large one, in a 4:3 frame the width
of the panel. A photograph of another shape is shown whole inside the frame, on a
shaded ground, rather than cropped to fit. The others are under it as small ones in
the same 4:3 shape as a gallery card: two to a row beside the details, and more
across where the panel has the width of the page to itself. They sit inside the
panel's margin, so the photographs and the buttons under them start from the same
edge.

The frame, not the photograph, decides the room it takes: a tall photograph and a
wide one fill the same space, so the panels under them do not move from one item to
the next because of a photograph's shape. An item nobody has photographed has a
frame of the same shape, holding the drawing its gallery card wears and the words
*No photograph yet.*

**Adding photographs.** Logged in, the place after the last thumbnail is a tile
with a plus, **Add photos**; an item with no photograph yet has it under the
drawing. Press it and choose one photograph or several: they upload as soon as
they are chosen, with nothing else to press. On a desktop you can drop them onto
the tile instead. Each gets a row while it goes, with its picture, its name and
where it is in a word: **Uploading** with a bar, **Added**, or **Not added** and
why. Where trying again could help — the connection dropped, or the server did not
answer — the row has **Try again**. A file that is not a photograph is not added,
and nor is a photograph of a kind the register does not keep: it keeps JPEG, PNG,
WebP and GIF, and the row says which it was. They go one after another, in the
order you chose them, and when every one is added the page shows them. If one is
not added, its row stays and the page offers **Reload** rather than reloading
under it. If you were logged out in the meantime, the row says to log in again:
nothing is shown as added that was not.

Each one added is a line in the history, *added a photo*, and a run of them
reads *added 3 photos*.

**On a touchscreen**, the tile reads **Choose photos**, for pictures already
taken, several at once, and **Take photo** stands under the photographs. It opens
the camera, and the photograph uploads as soon as you keep it: one tap from the
item's page to the shutter, which is the point of scanning its label to get there.

**From a phone.** Logged in on a desktop, the panel ends in a code of the page's
own address: *On your phone — scan to open this page there, then Take photo.*
Scan it and the phone is on that item, with **Take photo** under your thumb. A
visitor is not shown it, having nothing to upload with, and nor is a screen as
narrow as a phone's, which is already where it leads. A phone that arrives not
logged in is put back on the item after logging in, rather than dumped on the
gallery.

With no script running, the panel is a plain form: choose the photographs and
press **Upload**. Any that could not be kept are named at the top of the panel
when the page comes back, and the rest are added.

**In the full-size view**, logged in, a toolbar under the photograph edits it. The
photographs on the item page carry no buttons of their own: open one, and its tools
are there. The toolbar reads in three groups: the corrections (rotate either way,
and **Tune up**), the choices (**Crop**, **Default photo** and **Reference image**),
and at the far end on its own, **Delete**. Every one but Delete brings you back to
the same photograph still open, so a run of corrections is one press after another.
Delete cannot, so it asks first and puts you back on the item page.

**Default photo** makes this the one that represents the item in lists and
previews. It is not offered on the photograph that already is.

**Reference image** marks this as a picture of *this model*, not of *this unit*,
and pressing it again takes the mark off; the button shows which it is. Reference
images get a badge, and where the source site can be identified the badge is that
site's favicon. They are never watermarked. A location's photographs are of the
place itself, so they are not offered it.

**Tune up** is the one-press fix a phone does, levels and colour, held back so that
a sun-yellowed case stays yellow and a good exposure keeps its brightness. Once a
photograph is tuned, **Tuned up** stands where the button was, and **Undo tune-up**
beside it puts the photograph back exactly as it was. One step back is all that is
kept: rotate it, crop it or make it the default afterwards, and that edit is the
photograph now, so the undo goes.

**Crop** puts a box over the photograph, the whole of it less a margin, dims what is
outside it and draws lines across it in thirds, to square a machine up on a table.
Drag the box to move it, or any corner to resize it; a drag outside it draws a new
one. From the keyboard the box has the focus: the arrow keys move it, Shift with an
arrow resizes it, and Enter keeps it. **Apply crop** keeps what is inside; **Cancel**,
or `Esc`, leaves the photograph as it was. While you crop, the toolbar says how and
holds only those two, so Delete is never beside **Apply crop**. On a phone they are
two wide buttons at the foot of the screen.

**Fetch from reference** appears beside **Add photos** when the item has a
reference URL. It
takes the lead image from a Wikipedia page, or the preview image any other site
advertises, downscales it and files it as a reference image. It bypasses nothing,
so a site behind bot protection simply returns nothing. When it finds nothing, a
warning at the top of the Photographs panel says so and what to try instead:
check the Reference URL, or add a photograph yourself.

**Taken on the phone, seen on the desktop.** An item page open elsewhere notices a
photograph arriving and refreshes itself — see [when it changes while you are
looking at it](#when-it-changes-while-you-are-looking-at-it).

**Photographs and the count of what is photographed.** An item's own photographs
are its portrait; the ones on history entries are not, and `/stats` counts them
separately for that reason — see [section 17](#17-statistics).

**Watermarking.** Your own photographs are watermarked with the site logo as they are
served, and so are the ones on history entries; reference images are not. Set `RHDB_WATERMARK=0` to serve everything
untouched. The originals on disk are never modified — the watermark is applied to
a cached copy.

**Downloading them all.** Logged in as an administrator, the Photographs panel of a
computer, a part or a location has **Download all** at the right of its title. It
gives you the item's photographs in one ZIP file named for its tag
(`RH-0001-photos.zip`), without the watermark. They are the photographs as the
register keeps them, so a crop, a rotation or a tune-up you made is in them. Each
keeps the name it has on the site, which makes the default photo the one named for
the tag alone.

Reference images are left out (they aren't your photographs, and they aren't of
this unit). The photographs on the item's history entries are in a `history` folder
inside the ZIP, each named for the day of its entry (`2026-03-14-1.jpg`), so they
sort in the order they were taken. The button is there whenever there is something
to put in the file, so an item photographed only in its history has one too.

Nobody else is shown it. A visitor who finds the address is sent to log in, and a
viewer is refused, so a photograph without the watermark only leaves the register
in the hands of somebody who could edit it.

### How big they are served

You upload a photograph at whatever size your phone took it — several megabytes,
three to five thousand pixels across — and that is what is kept. It is never
resized, cropped or thrown away in the name of space.

What is *served* is a copy no bigger than the place it is going. A gallery card
gets a 400-pixel copy (800 on a retina screen), an item page's main photograph
1200. Those copies are made the first time they are asked for and kept beside the
originals, and rebuilt whenever the photograph behind them changes. Opening a
photograph full size — clicking it, or the lightbox — always gives you the
original, because reading the markings on a chip is what a 24-megapixel photograph
of a board is *for*.

To make the copies up front rather than making the next visitor wait for them
(worth doing after a deploy, and after any bulk import):

```sh
docker compose exec api python -m app.thumbs
```

The copies live in a dot-directory under `images/` and are excluded from backups,
since they can always be made again from the originals.

---

## 11. Files

The **Files** panel on every item page, and the `/files` page in the header, hold
the things that come with hardware but are not hardware: a driver disk, a manual,
a ROM dump, the utility disk that shipped with a card, a receipt.

A file is **linked to the things it is for**, by their asset tags, and to as many
of them as it needs: a driver disk to each of the cards it drives, a manual to
every machine it covers, a receipt to the one thing it is a receipt for, the
schematic a restoration was done from to the project. Machines, parts and projects
all have a Files panel, and it shows the files linked to that one thing and nothing
else.

Nothing is linked by a name. Renaming an item, or correcting its maker or its
model, moves no files, because a link names an asset tag and a tag never changes.

### Uploading one

A file is uploaded from the **Files** panel of the machine, part or project it is
for, and is linked to that one. Choosing the files is the whole gesture: they go the moment they
are picked, so what sits above the picker is asked first.

- **The other 4 Polpo PicoGUS** — there when you hold other units of the same
  model. Tick it and the file is linked to all of them as well; the tooltip says
  which they are. A unit you have disposed of is not counted.
- **Public** — tick it to publish the file as it arrives. Left alone, the file is
  kept back from visitors (see [Who can see a file](#who-can-see-a-file)). It
  starts ticked when **New files are public** is on in the settings, except on a
  private project, where it always starts unticked.
- **Note** — one line saying what the file is: `install disk`, `user's guide`. The
  notes you have written before are offered back.

**The same model** is the catalogue's model where the catalogue names the machine,
and otherwise the same maker and the same model as written. Case and spacing make
no difference, so `Trident TVGA8900` and `trident  tvga8900` are one model.

Uploads are limited to 64 MiB each. The stored filename is generated, never taken
from the upload; the name you uploaded is kept as data, and used for the download.

### A file's page

Every file has a page of its own, which is where selecting it in any list takes
you. It says what kind of file it is, how big, when it was added and what it is
linked to, with a **Download** button — and, for a PDF or a text file, a **View**
button before it, which opens the file in your browser to read rather than saving
it ([Reading a PDF](#reading-a-pdf), [Reading a text file](#reading-a-text-file)).
A ROM image's page shows the words in it too ([The text in a ROM](#the-text-in-a-rom)).
Everything you can do to a file is done there, and all of it but publishing is
done nowhere else — publishing is on every list too ([who can see a
file](#who-can-see-a-file)):

- **Note** — change it, and **Save**.
- **Public** — the tick that publishes the file. It takes effect the moment you
  click it.
- **Linked to** — every item the file is linked to, each with **Unlink**. The box
  under them, with **Link**, links it to one more, by asset tag; it offers what is
  in the register as you type. Machines, parts and projects can have files; an
  asset tag that is not in the register is refused with a line saying so.
- **Delete** — removes the file, and with it every link.

Unlinking never deletes anything. A file linked to nothing is unlinked, and is
found under **Unlinked** on the `/files` page.

A visitor is shown the same page for a published file, without the controls: what
the file is, what it is for, the download, and for a ROM the text in it.

### When another of the same model arrives

When other units of the same model have files that this one has not, this one's
Files panel lists them, each with **Link**. Only you see the list. It is how the
card bought next year gets its siblings' driver: nothing reaches a unit until you
link it, so a driver never lands on a card nobody has looked at.

### The files page

`/files` lists every file, newest first: its name, what it is linked to, its size
and when it was added. Selecting a row opens the file's page; the button at the
end of the row downloads the file, or, for a PDF or a text file, opens it in your
browser. On an account that can change files, **Public** sits before it ([who can
see a file](#who-can-see-a-file)). Five links to units of one model are shown as one —
**5 × Polpo PicoGUS** — and the file's page lists all five.

The row above the list narrows it, and **All** puts it back. **Documents**, **Disk
images** and the other kinds are offered as the files on the list call for them.
**Unlinked** and **Private** are yours alone, and are the two lists that want
attention: the files linked to nothing, and the files visitors cannot see. The
search box finds a file by its name, its note, or the asset tag or name of
anything it is linked to.

### What kind of file it is

Each file is drawn by its kind, read from the end of its name: a floppy disk for a
disk image, a chip for a ROM, a page for a PDF or a text file, and a picture, an
archive, a program, a sound, a tape, a CD or a hard disk. The extension is printed
under the drawing, which is what tells a PDF from a text file.

A disk image says which disk it is. An `.img` — or an `.ima`, `.vfd` or `.flp`,
which are the same thing under other names — the size of a floppy is drawn as that
floppy, and given its size the way it is printed on the disk rather than in KiB:

| An `.img` of | is shown as |
|---|---|
| 160, 180, 320 or 360 KiB | `5¼″ 160K` to `5¼″ 360K` |
| 1,200 KiB | `5¼″ 1.2M` |
| 720 KiB | `3½″ 720K` |
| 1,440 KiB | `3½″ 1.44M` |
| 1,680 KiB | `3½″ 1.68M` |
| 2,880 KiB | `3½″ 2.88M` |

An `.img` of any other size under 3 MiB is drawn as a 3½″ floppy with its size in
KiB, and one of 3 MiB or more as a hard disk. An Amiga `.adf` is a `3½″ 880K`. A
`.bin` under 4 MiB is drawn as a ROM, and a larger one as a CD image.

A ROM a survey copied ([ROMs](#roms)) is named for where it was read from, with the
first three digits of its segment as the extension: `DIAG01.C00` for a video card's
ROM at C000, `DIAG01.C80` for a card's at C800, `DIAG01.F00` for an XT's BIOS. Any
file named that way is drawn as a ROM (one you uploaded yourself included), as long
as it is a name a ROM can have and the file would fit where the name says:

- **From `.C00` to `.FF8`, ending in 0 or 8.** A ROM starts on a 2K boundary between
  C000 and the top of the first megabyte, so `.D80` is a ROM's name and `.DBF` (a
  dBASE table) is not.
- **No bigger than the room from there to the top of the first megabyte**, which is
  all a ROM read from there can be: 64 KiB for a `.F00`, 128 KiB for a `.E00` and
  256 KiB for a `.C00`. So a PC-98's `.D88` floppy image, far bigger than the 158 KiB
  above D880, is not taken for one.

The kind is how a file is drawn and which list finds it, and nothing more: it
decides nothing about what a file is linked to or who can see it.

### Who can see a file

**Nothing you upload is public until the box is ticked.** Tick **Public** as you
upload, or publish it afterwards from any list of files or from the file's page. If most of what you upload is meant for
visitors — drivers and manuals — turn on **New files are public** in the settings
and the box starts ticked, so a file goes up published unless you untick it
first. Either way the tick is on the upload box in front of you before the file
is chosen.

Until it is ticked, a visitor is not shown the file on any item page, does not see
it in the file list, and gets "not found" at its page, at its download link and,
for a PDF or a text file, at the link that views it.
You see all of your files, ticked or not, whenever you are logged in. In every
list of files — an item's or a project's Files panel and the `/files` page — each
row carries a **Public** button, pressed while the file is published. Press it to
publish the file or take it back; the list stays where it is, and the change holds
everywhere at once, exactly as the tick on the file's page does. A viewer's
account, which sees the private files without being able to change them, sees
*Private* on those rows instead.

A file linked to a private project is shown to a visitor only if it has been
ticked, and never with the project: the file's page and the file list say nothing
about what it is linked to that a visitor may not see. On a private project's own
page the **Public** box always starts unticked, whatever the setting says.

The default is off because the same box takes a driver disk and a receipt, and a
receipt has your name and address on it — and linking one to the single machine it is about
is exactly the case where forgetting would matter most. Unticking a file takes it
back down everywhere, immediately.

Files that were already uploaded when publishing arrived are ticked: they were
public before, and taking the collection's drivers and manuals off the site
overnight would have been the wrong way to protect the handful that are receipts.
Untick anything that should not have been there.

A register that had files before they were linked by asset tag keeps every one
where it was. A file that was attached to a model is linked to each item of that
model the register held on the day of the upgrade. A tag that said something
other than the model's name is kept, in the file's note; a tag that only repeated
it has gone, because the links say it.

### Reading a PDF

A PDF is shown by your browser's own viewer, the same one it uses for a PDF
anywhere else, so it can be read, searched and zoomed without being saved first.
Everything else is handed over as a download, because a file is whatever somebody
uploaded and a browser shown an uploaded page would run it as this site. So only
a file whose name ends `.pdf` and which really is a PDF is shown: one that is
called a PDF and is something else is downloaded instead, whatever it is called.
Some phones' browsers have no viewer of their own and save a PDF all the same.

### Reading a text file

A Markdown file and a plain text file have a **View** button too. It opens the
file as a page of the register rather than in a viewer of the browser's own: under
the banner, in the type and colours of the look you have chosen, light or dark,
with **Download** at the top and the file's own page a link above it.

- **Markdown** — a file ending `.md` or `.markdown`. Its headings, paragraphs,
  lists, tables, quotes, code and rules are set the way the register sets its own
  pages, and a link to a heading further down the file goes there.
- **Plain text** — a file ending `.txt`, `.nfo`, `.diz`, `.me` (a `READ.ME`) or
  `.1st` (a `README.1ST`); the `.bat`, `.ini` and `.cfg` files a machine's setup is
  kept in; and `CONFIG.SYS`, by its whole name, since most files ending `.sys` are
  drivers. It is shown in the register's fixed-width face exactly as it was typed,
  line for line and space for space, because the layout of a readme off a driver
  disk is often what it is saying: a table of jumper settings, a drawing of a DIP
  switch. A line longer than the screen is wide scrolls sideways inside its box
  rather than being wrapped. Web and email addresses in it can be followed, as in
  a note.

Either kind:

- **Old files read right.** A file that is not UTF-8 is read as a DOS text file
  (code page 437), which is what most readmes of the time were written in, so its
  accented letters and box drawing come out as they did on the screen they were
  written for.
- **A box joins up.** A file that draws boxes or lines with box-drawing
  characters, and a block of code in Markdown that does (a folder tree, say), is
  set in your own computer's fixed-width face rather than the register's: the
  register's has no box drawing, and a box drawn half in one face and half in
  another does not meet at the corners.
- **Nothing in it runs, and nothing is fetched.** HTML written into a Markdown file
  is shown as the text it is, not obeyed. A picture it names is shown as its
  description, because a page of the register loads nothing from anywhere else.
  A link to another file in the folder it came from is shown as its words, since
  that file is not here. Web and email links work, and one to another site opens
  in a new tab, as a link in a note does.
- **Only text is shown.** A file of up to 1 MiB is shown; a larger one has
  **Download** alone. One that is named as text and turns out not to be — it has
  the zero bytes a program or a disk image has — is downloaded instead, as a PDF
  that is not a PDF is.

Who may read one is the download's rule: a visitor gets "not found" at the **View**
link of a file that is not published.

### The text in a ROM

A ROM image's page has a **Text in it** panel: the words in the ROM, which are
what somebody looking it up would search for. Its copyright lines and version
strings, the identification string an AMI or Award BIOS carries (which names its
chipset and its board's maker), the name a video card's ROM gives its chip. It is
what the `strings` command prints, with the noise taken out:

- **A run of six or more readable characters, with at least four letters in it.**
  Shorter runs, and runs of capitals and punctuation with hardly a letter between
  them, are mostly the bytes of the ROM's code that happen to land on letters.
- **In the order they come in the ROM, each once.** A gap of several spaces is
  closed up to one, a line is cut at 160 characters, and the panel stops at 300
  lines, which is more than any BIOS has words.
- **A ROM with no words in it says so**: "No text in it."

It is the same text a survey's page shows for a ROM the survey copied
([ROMs](#roms)), so a BIOS a survey sent and a dump you uploaded yourself read the
same.

A ROM image is a file drawn as a chip ([what kind of file it is](#what-kind-of-file-it-is))
that holds the ROM's bytes as they are: one ending `.rom`, a `.bin` under 4 MiB, or
a ROM a survey copied, named for where it was read from (`DIAG01.F00`).
A ROM saved as hex — `.hex`, `.jed`, `.srec`, `.s19` or `.ihx` — is text already,
written as the digits of its bytes, and has no panel. Nor has a `.rom` over 4 MiB,
which is far larger than any ROM chip of the time.

Who may read the text is the file's rule ([who can see a file](#who-can-see-a-file)):
whoever can see the file sees the words in it, since anybody who can download it
could read the same words out of it themselves. A visitor is shown neither until
the file is published, and a ROM a survey sent starts private.

---

## 12. Projects

Everything so far has described what is owned. A project describes what is
intended: a repair, a build, a machine wanted and not yet found.

The two are different kinds of statement and are asked different questions. A
Spectrum has a board issue and a ULA; "recap the +2A" has a state, a list of jobs
and a pile of things on order. So a project is a record of its own, at
**projects** in the header, rather than more fields on a machine.

One list, and one kind of thing on it. A project can be as small as a sentence
noticed at the bench or as large as a build with a shopping list, and it can be
public or private — see *Noting something down* and *Private projects* below.

**A project need own nothing.** That is the point of it. The idea comes months
before the hardware — a plan to build a 486 exists long before there is a 486 to
point at — so a project can be written down on the evening it is had, and the
computers and parts attached to it as they turn up. A project with nothing in it
is the ordinary case at the start, not an unfinished one.

Only the name is asked for. It is the only thing a project can be found by: a
machine falls back to its manufacturer and model and then to its asset tag, and a
project has neither. A save without one is refused ([when a save is
refused](#when-a-save-is-refused)).

### The states

| Status | What it means |
|---|---|
| **planned** | Written down, not started. |
| **in progress** | Work has begun. |
| **stalled** | Waiting — on a part, on the weather, on the will. |
| **done** | Finished. |
| **abandoned** | Given up on. |

**stalled** earns its place because it is the true state of most projects most of
the time, and calling that "in progress" would make the in-progress list a lie and
the whole status useless. **abandoned** is kept apart from **done** for the same
reason: a project given up on is not a project finished, and folding the two
together would mean never being able to ask what was actually built.

The list page leads with what is in hand and puts what is over below it — which is
not the order the status menu offers, because a menu is read in the order a project
lives and a list is read to find out what to do next. What is over is said by its
status and not by fading the row: what has actually been built is worth reading,
and a faded line is a hard one to read.

### Three dates

**Started** is when work began, which is not when the project was thought of.
**Wanted by** is a hope rather than a record. **Finished** is when it was done.

None of the three is worked out from another, and any can be blank while the
others are not — a project can be finished without ever having been recorded as
started, because the part turned up and it took an evening.

### Its page

A project's page reads like an item's. At the top is a link back to all the
projects; then the name, its status and its tag, and, when logged in, **Mark
done** — while there is still something left to finish — **Edit** and
**Delete…** on the name's line, under it on a phone. Below that, a panel each: **Details** (the status, the three dates and
the notes), **Items**, **Tasks**, **On order**, **Files** and **History**, and last,
when logged in, the **Label** panel with its two print buttons.

### Marking one done

A project still in hand carries a **Mark done** button on its name's line,
beside **Edit**, for whoever is signed in. One click finishes
it: the status becomes **done** and a dated line saying so is written into its
history. There is no form in the way and nothing to confirm — it is one fact,
and a status set by mistake is put right on the edit form.

The **Finished** date is filled in with today, unless one is already recorded.
A date already there is somebody's statement about when the work actually
stopped — a machine finished in March and ticked off in May was finished in
March — and a button pressed later is in no position to correct it. Where today
is the wrong day, write the date on the edit form instead.

The button is drawn only while there is something left to finish: a project
already **done** or **abandoned** does not carry one, and either is reopened by
changing its status on the edit form. A finished project also drops out of the
menu of **projects already going**, which the entry forms and the **Work**
panel offer — that menu asks what is in hand.

### What it is about

Add any computer or part in the register. A note beside each says why it is there —
*the patient*, *donor for the keyboard* — which is a fact about the pairing rather
than about either end of it, and so has nowhere else to live.

A thing is on one project at a time: putting it on another takes it off this one,
jobs and all (see [the quick box](#noting-something-down) below).

The project's own form has them too, under **Items**: each thing it is about, with
**Remove** beside it, and a box to add another by its **tag or its name**. As you
type, the same suggestions the search box offers come up, computers and parts only;
choosing one puts its tag in the box. **Add item** puts it on the list and saves
nothing — the list, like every other field, changes the project only when **Save**
is pressed, and **Cancel** leaves it as it was. A tag still in the box when **Save**
is pressed is added too, rather than lost. So a new project can be written down with
the things it is about in one go.

A name has to be the whole name of one thing. If nothing has it, or two things do,
the box says so under it and asks for the tag instead, and everything else typed
on the form is kept. Something already on another project says which one beside
it: saving moves it here.

It reads both ways. The project lists what it is about, and **each item's own page
gains a Projects panel** saying what it is spoken for — so you find out a board is
already promised while looking at the board, rather than having to find the project
that promised it. Nothing is drawn on an item that is in no project, which is most
of them.

Taking an item out, or deleting the project altogether, leaves the hardware alone.
Deleting the plan is not disposing of the machine. **Delete…** asks before it does
anything, since it takes the project's tasks, orders and history with it.

### Tasks

A sentence and a tick, and deliberately nothing else. A task list that asks for a
priority, an estimate and an owner is a task list nobody writes anything in.

Outstanding jobs sort above finished ones, because the list is read to find out
what to do next and a long tail of ticked lines between you and it is the thing
that stops task lists being read at all. Ticking one dates it with today; putting
it back clears that date, since a job that is not done has no day it was done on.

A tick is sent the moment it is made. Without JavaScript there is a **Save**
button beside it instead. A tick says what the box shows, rather than "flip it":
a page left open in another tab since the job was ticked cannot untick it by
mistake.

A job can be about one of the things on the project rather than the project as a
whole — *recap the PSU* is about the PSU. The tag of that thing is beside the job,
and when logged in it is a menu: choose the thing, or *the project*. A job about a
thing is also listed on that thing's own page, under **Work**.

### On order

What has been bought for the project, and whether it has turned up.

Each line records what it is, who from, when it was ordered, when it is due, and
what it cost. Give it a link to where it was bought and what it is becomes that
link, opening in a tab of its own; a link of a kind the register does not follow
(see [an item page](#4-an-item-page)) leaves it as words. What is still coming sorts first, soonest first; a line with no
expected date sorts last among them, because it is not due sooner than one that is
due — it is simply not known.

**Nothing becomes a part by arriving.** When the Gotek turns up you add it to the
register the ordinary way and tick the order, which keeps an order a note about a
purchase rather than a half-made asset, and keeps the register a list of things
that exist.

#### What it cost

This is the one place in the whole register that records money.

Everything else here describes what a thing *is*. An order describes a
transaction, and what it cost is most of what there is to say about one. It is
stored as a whole number of pence, for the reason every other quantity in the
database is stored as an integer in a small fixed unit: it adds up and sorts
exactly, which a decimal of pounds does not.

The cost is for **the whole line as paid**, not a unit price — four SIMMs for
twelve pounds is a quantity of 4 and a cost of £12. That is the figure on the
receipt, and dividing it to store a unit price would invent a number nobody
quoted.

Leaving it blank means **not written down**, which is not the same as free. The
total under the table says so: it gives what has been spent and then how many
lines had no figure, because a total quietly counting unpriced lines as zero would
be smaller than the truth and would look exactly as authoritative.

**The costs are private.** Projects are public to read, like the rest of the site
— what is being built is worth reading about — but the cost column and the total
are drawn only for whoever is signed in. A visitor sees what was ordered, who from
and whether it arrived. The JSON API is behind the login in its entirety, so the
figures are not readable there either.

### Files

A project has a **Files** panel of its own, the same as a machine's: a receipt for
what was ordered, the schematic the work was done from, the dump of a ROM before
it was reflashed. A file uploaded there is linked to the project, and can be linked
to the machines it concerns as well, from the file's own page (see
[Files](#11-files)). On a private project the upload's **Public** box always starts
unticked.

### Its history

A project keeps a history exactly as a computer or a part does, at the foot of its
page: the same note bar, the same photographs hung on entries, the same folding of
a run of identical actions into one line, the same **Notes**, **Changes** and
**All**. See [section 15](#15-history) — there is
nothing different to learn.

That is not a coincidence of design so much as the whole of it. A project is given
an asset tag from the same pool the computers and parts draw from, and the history
is keyed by that tag rather than by any one table — so a project could keep a
history without a line of code being written for it.

The history is also written for you as you work: taking an item on, ticking a job,
ordering something and marking it in all leave a dated line. Membership is recorded
on both sides — the project says what it took on, and the machine says what it is
wanted for.

### Something to do today

At the top of the projects page, one project picked out: a photograph or three of
the things it is about, what state it is in, how long it has been since anything
was written about it, and the first few jobs still unticked. The name and the
pictures are all links — to the project, and to the machines themselves.

A list of twenty projects in hand is a list nobody picks from, because every one of
them is a decision and the decision is what stops the evening before it starts.

**The draw is deliberately unfair.** A project is likelier to come up the longer its
history has been quiet, and likelier again if its status is *stalled* — the state
that means waiting on a part, the weather or the will, and the one that never comes
up again on its own. A project written about today is still in the draw, only
rarely: what you worked on this morning is a fair answer to what to do this
afternoon.

**Shuffle**, at the right of the panel's title, draws again. It stays where it is
whatever comes up — with three photographs or none, one job or five — so it can be
pressed again and again without being looked for. It never hands back the project
already on screen unless that is the only one in hand, so pressing it always
changes something when there is anything to change it to. The new suggestion
replaces the old one in place and the list below stays where it was; without
JavaScript, Shuffle loads the page again with the new draw. Reloading the page
draws again too.

Finished and abandoned projects are never offered, the panel steps aside while you
are searching the list, and a visitor is only ever shown a public one, Shuffle
included.

### Noting something down

Most projects start as one sentence at the bench: a board that wants a recap, a
drive that needs a belt, a machine that would run if it had a power supply.

The box at the top of the projects page is for exactly that. It takes an **asset
tag** (optional), a **name** (optional) and **what needs doing** (the only one it
insists on), and makes a project with the item attached and each line of it a job.
Leave the name out and, where you gave a tag, it is called *Amstrad PC1640* —
after the thing, by whatever it is called; leave the tag out too and the first job
names it.

The same box is on every computer's and part's own page, under **Work**, with the
tag already filled in — because standing at the thing having just seen what is
wrong with it is when this actually gets written. Where the thing already has a
project, the jobs go on that one; where it has none, one is raised. That panel also
carries the menu of **projects already going** — picking one **moves** the thing
there, jobs and all, because a thing is on one project.

**A thing is on one project; a project is about many things.** Putting a board on
the big rebuild takes it off whatever it was on, and says so in both histories.

There used to be two lists here: a lightweight queue of flagged items, and
projects. They were the same idea at two sizes, and getting from one to the other
meant retyping it. Now the quick box makes the real thing straight away.

### Checking something in

Both boxes above want an asset tag, so both need the thing to exist already. But
what is wrong with a machine is usually seen while it is being unpacked — before
it has a tag at all, with the entry form open in front of you.

So the forms for a computer and a part carry the same gesture at the foot:
**Work needed**, one job to a line, and **Project**, a menu of the projects
still in hand.

- Leave the box empty and nothing happens, which is most arrivals.
- Write something and you get a project called *Amstrad PC1640* — the machine's
  own name, not its tag — with the machine on it and each line a job. Readable by
  anybody, like the rest of the register; tick **private** on its own form for one
  that should not be. The same name and the same thing the box on an item's own
  page makes, because it is the same gesture. A machine with nothing filled in yet
  has no name to be called after, so that one falls back to its tag; and two of the
  same model give two projects called the same thing, told apart by their own tags
  beside them on the list.
  Rename it on its own form if it turns into a piece of work with a character of
  its own; publish it there too.
- Or pick a project from the menu, and the item and the jobs go on that one
  instead — which is what a part bought for a build already in hand actually is.
  The menu offers open projects only; a finished one is not something a machine
  arriving today is joining.

The same two fields are on the **edit** form, and on `POST /api/computers` and
`POST /api/parts` as `work_needed` and `work_project` — so a machine dictated to
the MCP server arrives with its faults written down like one typed in. The box is
write-only: it never shows what the project already says, so saving a form again
cannot write the same job twice. To read what a thing needs, look at the **Work**
panel on its own page — which lists **the jobs written against that thing**,
outstanding first, with the project it belongs to named in a line above them. Jobs
that are about the project rather than any one thing on it — *order the caps*,
*find a service manual* — live on the project's own page and not here.

### Private projects

**Every project is public unless you say otherwise**, which is the tick on its own
form. They used to start private when made from a quick box, on the reasoning that
a line typed in five seconds has not been considered for publication — but this is
a public catalogue of old machines, what is wrong with one is a good part of what
is worth reading about it, and the tick was being cleared on nearly every project.
So keeping one back is a decision now rather than a starting point (ADR-0004).

What *private* does is unchanged. A private project is kept out of **five** places,
and it is only private with all five:

- the projects list leaves it out;
- its own page answers a stranger with a 404 — not a login prompt, because somebody
  who guessed the tag should not be told there is something there to guess at;
- the search and the suggestion list drop it, and so does the "projects also match"
  line on the gallery;
- the sitemap does not name it — that is the one of the five read by machines
  rather than people, where a tag is an invitation;
- and the **Work** panel on the pages of the machines it is about names neither it
  nor its jobs, which is the one a private record could otherwise announce itself
  in while being correctly hidden everywhere else. The jobs go too, and not only
  the name: what a private project keeps back *is* what is wrong with the machine,
  so showing the jobs while hiding the label would publish the whole of it and
  withhold the wrapper.

There is a sixth thing it does, quieter than the others. **An item's history names
a project exactly while that project is public.** An item page is public and so is
its history, and the history is the part of the register nothing rewrites — so a
line reading *"wanted for Recap the +2A (RH-J0Y7)"* would publish the name and
publish it for good. A private project writes nothing there; publishing one writes
the lines that were held back, and withdrawing one takes them out again. That
delete is the only place the register rewrites its own log, and it is the point: a
name taken out of publication cannot be left behind in the one public place it was
written.

The whole JSON API is behind the login, so it carries `private` like any other
field and lists private projects normally. What the flag governs is what the public
site shows.

### Finding one

Projects are searched by the same words everything else is. Typing in the header
box offers them in the suggestion list alongside the machines, and the match reaches
**the jobs and the things on order as well as the project's own words** — so typing
*Gotek* finds the project with one in the post.

A whole-page search from the header lands on the gallery, which stays a gallery:
projects are not cards there, because that grid is a wall of photographs of things
owned and a plan is not one of those. Instead the line above the results says how
many projects matched and links to them. The projects page has a search box of its
own for sifting without leaving it.

## 13. Labels and QR codes

Every item page, when logged in, has a **Label** panel: a picture of the first
label as it will print, and under it a print button for each of the two labels.
They start out as the **Small label** and the **Full label**, each a PDF, and each
can be set up for the printer and the job it is actually used for ([two labels,
each set up for its job](#two-labels-each-set-up-for-its-job)). As they start out:

- **The full label** (6×4 inches) carries the asset tag, the name, the
  specifications and a QR code.
- **The small label** (51×19 mm, sized for a DYMO LabelWriter) carries
  the QR code, the asset tag and the make and model. A drive's bay size and
  capacity go on one line the way a drive is spoken of — `3.5" 1.44MB`; a hard
  disk's capacity and CHS geometry keep a line each; a screen's resolution and the
  rates it will run at keep a line each too, being two things said rather than one.

  Everything on it is measured against the width there actually is. A line too long
  wraps, and where it has nowhere to break — a resolution, a part number — it is cut
  with an ellipsis to say so. Nothing is drawn past the edge, which is what used to
  happen: a line wider than the label was printed straight off the side of it,
  through whatever else was in the way, and the part you could not see was lost with
  nothing to indicate it.

Both sizes, and all four kinds, carry **the word `COMPUTER`, `PART`, `PROJECT` or
`LOCATION` running up one end**, in black like everything else on the label — a label printer
has no grey to print, only a head that is on or off, so anything grey comes out as
a dither and a dithered word at five point is a smudge. A tag answers *which one is this*, and the code answers
*tell me everything*; neither answers *what am I holding*, which is the first
question a drawer of mixed stickers raises and the only one a stranger to the
collection can ask. It sits up the end rather than among the lines because it is
not one of the facts — it is what sort of thing the other facts are about — and
because the end of a label is the part still showing when the rest is face down.

A part keeps its `Type:` line, which says *which sort* of part — Storage, Video —
and so finishes the word rather than repeating it. A computer's `Type: Computer`
line has gone, the word at the end having made it the label saying the same thing
twice in its most valuable line.

**The QR code encodes `<base_url>/items/<asset_tag>/`**, which the app resolves
to the right computer, part, project or location page. Because only the tag is taken from a
scanned code, labels printed against an older URL still resolve.

### A project has one too

A project's page carries the same **Label** panel with the same two buttons, and
its label is made by the same code and carries the same kind of code.

What it is *for* is different, though. A machine's label goes on the machine; a
project's goes on **the things you have bought for it**. Stick the small one on
the jiffy bag as it arrives, and months later scanning it opens the project it was
bought for, with its orders on it — which answers the question a mystery box under
the desk actually raises, which is not "what is this" but "what did I buy this
for".

The small one is the default here, as it is for a part, since it is going on a
parcel rather than being read across a room. It carries the tag, the project's
name and its state — *in progress* against *done* being most of what you want to
know before opening the box. The full one adds the dates and the summary.

Nothing counted goes on either: how many jobs are left and how many things are
still in the post are true this afternoon and false next week, and a label is
printed once and then lives on a box for a year. The code is there for everything
that moves.

### A location has one too

A location's page has the same **Label** panel, and its label is made from the
label's list like anything else's ([what's on it](#whats-on-it)): **Tag** is its
tag, **Name** its name, and **Where it's kept** the path of the locations it is in
(`WORKSHOP / RACK 3`). A label set up for boxes on shelves is better with Name
first, then Where it's kept and Tag. The small one is the default, as it is for a
part. The path is what is true on the day it is printed, which is why the code never
holds it: move the box and the label still scans to the right page, which shows
where it is now. Reprint it when the path on the label has gone stale enough to
mislead.

**labels for everything inside**, on a location's page, makes one PDF of the
first label: the location's own, then one for each location inside it and each
thing kept in it, all the way down, one to a page on the first label's stock and
set up as it is. Choose **sheet** to have them laid out on A4, three across and
seven down on 63.5×38.1 mm sheet labels, rather than one to a page for a label
printer.

### Two labels, each set up for its job

**Settings → Labels** has a group for each of the two labels, so each can be set
up for the printer and the job it is used for: a sticker for the parts drawers on
a Niimbot, say, and a card for the shelf edge on a sheet printer. An installation
that changes nothing prints exactly the labels it always has.

Each label has:

- **Name** — what its print button says, and what this page calls it. *Small
  label* and *Full label* describe the two as they start; a label set up for one
  job is better called after it.
- **Code** — a QR code, a Code 128 barcode, both, or none ([QR code, barcode, both
  or none](#qr-code-barcode-both-or-none)).
- **Goes to** — where its print button sends it: a PDF, a Niimbot over Bluetooth,
  or a print agent's queue ([where a label goes](#where-a-label-goes)).
- **Stock** — what its PDF is drawn on: a 6×4 inch sheet; a DYMO LabelWriter's 51×19
  mm tape, 89×36 mm large address labels or 70×54 mm multipurpose labels; or a
  Niimbot's 50×30 or 40×30 mm label. The PDF's only: a label sent over Bluetooth is
  printed on the roll **Bluetooth label size** says is in the printer, and one sent
  to a print agent on the stock that agent has loaded. The same label goes to
  different printers from different places — the phone at the shelf to the Niimbot,
  the computer in the workshop to the DYMO — and the stock belongs to the printer.
- **What's on it** — which details are printed, and in what order ([what's on
  it](#whats-on-it)).
- **Type** — the face its words are set in ([the type on a
  label](#the-type-on-a-label)).

**The stock decides the shape.** On a 6×4 inch sheet a label is laid out as a full
one: the tag large, the name under it, the details listed down the page and the
QR code beside them, or a barcode alone across the foot of the page under them. On
anything smaller it is laid out as a small one: the code at
one end and the words beside it, sized to the height of the label. So the full
label sent to a Niimbot comes out the size of the roll, carrying the full label's
code, details and face, rather than a 6×4 layout crushed onto 50 mm.

#### What's on it

A list of details, each with a tick to print it and **up** and **down** to move it:

- **Tag** — the asset tag.
- **Name** — what it is called: its own name, or its make and model where it has
  none.
- **Make and model** — the make and model as well, for a thing with a name of its
  own.
- **Specifications** — what a label has always carried for that kind of thing, as
  much as its shape has room for. On a small label: a drive's capacity and geometry,
  a screen's size and resolution, a project's state, and nothing for a machine,
  whose build does not fit on a sticker, or for a location. On a full one: a
  machine's build, a part's specification, a project's status, dates and summary,
  and a location's kind and notes.
- **Serial number**.
- **Where it's kept** — the path of the locations it is in (`WORKSHOP / RACK 3 /
  SHELF 2`) on the day it is printed: for a location, the locations it is inside. A
  part fitted in a machine is kept where the machine is. It is printed whatever the
  item's **Visible** tick says: the tick is about who reads the item's page, and a
  label is read by whoever is holding the thing.

And a tick of its own for **the word up the end**.

**The first detail is printed largest**, and the rest follow it in order. On a
full label a name is set in bold, as it always has been, and the other details are
listed under it. Each label starts out as **Tag**, **Name** and
**Specifications**, with the word up the end: the labels the register has always
printed.

A detail a thing does not have is simply not there: a project has no serial number
and is kept nowhere, and a location has no make and model and no serial number.
Nothing ticked leaves the label its code alone, and the word up the end if that is
ticked.

**A crowded label makes room before it leaves anything off.** Everything is measured
against the room there is — a line too long wraps, or is cut short with an ellipsis
where it cannot break — and where the details ticked need more lines than there is
room for, the type comes down until they fit: the growth a larger label's type is
given ([the label as a picture](#the-label-as-a-picture)) is handed back, as far as
the size the 51×19 mm tape prints at and no further. Past that, the last ones go, so
the details put first are the ones a crowded label keeps.

**A location follows the list too**, as a machine or a part does — its tag, its
name, where it is kept, and on a full label its kind and notes — so a label set up
for the boxes on the shelves says what a box on a shelf has to say, in the order its
list gives.

#### Seeing it as you set it up

**Beside each label's settings is a picture of it**, drawn by the code that draws
the label itself, and it is drawn again whenever one of them changes, before
anything is saved. Tick a detail or move one, choose another code, another stock or
another face, and the picture shows what that does to the label. **Save** keeps
it; leaving the page without saving keeps nothing.

It is **a label for an example**, not for anything in the collection: a thing with
every detail a label can carry — a name of its own, a make and model, a serial
number and a place it is kept — so that every tick has something to print. Its tag
is `RH-DEMO`, a tag the register never issues, so its code opens nothing if it is
scanned. A menu under the picture says what sort of thing the example is — a
machine, a part, a project or a location — because each carries the list
differently: a machine's specifications are its build, which a small label has no
room for; a project has no make and model or serial number, and is kept nowhere; and
a location has its tag, its name and where it is kept, and on a full label its kind
and notes. The first label
starts on a part and the second on a machine, which are what each is printed for as
the two start out.

It is drawn on **the stock the label goes to**, as the Label panel's picture is
([the label as a picture](#the-label-as-a-picture)): its own **Stock** when **Goes
to** is a PDF, the size the Bluetooth printer is loaded with when it goes over
Bluetooth, and the agent's stock when it goes on a print agent's queue. A line
under the picture names the stock. It follows the settings on this page and not the
menus under *This browser*, which say where one browser sends a label rather than
what the label is.

**When something ticked does not fit**, another line says so — *No room for Serial
number, and only part of Specifications* — so a tick that changes nothing in the
picture says why. It is what is left off once the type has come down as far as it
goes ([what's on it](#whats-on-it)).

On a wide screen the picture stands beside the label's settings and stays in view
while the list is worked down; on a phone it is at the top of the label's group.
With no script it is the label as it was saved, for the example each label starts
on, and **Save** draws it again; the menu needs a script, and is not offered
without one.

### QR code, barcode, both or none

Each label's **Code** decides what kind of code it carries, on items, projects and
locations alike.

- **QR code**, the default and what every label had before. A phone's camera
  reads it, and it holds the item's URL, so a phone with no app at all opens the
  page.
- **Code 128**. A barcode holding the tag and nothing else, the seven characters
  `RH-K7Q2`. Any handheld barcode scanner reads one, quickly and from a distance,
  and the cheapest ones read nothing else. It runs across the label under the
  words, on a 6×4 sheet as on a small label. Nothing is printed under the bars: the
  tag goes on the label as a detail, where its list puts it.
- **Both**. The QR code where it always was, and the barcode under the words. A
  label too short to hold both at sizes worth scanning carries the barcode alone,
  as **Code 128** would: that is the 51×19 mm tape, where a QR code would have to
  shrink below 12 mm to make room for the bars.
- **None**. Words alone, for a shelf edge or a box read from across the room, and
  the words have the room the code would have had. A label with no code cannot be
  scanned: a phone has nothing to open, and an [audit](#audit) cannot open a
  location from it. It suits a label that sits beside a coded one, not one that
  stands alone.

A barcode never holds the URL. A URL is forty-odd characters, which makes a
barcode too long for a small label to hold. It is also the part that changes
when a site moves to a new address. The tag never changes, so a barcode printed
today scans in five years whatever the site is called by then. A QR code keeps
the URL because a phone's camera needs one to open anything. Only the tag is
taken back out of it either way.

The barcode's bars are drawn at a whole number of the printer's dots each, for
the reason the QR code's squares are ([the label as a picture](#the-label-as-a-picture)).
A bar one dot wider than its neighbour is a different bar to a scanner. That holds
in the PDF as well as in the picture: the PDF is drawn for the printer its label is
made for — 300 dots an inch for the DYMO's 51×19 mm tape — so print it at its
actual size rather than scaled to fit the page.

No bar is narrower than a quarter of a millimetre, and a barcode running across a
label is as wide as the label allows. The white either side of the bars, which a
scanner needs, may stand in the margin at the ends of the tape, since it prints
nothing there. On the 51×19 mm tape that is four of the DYMO's dots to a bar, a
third of a millimetre.

**The bars are as tall as the words let them be.** The words are set as they would
be with no bars there, at the top of the label and as large as it gives them, and
the bars rise from its foot to just under the last line, so the white a label with
little written on it would have had is barcode instead. With nothing ticked, the
word up the end included, they run the label's whole height; the word, where it is
ticked, stands clear above any bars that run under it.

They are never shorter than they have always been: a little over a third of a small
label's height, and on a 6×4 sheet 0.9 inches for a barcode alone and about
two-thirds of an inch under the words with both codes. A label whose words need
more than the rest keeps those bars and makes room the way any crowded label does
([what's on it](#whats-on-it)). On a 6×4 sheet, where the type does not come down,
that means its last lines go: a machine whose build fills the sheet gives the bottom
of it to a barcode running across, and the picture on **Settings → Labels** says
what was left off ([seeing it as you set it up](#seeing-it-as-you-set-it-up)).
With both codes the QR code keeps its size, and the bars have only the height that
it and the words leave.

### The type on a label

Each label's **Type** chooses the face its words are set in.
*Label face*, the default, is Audiowide, which every label has been printed in so
far. *As the look* uses the interface face of the look the site wears ([the
type](#the-type)), IBM Plex Sans or IBM Plex Mono, so the labels match the site. The
codes are never changed: they are there to be read by a machine.

### The label as a picture

A label is also a **picture of itself**, at `label.png` beside the `label.pdf` on
every item. It is the same label — same lines, same code, same word up the end —
drawn at the size and the resolution of a particular printer rather than as a page
to be scaled onto one.

That is what a small thermal label printer needs. A PDF is a description of a
label that something has to decide how to print; these printers are not sent pages
at all, but a bitmap the width of the print head, and a head prints a dot or
leaves it blank with nothing in between. Handing one a scaled-down page gives you
grey, and grey on a thermal printer is a dither: readable as a word, fatal to a QR
code, whose squares have to stay square.

So the picture is drawn in the printer's own dots. **Ask for it by the label stock
you are printing on** — `?media=dymo-11355` for the 51×19 mm multipurpose tape,
`?media=niimbot-50x30` for a 50×30 mm Niimbot label — and optionally `?dpi=` for a
head that is not 300 dots to the inch. The stock decides the shape and the printer
decides the dots, which are two different questions and used to be one.

**The QR code is drawn at a whole number of dots to the square.** A code scaled to
whatever was left over comes out with some squares a dot wider than their
neighbours, and at eight dots to the millimetre that unevenness is a quarter of a
square — enough that a phone reads the label as a picture of a QR code rather than
as a code. It is sized down to the nearest whole multiple instead, and the
remainder becomes margin.

**The type grows with the label, up to what the column will hold.** The sizes on
the small label are the tape's, because they are what fits on a tape; printed
unchanged on a 50×30 mm label they left a third of it empty. So they are held as a
proportion of the height and a taller label gets larger type — bounded by the
width, since a 40×30 mm label is as tall as a 50×30 and a third narrower, and type
sized by the height alone put *PC1512* in a column that could not hold it. It is
growth the label gives back when its details need the room: a crowded label's type
comes down until they fit, as far as the tape's own size.

**What the code does not use, the words get.** A code is printed at a whole number
of dots to the square, so a box sized to anything else leaves a fraction of a
square per square unused — four millimetres of white, on a 50×30 mm label, around
a code that looked as though it had been given room and not taken it. The words
have that space now, and the code is as large as it can be with the words still
whole.

**The writing sits down the middle of the label**, not hung from the top. What is
written is as tall as it is; where the label is taller than that, the difference
is a margin and belongs at both ends. Where a barcode runs under the words, the bars
have that difference instead ([QR code, barcode, both or
none](#qr-code-barcode-both-or-none)).

**On a taller label the code stops growing.** It is sized by the height on a
51×19 mm tape, where the height is what there is least of. A 50×30 mm label is a
different shape, and a code as tall as that one takes over half its width — which
came out as *Seagate ST-225* clipped to *Seaga…* on a label two thirds empty. So
the code takes at most its share of the width and sits centred in the height, and
the words get the rest. The tape is unaffected.

**The Label panel shows it.** The picture above an item's print buttons is the
first label's, drawn for the printer its button sends to ([where a label
goes](#where-a-label-goes)): its own stock when the button hands over a PDF, the
size **Settings → Labels** says the Bluetooth printer is loaded with when it prints
over Bluetooth, and the stock in a print agent's printer when it goes on that
agent's queue. A browser that has chosen a printer of its own is shown that
printer's label, and a browser running no script is shown the PDF's, which is what
its button then hands over. It is the label the printer is sent, dot for dot, so a
name too long for the label is cut short in the picture exactly as it will be on
the label — seen before it is printed rather than after it is stuck on something.

Nothing about the existing buttons changes: they are still PDFs, and a PDF is
still the right thing for a sheet, for a Dymo through the print dialogue, and for
printing from a phone through AirPrint.

`<base_url>` comes from `RHDB_BASE_URL` in `.env` for labels rendered by the
site, and from `base_url` in `tools/config.yml` for the command-line tool. **Set
it correctly before you print anything.**

### Where a label goes

A print button used to do one thing: hand you a PDF. Each label's now does
**whatever this installation, or this device, says it should** — because a label
is only useful where there is a printer, and which printer is within reach is a
fact about the thing in your hand rather than about the collection.

Each label's **Goes to**, under **⋯ → Settings → Labels**, sets it. The choices are
worked out from what you actually have:

- **a PDF to download** — what it always did, and still the answer for a sheet
  printer, for a Dymo through the print dialogue, and for AirPrint from a phone.
- **a Niimbot over Bluetooth** — the browser connects to the
  printer directly and sends it the label. Nothing goes through the server. This
  is written for the **B1 and the B21**, which have the same 384-dot head; the
  B18 is a different printer despite the name and is not supported.
- **one entry for each print agent you have configured** — *workshop-pi — 51×19 mm
  multipurpose tape*, say. Pressing print puts the label on that printer's queue
  and the agent prints it within a few seconds.

**A browser may overrule the site.** At the foot of the same page, *This browser*
sets where that browser sends each label, a menu for each, and it is remembered
here and nowhere else — the phone by the shelf and the machine in the workshop
answer differently, and neither needs to know about the other. It is the same shape
as the theme button: the site says what a browser that has not chosen gets, and a
browser that has chosen keeps its choice.

**Nothing changes for an installation that changes nothing.** The default is the
PDF for both labels, so the buttons behave exactly as they did.

**With no script, it is a PDF.** Each button is a link to its label's PDF in the
markup, and that is what it stays in a browser running no JavaScript. Everything
above is the page deciding to do something else instead, never a promise the
markup made and could not keep.

#### Bluetooth, and the iPhone

Bluetooth from a web page needs a browser that has it, which means **Chrome or
Edge on a Mac, a PC or Android**. Safari does not have it and Apple has said it
does not intend to add it, so on an iPhone or iPad the answer is one of:

- **open the site in [Bluefy](https://apps.apple.com/app/bluefy-web-ble-browser/id1492822055)**, a browser that does have it. You will sign in
  again there — it keeps its own cookies — and then the button works as it does
  anywhere else.
- **use a PDF and the share sheet**, which is what AirPrint is for.
- **send it to a print agent**, if the label is going on a shelf rather than into
  your hand.

Pressing the Bluetooth button in Safari says so rather than failing quietly.

**If the printer is not in the list**, press **show every Bluetooth device** and
look for it by name — it will be called something like `B1-G327071185`. The short
list is filtered on what a NIIMBOT advertises about itself, and Bluefy does not
handle that filtering the way a desktop browser does. The long list always works
and is one extra tap.

**If it is in the list but will not connect**, close the NIIMBOT app — properly,
not just to the background. These printers talk to one thing at a time, and while
their own app has hold of one nothing else can have it.

**What you see in your phone's Bluetooth settings is a different radio.** These
printers have two Bluetooth addresses — an old-style one, which is what appears in
the settings list and refuses to pair, and a Low Energy one, which is the only one
a browser can talk to and which does not appear there at all. Seeing the printer in
iOS Settings therefore says nothing about whether this will work, and failing to
pair it there is expected rather than a fault.


### Printing to a printer somewhere else

The buttons hand you a file, which is right when the printer is on the machine you
are holding. It is no use at all when the label printer is on a Raspberry Pi in the
workshop and you are upstairs with a phone.

So the register keeps **a print queue**, and a small **agent** runs on the machine
the printer is plugged into. You send a label to a named printer; the agent picks
it up within a few seconds and prints it.

**The agent asks; the register never calls out.** The agent opens every connection
— it asks the register whether there is anything for it, fetches the label, prints
it and says how it went. Nothing has to be forwarded to the machine in the
workshop, no port is opened on your home network, and the register can be a server
on the internet while the printer is on a desk behind a broadband router. It also
means an agent that is switched off is not an error: its jobs wait for it.

**Each agent has its own key**, set in `.env` on the server, and that key opens
nothing else — an agent can ask for its own jobs, fetch the labels for them and
report on them, and that is the whole of what it can do. It cannot read the
register, and it never learns your password.

```
RHDB_PRINT_AGENTS=workshop-pi:9f3c…:dymo-11355:pdf,bench:1a7d…:niimbot-50x30:png
```

Each entry is `name:key:stock:format`. The name is what you send a label to. The
stock is what is loaded in that printer: `full-6x4` (a 6×4 inch sheet), `dymo-11355`
(51×19 mm tape), `dymo-99012` (89×36 mm large address labels), `dymo-99015` (70×54
mm multipurpose labels), `niimbot-50x30` or `niimbot-40x30`; an entry naming any
other stock is left out rather than guessed at. The format is what the printer would
rather be handed — `pdf` for anything going through CUPS, which is a Dymo, a Brother
or a sheet printer, and `png` for a printer that takes dots. Generate a key with
`openssl rand -hex 32`, one each, and never reuse one.

With nothing set there is no queue and no way in: the feature is off until an
agent is named.

**Sending a label:**

```sh
curl -H "Authorization: Bearer rhdb_…" -X POST https://db.example.com/api/print/jobs \
  -H 'content-type: application/json' \
  -d '{"agent": "workshop-pi", "kind": "part", "asset_id": "RH-0117"}'
```

`media`, `dpi`, `format` and `copies` may be given and otherwise come from the
agent's own settings. `label` is `small` or `full`, the first label or the second
whatever they are called, and says whose code, details and face the label carries;
left out, it is the first. Either is laid out for the agent's stock, as any label
is. `GET /api/print/jobs` says what is queued, what has printed and what went
wrong.

**A job that is picked up and not finished comes back.** If the agent is unplugged
mid-print, or its Pi reboots, the job returns to the queue after a few minutes
rather than sitting claimed by a machine that is never going to come back. The
cost of that is a label printed twice, which is a label; the cost of the other
behaviour is a job lost in silence.

Finished jobs are swept after a week. What is on the queue is a list of what is
about to happen, not an archive — the item's own history is where a permanent
record would belong, and a label being printed is not an event in the life of the
machine.

See [the print agent](#print_agentpy) for what to install on the Pi.

For bulk printing, or for printing from the machine the label printer is attached
to, see [command-line tools](#22-command-line-tools).

---

## 14. Storage

A collection lives in rooms, on racks and shelves, and in boxes and bags. Each of
those is a **location**: a record in the register like a machine or a part, with
an asset tag from the same series (`RH-K7Q2`), a page of its own and a label to
stick on it. Things are kept in locations, and locations are kept in other
locations, as far down as you like:

*Workshop → Rack 3 → Shelf 2 → Box 14 → Bag 6*

That chain is what an item's page shows as its **Location**, and it is worked
out rather than written down. The bag only knows it is in Box 14, and the box
only knows it is on Shelf 2. So **moving a box moves everything in it**: carry
Box 14 up to the loft, tell the register that once, and the thirty things inside
are in the loft from that moment, without thirty edits.

The same holds further in. A card fitted in a machine is wherever the machine is,
and a drive mounted on the card is wherever the card is, so carrying the machine
to another shelf carries its cards. Everything in the register is inside at most
one thing — a location, a machine or a part — and where it is kept is the first
location above it.

### A location

**+ New → Location**, or by naming a new one in an item's **Location** box ([where
it is kept](#where-it-is-kept)). It has:

| Field | |
|---|---|
| **Name** | What it is called where it is: `Shelf 2`, `Box 14`, `Blue crate`. It does not need to say where it is, because the path already does. Required. |
| **Kind** | Building, room, rack, shelf, box, bag, bench or other. It describes the location and gives no rules about what goes in what: a bag may hold a box if that is how your loft is. A bench is the one kind that changes anything, because a survey leaves what is kept directly on it where it is ([bench cards](#bench-cards)). |
| **Inside** | The location it is in. Leave it blank for the top of a tree, such as a building or a room. |
| **Notes** | How to find it, for whoever is sent to fetch something: `third rack on the left`, `under the stairs, behind the hoover`. |

It can have photographs, which are handled like an item's ([section
10](#10-photographs)). A photograph of where a box sits is often quicker to read
than any note.

A location cannot be put inside itself, or inside anything that is inside it. The
save is refused and says why. Anything else is allowed, including an empty box,
which stays on the register until you delete it. An empty crate keeps its name
and its label for the next time you fill it.

Deleting a location deletes the location and nothing in it. A box is where
things are, not what they are made of, so what was directly inside it — things,
and smaller locations with their contents still in them — is left nowhere, each
with a move in its history saying so, and the question **Delete** asks says so
first. To keep them where they are, move them up a level first with **empty into
the location above**, which puts them where the location itself was.

### A location's page

At the top is its path, starting from **Locations** and with each step a link, then
its name, tag, kind and notes, and its photographs beside them. Below that is
**What's here**:

- **Locations inside it**, each with how many things it holds, counting all the
  way down.
- **Things kept here**: the machines and parts recorded in this location itself,
  each as a card. A part fitted in one of those machines is not listed again
  under the machine. It goes where the machine goes.

A visitor, on a site whose location pages are public, is shown only the things
whose **Visible** tick is on, and the counts count only those.

A location with nothing in it says **Empty** in place of the list, so scanning a
shelf's label tells you at once whether it should be bare.

The **Label** panel prints its labels, and **labels for everything inside** prints
a sheet of them (see [section 13](#13-labels-and-qr-codes)). Its **History** lists
when it was made, when it was moved and where to, and what changed.

### Every location

**Locations**, among the sections ([the header](#the-header)), lists every location
as a tree: each one under the location it is inside, with its kind, its tag and how
many things it holds, counting all the way down. The locations in one place are in
order of name, with numbers counted as numbers, so **Shelf 2** comes before
**Shelf 10**. Each name opens that location's page.

Empty locations are listed too, since they are the ones to fill, merge or delete.
An administrator also gets **+ Location** at the top of the list, for a location at
the top of a tree. A register with no locations yet says so.

### Where a thing is

On an item's page, the **Location** row shows the whole path, each step a link to
that location. Under it are the notes and the first photograph of the location
the thing is in, if it has them. That is the one telling you *third rack on the
left*. **Also here** links to the location's page, for the rest of what is in the
box.

A part fitted in a machine shows the machine's location, and says it is the
machine's ([where it is kept](#where-it-is-kept)).

A visitor sees the row only on a thing whose **Visible** tick is on. Each step is
a link while location pages are public, and a plain name while they are not: a
link to a page that answers **Nothing here** would be a link to nothing.

### Audit

**☰ → Audit**, or `/audit`: a screen made for a phone in one hand and a
handheld barcode scanner in the other, or for the phone's camera on its own.

A round starts by asking how you are scanning: **handheld scanner** or
**camera**, the second only where there is a camera to use, and the one chosen
last time on that phone picked out. Scanning a label answers it too. **camera**
opens the camera straight away, with each scan's answer and what to scan next
written under the picture; **close** comes back to the screen, and **camera** on it
opens it again.

After that the screen says, in large type, what to do next:

- **Scan a location or a machine**, while nothing is open;
- **Scan things into Shelf 2**, with the path to Shelf 2 under it, once it is
  open.

Under the prompt are a panel saying what the last scan did and the list of this
round's scans. The controls are the site's ordinary buttons: **next**,
**finish**, **camera**, **type a tag** and the sound switch.

There is no box to type into. A scan is taken as it arrives and goes the moment
it is whole: the seven characters `RH-K7Q2` a barcode holds, or the whole web
address a QR code holds, which ends `/items/RH-K7Q2/`. So a scanner that reads
both works the same with either code, and whether or not it presses Enter after
one. Anything else goes when Enter is pressed. A line under the prompt
says **ready to scan** while the screen is listening; if it says it is not, tap
it. **type a tag** opens a box, with the phone's keyboard, for keying a tag in by
hand. With scripting turned off the box is always there, with **scan it**.

The audit moves things, so it is for administrators. Anybody signed in can
open a location's page to see what is in it.

**Scan where, then scan what is in it.** Every scan is acted on the moment it
arrives:

1. **Scan a location's label, or a machine's.** It is open. The panel shows its
   name, where it is, and how many things the register expects to find in it, or
   **Empty**.
2. **Scan what is in it.** Anything the register already has inside it, however
   far down, is **✓ Found**. Anything recorded somewhere else, or nowhere, is moved
   in there and then, and the panel says **→ Moved in** and where it was. That goes
   for a box scanned onto a shelf and a machine scanned into a box as much as for a
   card scanned into a machine, and whatever is inside the thing scanned comes with
   it: the panel says how many. Each moved line in the list has **Undo**, which
   puts it back where it was.
3. **Next**, when you have finished there. Nothing is open, and the next scan
   opens whatever it is. Until you press it, everything scanned goes into the open
   one, a location included: scanning Shelf 3 while Shelf 2 is open puts Shelf 3
   on Shelf 2.
4. **finish** when you are done (below).

That one rule covers putting away, moving, building and checking:

- **Put things away**: scan the location, then each thing.
- **Move a box**: scan where it is going, then the box. Everything in it comes too.
- **Fit parts in a machine**: scan the machine, then each card, drive and board
  going into it. A part scanned into a machine is taken out of wherever it was — a
  box, a shelf, another machine — and its history records both ends.
- **Check a shelf**: scan the location, then everything on it, then **finish** and
  read the report.
- **Find where a part is**: with nothing open, scan it. The panel says where it is,
  and nothing moves. A location or a machine scanned with nothing open opens
  instead, and its panel says where it is too.

**What is refused.** These scans move nothing. They sound the error and are listed
under *not recognised* in the report:

- a code that is not a tag in this register, with the text that was scanned;
- a project, which is work and is not kept anywhere;
- something disposed of, with the date it went;
- something that cannot go into what is open: a location or a machine into a
  machine, or anything into something inside itself, such as a shelf into a box
  that sits on it.

A thing scanned twice in a round is shown again and changes nothing, and so is the
open location or machine scanned again. A location opened twice in a round is one
entry in the report.

#### Seeing and hearing what happened

Each scan is shown three ways, so it can be read across a room and still be
understood with the sound off:

| | Panel | Sound |
|---|---|---|
| Found, or a location or a machine opened | green, **✓** | one short high beep |
| Moved in | green, **→** | two rising beeps |
| Refused | red, **✕**, and the reason | one low buzz |

A phone that can vibrate does so on a refusal. The words are always there as
well as the colour and the icon, so nothing depends on telling green from red.
The sound has a switch on the screen, which this browser remembers. If your
system is set to reduce motion, the panel changes without the flash.

#### The report

**finish** ends the round and shows, for each location and machine it opened:

- **Found**: expected and scanned.
- **Moved in**: scanned here and recorded somewhere else before, with where. Each
  can still be undone.
- **Not scanned**: things the register says are here that were not scanned. They
  stay where the register has them, because a round that put three things on a
  shelf has not checked the other forty. If this round was a check, press
  **record as missing**. Each of them then gets a line on its history saying it
  was not found at the check of that location on that date.
- **Not recognised**: every refused scan, with what was scanned and why.

A round survives the phone locking, the page being reloaded and the battery
dying, because each scan is saved as it arrives. Open the audit again and an
unfinished round is there to carry on with, or to finish.

### Scanners

**A handheld barcode scanner needs no setting up.** USB, Bluetooth, an old PS/2
one, or one plugged into a phone through an OTG adaptor: they all act as a
keyboard that types the code, and most press Enter after it. The audit takes a
code as soon as a whole tag has arrived, so a scanner works whether it is set to
send Enter or not. Set it to the same keyboard layout as the computer or phone it
is plugged into.

On a phone, the audit listens for the scanner without bringing up the
on-screen keyboard, so the keyboard is not in the way of the panel while you scan.
Press **type a tag** to bring it up and key a tag in by hand. An Android phone with
a scanner plugged in hides its keyboard anyway.

A tag is taken in any case, and out of a whole URL. A scanner reading a QR code
types the URL it holds, and that works the same as the barcode beside it.

**The camera works too.** **camera** in the audit reads QR codes and Code 128
barcodes, and so does **Scan** in the banner ([scanning a
label](#scanning-a-label)).

**The search box takes a scanned tag as well.** Scan a label into it anywhere on
the site and Enter opens that item or location, rather than searching for it.

### Locations typed before there were locations

A register that was keeping its locations as typed text has them turned into
locations by the upgrade. Every different spelling becomes a location of its own,
named exactly as it was typed, of kind *other*, and at the top level. So does
every place the register was remembering because something used to be kept
there. Each machine and part is put in the location it named. Spellings that
differ only in capitals become one location, which is how the old suggestion list
already treated them.

Nothing is lost, and nothing is guessed. The upgrade cannot know that `loft
crate3` is inside `Loft`, so they sit side by side, at the top of
[**Locations**](#every-location), until you tell it. Do that on
each location's page with **Inside**, or in the [audit](#audit) by printing the
new locations' labels and scanning each into the one it is in. Two spellings of one crate can be put together with
**merge into** on a location's page. Everything in the one moves into the other,
which keeps its tag, and the first is deleted.

---

## 15. History

Every item has a dated history, and it fills itself in. Creating, editing,
photographing, linking, unlinking, disposing, correcting a disposal and restoring
all write a line saying what changed, and a [survey](#in-the-history) writes one
saying what it found.

Detaching a board writes on both sides of the one event: the machine's history
says which tag its board became, and the board's history opens by saying which
machine it came out of, because that is its birth rather than a creation out of
nothing.

**You can add a note** from the box at the top of the History panel — `tested`,
`cleaned`, `recapped`, `bought a replacement PSU for it`. Notes are marked as
notes; everything else is an automatic change record. Photographs go in from the
same box, and neither half needs the other: words on their own, photographs on
their own, or both together.

### Reading it

**A line at the top says how long it has been here.** On a computer or a part,
the History panel opens with when it was acquired, where from, and how long it has
been held: *Acquired 2024-05-18 from Club swap meet · held 2 years 4 months*. For
something disposed of, the time held runs to the day it went, and with no date of
disposal there is no figure rather than one counted to today. With no acquired date
the line says only where it came from, and with neither it is not there: the day
the register was told about something is not the day it arrived, and the line does
not pretend it is. Both halves are the **Source** and **Acquired date** the Details
panel already shows, so a visitor reads the line too.

**Notes first.** Under the note box are three links: **Notes**, **Changes** and
**All**. Notes are what you put there yourself — the notes you wrote and the
photographs you added as entries of their own. Changes are what the register wrote
as you worked: edits, photographs added to the gallery, links, moves, disposals.
All is both, newest first, as the history always read. The panel opens on Notes,
unless the thing has no notes yet, in which case it opens on All rather than on an
empty panel above forty changes. Pressing **Notes** there says *No notes yet.*

Each of the three is a link with an address of its own, so it works with no
JavaScript and can be sent to somebody. On a tabbed page it stays on the History
tab, and adding a note, attaching a photograph or deleting a line comes back to the
one you were reading.

**The latest 20, then Show all.** A long history shows its twenty most recent lines
and a **Show all** button saying how many there are: *Show all 41*. A run folded
into one line counts as one line, here as everywhere.

A project and a location have the same three links and the same twenty lines. The
line at the top is a computer's or a part's, since neither of the others is
acquired.

### Photographs on an entry

**A photograph is an entry in its own right.** Choose one with the **Photos**
button in the note box and press **Add note** with the box empty: the log gets a
line of its own, marked *photo*, with its own time on it and the pictures in a row
across it. A photograph of the board with the capacitor missing is a thing said
about the board, and it used to need a sentence typing beside it before the
register would keep it at all.

**Or with words, in the one gesture.** Type the note and choose the photographs
together and they stay one entry: the board before the recap with what you did to
it written beside it. There is no caption box, because the entry's own message is
the caption — writing one would be writing the sentence twice.

**An entry already written takes one too**, from the small camera button at the
right of its line — the swap the register logged last week, photographed when the
lid next came off. That upload goes the moment the photograph is
picked, the way the gallery's do. Nothing is written into the history about it, because an entry
gaining or losing a photograph is an edit to the record rather than something that
happened to the machine.

An entry's camera and delete buttons stand together at the right of its line, in
the same column on every entry, and beside the middle of an entry that runs to more
than one line. On a phone the date sits above each entry rather than beside it, so
the words have the width of the screen, and the buttons keep their column at the
right.

**These are not the item's photographs.** They are not in the gallery, one is
never the item's default picture, they are not counted among the collection's
photographs, and an item whose whole history is photographed still counts as
never photographed on the statistics page. A picture of a repair is not a picture
of the machine. They are kept apart on disk for the same reason, so nothing can
mistake one for the other. Click one to open the original full size, as with any
other photograph here. The arrows walk that entry's photographs and no others: the
gallery's are not reached from a repair, nor a repair's from the gallery or from
another entry. The big view's toolbar — rotate, crop, delete — is not offered,
because those act on a picture *of* something rather than on a picture of a
moment. The way one of these goes is with the line it belongs to: there is one
trash button a line, at the right, and on a photograph entry that button is the
photographs.

**Deleting an entry.** Each line has a trash button when you are logged in. A
history is written by the register rather than by hand, so it collects lines nobody
wants — a correction made twice, a photograph added and taken off again. Deleting
one takes any photographs hung on it as well, and a folded line takes the whole run
it stands for: a line reading *×10* that removed one of them and came back saying
nine would not be doing what it says.

Nothing is written to the history about the deletion. That is the same rule an
entry gaining or losing a photograph follows — editing the record is not something
that happened to the machine, and a history that logged its own editing would grow
a line for every line it lost.

**A run of the same thing done in one sitting reads as one line.** Ten
photographs deleted one after another is "deleted 10 photographs", not ten
consecutive identical entries. An entry carrying photographs is never folded this
way, in or out: folding rewrites several entries as one sentence, and the
photographs would end up under a line that is not the one they were taken for.

**A visitor sees the date; whoever can edit also sees the time of day.** The
gallery's recency sort keys are trimmed to match, so an anonymous visitor and a
logged-in one see the same ordering rules applied to the precision each of them
is shown.

History is searchable, which is often the point of writing it. Searching
`recapped` finds everything you have recapped.

### Moves

Every time a thing or a location changes what it is in, its history records a
move: put on a shelf, fitted in a machine, mounted on a card, taken out of one. A
move says where it was and where it went, each as a link, along with when and who
moved it. It also says how: **by edit** on a page or a form, **by scan** in the
audit, **by survey** ([a part of its own](#a-part-of-its-own)), or **through the
API**. That is how *where was this before it went to the
workshop?* gets an answer, and *which machines has this card been in?*, and how
something that cannot be found leaves a trail of the last places it was. A card
fitted or taken out before the register kept moves has a line of history saying
so, rather than a move.

A thing that moves records the move on its own history, and only there. The
thirty things in Box 14 have not been moved by anybody when the box goes to the
workshop: they are where they were, in Box 14. Their pages show the new path at
once, and the box's history says when it changed. A machine carried to another
shelf is the same: the cards in it have not moved.

A move undone in the audit is recorded as a move back, rather than wiped out.
The history says what happened, and that happened.

---

## 16. Disposing, restoring and deleting

### Status

Logged in, an item page has a **Status** panel in its side column, with three
answers to one question — where does this thing stand?

- **In the collection** — the ordinary answer.
- **Might sell** — still here, and on your [shortlist](#might-go-the-for-sale-shortlist).
- **Disposed** — gone, with **Why** and **When**: sold, binned or given away, and
  the date it went, which is today unless you change it ([disposal](#disposal)).

Choose one and press **Save**: nothing changes until you do, so a stray tap cannot
put a machine back on the shelf or take it off. **Why** and **When** belong to
**Disposed**, so they open when you choose it and close again when you choose
something else. With JavaScript switched off they are always there, and only
**Disposed** reads them.

On something already disposed of, the panel opens on **Disposed** with what you
wrote at the time. Change **Why** or **When** and save to correct them; the parts
that went out with it are corrected too, so restoring it still brings them back.
Choosing **In the collection** or **Might sell** restores it.

A visitor never sees the panel: a disposed item shows them its **Disposed** banner,
and **Might sell** shows them nothing at all.

### Might go: the for-sale shortlist

Between keeping a thing and having got rid of it there is *this one could go*, and
it had nowhere to live but a note on the item — which anybody can read — or your
memory, which is worse.

**Choose Might sell under [Status](#status) on any item page** and it joins
**/for-sale**, a list of everything you have flagged. Choose **In the collection**
and it leaves. So does disposing of it: something that has gone is not something
you might sell, and it is one status or the other.

**Nobody but you sees it.** The choice and the marker are not rendered for a visitor,
`/for-sale` asks for a login, and — the part that is easy to get wrong — a visitor's
search does not match on it either. Searching the site for `true` does not hand a
stranger your shortlist.

It is a flag and nothing more: no price, no note, no date. Write why in the item's
history if you want it written down. A thing you have actually decided to sell is a
different job, and this is the list you make before that decision.

A viewer's account reads `/for-sale` and cannot change what is on it — see
[administrators and viewers](#administrators-and-viewers).

### Disposal

**Disposal is how something leaves the collection while keeping its record.** Sold,
binned, donated, given away, cannibalised. **Disposed** under [Status](#status)
on an item page takes a reason and a date.

A disposed item keeps everything — its page, its photographs, its history, its
tag. It is hidden from the gallery unless you tick **show disposed**, and left
out of every figure on the statistics page except the count of disposals itself,
because a disposed item is a record of something gone.

**Disposing of a machine disposes of what is in it** — the parts installed in
it, and anything mounted on those in turn — on the same date and for the same
reason. So does disposing of a part with others mounted on it: a controller card
goes with its drive. A part already disposed of keeps its own record.

**Restoring** puts it back: choose **In the collection** (or **Might sell**) under
Status and save. Restoring a machine brings back only the parts that
went out with it. A part restored on its own, out of a machine that is still
disposed of, comes out of it and is nowhere until you put it somewhere. Nothing can
be fitted in, mounted on or kept in something that has been disposed of.

### Deletion

For when the record itself should not exist — a duplicate, a mistake, a thing
scrapped that was never worth a line — a disposed item can be deleted outright
from the banner on its page.

**Only a disposed one.** The reversible step is a precondition of the
irreversible one, so nothing goes that has not already been marked as gone once,
deliberately, on an earlier day.

The confirmation page lists exactly what will go — the photographs, which are
deleted from disk, the history, and the photographs hung on the history, which
are counted with the rest because they are files and they go too — and asks you
to **paste the item's own URL** into a box. Nothing about that asks the database a question it does not
already know the answer to; the point is that deleting the wrong thing takes a
deliberate act, so a delete cannot be a stray click on a page you landed on by
accident.

**Deleting a machine deletes everything in it**, all the way down: the cards in
it, the drives on those cards, their photographs and their histories. The
confirmation page lists each of them, and to keep one, take it out first.
Deleting a part does the same for whatever is mounted on it. Everything in a
disposed thing was disposed of with it, so nothing still in the collection can go
this way. A location is different, and deleting one deletes nothing in it ([a
location](#a-location)).

Whatever else pointed at the deleted item, such as a file linked to it or a project
about it, is unlinked from it.

**A deleted thing's tag is never given to anything else.** Its label may still be
on a shelf somewhere, and scanning it should find nothing, rather than something
that was given the tag later.

---

## 17. Statistics

`/stats` is the collection by numbers, and it is public.

- **A headline** — how many things, how many machines, how many parts, how many
  photographs.
- **Portrait coverage** — how many things still here have no photograph of
  themselves, and a link to exactly which ones. This is the one figure on the page
  that is a job rather than a curiosity, so it is always shown rather than being
  dealt into the shuffle below it; see [below](#what-counts-as-a-portrait).
- **Eight things about it** — a pool of a hundred-odd figures nobody strictly
  needs (most and least reliable maker, the longest wait between a thing being
  made and arriving here, what every floppy would hold if each had a disk in it,
  which boards fit nothing but the case they came out of, how many parts nobody
  has written a word about, how many slots would still be empty if every card
  here were plugged in at once), from which the page draws eight at random on
  each visit. The pool is built in themed groups — the boards, the cards, the drives,
  the machines, how old it all is, where it came from, the register itself, and
  what state it is in — but they are shuffled together, and the page does not know
  or care which group a tile came from. It used to hold the coverage figure too;
  that one was promoted out, because a work queue that appears on some visits and
  not others is no use as a work queue, and a figure both fixed and shuffled would
  come up twice on one page. A figure only joins the pool when it has something to
  say, so a young register offers fewer rather than offering blanks, and no two
  tiles in one draw show the same number. Reload to shuffle.
- **Ranked charts** — makers by parts held, what the parts are, expansion buses,
  ports, condition, and makers by how much of their hardware still works. A chart
  with nothing to count yet is left out, for the same reason as the figures, rather
  than drawn as a heading over nothing.

**Almost every number is a link** to the items it counted, shown in the same grid
as the gallery. That is the point of the page: a figure you cannot get behind is a
figure you cannot check. The handful that are not links are the ones about the
register rather than about the hardware — how many entries have been written, how
many of those were written by hand — because an entry in a history is not an item
the gallery can show, and a link to everything would be a link that lied about
what it counted.

### About the reliability chart

"Reliability" there means one thing: **the share of a maker's parts recorded as
Working.** Not "Restored" — a part that had to be restored is evidence of the
opposite. And only parts still in the register, since a disposed one may have
been sold in perfect working order. A maker needs five parts to qualify;
"Unknown" and "Generic" are not makers. The caption on the page says so, because
a league table whose entry conditions are hidden is an opinion with a bar chart.

### What counts as a portrait

A portrait is a photograph of the object itself, in the object's own folder, named
for its tag — what the item page and the gallery card show. **A photograph on a
history entry is not a portrait.** Those live in a folder of their own, filed under
the entry rather than under the thing, and they answer a different question: an
object with six pictures of its recap and nothing else is still an object nobody
has photographed in the sense this figure means. See [section 10](#10-photographs)
for the difference and [section 15](#15-history) for the history side of it.

The figure and the list behind it are the same question asked once. Both read the
files on disk, which is what the item page draws; the "default photo" recorded
against an item is a note of which file was chosen, not the answer to whether there
is one. Both count only what is still here, so a disposed item is not on the queue
— its record can keep its picture, but nobody can go and take a new one.

### Everything counts what it says it counts

Figures are counted live, from typed columns rather than by reading numbers back
out of text — so a figure on the page is the same figure the database sorts on.
Where a figure adds up quantities rather than counting assets (slots, chips,
drives), the note under the heading says whose they are.

### Traffic

`/traffic`, behind the login, is a GoAccess report built from the proxy's access
logs and rebuilt every five minutes. It covers the last six weeks or so: the
proxy keeps fifteen rolled-over logs behind the live one, and the report is built
from all of them. Until the first report has been built, the page says so.

The report is GoAccess's own page, built from what visitors' browsers sent, so it
is shown apart from the register: its scripts run in a sandbox of their own, reach
nothing else of the site's, and cannot act as you. The sandbox gives it nowhere to
keep anything and no way to hand you a file, so a theme or a layout picked in its
options lasts until you leave the page, and **Export as JSON** does nothing.

---

## 18. Logging in

**Reads are public. Writes need a login.** Unless you close the site, which is
[below](#a-site-only-its-people-can-read).

Anonymous visitors can browse the gallery, item pages, the statistics, the
published files and the photographs. The new and edit forms, the label PDFs, every
write, the JSON API and the API docs need somebody signed in.

The login boxes say what they are for, so a password manager — the browser's own,
or one you keep elsewhere — offers the right entry and fills both. Nothing has to
be typed from memory or copied between windows.

The page also says what it is not for. Under the button it tells you that
browsing needs no login — on a site that is not [closed](#a-site-only-its-people-can-read) — and that signing in keeps one cookie, so somebody who
followed a link here without meaning to can read that and go back to what they
were reading. An attempt that fails says only that the pair was not recognised,
never which half of it was wrong — which would tell a stranger whether the name
they guessed exists. Enough wrong attempts in a row and the page stops taking
them for a few minutes and says that instead, rather than going on answering as
though the next one might be read.

### The first visit

A new installation has no accounts, and until it has an administrator **every
page opens on Set up**. Nothing is readable and nothing is writable before somebody
has said who runs the site.

Set up asks for three things: a **setup code**, the username you want, and a
password for it, twice. The account it makes is an administrator, and once there
is one Set up is gone for good — its address answers "not found" from then on. (An
administrator made from the [command line](#from-the-command-line) does the same.)

The setup code is what stops a stranger doing it first. A fresh install is on the
internet from the moment its certificate arrives, and without the code whoever
found the address before you did would be the one choosing the password. The app
writes the code to its own log when it starts with no accounts, and only somebody
who can read the log on the server can read it:

```sh
docker compose logs api | grep -i "setup code"
```

It looks like `K7QM-2HXP-9RTA`, capitals or not. A new one is written every time
the app starts until setup is done, so after a restart use the newest. Wrong codes
count against the same limit as wrong passwords.

**An installation upgraded from a single login skips Set up.** If
`RHDB_AUTH_USER` and `RHDB_AUTH_PASSWORD` are set in `.env` when the app first
starts with no accounts, it makes an administrator from them and says so in the
log: you sign in exactly as you did before. From then on the accounts are the
login and those two variables are not read by the site — change your password
through the account, not in `.env`. The tool server still reads them until it has
a token of its own ([section 21](#21-the-tool-server)); once it has, delete them.

### Administrators and viewers

Every account has one of two roles.

| | Visitor (not signed in) | Viewer | Administrator |
|---|---|---|---|
| The public pages | ✓ | ✓ | ✓ |
| What is kept back from visitors | | ✓ | ✓ |
| The JSON API and its docs | | read | read and write |
| Adding, editing, deleting anything | | | ✓ |
| Settings, accounts, the traffic report | | | ✓ |

*What is kept back from visitors* is everything the rest of this manual says a
visitor is not shown: unpublished files, private projects, where things are kept,
the for-sale shortlist, what an order cost, surveys and the Ethernet addresses
they read, and the time of day on the history. A viewer reads all of it and
changes none of it — the account for somebody you would show the whole
collection to but would not hand the keys.

A viewer who opens something only an administrator may use — an edit form, the
settings — is told so, rather than being sent to log in again as the same person.

### Adding people

**⋯ → Settings → Accounts**, or `/settings/users`, for administrators. It lists
every account with its role, whether it is switched on, and when it last signed
in, and has a box at the foot for a new one: a name, a role, and its password
twice. Give the person their password some other way than the register — it never
sends anything anywhere.

Each account's name is a link to its own page, where an administrator can:

- **change its role** between administrator and viewer;
- **switch it off**, or back on;
- **set a new password** for it, which is how a forgotten one is replaced;
- **revoke its API tokens**, one at a time.

A username is letters, digits and `.` `_` `-` `@` `+` — an email address will
do — and is matched without regard to case, so `Ada` and `ada` are one account. A
password is at least 10 characters; there are no other rules about what goes in
it, because a long one a password manager made is better than a short one with a
digit on the end.

**Switching an account off** signs it out everywhere at once and stops its API
tokens working. It is kept, so switching it back on restores it as it was.
**Changing a password** signs that account out everywhere else.

There is always at least one administrator, and the page says so rather than
doing it if you try to make the last one a viewer or switch it off.

### Your account

**⋯ → Account**, or `/settings/account`, for everybody who is signed in — viewers
included. It is where you:

- **change your password**, which asks for the one you have now first, so a
  browser left signed in is not enough to take the account over. Every other
  browser signed in as you is signed out; this one stays in;
- see **where you are signed in** — each browser, when it signed in and when it
  was last seen — and **sign out everywhere else**, for the phone you lost or the
  machine at the club you forgot;
- make and revoke **your API tokens** ([below](#api-tokens)), and open the
  **API docs**: the interactive console at `/docs` that a token is for.

### From the command line

Everything the Accounts page does, the `accounts` command does too, inside the
app's container. It asks for a password twice and does not echo it:

```sh
docker compose exec api python -m app.accounts list
docker compose exec api python -m app.accounts add ada --role viewer
docker compose exec api python -m app.accounts password ada
docker compose exec api python -m app.accounts role ada admin
docker compose exec api python -m app.accounts disable ada
docker compose exec api python -m app.accounts enable ada
```

It is the way back in if every administrator's password is lost: anybody who can
run commands on the server can already read the database, so it asks for nothing
more.

### A site only its people can read

**Visitors must log in**, in the settings' Server options, closes the site. With
it on, somebody who is not signed in is shown the login page and nothing else: no
gallery, no item pages, no photographs, no files, not the catalogue of models, not
a link preview. Scanning a label takes them to the login, and signing in takes
them on to the item.

What stays open is what has to: the login page and what it is drawn with, the
health check a monitor calls, and the door a print agent collects its labels at,
which takes the agent's own key ([printing somewhere
else](#printing-to-a-printer-somewhere-else)). The sitemap is gone, and a crawler
that follows a link in reaches only the login page, which asks not to be listed —
the same reasoning as [search engines](#search-engines): a crawler has to be let in
to be told to leave.

It is off by default, because a catalogue is usually meant to be found. It is the
answer to *keep this to the people I have given accounts to* — which **Block search
engines** is not, being a request a crawler may ignore.

### Signing in and out

- **In a browser**, you sign in through the login page and are given a session
  cookie holding a random key, which the register keeps a record of. Signing in
  lasts 30 days. The log out button is in the header, and ends that session.
- **The JSON API and the docs** take an API token (below). They also still take
  HTTP Basic with an account's username and password, for the tools that were set
  up before there were tokens.

Both doors keep your place. Logging in returns you to the page you were asking
for — which matters most to a phone that has arrived by scanning a label and would
otherwise be handed the gallery and told to find the thing in its hands again — and
logging out leaves you on the page you were reading rather than at the front door.
A search in the address counts as part of where you were. The exception is a page
the login was what let you see: logging out of an edit form leaves you on the item
it was editing, and out of a new form or a delete confirmation, which have no item
behind them, on the gallery. On a closed site every page is one of those, and
logging out lands on the login page.

Editing controls simply do not appear for anybody who may not use them.

### API tokens

A token is a password for a program: the tool server, a script, the print agent's
machine. It acts as the account it was made for, with that account's role, so a
viewer's token can read the API and not write to it. Make one per program, so a
leaked one can be withdrawn without breaking the others.

Make yours on **⋯ → Account**: give it a name that says what it is for — *tool
server*, *print desk* — and press **Make token**. An administrator can revoke
anybody's from their page under Accounts. The command line does the same:

```sh
docker compose exec api python -m app.accounts token ada "tool server"
docker compose exec api python -m app.accounts tokens
docker compose exec api python -m app.accounts revoke 7
```

The token is shown once, when it is made, and never again; the register keeps
only a fingerprint of it. It starts `rhdb_`, so it is recognisable in a
configuration file and to a secret scanner. Send it as a bearer token:

```sh
curl -H "Authorization: Bearer rhdb_…" https://db.example.com/api/parts
```

A token stops working when it is revoked or when its account is switched off.
The lists say when each was last used, which is how to find the one nothing uses
any more.

### What the log says at startup

The app says which state it came up in, so a misconfiguration is in the log on the
first start rather than found weeks later:

- **no accounts yet** — a warning, with the setup code;
- **no accounts, and `RHDB_AUTH_USER` and `RHDB_AUTH_PASSWORD` set** — that it
  has made an administrator from them;
- **accounts, and those two still set** — a reminder that the site no longer reads
  them;
- **`RHDB_OPEN` set** — that it no longer does anything. It used to let an
  installation run with no login at all. There is no such state any more: a site
  that is meant to be read by anybody is simply a site with a login and **Visitors
  must log in** off, which is the default.

It never writes a password, a token or a session key to the log, only the names
of the variables.

---

## 19. Settings

**⋯ → Settings**, or `/settings` directly. For administrators, like everything
else that changes the site rather than reads it, and not linked where anybody else
would see it.

Everything else the register holds is a fact: this machine has that chip, that
card came out of this box. The settings are the first things it keeps because
somebody *prefers* them, which is why they live on a page of their own rather
than in a corner of an item's form.

Everything on it is kept in the database, so it survives a restart and
everybody who opens the site gets it. It is a row of tabs, each a page of its
own: **Appearance** at `/settings`, **Labels** at `/settings/labels`, **Server**
at `/settings/server`, then **Accounts** and **Your account**. Each page's **Save**
saves what is on that page and nothing else, so a switch on another tab is never
touched by saving this one.

**Appearance** — the site's name, the look it is dressed in, the faces it is set
in, where its sections sit, how its buttons are written, whether photographs are
watermarked, and which theme it opens in.

**Labels** — the two labels, each with its name, its code, where it goes, the
stock its PDF is drawn on, what is on it and its face ([two labels, each set up for
its job](#two-labels-each-set-up-for-its-job)), and a picture of it that changes as
they do ([seeing it as you set it up](#seeing-it-as-you-set-it-up)); the size a
Bluetooth printer is loaded with; and, for this browser alone, where it sends each
label whatever the site says.

**Server** — what this installation shows the outside world: whether visitors must log in to read anything, whether it
asks to be kept out of search engines,
whether a visitor is shown where things are kept, and whether a new file starts
out public. At its foot is [the version that is running](#the-version-that-is-running).

Press **Save** and the page says so. There is no history on a setting — the
change log is about the collection, and these are not.

The last two tabs are **Accounts**, the people who may sign in ([adding
people](#adding-people)), and **Your account**, your own password, sessions and
tokens ([your account](#your-account)). The tab you are on is in bold with a line
under it, and on a phone the row wraps onto a second line rather than hiding a tab
off the edge. Your account is the one page under Settings a viewer may open, and a
viewer sees it without the row of tabs, which would have only the one.

The page itself is deliberately bare: a control says what it is in as few words
as will do, and the reason for it is in a tooltip you get by resting the pointer
on the row for a moment. A page of settings each carrying a paragraph is a page
nobody reads. What follows here is the full version of those tooltips, which is
what a manual is for.

### What the site is called

The name goes in the banner beside the logo — or at the top of the side rail,
where the rail is showing — in the browser's tab, and in the preview a shared link
unfolds into. Change it and all of them change together.

A rail collapsed to its icons has room for the logo and not the name, so it keeps
the name in the logo's tooltip.

In the banner and on the rail, open or collapsed, the logo and the name are one
link to the front page, which a screen reader reads out as the name, once.

It names *this collection*, not the software: the register is still the Retro
Hardware Database wherever it is installed, and the API's own documentation at
`/docs` still says so. Along with dropping your own `logo-256.png` into the
branding directory — [INSTALL.md](INSTALL.md) has that — this is what makes an
installation look like yours rather than like the one it was copied from.

Leave the box empty and it goes back to the name the software ships with, which
is also what a fresh install starts on.

### Search engines

**Block search engines** is off by default, which is what a catalogue meant to be
found wants. Tick it and every page tells a crawler not to file it, and the
sitemap stops being advertised in `robots.txt`.

It is written as the thing you switch *on* rather than as a permission you switch
off, because that is the way round somebody thinks of it: you go to the settings
page wanting to keep the site out of Google, not wanting to revoke its licence to
be in it.

What it deliberately does *not* do is slam the door in `robots.txt`. A crawler
that is refused entry never reads the page, never sees the instruction not to
list it, and files the address anyway from whatever links to it — so the way to
stay out of a search engine's results is to let the crawler in and tell it to
leave. That is what this does.

It is a request rather than a lock, and the honest crawlers honour it. Anything
that must not be read by a stranger belongs behind the login, not behind this.

### Visitors must log in

**Visitors must log in** is off. Turn it on and the whole site is behind the
login: a visitor is shown the login page and nothing else, and the sitemap is
withdrawn. What stays open,
and why, is in [a site only its people can
read](#a-site-only-its-people-can-read).

### Where things are kept

**Show locations** is off. Where a thing is kept is not something a catalogue has
to publish. A public page saying which loft the rare machine is in is an address
as much as a description, and a location's page, with a photograph of the room
and a note on how to find the rack, is the address with directions.

It decides two things:

- **The [Visible](#where-it-is-kept) tick a new item starts with.** Each machine
  and loose part has its own tick beside its Location, and only a ticked one tells
  a visitor where it is kept: its page has a Location row, the list shows where it
  is, and a visitor's search matches on the names along its path. Changing the
  switch later changes no item already in the register, just as **New files are
  public** only decides how the upload box starts. The items that were in the
  register when the tick arrived were given whatever the switch said that day, so
  nothing a visitor could see changed.
- **Whether a visitor can open the locations themselves.** With it off, there is
  no **Locations** section, and the list's address answers **Nothing here**. A
  location's page, its photographs and its labels answer **Nothing here**, as a
  private project's page does, rather than asking for a login. A visitor who scans
  the label on a box learns nothing about the box, not even that the tag is a
  location. The suggestions under the search offer no location, and a ticked
  item's path is shown as names, with no links.

With it on, a location's page is as public as an item's, but it shows a visitor
only the things whose tick is on, and counts only those.

Signed in, you always see everything, whichever way the switch and the ticks are
set. So sign in the phone you scan with: scanning your own box while signed out
gets you the same **Nothing here** a stranger gets.

Turn it on for a collection kept somewhere public, such as a museum shelf, a club
room or a shared workshop, where where a thing lives is half of what a reader
wants to know.

**Audit** is for administrators, whichever way the switch is set
([audit](#audit)).

### New files

**New files are public** is off, so every file you upload is kept back from
visitors until you tick it. Turn it on and the **Public** box in every upload box
starts ticked instead: a driver or a manual goes up published unless you untick
it before choosing the file. It only moves where the tick starts. Nothing already
uploaded changes, and a private project's uploads start unticked either way. See
[Who can see a file](#who-can-see-a-file).

### The version that is running

At the foot of **Server**, a line says which version of the register this is: the
release, and the commit it was built from, such as **Version 0.1.0 · 42dc15a**.
The release number changes only when a release is made, and an installation that
follows the code as it is written runs many builds under one number. The commit is
what tells two of them apart, and what to compare with the newest commit in the
project's repository to see whether this one is behind.

The build is told the commit when the image is made. The images a release publishes
are told it, so an installation that pulls them shows the commit the release was
tagged on. `./deploy.sh` tells it too, and so does
`RHDB_COMMIT=$(git rev-parse --short HEAD) docker compose up -d --build` by hand. A
build that was not told, such as a plain `docker compose up -d --build`, shows the
release alone, because it has no way to find out.

The line is on Settings, so only an administrator sees it. A visitor has no use for
it, and telling strangers exactly which build is running would tell them which
fixes it does not have yet.

### Photographs

**Watermark photographs** is on by default. The mark is
composited into a corner of the copy that is served, so a photograph saved or
reposted elsewhere still says where it came from; the original on disk is never
touched, and turning this off simply serves it.

Reference photographs — the ones fetched from somewhere else because the
collection has none of its own yet — are never watermarked either way. Marking
somebody else's picture would be claiming it.

### The look

**Preset** is the look the whole installation wears. Seven of them ship with the
register: *Default*, *Breadbin*, *Rubber Key*, *Phosphor*, *Amber*, *Big Box
Beige* and *Ninety-five*. The names are the hardware they are drawn from, and
each one is a set of colours, corner radii, a border width, a shadow, three
typefaces and at most one ornament — Breadbin's striped rule under the banner,
Rubber Key's rainbow flash at the end of the banner's rule and of every panel's
title band — and nothing else. **A preset never moves anything.** Every page
keeps its layout, its columns and its breakpoints whichever one is chosen, so
picking one is a change of dress and never a change of furniture.

They are shown as a row of faces rather than as a menu, because the thing being
chosen is a look and a list of words cannot show one. Each face is split down the
middle: its light half on the left, its dark half on the right. That is not
decoration — a preset *is* two sets of colours, and which of them a reader gets
is decided further down the page by **Theme** and by the reader's own device.
The chosen face is outlined and also says **Chosen** in words, so the answer does
not rest on a colour somebody may not be able to see.

The faces are reachable by the Tab key and answer the arrow keys, as a row of
radio buttons does anywhere else.

Unlike the theme, **this one is not a default a device can overrule**. It is the
installation's own look: everybody who opens the site gets it, and a visitor is
offered no way to change it — their choice is light or dark, and that is all.
The preset decides which pair of looks those two words pick between.

A preset can be pinned from the environment with `RHDB_PRESET`, in which case
the faces are greyed and will not take an answer, like any other pinned setting.
If it is ever set to a name the register does not know, the site comes up in
*Default* rather than in no look at all.

### The accent

**Accent** is the one colour the register uses to mean *press this*, *this is a
link*, and *this is where you are*: the primary button, the links in a panel, the
bar on the figures page, the ring round whatever the Tab key has reached.

Every preset brings its own — Breadbin's is a deep blue, Phosphor's the green of
the screen it is drawn from — and *As the preset* leaves it there, which is what a
new installation gets. Beside it are eight the register offers by name: *Blue*,
*Teal*, *Green*, *Amber*, *Red*, *Magenta*, *Violet* and *Slate*. Under them,
**Custom accent** takes any colour written as `#rrggbb`, which is how an
installation whose collection already has a colour gets that colour and not the
nearest of eight.

Like the preset, they are shown as faces rather than as a menu: each one a real
primary button and a real link in the colour it is offering, drawn for the preset
in force. So what is being chosen is the thing itself rather than a name for it,
and an accent is seen before it is lived with.

**The colour you give it is not always the colour on the page, and this is on
purpose.** One colour has four jobs to do: fill a button with white or black
writing across it, be read as a link on three different shades of page, show as a
bar against its own track, and draw a focus ring that can be seen. No single
colour does all four on every preset — a yellow that looks right on a button is
invisible as a link on white — so the register works the four out from the one:

- **The button keeps your colour exactly**, wherever it can hold its own against
  the page and carry white or near-black writing. That is most colours, and it is
  the one that matters: the button is where an accent is recognised.
- **Whatever has to move, moves lighter or darker and no other way** — the hue is
  never changed, so what comes back is your colour and not a colour near it.
- **The writing on the button** is white or near-black, whichever reads better on
  the fill.

A yellow shows what that means. On a dark page it is used exactly as given:
yellow button, yellow links, black writing on the button. On a white page the
same yellow is a button with no edge to it — a pale shape on a pale page — so
there the button is a dark yellow and the links darker still, and the ring in
between. Two pages, one colour, and a reader can see it on both.

It is worked out for the preset *and* for the mode, so a reader on the dark theme
gets a set adjusted for a dark page rather than the light one's set on a dark
page. The register will not use a set that fails: every colour it derives is held
to 4.5:1 for anything written and 3:1 for anything drawn, on all three shades of
page, and that is tested across the whole colour space rather than on the eight —
which is why the box will take any colour at all without asking you to check it.

**Custom accent** wins over the eight when it is filled in: the named choice
stays as it was, so emptying the box hands the answer back to it. Anything that is not six
hexadecimal digits behind a `#` is not an answer, and the page keeps what it had.

This is the installation's, like the preset: a visitor chooses light or dark and
nothing else.

### The theme

**Theme** is a menu, and holds the theme a visitor gets who has never chosen
one: *the visitor's system setting*, *light*, or *dark*. It is a default and not
a rule. A menu rather than a row of buttons because the list is expected to grow,
and a fourth and fifth choice should cost a line each rather than a redesign.

A device overrules it. The ⋯ menu's theme button chooses for the browser it is
pressed in — the phone by the shelf and the machine in the workshop can each read
differently — and that choice is kept in the browser and travels nowhere. Once a
browser has made one it keeps it, and the setting here is what everybody who has
not made one gets.

### The type

The register sets its words in three faces, and which face a word gets is decided
by what kind of word it is rather than by where it sits on the page. What somebody
**wrote** — an item's name, its summary, the one big number at the head of the
figures — is in the display face. What the register **says** — a label, a button,
a heading, a hint, the words in a menu — is in the interface face. What somebody
**recorded** — an asset tag, a serial, a date, a size, a filename, every value in
a table — is in the data face, which is monospaced, so a column of serials reads
down as well as across.

**Type** is a menu of four, and it repoints those three faces:

- *As the preset* leaves them as the chosen look names them, which is what a fresh
  install gets. Phosphor and Amber are monospaced throughout, because the screens
  they are drawn from were; Breadbin, Rubber Key, Big Box Beige and Ninety-five
  set their titles in the interface face rather than the serif.
- *Catalogue* is a serif for what was written, a sans for the interface, a
  monospace for what was recorded — the three roles at their most distinct.
- *Plain* drops the serif: the interface face does the writing too, and recorded
  values stay monospaced.
- *Ledger* is monospaced throughout, prose included.

Only the face changes. Every size, weight and line height stays where it was, so
choosing one of these never moves anything: a long name may break a line
differently, and that is the whole of it.

The three faces ship with the register and are served from it, like everything
else on the page — nothing is fetched from anywhere else while somebody is
reading, and choosing a type sends no request to a third party.

### Where the sections sit

**Navigation** is *Side* or *Top*, and decides where the sections live on a wide
screen. *Side* is what a new installation gets.

At 1100px and wider, *Side* puts a rail 216px across down the left of the window,
and the page is laid out in the rest. Where the window is wide enough the rail
spends only margin: a page you read has its whole 1000px beside it from a 1216px
window, and a list or a form its whole 1440px from 1656px. In a narrower window the
page gives the rail the room it needs rather than sliding under it. The
rail carries the name and mark, then the sections, each with the number of things
in it beside its name — for **Locations**, the number of locations — and **Scan**
under them, where there is a camera to use. For an
administrator it also carries everything **+ New** offers — **Computer**, **Part**,
**Project** and **Location** — as one press each, and **Recent**: the last three
things you edited, tag first, which is the rail's best argument at a bench where
you go back to the same two machines all afternoon. At its foot are the theme
button, which everybody gets, then
**Audit**, **Might sell** and **Traffic** where your account reaches them,
**Settings** for an administrator or **Account** for anybody else signed in, and
**Log out** — or **Log in** for a visitor — and **Collapse**. On a window too short
for all of it, the rail scrolls on its own, apart from the page beside it, rather
than leaving its foot below the bottom of the window.

The rail wears the look like the rest of the page. Whichever preset is chosen, in
light and in dark, it stands on one of that look's own colours, with a rule between
it and the page.

With the rail showing, the banner above the page holds the search box and nothing
else: the sections, **Scan**, the **+ New** menu and the ⋯ menu are in the rail,
and nothing is in both. Scan sits with the places for the reason it sits with
**Browse**, **Find** and **More** in a phone's bar: it is somewhere you go, and the
rail is that bar laid down the side. Where there is no rail — *Top*, or a window
narrower than 1100px — Scan stays in the banner beside the search box.

**Collapse** narrows the rail to a strip of icons, each still carrying its name
for a screen reader and in a tooltip. The choice is the browser's rather than the
installation's — the wide screen in the workshop can keep the rail open while the
laptop folds it away — and is kept on the device that made it, as the theme is. It
is a plain link and works with the scripting turned off. A page that had given up
room to the rail gets it back (at 1440px, a sixth card across on Browse); a page
already at its whole width keeps it, and moves to the middle of the wider space.

Below 1100px there is no rail whichever way this is set: the banner carries the
sections as it always has, and a phone gets the tab bar. There is no phone form of
a rail, so *Side* and *Top* are the same thing on a phone.

A visitor sees the rail without the things that are not theirs: nothing to add, no
**Recent**, no **Audit**, no **Might sell**, no **Traffic**, no **Settings**, no
**Account** and no **Log out**. The counts they do see, because the size of a
collection is part of what a catalogue is for.

### Button text

**Button text** is *Capitalised* or *Lower case*, and decides how the first word
of a button, a menu item, a tab or a status chip is written: **Save** and **Add
note**, or **save** and **add note**.

It reaches the controls and nothing else. A field label, a legend and a heading
are capitalised whichever is chosen — `Manufacturer`, `Acquired date`,
`Appearance` — because those name a thing rather than ask for an action, and a
page that lower-cased them would read as a page with a fault.

An acronym keeps its capitals either way: `OK`, `API docs`, `CPU family`. That is
why this is done as the page is built rather than left to the browser's own
lower-casing, which cannot tell an acronym from an ordinary word and would hand
back `ok` and `api docs`.

*Capitalised* is what a new installation gets. *Lower case* is 0.1's voice, kept
because it is a voice and not a mistake: an installation that liked the quieter
controls can have them back with one answer.

### Set in the environment

An installation can pin a setting from outside the application. One that is
pinned is **greyed out** on the page — it shows the value it has been given, it
will not take an answer, and saving the form leaves it alone. A line at the foot
of the page says that is what greyed means, and appears only when something is
greyed.

The environment wins because it is the deployment speaking, and a setting a
container was started with is not something a click should be able to overrule —
the click would be forgotten at the next restart and nobody would know why. To
change one of these, change it where it is set and restart; to hand it back to
the page, unset it and restart.

| setting | pinned by |
|---|---|
| Preset | `RHDB_PRESET` |
| Watermark photographs | `RHDB_WATERMARK` |

The rest are the page's alone. This table is the place to look when you want to
know *which* variable a greyed control is waiting on: the page says only that
`.env` is where to go, because naming the variable on every row is the kind of
detail that belongs in a manual rather than on a form.

---

## 20. The REST API

Interactive documentation and a console are at `/docs`, linked from
**⋯ → Account** beside your tokens (login required). The schema is at
`/openapi.json`.

| Method | Path | |
|---|---|---|
| `GET`, `POST` | `/api/computers`, `/api/parts` | list, or create — the server assigns the asset tag |
| `GET`, `PATCH`, `DELETE` | `/api/computers/{id}`, `/api/parts/{id}` | fetch, partial update, delete — with everything inside it, once it has been disposed of |
| `GET` | `/api/items/{id}/log` | an item's history, with any photographs on each entry |
| `GET`, `POST` | `/api/locations` | list (each with its path), or make one — the server assigns the tag |
| `GET`, `PATCH`, `DELETE` | `/api/locations/{id}` | fetch (with what is kept in it, and the locations inside it), rename, re-file, move inside another, delete — leaving what was in it nowhere |
| `GET` | `/api/items/{id}/moves` | where a thing or a location has been, newest first |
| `GET` | `/api/machines` | the catalogue of machines known as models — home computers, consoles, documented branded PCs — and the variations each was built in. Public, like [/machines](#the-list-of-what-it-knows), because none of it is about this register |
| `GET` | `/api/files` | the files kept beside the register, and the asset tags each is linked to |
| `GET` | `/api/surveys`, `/api/surveys/{id}` | [surveys](#23-surveys), waiting first and then newest first, and one survey: its machine and how it was found, its tests, what it found and the answer each thing was given |
| `GET`, `POST` | `/api/projects` | list, or start one. `?open=true` for the ones neither finished nor abandoned, `?status=stalled` for one state |
| `GET`, `PATCH`, `DELETE` | `/api/projects/{id}` | fetch (with its items, tasks and orders), partial update, delete |
| `POST`, `DELETE` | `/api/projects/{id}/items`, `/api/projects/{id}/items/{asset_id}` | put a computer or part in a project, or take it out |
| `POST` | `/api/projects/{id}/tasks` | add a job |
| `PATCH`, `DELETE` | `/api/projects/{id}/tasks/{task_id}` | tick, reword or drop one |
| `POST` | `/api/projects/{id}/orders` | record something bought |
| `PATCH`, `DELETE` | `/api/projects/{id}/orders/{order_id}` | mark it in, change it, or cancel it |

`GET /api/parts?computer_id=RH-4K7Q` and `?type=sound` filter the list.

**Where a computer or a part is kept** is `location`. A computer or part reads
back with `location`, the tag of its location (or `""` for none), and
`location_path`, the path as words, such as `Workshop / Rack 3 / Box 14`.
`location_path` is written from the location and ignored if you send it. To move
something, send `location` as a location's tag, or as a name: a name that matches
exactly one location means that one, and a name that matches none makes a new
top-level location, as the form does. A name that matches several is refused with
`422` and the tags it could have meant, rather than guessed. A move made here is
recorded as made **through the API**, with the token's account as who made it.

**What a part is fitted in** is `computer_id`, the machine it is installed in, or
`parent_id`, the part it is mounted on. A thing is in one place, so at most one of
`computer_id`, `parent_id` and `location` is ever set: sending one puts the part
there, clears the others, and is recorded as a move. A request that sends a
machine or a part and a location fits the part, and the location is not used; one
that sends both a machine and a part mounts it on the part. Sending `""` or
`null` for either takes the part out of whatever machine or card it is in, and it
is then nowhere. A part sent inside itself, or inside anything mounted on it, is
refused with `422`, and so is anything sent into something that has been disposed
of.

`location_public` is the [**Visible**](#where-it-is-kept) tick, `true` or
`false`. Left out when something is made, it starts as **Show locations** says.

`DELETE` on a computer or a part that is still in the collection is refused with
`409`: dispose of it first, as on its page. Deleting one deletes everything inside
it.

A location takes `name`, `kind` (`building`, `room`, `rack`, `shelf`, `box`,
`bag`, `bench`, `other`), `parent` (the tag of the location it is in, or `null`
for the top) and `notes`. A `parent` that would put it inside itself is refused
with `422`. A `DELETE` leaves whatever was in it nowhere.

`PATCH` changes only the fields you send.

A year is a year in full, `1000` to `9999`, or `null` for not recorded, as on the
forms ([when a save is refused](#when-a-save-is-refused)), and a TopBench score is
a whole number. Anything else is refused with `422`, and nothing is written. A
record saved with a short year before the register asked for four digits still
reads back as it was: leave `year` out of a `PATCH` to leave it alone, or send the
year in full to correct it.

A catalogue identity is the one nested shape, because it is not a string. Its
`machine` object takes `model_key`, `issue`, `style`, `region` and `chips` (a
`{role: variant}` map). Omitting it leaves the existing identity alone; sending
`null` forgets it. A model key or a chip socket the catalogue does not have is
refused rather than stored.

A part takes one too, and only a motherboard may: it asks for `model_key`,
`issue` and `chips`, and refuses `style` and `region` — those are facts about a
whole machine in a case. Both read back with `variant`, the rendered line, which
is written from the rows and ignored if you send it.

`POST` to `/api/computers` or `/api/parts` also takes `work_needed` (one job to a
line) and `work_project` (the tag of a project already going), which do what the
same two fields on the entry form do — see [checking something
in](#checking-something-in). A `work_project` naming no project is refused with a
404 and nothing is created; unlike the form, a caller here typed the tag, and
filing the work somewhere else quietly would be the worse answer. `PATCH` does not
take them: the note belongs to checking something in, and an item that already
exists has the box on its own page. Every computer and part reads back with
`project`, the tag of the project it is on, or null.

Authenticate with an [API token](#api-tokens):

```sh
curl -H "Authorization: Bearer rhdb_…" https://db.example.com/api/parts?type=video
```

A viewer's token reads and is refused a write with `403`. HTTP Basic with an
account's username and password still works, for tools set up before there were
tokens.

---

## 21. The tool server

The `mcp` service wraps the REST API and exposes it as a set of tools over the
Model Context Protocol, on `http://localhost:8001/mcp` (streamable HTTP
transport). It starts with the rest of the stack. A project configuration file,
`.mcp.json`, is committed at the repository root.

The tools are:

- `list_computers`, `get_computer`, `create_computer`, `update_computer`,
  `delete_computer`
- `list_parts` (filter by `computer_id` or `type`), `get_part`, `create_part`,
  `update_part`, `delete_part`
- `list_machine_models` — the catalogue behind the `machine_*` arguments of
  `create_computer` and `update_computer`, which file a Spectrum, a C64 or a Mega
  Drive against a model and record its board issue, style, region and chips
- `list_projects` (filter by `status`, or `open=true` for what is still going),
  `get_project`, `create_project`, `update_project`, `delete_project`
- `add_project_item`, `remove_project_item` — what a project is about
- `add_project_task`, `update_project_task` (tick it), `delete_project_task`
- `add_project_order`, `mark_project_order_delivered`, `delete_project_order` —
  `cost_p` is pence as a whole number, and is the cost of the whole line as paid
- `list_locations`, `get_location` (with what is in it), `create_location`,
  `update_location`, `delete_location` — where things are kept. The `location`
  argument of `create_computer`, `update_computer`, `create_part` and
  `update_part` takes a location's tag or its name, as the API does, and
  `location_public` the [**Visible**](#where-it-is-kept) tick beside it

`create_computer` and `create_part` also take `work_needed` and `work_project`, so
a machine dictated as it comes out of the box arrives with its faults written down
— [checking something in](#checking-something-in). A fault is something somebody
observed, never something inferred from the age or the model.

It stores nothing of its own. Every call is an HTTP request to the API, so the
tool server, the GUI and the command-line tools all work against the same
database and obey the same rules.

It signs in with `RHDB_API_TOKEN` from `.env`: make an [API token](#api-tokens)
for it — an administrator's, if it is to write — put it there, and restart the
`mcp` service. Until it has one it falls back to `RHDB_AUTH_USER` and
`RHDB_AUTH_PASSWORD` over HTTP Basic, which keeps an upgraded installation working
on its first start. `create_*` assigns the next asset tag;
`update_*` changes only the fields you pass. A year is a year in full, as the API
asks.

---

## 22. Command-line tools

The scripts in `tools/` talk to the REST API over the network, so they can run on
whichever machine has the hardware attached — the one with the label printers, or
the one with the floppy reader.

```sh
cd tools
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
export RHDB_API=https://db.example.com
export RHDB_API_TOKEN=rhdb_…
```

Give each machine its own [API token](#api-tokens), so one can be withdrawn
without the others. A username and password (`RHDB_AUTH_USER`,
`RHDB_AUTH_PASSWORD`) still work in its place.

Shared access and configuration live in `tools/rhdb.py` and `tools/config.yml`
(base URL, label sizes, printer names — nothing secret). Every script also takes
`--api` to override the URL for one run.

### make_labels.py

Label PDFs with a QR code for each item.

```sh
python make_labels.py                 # every item
python make_labels.py RH-4K7Q RH-9J2X # named items
python make_labels.py --small RH-4K7Q # the small label
python make_labels.py --auto RH-4K7Q  # full + small for a computer,
                                      # small for a part
python make_labels.py --print RH-4K7Q # send it to a CUPS printer
python make_labels.py -o out.pdf ...  # write somewhere specific
```

Label geometry, the QR error-correction level, rotation, the display font and the
printer names are all in `tools/config.yml`. List your printers with
`lpstat -p`.

### print_agent.py

The half that runs on the machine the label printer is plugged into. It asks the
register for a job, prints it and reports back, and it does nothing else — it is
about a hundred lines and needs **nothing installed but Python 3 and CUPS**, so a
Raspberry Pi with a Dymo on a USB port is a complete installation.

```sh
export RHDB_API=https://db.example.com
export RHDB_PRINT_AGENT=workshop-pi
export RHDB_PRINT_KEY=9f3c…            # this agent's key, from the server's .env
export RHDB_PRINTER=DYMO_LabelWriter_450_Turbo   # blank = the system default
export RHDB_MEDIA=w51h144                        # the roll that is loaded
python3 print_agent.py
```

**Say which roll is loaded.** A label is rendered at exactly the size of the stock
it is going on, so the page CUPS prints it on has to be that size too. Left unsaid,
CUPS scales it onto the printer's default — which on a label printer is usually a
different roll, and a scaled label is a soft QR code and a name that runs off the
end. `lpoptions -p <printer> -l` lists the names your driver takes. Leave
`RHDB_MEDIA` empty if you would rather set the default on the printer itself,
which is the other right answer.

**`--check` is the first thing to run**, and the thing to run again whenever it
stops working. It says what the agent has been told — which register, which
printer, which roll, and enough of the key to compare against the server without
putting the whole of it on a screen — and then tries the key and says what came
back. A key that is wrong is a fault neither machine can describe on its own: the
register can only answer *not this key*, and the agent only knows the key it was
handed.

`lpstat -p` lists the printers CUPS knows. `--once` does a single pass and stops,
which is what to run first: it prints whatever is waiting and tells you what
happened, without leaving anything running. `--dry-run` goes through the whole
motion and writes the label to a file instead of printing it, for proving the
connection before there is a printer at all.

To leave it running, install it as a service:

```sh
sudo cp print-agent.service /etc/systemd/system/
sudo systemctl enable --now print-agent
journalctl -u print-agent -f
```

`tools/print-agent.service` is a working unit file with the environment in it;
edit the values at the top and nothing else.

**An edited unit file is not read until `systemctl daemon-reload`.** Restarting
alone serves the cached copy, so a key you have just corrected can sit unused
while the journal goes on saying it is wrong. And if the service stops with
`status=78`, it is saying it has been set up wrongly rather than that something
went wrong — it will not restart on that, on purpose: a key the register does not
know will not start being one, and retrying it every ten seconds only earns the
address a rate limit. The agent holds no state, so
restarting it is always safe and it recovers from a lost network by itself.

### survey_agent.py

The half that runs beside the machines being [surveyed](#23-surveys), on any
computer that can read the folder their reports are written into. The one that
serves them their network drives is the obvious one. It answers their questions,
sends their reports and writes back what the register said. Like the print agent
it needs nothing but Python 3.

```sh
export RHDB_API=https://db.example.com
export RHDB_SURVEY_AGENT=bench
export RHDB_SURVEY_KEY=1a7d…            # this agent's key, from the server's .env
export RHDB_SURVEY_DIR=/srv/surveys     # the folder the machines write into
python3 survey_agent.py
```

It watches that folder and every folder inside it.

- **A question** is a file ending `.ASK`, holding the lines a report would hold
  about what the machine has found so far, and the machine's `TAG` once it has
  been typed. The agent sends it with the ROM copies it names. Within a few
  seconds the answer is beside it, ending `.ANS`: `TAG=` with the machine, when
  the register can tell which it is; an `_ANSWER` line for each thing found that
  already has one (a tag, with `BENCH` after it for one kept on a bench, or
  `MACHINE`, or `OUT`); a `_NAME` line for each thing the register can name
  (`SYSTEM_NAME` for the machine itself); and `NIC_ROM=` with the network card's
  boot ROM, when its text says which one that is.
- **A report** is any other file with an `[RHDB]` section. It is sent once it
  has been left alone for ten seconds, and the register's answer is written
  beside it, ending `.RCT`: a few short lines for the survey program to show as
  they are. The report and its ROMs then move into `SENT`.
- **A soak's report** is rewritten after every pass, so it is sent when the soak
  stops. One that has not changed for an hour is sent as it stands, because the
  machine was switched off.
- **A report the register refuses** moves into `REFUSED`, with a file ending
  `.WHY` beside it saying why. Its receipt says so too, so the machine waiting for
  one is not left waiting. One it could not deliver stays where it is and is
  tried again.
- **A file the register fails on**, as against one it refuses, stays where it is
  too. It is tried again after a few seconds, then less and less often, down to
  every two minutes, or at once if the file changes. Nothing else waits for it: the
  other machines' questions and reports carry on.

Every name it writes fits in eight characters and three, so a DOS machine can
read it. A report carried on a floppy from a machine with no network can be
copied into the folder by hand, and is sent like any other.

`--check`, `--once` and the unit file `tools/survey-agent.service` work as the
[print agent's](#print_agentpy) do. One thing differs: the agent moves files the
machines wrote, so it runs as the user that owns the folder, and the unit names
that folder a second time, in `ReadWritePaths`, as the one place it may write.

### import_report.py

Reads a hardware detection report from a boot disk — HWiNFO on a 386 or better,
MSD on an XT or 286 — and **proposes** updates. It writes nothing until you
confirm.

Put the report at `tools/imports/<asset_tag>.txt` and run:

```sh
python import_report.py               # every report in imports/
python import_report.py RH-4K7Q       # just one
```

What it maps:

| From the report | Onto |
|---|---|
| Main Processor, OS | the computer |
| Onboard video, BIOS, Chipset, onboard I/O ports | the motherboard linked to it |
| each detected, non-empty drive | one storage part |

Memory is deliberately left alone: HWiNFO's total is unreliable on pre-Pentium
machines, so a machine's memory is entered by hand.

A machine that can run a [survey](#23-surveys) program reports itself instead,
and is recognised the next time without being asked.

### adopt_machines.py

Goes through the machines that have **no catalogue model** and proposes one for
each, from what is typed in their manufacturer and model boxes. It writes nothing
until you pick a match by number.

```sh
python tools/adopt_machines.py             # go through them, asking
python tools/adopt_machines.py --list      # the report only; writes nothing
python tools/adopt_machines.py RH-4K7Q     # just this one
```

Confirming writes **one field**: the model key. Not the manufacturer, not the
model, not the year, not the CPU — the machine in front of you is the authority on
those and the catalogue is a starting point. Where the two disagree, the
disagreement is printed and the record is left exactly as it is: two IBM 5170s in
this register are dated 1985 and 1988, the catalogue says the AT came out in
1984, and all three are true of something.

A machine the catalogue does not know is left uncatalogued, which is a correct
state and not a failure. Disposed machines and bare boards are left out — a board
is filed by reading it, not by matching a name.

### catalogue_list.py

`catalogue.txt` in the repository root is the machine catalogue as plain text —
every maker and every machine, and none of the detail — for the question that is
asked far more often than any question about a board issue: what is in it?

```sh
python tools/catalogue_list.py            # rewrite it
python tools/catalogue_list.py --check    # is it in step?
```

It is generated from `api/app/machines.yaml`, so it goes stale the moment a
machine is added. Add one, run this, and commit both; a test fails if you forget.
Unlike the other scripts here it reads the catalogue file directly rather than the
API, so it needs no network and no login.

---

## 23. Surveys

A machine can fill in its own record. Started with a survey program, it tests
itself and writes a report of what it is made of, down to the serial numbers of
its hard disks. An agent on a computer nearby sends the report to the register,
which files it against the machine.

Everything a survey finds gets one of three answers:

- **Left out.** Nothing is made of it.
- **Part of the machine.** It goes into the machine's own record, or its
  motherboard's.
- **A part of its own.** It is a tagged part fitted in the machine: one the
  register has, or a new one.

The machine itself is one the register has, or a new one. Every serial number
and Ethernet address a survey reads is recorded, whatever its answer, so nothing
is new twice.

Most answers are the register's to give. The processor and the memory are
always part of the machine, and a hard disk it has met before is known by its
serial number. The rest are asked once and remembered, so surveying a machine
again means starting it with the survey program and leaving it to get on with
it. A survey also fills in what the parts in the machine say about themselves
(a disk's geometry, a card's chip), keeps a copy of every ROM it read, marks a
machine that passed every test **Working**, and marks a motherboard whose own
tests all passed **Verified** and **Working**.

### What it takes

- **A survey program** on the machine, which writes the report described in
  [what a report says](#what-a-report-says). A machine that can start from the
  network runs one with no disk at all, so nothing has to be carried to it or
  back.
- **The survey agent**, on a computer that can read the folder the reports are
  written into and can reach the register ([survey_agent.py](#survey_agentpy)).
- **A key for the agent**, in `.env` on the server:

```
RHDB_SURVEY_AGENTS=bench:1a7d…
```

Each entry is `name:key`. Give it a third part naming a [print
agent](#printing-to-a-printer-somewhere-else), as `bench:1a7d…:workshop-pi`, and
the label for every tag a survey makes is printed there, so a new hard disk's
label is waiting by the time the machine is switched off. Without one, a survey
offers to print them at the machine, where the small label goes to a print
agent ([at the machine](#at-the-machine)). Generate a key with
`openssl rand -hex 32`, one for each agent. With nothing set the register takes
no surveys.

**The key opens nothing else.** The agent can send surveys, and ask what the
register already knows about the machine in front of it: which machine it is,
and the answers it holds for what the survey has found. It cannot list or read
anything else, and it never learns your password.

**The agent asks, and the register never calls out**, as with the print agent.
Nothing has to be forwarded to the bench, and an agent that is switched off is
not an error: the reports wait in their folder until it is back. So does a
report written while the register cannot be reached.

### At the machine

Before it tests anything, the survey reads what it can about what the machine is
made of, including whatever can say which one it is: each hard disk's serial
number, the network card's Ethernet address, a Plug and Play card's and a
monitor's serial numbers, and on a later PC the serial numbers its BIOS keeps for
the machine and its board. It asks the register,
through the agent, which machine this is and which of the things it found
already have an answer. The agent sends the machine's ROMs with the question, so
the register can also say what each thing is: a card by its ROM or its chip, a
hard disk by the name it gives itself, a later PC by what its BIOS says.

- **A machine the register recognises** is named on the screen, and nothing is
  asked about it.
- **Otherwise the survey asks for the machine's tag.** Type it from the label,
  **N** for a new machine, **B** for a new motherboard on its own (a bare board
  on the bench), or Enter to leave it for later.
- **For each thing found that has no answer yet**, it asks for one (the
  motherboard first, in a machine with none on record), showing the thing by
  the register's name for it where there is one: the tag on its label,
  **N** for a new part, **M** if it is built into the motherboard (for a drive,
  part of the machine), **X** to leave it out, or Enter to decide later. It
  offers only the answers that fit ([what it does with what it
  finds](#what-it-does-with-what-it-finds)). In a machine being added (**N**),
  Enter makes a new part as **N** does, since everything in it is new. On a
  board being added (**B**) it does not: what is plugged into a bare board on
  the bench is often there only for the test, so Enter leaves it for later.
- **N for something nobody can name** asks its make and then its model, so the
  new record has a name from the start. Type them from its label, or press Enter
  to leave either out. A new machine is asked the same, unless its BIOS says what
  it is, and is offered the company that wrote its BIOS as its make where that is
  who made it ([who made it, from its BIOS](#who-made-it-from-its-bios)). A new
  motherboard is asked the same, as printed on the board, unless its BIOS names
  it. Nothing that already has a name is asked about.
- **Parts on record it did not find.** In a machine the register knows, each
  part the register has fitted in it that the survey did not find is shown in
  turn: Enter if it is still fitted, **X** if it has been taken out. A part
  taken out is left with no location until you put it away.
- **Anything else.** Then the survey asks for anything else fitted that it
  could not see, as many times as there is something to give: the tag of a part
  the register has (it is fitted in the machine, as a tag typed for anything
  found is), **N** for a new part (its make and model are asked), or Enter when
  there is nothing more.
- **Labels for what is new.** Where the small label goes to a print agent's
  queue (its **Goes to**, [where a label goes](#where-a-label-goes)) and the
  survey is about to make something (**N** or **B** for the machine, or **N**
  for anything it found), it asks once, after everything else, whether to
  print a small label for each new tag on that printer. **Y** puts them on its
  queue when the report is filed: the machine's label (or the new board's) and
  each new part's. Enter prints none. A survey agent with a printer of its own prints them anyway ([what it
  takes](#what-it-takes)), and is not asked.

The tests run, the report is written and the agent sends it. The register's
answer comes back to the screen, naming the machine and saying what it filled in
or corrected and what is waiting for you.

With nobody at the keyboard, nothing is asked. The tests run, the report goes,
and whatever needed an answer waits on [the Surveys page](#the-surveys-page). If
the register cannot be reached, the survey asks only for the machine's tag, and
a new machine's or board's make and model.

### Which machine it is

The register works it out in this order:

1. **The answer at the machine.** A machine's tag or a motherboard's (a
   motherboard fitted in a machine stands for the machine), **N** for a new
   computer, or **B** for a new motherboard on its own.
2. **What is inside it.** A hard disk, a CD-ROM drive, a CompactFlash card, a
   network card or a Plug and Play card the register has in a machine, as a part
   fitted in it or as part of it, says it is that machine. A monitor does not:
   one is moved from machine to machine more often than anything inside them. So
   does a serial number from the BIOS that matches a machine's, or a
   motherboard's fitted in one. A motherboard the register has in no machine,
   known by that serial number, says this is that board when nothing was typed
   (a bare board surveyed on the bench). With a machine's tag typed, or **N**, it
   is a board going into that machine.
3. **Neither**, and the survey waits for you to say.

A survey that cannot be sure does nothing and waits:

- the answer at the machine and what is inside disagree (`RH-4K7Q` typed, or
  **N** or **B**, with a hard disk the register has in `RH-9J2X`). With **B**, a
  motherboard the register already has, known by its serial number, disagrees
  too, since **B** would add it twice;
- what is inside points at two machines;
- the tag typed is not a machine or a motherboard: a part, a location, a
  project, something disposed of, or a tag the register never issued.

The register issues every tag ([asset tags](#asset-tags)), so a tag it never
issued is a typing mistake, and a survey never makes anything under one. **N**
is how a new machine is asked for. It has no name until you give it one, so it
is called by its tag, and its label is printed on the agent's printer if it has
one.

**B** is how a new motherboard is asked for: a board on its own, tested on the
bench before it goes into a case. It is named as a new board in a machine is
([a part of its own](#a-part-of-its-own)) and filed as a bare board is ([part of
the machine](#part-of-the-machine)). Like a new machine, it has no location
until you put it away, and its label is printed on the agent's printer if it
has one.

The survey's page says how it found the machine (typed, or recognised by its
hard disk `RH-K7Q2`), so it is always plain why a survey went where it did.

### What it does with what it finds

Which answers a thing can have follows the register's own rules about what is a
part and what is a line on a machine's record ([two ways of describing a
machine](#two-ways-of-describing-a-machine), [drives](#8-drives)):

| Found | Its answer |
|---|---|
| The processor and its maths coprocessor, the memory, the operating system, the BIOS, the chipset, the machine's own maker, model and serial number, and its TopBench score | Always part of the machine. Nobody is asked. |
| A hard disk | A part of its own, or left out |
| The motherboard, in a machine with none on record | A part of its own, or left out |
| A floppy drive, a CD-ROM drive or a CompactFlash card | A part of its own, part of the machine (a row in its **Drives**), or left out |
| The network card, the video card, any other card seen through its ROM or on a PCI bus (a disk controller, a sound card), and the serial and parallel ports | A part of its own, built into the motherboard, or left out |
| A sound card that answers as a Sound Blaster does (at 220h to 280h), or an AdLib's sound chip (at 388h) | the same |
| A Gravis UltraSound (at 220h to 260h), or an MPU-401 MIDI interface (at 330h) on a card of its own | the same |
| A Plug and Play card | the same |
| Expanded memory on a PC, an XT or an AT, through the memory card's own driver | the same |
| A monitor that says what it is | A part of its own, or left out |
| Anything else fitted, given at the machine | A part of its own |

A sound card and expanded memory are looked for, since neither has a ROM or a
PCI number to be found by. The survey program tries a Sound Blaster's reset at
each of its usual addresses and an AdLib's timers at 388h, which a card in no
way like either at those addresses would not answer. Expanded memory is found
through the driver of the card that provides it, so a card whose driver is not
loaded is not found, and on a 386 or later expanded memory is EMM386's, made by
the processor, and is not a card at all. What none of this finds is asked for
under **Anything else**.

The rest is found the way DOS diagnostic programs always found it, by asking the
hardware itself:

- **Plug and Play cards** answer the isolation every Plug and Play BIOS and
  driver uses. Each gives its maker's code (`CTL` is Creative Labs), its model,
  a serial number and, nearly always, its own name (`Creative SB AWE64 PnP`).
  The survey program reads them where the BIOS or a driver set them up, and
  changes none of it. A Sound Blaster, an AdLib, an MPU-401 or a Gravis
  UltraSound found at a Plug and Play card's own ports is that card, not a second
  one, and a Plug and Play network card the survey runs through is the network
  card.
- **A monitor** says what it is through the video card (DDC, which most monitors
  made since 1994 have, with a video card whose BIOS can ask): its maker, its
  model and its serial number.
- **The video card's chip** answers in its own registers, so a VGA card that
  neither the PCI bus nor its ROM names is named by its chip (`Tseng Labs
  ET4000`): Tseng Labs, Cirrus Logic, S3, Trident, Western Digital and Paradise,
  Oak, Video Seven and Headland, Chips and Technologies, ATI, Compaq and Genoa.
  The registers the survey program changes to ask are put back. Two cannot be
  read back, and are left as each card's own software leaves them: a Trident
  chip's register mode, and a Tseng Labs chip's extensions, locked. A Tseng Labs
  chip is not asked for beside a second, monochrome display adapter, whose
  setting shares its port.
- **A Gravis UltraSound** is found by its sound memory, and **an MPU-401** by its
  reset. Both answer at addresses a network card can be set to, and the survey
  reports through its network card, so they are only looked for where that card
  is on the PCI bus. Elsewhere, give either under **Anything else**. A Sound
  Blaster 16 has an MPU-401 of its own (any Sound Blaster whose DSP is 4 or
  later), so one found beside it is that card's.
- **The ports**: which chip each serial port has (the `16550A` a fast modem
  needs, or the `8250` of the first PCs), and whether a parallel port is an ECP
  port or a bidirectional one (which a parallel-port Zip drive wants).

A game port is not looked for. It says nothing until a joystick is plugged into
it, and it could be the sound card's or the I/O card's.

The network card a survey runs through is one thing, however the survey sees
it: by its Ethernet address, on the PCI bus, and through its boot ROM where the
survey can tell which ROM that is. It is asked about once.

An answer is remembered. The next survey that finds the same thing in the same
machine gives it the same answer without asking. A thing with a serial number
or an address is known by that wherever it turns up, and anything else by what
it says it is: the name in its ROM, its maker and model on the PCI bus, the
addresses of the ports, a floppy drive's size. Two of the same in one machine
are counted, since the survey cannot tell which is which. An answer that no
longer holds, because the part it named has been taken out since, is asked
again.

A drive the register already has in the machine is not asked about either:

- **A row in its Drives** of the same kind (a floppy drive's or a Gotek's of
  the same size, an optical drive's, a CF or SD card's) means the drive is part
  of the machine. Each row stands for as many drives as it counts.
- **A part fitted in it** of the same kind (`Floppy/Gotek` of the same size,
  `Optical`, `SD/CF card`) is that drive, unless the part's serial number says
  it is another.

So a machine whose drives were written down before surveys asked about them is
never recorded twice. A drive that matches neither is asked about, which is also
how a survey says the BIOS has a 1.44MB drive where the record has a 1.2MB one.

A survey also lists what the register has in the machine that it would expect
to find and did not: a hard disk that did not answer, a card that has gone.
Nothing is changed. It is there to be looked at.

### Serial numbers and addresses

Every serial number and Ethernet address is recorded the first time a survey
sends it, whatever its answer, with the machine it was in and when: a hard
disk's, a CD-ROM drive's or a CompactFlash card's, a network card's address, a
Plug and Play card's serial number and a monitor's. Each survey
that reads it again moves where and when it was last seen. So a thing is only
ever new once: a disk left out is known the next time, wherever it turns up,
and stays left out until you change its answer.

A number read twice in one survey, as when one disk answers at both addresses on
its cable, is recorded once. A serial number that is nothing but question marks is
not one: it is what a survey program prints for bytes that are not text, such as the
noise from a connector with no disk on it. It is not recorded, and the disk is
treated as [one with no serial number](#a-part-of-its-own). A model that is
nothing but question marks is ignored the same way.

- **A part of its own** carries its serial number as its **Serial number**, and
  a network card its address as its **Ethernet address**.
- **Part of the machine**, it is kept with the machine: the machine's own serial
  number, the address of a network chip on its board.
- **Left out**, or not answered yet, it is kept on its own and belongs to
  nothing.

They are all listed under **Seen** on [the Surveys page](#the-surveys-page).
Signed in, a search for a serial number or an address finds it there too, so the
number on a drive's label says where that drive has been, even if it was never
made a part.

### Part of the machine

What is part of the machine goes into its record, filling what has not been
recorded and never changing what has, but for two things: the TopBench score, which
is always the newest survey's, and one memory total that an older survey wrote short
(below). Where the survey read something different, its page shows the two side by
side and leaves the record alone: 640 KiB recorded and 512 KiB found is worth
knowing, and which is right is yours to say.

| Found | Written into |
|---|---|
| The processor and its measured speed | **CPU**, the way the form asks for it: `Intel 486DX2-66`. A chip that answers CPUID is named by what it answers (`AMD K6-2-300`, `Intel Pentium MMX-233`). A chip too old to say who made it is written without a maker, as `80286-12`. |
| The score TopBench gave, where the survey program ran it | **TopBench score**, over a score already recorded ([about TopBench](#about-topbench)). A score the form would refuse (anything but a whole number, like `104`) is ignored. |
| A maths coprocessor | the **FPU** socket, on a machine the catalogue gives one (`Intel 8087`); otherwise **FPU** on the motherboard fitted in it |
| The memory the BIOS counts: the conventional memory, and the memory above 1 MiB | **Installed RAM**, as a plain total of the two, when nothing about the machine's memory is recorded yet (below) |
| The operating system on the first hard disk | **Operating system** |
| What a later PC's BIOS says the machine is: its maker, model and serial number | **Manufacturer**, **Model** and **Serial number**. A placeholder such as `To be filled by O.E.M.` or `System Product Name` says nothing, and is ignored. With no maker from there, the company that wrote its BIOS, where that is who made it ([who made it, from its BIOS](#who-made-it-from-its-bios)). |
| A floppy drive, a CD-ROM drive or a CompactFlash card answered as part of the machine | a row in **Drives**: a floppy drive's bay and size as the BIOS has them (`3.5"`, `1.44MB`), the others' model. A row already there for it is left as it is. |
| The BIOS's maker, version and date | the **BIOS ROM** socket, on a machine the catalogue gives one (`BIOS 10/27/82` on an IBM 5150); otherwise **BIOS** on the motherboard fitted in it |
| The chipset a later PC's bus names | **Chipset** on the motherboard fitted in it |
| A card, or the ports, answered as part of the machine | **Onboard video**, or **Onboard I/O ports**, on the motherboard fitted in it, or a line of their own for anything else (`Onboard sound`). The ports are counted as the form counts them (`2× Serial, Parallel`), with **UART** and **Parallel mode** beside them (below) |

A machine with no motherboard on record is asked about one, as a thing of its
own: the tag of a board the register has, **N** to make one, or **X** for none.
Its BIOS, its chipset, its serial number and the lines of anything built into it
then go on that board, and the BIOS's ROM is linked to it. With none, a board's
lines are remembered and nothing is written. A machine whose catalogue model
keeps its BIOS in a socket of its own (an IBM 5150's **BIOS ROM**) is never
asked.

The speed and the TopBench score are the ones measured, so a machine surveyed
with its turbo switched off is written at its slower speed where no CPU is
recorded, and keeps its lower score until it is surveyed with the turbo on.

**The memory total.** A PC's BIOS counts its memory as two figures: the
conventional memory below 640 KiB, and the memory above 1 MiB. The 384 KiB between
them is in neither. A chipset may move it above 1 MiB, use it to shadow the ROMs, or
lose it, so the two can add up to a little less than is fitted. Where there is any
memory above 1 MiB, the total is rounded up to whole MiB: 639 KiB and 15220 KiB make
16 MiB. The survey's page shows the total with the two figures it came from, and,
where the survey program says, how it found the memory above 1 MiB: a BIOS call
(`INT 15h E801h` or `INT 15h 88h`), the CMOS, or the XMS driver.

**A total an older survey wrote short.** Survey programs running under HIMEM.SYS
could not always see the memory above 1 MiB, and a survey then wrote the
conventional memory alone as the machine's total: `639 KiB` for a 16 MiB PC. A
survey that finds memory above 1 MiB corrects a total like that, and only that: one
that is exactly the conventional memory it found, kept as a bare total, with no
modules, chips or note. The register cannot tell who wrote such a total, but on a
machine with memory above 1 MiB it is short whoever did. The survey's history line
says it corrected it (`Corrected memory from 639 KiB to 16 MiB.`), and so does its
page. Any other total is left alone, and where it differs, the two are shown side by
side.

**The ports.** A survey sees the serial and parallel ports, and nothing else a board
or an I/O card has (its IDE, floppy, game or PS/2 connectors). It counts them in the
words the form uses for a board's **Onboard I/O ports** and an I/O card's **Ports**
(`2× Serial, Parallel`), so the form shows them and saves them as they are, and
writes what it read of each on a line of its own: **UART**, the chip each serial port
has (`2× 16550A`, the chip a fast modem needs, or the `8250` of the first PCs), and
**Parallel mode** (`ECP`, or `bidirectional`, which a parallel-port Zip drive
wants). Ports already recorded are kept:

- with as many serial and parallel ports as the survey found, it adds the **UART**
  and **Parallel mode** lines where they are missing;
- with no serial or parallel port recorded at all, it adds the ones it found, after
  the rest;
- with a different number, its page shows the two side by side, and so it does for a
  **UART** or **Parallel mode** recorded that says something else.

A motherboard on its own (a bare board tested on the bench before it goes back
in a case) is filed the same way, and gets what belongs to a board: its BIOS,
its chipset, its serial number and its condition. Its TopBench score goes on a line
of its own, because a score is the whole machine's and a board on the bench runs
with whatever processor and memory are to hand, so the line says which:
`TopBench: 1051 (Intel Pentium MMX-233, 64 MiB)`. Like a machine's score, it is
always the newest survey's. Type its tag at the machine, or **B** for one the
register does not have yet.

### A part of its own

A part of its own is a tagged part fitted in the machine. The answer at the
machine says which:

- **Its tag** names a part the register has. This is how a disk catalogued by
  hand, before anything had read its serial number, is joined to its own record
  rather than added twice.
- **N** makes a new one, fitted in the machine and named as it names itself: a
  hard disk as `QUANTUM FIREBALL1080A`, with its interface, capacity and
  geometry; a CD-ROM drive (`Optical`) or a CompactFlash card (`SD/CF card`,
  with its capacity and geometry) the same way; a floppy drive by its size
  (`1.44MB`, for 3.5" disks), since a floppy drive cannot say what it is, so
  the make and model typed at the machine are its name; a sound card or an
  expanded memory card the same way, since neither can say who made it (a
  Sound Blaster clone answers just as a Sound Blaster does), and an MPU-401 the
  same; a Gravis UltraSound as itself; a Plug and Play card by its maker's code
  and its own name (`Creative Labs`, `SB AWE64 PnP`); a monitor by its maker and
  model (`Dell`, `P1110`), with its serial number; anything else given at the
  machine by its make and model; a card by its ROM, its chip on the PCI bus or
  its chip's registers (`Tseng Labs`, `ET4000`); a network card
  by its chip where it is on the PCI bus, and otherwise by the driver it was run
  with, or the Plug and Play card it is; the ports as an I/O card with them on
  it; a motherboard as a later PC's
  BIOS names it (SMBIOS), with the serial number it keeps, or by the company that
  wrote its BIOS where that is who made it (`Compaq`). One that names
  nothing is named by the make and model typed at the machine, into its
  **Manufacturer** and **Model**. It is written with what it says about itself
  (below). Its label is printed on the agent's printer, if it has one.

A make and model typed for a new machine go into its **Manufacturer** and
**Model** the same way. They do not choose a catalogue model for it, because the
catalogue names models its own way (`PC XT` for a 5160): pick that on the form, or
with [adopt_machines.py](#adopt_machinespy), and the next survey fills in the BIOS
and the rest. What was typed names the record and nothing else. It is never how
the thing is known the next time.

Then, wherever the register has that part:

| The register has it | The survey |
|---|---|
| fitted in this machine | confirms it, and fills in what its record is missing. |
| on a bench itself | leaves it where it is ([bench cards](#bench-cards)), and fills in what its record is missing. |
| kept anywhere else (a shelf, a box), or nowhere | moves it into the machine, as a scan in the [audit](#audit) would, and fills in what its record is missing. The move is recorded as made **by survey**. |
| in another machine | waits for you, and changes nothing. A survey never takes a part out of another machine. |

**What a part says about itself** is written into a new part's record, and into the
record of a part the register has wherever that record has nothing:

| Found | Written into |
|---|---|
| A hard disk, a CD-ROM drive or a CompactFlash card | its model, as it gives it, and its **Kind**, **Interface**, **Protocol**, **Capacity** and **CHS** (its geometry), as far as it says them |
| A floppy drive | **Kind**, **Media** and **Size** (`3.5"`, `1.44MB`) |
| A video card | **Chip**, from the PCI bus or the chip's registers (`Tseng Labs ET4000`); **Interface**, where it is on the PCI bus and the board has no bridge to a second bus (an AGP slot is behind one, and a card in it looks to the survey like a card on the PCI bus); and **Type** as the BIOS sees it (`VGA`, `EGA`, `CGA`, `MDA`, `Hercules`) |
| A network card, or any other card on the PCI bus | **Chip** and **Interface** (`PCI`) |
| A sound card found at its address (a Sound Blaster, an AdLib, a Gravis UltraSound, an MPU-401), or a Plug and Play sound card | **Address**, where it answered (`220h`, or each address a Plug and Play card's devices answer at); a Sound Blaster's **DSP** version (`3.02`), which says which Sound Blaster it answers as; an UltraSound's **Memory** |
| Expanded memory | **Size** |
| The ports, as an I/O card | **Ports**, **UART** and **Parallel mode** ([the ports](#part-of-the-machine)) |

A part the register has is filled in however it was answered: by its serial number
or address, by its tag at the machine, by an answer remembered (a disk with no serial
number), or by **Link** on the survey's page. A part with neither a maker nor a model
recorded is named as a new one would be, and a disk with no model gets the one it
gives itself. Nothing already recorded is changed. The survey's page says what it
filled in on each part (`RH-K7Q2's capacity and geometry`), and so does the part's
own history, dated with the survey: `Filled in capacity and geometry in a survey of
RH-F792.`

A hard disk the survey can see only through the BIOS (MFM, RLL, ESDI, and SCSI
behind most controllers), or an early IDE disk that reports no serial number,
cannot say which one it is. It is answered like a card, and known the next time
by its size in the same machine. Its capacity and geometry are the BIOS's, which
for an MFM or RLL disk is the drive type set up in the machine's CMOS.

### Who made it, from its BIOS

Most PCs' BIOSes were written by a few companies (AMI, Award, Phoenix, Quadtel,
MR BIOS, Chips and Technologies) for everybody's boards, and say nothing about
whose board they are on. Some makers wrote their own: Compaq, IBM, Amstrad,
Olivetti, Tandy, Zenith, Toshiba and Commodore. HP and Dell had theirs written
by Phoenix and put their own name in it. A BIOS from one of those makers says who
made the board it is on, and nearly always the machine:

- **A new motherboard** is named by that maker (`Compaq`), unless a later PC's
  BIOS names the board itself (SMBIOS). So it is not asked its make and model at
  the machine. A board on record with no **Manufacturer** has it filled in.
- **A new machine** is offered that maker at the machine (`Make (Enter for
  Compaq):`). Press Enter to take it, or type what the badge says. A machine
  with no **Manufacturer** recorded, new or not, has it filled in when nothing
  was typed and a later PC's BIOS gives no maker of its own.

The register reads the maker from the copy of the BIOS that comes with the
survey, and from the survey program's own reading of the BIOS when no copy
came. A BIOS from one of those houses that carries another maker's name for
compatibility (some say `COMPAQ`) names nobody.

A badge can say otherwise. An AT&T 6300 is an Olivetti inside, with an Olivetti
BIOS, and a Sinclair PC200 is an Amstrad. Type the badge at the machine, or put
it right on the form. A survey never changes a **Manufacturer** that is already
recorded, and does not list its BIOS's maker as a difference from one.

**A card's ROM** names who made it in the same way. A video card's BIOS, a disk
controller's or a SCSI card's names the company whose chip or card it is (`Tseng
Labs`, `Western Digital`, `Adaptec`), and a branded machine's own cards carry the
machine's maker (`Compaq`). A new card made from it has that company as its
**Manufacturer**, as a card on the PCI bus has its chip's maker, and the rest of
the ROM's name for it as its **Model** (`ET4000`). A ROM that names a program
rather than a company (netboot, the XTIDE Universal BIOS) gives the card a model
and no maker, because the card is whoever built it.

### Bench cards

A **bench** is a location of kind *Bench* ([a location](#a-location)): the
table where machines are tested. Anything kept directly on one, and anything
mounted on that (a boot ROM on the bench's network card), is the bench's own
equipment, and a survey never takes it for part of the machine in front of it.
It is never fitted in the machine, never counted when working out which machine
this is, and never moved. So the network card that starts every machine on the
bench in turn stays on the bench, and the survey's page names it as the card the
survey came through.

A box, a tray or a drawer on the bench is storage like any other. A card kept in
one is found and fitted the way a card on a shelf is, because a tray of spare
cards beside the machines is stock, not the bench's kit. To make a card the
bench's, put it on the bench itself.

A card becomes a bench card by being put on a bench. The first time a survey
reads its address:

- type its tag at the machine, if the register already has it on a bench, and
  the address is recorded where it stands;
- or press Enter to decide later, and **Add to bench** on the survey's page;
- or press **N**, which fits the new card in the machine being tested, and then
  move it to the bench. Until then the register takes it for that machine's own
  card.

From then on it is recognised and left alone, whichever machine it is in.

The bench's monitor is the bench's in the same way. Kept on the bench itself, it
is known by its serial number and left there, whichever machine it is showing,
and **Add to bench** on the survey's page makes one of a monitor a survey found.

A machine standing on the bench is still a machine. What is fitted in it is its
own, so moving a machine to the bench to work on it does not make its cards the
bench's.

### Working, from the tests

**Condition** is blank until somebody says, because "not recorded" should never
be guessed as **Working** ([adding a computer](#5-adding-a-computer)). A survey
is not a guess. It is the tests, run, and its line in the history says how they
went.

So a survey whose every test passed marks the machine **Working**, over any
condition but **Restored**: blank, **Untested**, **Partially working**, **Faulty**,
**For parts/repair**, and a word typed outside the list (`RAM fault`). A machine
recorded as **Faulty**, repaired, and surveyed, is **Working** without anybody saying
so twice. **Restored** says more than **Working** does, and is left as it is. A test that
does not apply to the machine (a clock on an XT, a second interrupt controller on a
PC) does not count against it. One that was skipped does, because a skipped test
has not been run.

- **Every survey that passes every test does it**, not only the first: a machine
  that somebody has marked **Faulty** since its last survey is marked **Working**
  again by the next one that passes every test. Until then, what they wrote stands.
- **The newest survey decides**, by when it was taken. A survey filed late, older
  than one in which a test failed, marks nothing.
- **A failed test** goes in the history and is marked on the Surveys page. A
  failure says where to look rather than what the machine is, so a survey never
  writes **Faulty**, and never takes **Working** away.
- **The history says so**: `Marked Working.` in the survey's line on the machine, and
  where the condition it raised was one somebody chose, what that was: `Marked Working
  (it was Faulty).` ([in the history](#in-the-history)). That holds for a machine whose
  board is part of its own record that its board tests raise, too.
- **Deleting a survey** leaves the condition, as it leaves everything else it
  filled in.

A soak (the tests over and over until somebody stops them) counts the same, and
its line in the history says how long it ran.

**A computer whose every test passed is verified**, whatever its condition. It has
the [blue check](#the-blue-check) until a newer survey of it fails a test, and the
next survey that passes every test gives it back. A survey with a test skipped and
none failed changes nothing either way, and nor does one stopped part way.

A TopBench score is a measurement, not a test, and counts neither for nor against
**Working**. A machine scoring half what it should is telling you something ([about
TopBench](#about-topbench)), but not that a test failed.

A motherboard surveyed on its own goes by its own tests instead ([below](#verified-from-the-boards-tests)),
which ask more of its memory. Every test passing marks a blank or **Untested** board
**Working**, but only its own tests passing raise it from **Faulty**, and a **Faulty**
board that passes every test without them is pointed out on the survey's page.

Machines whose newest survey had already passed every test were marked the same way
as the register was upgraded, unless somebody had changed the condition since that
survey. That survey's line in the machine's history says so, in the same words.

Only the machine's condition changes, and the parts in it keep theirs, except
where a test is of one part and the survey knows which part that is. The
motherboard has tests of its own, and a survey that verifies it marks it
**Working** ([below](#verified-from-the-boards-tests)). So do the video card, the
network card, the card with the ports, a floppy drive and a memory card ([a part its
own test shows working](#a-part-its-own-test-shows-working)). Every other part keeps
its condition, because no test says anything about it alone.

### Verified, from the board's tests

A motherboard whose own tests all passed in a survey is marked **Verified**. It is
about the board alone: every chip on it and all of its memory were tested and passed,
whatever else was plugged in. A board tested on the bench with no keyboard, or in a
machine whose floppy drive failed, can still be verified.

The board's tests are the timer tick, the processor, the maths coprocessor, the BIOS
ROM, the 8253 timer, the 8237 DMA controller, the 8259 interrupt controllers, NMI and
parity, the clock and CMOS, and the memory (the free memory and the memory in use).
Each must pass, or not apply (a coprocessor that is not fitted, a clock on an XT), and
the memory always applies. The option ROMs, the serial and parallel ports, the
keyboard, the video memory and the floppy are tests of cards and peripherals, and do
not count. Nor does the keyboard controller: it is on the board, but the survey
program tests it with the keyboard, and stops when no keyboard answers.

**The clock's battery.** A clock that has lost what its battery keeps does not count
against the board, any more than a clock on an XT does: the battery runs down and is
changed, and is not a fault in the board. That is a clock whose memory says it is no
longer valid, whose divider has stopped, or whose settings or checksum the BIOS found
lost, as when it starts at 1 January 1980. A clock that runs but counts its seconds
wrong, or whose interrupt does not arrive, still fails the board. The survey's page
says **Passed (the clock's battery does not count)** when that is what happened.

**All of the memory.** Where the BIOS counts memory above 1 MiB, the survey must have
tested all of it but 128 KiB. The survey program reaches it through HIMEM.SYS, and
cannot test what another program is holding. A CD-ROM driver (UDVD2, for an IDE CD
drive) keeps 128 KiB of it as a buffer, so a PC with its CD drive working can still be
verified. More than that cannot go untested: a survey run without HIMEM.SYS, or with
a RAM disk or a disk cache holding some of the memory, cannot verify a board with
memory above 1 MiB. The 64 KiB of the HMA may be DOS's, and is not counted. Reaching
that memory also proves the keyboard controller's other job, the A20 gate, since
HIMEM.SYS does not load without it.

The survey's page says how much was not tested. A board verified with a CD-ROM
driver's buffer left out says **Passed (128K of the memory above 1 MiB was not
tested)**. A 386 with 4 MiB surveyed without HIMEM.SYS says **3008K of the memory
above 1 MiB was not tested**, and is not verified.

**What carries it** is the motherboard the survey is filed against: the board fitted
in the machine, or a board surveyed on its own (its tag typed at the machine, or
**B**). A machine whose board is part of its own record (an IBM 5150, whose BIOS ROM
is a socket on the machine) carries it itself. A machine with no motherboard on record
verifies nothing until a motherboard is given for it on the survey's page, and a
survey waiting for its machine verifies nothing until it is filed. A computer with a
verified motherboard fitted in it is shown as verified too, for as long as that board
is in it and verified.

**The newest survey decides.** A later survey whose board tests fail takes
**Verified** away, and the next one that passes gives it back, with its own date. A
survey that did not run every board test, or left more than 128 KiB of the memory
untested, changes nothing either way. Surveys are put in order by when they were
taken, so one filed late does not outvote a newer one. **Verified** is read from the
surveys themselves, so deleting a survey takes away what it said, and changing a
survey's answer for its motherboard moves what it said to the board given.

A verified board has the [blue check](#the-blue-check), and so has a computer it is
fitted in. On the board's page, **Details** says when it was verified and with what
(`2026-11-25, with TINYDIAG 0.14.0`), and links to the survey for somebody signed in.
On a computer showing its board's check, it says which board too (`Its motherboard,
RH-XQZ7: 2026-11-20, with TINYDIAG 0.14.0`). The board's history says when a survey
verifies it, and when a survey takes that away ([in the history](#in-the-history)).
The computer's says nothing of the board's check, which is the board's.

**A verified board is Working.** A survey that verifies a board marks it **Working**
when its condition is below that: blank, **Untested**, **Partially working**,
**Faulty** or **For parts/repair**. A board recorded as **Faulty**, repaired, and
verified, is **Working** without anybody saying so twice, and so is one with a word
typed outside the list (`RAM fault`). **Restored** says more than **Working** does,
and is left as it is.

- **Every survey that verifies it does it**, not only the first: a board already
  verified that somebody has since marked **Faulty** is marked **Working** again by
  the next survey that passes it. A survey filed late, older than the newest that
  decided, verifies nothing and marks nothing.
- **It is the board's alone**, or the machine's where its board is part of its own
  record (an IBM 5150). The computer a verified board is fitted in keeps its own
  rule ([working, from the tests](#working-from-the-tests)), because a machine whose
  floppy drive failed is not working because its board is. A machine whose board is
  part of its own record is marked by either rule.
- **Giving a survey's motherboard later**, on the survey's page, marks the board given
  where the survey verifies it, as answering at the machine would have.
- **Nothing takes it back.** A later survey that fails the board takes **Verified**
  away and leaves the condition, since a survey never writes **Faulty**, and deleting
  a survey leaves it too.
- **The board's history says so**: `Marked Working.` at the end of its line, or
  `Marked Working in a survey of RH-F792.` where it was verified already. Where the
  condition it raised was one somebody chose, the line ends with what that was:
  `It was Faulty.`

Boards already verified when this arrived were marked the same way as the register
was upgraded, without a line in their histories.

### A part its own test shows working

Some of a survey's tests are of one part, and the survey knows which part that is:
the one given for it at the machine, or on the survey's page, or for the floppy
controller the one fitted in the machine. Where that part's own
test passes, it is marked **Working** over any condition below that, as a [verified
board](#verified-from-the-boards-tests) is. It has the [blue check](#the-blue-check)
too, whatever its condition, until a newer survey fails that test.

| The part | What shows it working |
|---|---|
| The video card | the video memory test |
| The network card | the survey itself, which reached the register through it |
| The card with the serial and parallel ports | the serial test where the survey found a serial port, the parallel test where it found a parallel port, and the floppy test where the card's **Ports** lists a floppy controller |
| The floppy controller fitted in the machine, where no card given for the ports has one | the floppy test, where it is the only part fitted in the machine whose **Ports** lists a floppy controller |
| Floppy drive A: | the floppy test, where it read every track of the disk in A: (`80 cyl x 2 sides, write ok, 300.1 rpm`) |
| Floppy drive B: | the floppy test run with `/WRITEB`, where it wrote every track of the scratch disk in B: (`, B: ok`) |
| A memory card given under **Anything else** | both memory tests, with all the memory the PC counts tested |

- **Only a part of its own.** Video, a network card or ports built into the
  motherboard are the board's, and the board goes by its own tests
  ([verified](#verified-from-the-boards-tests)). Nothing left out is marked.
- **Every test of it must pass.** One that failed fails the part. One that was
  skipped or not run says nothing either way, and so does a floppy test with no
  floppy drive to test, since the card's controller was not tried. A card given for
  two things (a Hercules card given for the video and for its parallel port) needs
  both to pass.
- **The network card** needs no test. The report reached the register through it,
  so it sent and received. A bench card is marked as a fitted card is.
- **A floppy controller of its own** (an IBM PC's or an XT's floppy card) is found
  by no question at the machine, and the survey only asks whether it is still there.
  The floppy test is the card's where it is the one part fitted in the machine whose
  **Ports** lists a floppy controller. A motherboard that lists one too, or a second
  card, makes it nobody's, since the survey cannot tell which controller answered.
  Where the card the ports were given as lists one, the test is that card's. Any pass
  counts, with no disk in A: too, and any failure fails it, since a failure on A: can
  be the controller's.
- **A floppy drive** counts only where the test reached it. With no disk in A:, the
  floppy test passes on the controller alone (`IRQ6 ok; no disk in A: to read`),
  which says nothing of the drive. A failure on A: (its boot sector, a track, its
  speed or the write) is the drive's. A controller that did not answer (`no IRQ6
  after controller reset`) says nothing of either drive. B: is tested only with
  `/WRITEB`, which writes over the disk in it.
- **A memory card** is shown working by the memory tests, which test all the memory
  the PC counts, the card's among it wherever it sits. Both must pass, and no more
  than 128K of the memory above 1 MiB may go untested, as for a verified board: a
  286 or later surveyed without HIMEM.SYS has had none of it tested. A memory test
  that fails fails the card, since the survey cannot say whose memory failed. A card
  given for the expanded memory the survey found is not marked, since no test
  reaches expanded memory. Memory the PC does not count (a card whose switches it is
  set below) is not tested at all, and the survey cannot tell: giving the card at the
  machine is taken to say it is in use.
- **Over any condition but Restored**, as a verified board is: blank,
  **Untested**, **Partially working**, **Faulty**, **For parts/repair**, and a word
  typed outside the list. **Restored** says more than Working and is left. Every survey that passes the part raises it again, so a **Faulty**
  written by hand stands until the next survey that passes it. The part's history
  says what the condition was.
- **The newest survey decides**, by when it was taken. A survey filed late, older
  than one that failed the part, marks nothing.
- **A failure never writes Faulty.** A later survey whose test of the part fails
  leaves its condition as it is, and takes its check away. Where the part is
  recorded as **Working** or **Restored**, the survey's page points the failure out.
- **Giving a part on the survey's page** (its tag, **New part** or **Add to
  bench**) marks it where its test passed, as answering at the machine would have.
  Giving another part in its place moves the check to the part given.
- **Deleting a survey** leaves the condition, as it leaves everything else it
  filled in, and takes away the check it gave.
- **Every other part** (hard disks, CD drives, sound cards, cards known by their ROM
  or on the PCI bus, a monitor, and anything but memory given at the machine) has no
  test of its own in a survey. It is never marked, and never has the check.

The part's history says so, dated with the survey: `Marked Working in a survey of
RH-F792: its video memory test passed.`, or `Marked Working in a survey of RH-F792:
the survey came through it.` for a network card. Where it raised a condition somebody
chose, the line ends with what that was: `It was Faulty.` The machine's line names the
parts it marked (`Marked RH-K7Q2 Working.`), and so does the receipt at the machine.
A part already **Working** or **Restored** is not marked, so where the survey gives it
the check its line says that instead: `Verified in a survey of RH-F792: its video
memory test passed.` Where a survey takes the check away, the line says why: `No
longer verified: its video memory test failed in a survey of RH-F792.`

Parts that the surveys already taken showed working were marked the same way as the
register was upgraded, without a line in their histories.

### The blue check

Whatever a survey's tests have shown working has a blue check beside its name: by the
title of its page, in the gallery (on its card and in the table), on **Every item**, in
a machine's list of parts and on a catalogue model's page. The check says Verified to a
screen reader, and when the pointer rests on it. It is on:

- **a motherboard** whose own tests passed ([verified, from the board's
  tests](#verified-from-the-boards-tests)), or a machine whose board is part of its
  own record (an IBM 5150);
- **a computer** whose every test passed ([working, from the
  tests](#working-from-the-tests)), and a computer with a verified motherboard fitted
  in it, for as long as that board is in it and verified;
- **a part whose own test passed** ([a part its own test shows
  working](#a-part-its-own-test-shows-working)): the video card, the network card the
  survey came through, the card with the ports, a floppy drive and a memory card.

Nothing a survey has not tested has one. A hard disk, a CD drive, a sound card, a card
known by its ROM or on the PCI bus, a monitor and anything but memory given at the
machine are found and named, but never tested, so none of them ever has the check.

Each goes by the newest survey that decided about it, by when it was taken, so a
survey filed late does not outvote a newer one. A survey that fails it takes the check
away and leaves its condition as it is (a survey never writes **Faulty**), and the next
survey that passes it gives the check back, with its own date. A survey that skipped
one of its tests, or never ran them, changes nothing either way. The check is read
from the surveys themselves, so deleting a survey takes away what it said, and giving
another answer for something on a survey's page moves what the survey said to the
thing given.

The check is not the condition. Something marked **Faulty** by hand since its last
survey keeps its check until a survey fails it, and something recorded **Working**
that no survey has tested has none.

On its page, **Details** says when it was verified and with what (`2026-12-10, with
TINYDIAG 0.14.0`), and links to the survey for somebody signed in. A computer shows
its own check there where it has one, and otherwise its motherboard's, naming the
board (`Its motherboard, RH-XQZ7: 2026-11-20, with TINYDIAG 0.14.0`). The history
says when a survey gives the check and when one takes it away ([in the
history](#in-the-history)).

When the check came to computers and parts, it was worked out from the surveys already
taken, without a line in any history.

### ROMs

A survey can send copies of the machine's ROMs: the BIOS, and each option ROM
(a video card's, a disk controller's, a network card's boot ROM). Each is kept
as a [file](#11-files), with a note saying what it is (`BIOS, Award 4.51PG
08/22/96`, `option ROM at C800`), linked to what it belongs to: the BIOS to the
machine or its motherboard, and a card's ROM to the card, or to the machine if
the card is part of it. The ROM of something left out is not kept. A network
card's boot ROM goes with the card wherever the survey can tell which ROM that
is, so a bench card's boot ROM is the bench card's in every machine. Where the
survey program cannot tell (netboot's ROM says neither that it is a network
card's nor whose), the register reads the ROM's text, and one ROM that says it
starts a machine from the network is the card's.

The BIOS is the ROM that runs to the top of the first megabyte, wherever it
starts. On an XT that is F000. A later board's BIOS is bigger, and starts lower
(E000, or E800).

- **The same ROM is one file.** One read again, from this machine or from
  another of the same model, is the file already kept, linked to one more
  thing. A copy of a ROM holds more than the ROM, so a copy that differs from
  a kept one only in bytes that are not ROM is that ROM read again: what the
  bus floated where nothing is fitted below the BIOS (a 5150's empty sockets),
  and what a BIOS run from shadow RAM wrote into its own copy as it started (a
  few hundred bytes at most).
- **A ROM burnt again is a file of its own**: a disk table patched and its
  checksum put right, or another revision of the chip. A ROM as it was burnt
  sums to zero and a copy something has written into does not, which is how the
  two are told apart.
- **A copy read again is not lost.** The survey's page says, beside the ROM,
  that it is the file read again and how many bytes its copy differs in, and
  **This copy as it was read** hands over that survey's copy byte for byte.
- **They start private**, whatever **New files are public** says. A BIOS is
  somebody's copyright, and publishing one should be a decision.
- **The text in each ROM is on the survey's page**: copyright lines, version
  strings, the identification string an AMI or Award BIOS carries (which names
  its chipset and its board's maker), and the name a video card's ROM gives its
  chip. The BIOS's maker, version and date are read from it, and so are the maker
  and the name of a card made from its ROM ([who made it, from its
  BIOS](#who-made-it-from-its-bios)). The same text is on each ROM's own page as a
  file, for whoever may see the file ([the text in a ROM](#the-text-in-a-rom)).

A BIOS date is written as the BIOS writes it, month first (`10/27/82`), because
that is how it is known and looked up.

### The Surveys page

**☰ → Surveys**, or `/surveys`. Anybody signed in can read it, and an
administrator can act on it.

**Waiting** comes first: the surveys that need you. Under it is every survey,
newest first, with its machine, when it was taken and how its tests went.

A survey waits for one of two things:

- **A machine.** Nothing has been done, because it is not certain which machine
  this is. Type a tag and press **File**, and it is filed there as if the tag
  had been typed at the machine; where that would move a part out of another
  machine, the page says so first. **New computer** opens the form for a new
  machine with what the survey found already in it. Saving makes the machine
  and files the survey against it. **New motherboard** does the same for a
  bare board, with the form for a new part set to a motherboard.
- **An answer.** Everything else is done, and something found is waiting for
  the answer nobody gave at the machine. Its line offers the answers that fit:
  a box for a part's tag with **Link**, **New part**, **Add to bench** for a
  hard disk, a drive or a network card, **On the motherboard** (for a drive,
  **Part of the machine**) and **Leave out**.

A survey's page shows:

- when it was taken, through which agent, and through which bench card if any;
- the machine, and how it was found;
- the machine's memory, with the two figures it was worked out from ([the memory
  total](#part-of-the-machine));
- the machine's TopBench score, where the survey program ran TopBench;
- each test and its result, with what a failed one found;
- how the board's tests went, and which motherboard they were of
  ([verified](#verified-from-the-boards-tests));
- everything it found, and the answer each was given;
- what it filled in, on the machine and on the parts in it, what it changed that
  was recorded (a TopBench score, or a memory total it corrected), and what it read
  that differs from the record;
- what the register expected to find and did not;
- the ROMs, and the text in them;
- the report itself, as the program wrote it.

An answer can be changed there afterwards. A disk left out can be made a part,
and the next survey follows the new answer.

It also shows the machine's own date and time beside the real ones. A machine
whose clock thinks it is 1980 has a flat battery, and this is the quickest way
to find one.

**Delete** removes a survey and its report. What it filled in or corrected stays, since that
is the record now, and so do its ROM files and the serial numbers it recorded.

**Seen**, the page's second list, is every serial number and Ethernet address a
survey has sent: what each belongs to (a part, a machine) or that it was left
out, and where and when it was last seen. Each opens the last survey that read
it.

### In the history

Each survey writes one line on the machine's history, marked *survey* and dated
when it was taken (by the agent's clock, since a machine's own is often wrong):

- `Surveyed: every test passed. Filled in CPU, TopBench score, memory and operating system.`
- `Surveyed: every test passed. Corrected memory from 639 KiB to 16 MiB.`
- `Surveyed: every test passed. Updated TopBench score from 1049 to 1083.`
- `Surveyed: every test passed. Filled in RH-K7Q2's capacity and geometry.`
- `Surveyed: 2 of 17 tests failed (RAM, floppy).`
- `Surveyed: 14 of 17 tests passed, 3 skipped.`
- `Surveyed: every test passed, 48 passes over 12 hours.`
- `Surveyed: every test passed. Verified.`
- `Surveyed: 1 of 17 tests failed (floppy). Marked Working. Verified.`
- `Surveyed: every test passed. Marked Working. Marked RH-K7Q2 Working too.`
- `Surveyed: every test passed. Marked Working (it was Faulty).`
- `Surveyed: 1 of 17 tests failed (floppy). Marked RH-K7Q2 and RH-0QX4 Working.`

**Verified** at the end of a line means the survey verified what it was filed against
(a board surveyed on its own, or a machine whose board is part of its own record), and
**No longer verified** that its board tests failed and took that away. A motherboard
fitted in a machine has a line of its own when either happens to it, dated with the
survey: `Verified in a survey of RH-F792.`, or
`No longer verified: a survey of RH-F792 failed (RAM).` Where the survey marked it
**Working** as well, its line says so: `Verified in a survey of RH-F792. Marked
Working.`, or `Marked Working in a survey of RH-F792.` for a board that was verified
already ([a verified board is Working](#verified-from-the-boards-tests)).

A computer's own [check](#the-blue-check) needs no words of its own: `every test
passed` is what gives it, and a line naming a failed test is what takes it away.

A part the survey filled in has a line of its own in the same way, dated with the
survey: `Filled in capacity and geometry in a survey of RH-F792.` So has a part its
own test showed working: `Marked Working in a survey of RH-F792: its video memory
test passed.`, or `Verified in a survey of RH-F792: its video memory test passed.`
where it was **Working** already, and a part whose check a survey took away: `No
longer verified: its video memory test failed in a survey of RH-F792.` ([a part its
own test shows working](#a-part-its-own-test-shows-working)).

"Every test passed" means every test that applies to the machine, and the
counts are of those: a clock test on an XT is no test at all, so it is not
counted. A skipped test has not been run, so a survey with one never says every
test passed.

A visitor sees it, as they see the rest of the history, and it says nothing a
visitor is not shown: no serial number, no address, nowhere anything is kept.
For somebody signed in it links to the survey's page. A part a survey adds or
moves gets the lines any part would, and an Ethernet address is never written
into any of them.

### Who sees what

- **Surveys**, their reports, the **Seen** list and the text in the ROMs are for
  people signed in.
- **Ethernet addresses** are shown only to people signed in, and only their
  searches find them. An address is what a network knows a machine by, and a
  visitor has no use for one.
- **A hard disk's serial number**, once the disk is a part, is its **Serial
  number**, which is public and searchable like every serial number in the
  register. One that belongs to nothing is on **Seen** alone.
- **ROM files** start private.
- **The history line** is public, and says nothing that is not.
- **Verified** is public, as **Condition** is: the blue check, when the survey was
  taken, and the program that ran the tests. The survey it links to is for people
  signed in.

### What a survey never does

It never changes something already recorded, with two exceptions: the TopBench
score, which is always the newest survey's, and a memory total an older survey wrote
short, from the conventional memory alone ([part of the
machine](#part-of-the-machine)). It never makes anything nobody
asked for: a new machine or part comes only from **N** or **B** at the machine,
or from **New computer**, **New motherboard** or **New part** on its page. It never moves the machine it is
surveying or anything kept directly on a bench, and never takes a part out of another
machine. It never writes a condition other than **Working**, and changes one
somebody chose only to mark **Working** a board it verifies or a part its own test
shows working. It never publishes or deletes anything.

### What a report says

This is for whoever writes a survey program. A report is plain text, and may
say anything at all to the person reading it. The register reads its `[RHDB]`
section: a line `[RHDB]`, then one `KEY=VALUE` to a line. A file with several
reports in it, one after another, is several surveys, and a key the register
does not know is ignored, so a program is free to say more than this.

| Key | Says |
|---|---|
| `TAG` | the machine's tag as typed at the machine, `NEW` (**N**), `NEW BOARD` (**B**), or empty |
| `TOOL`, `VERSION` | the program, and which version of it |
| `DATE`, `TIME` | the machine's own clock |
| `RESULT` | `PASS`, `FAIL` or `ABORTED` |
| `TEST_<name>`, `DETAIL_<name>` | each test's result (`PASS`, `FAIL`, `SKIP`, `NA` for one that does not apply, or `NOTRUN`), and what it found. A board is [verified](#verified-from-the-boards-tests) by `TICK`, `CPU`, `FPU`, `ROM`, `PIT`, `DMA`, `PIC`, `NMI`, `RTC`, `RAM` and `RAMSYS`, the video card is [shown working](#a-part-its-own-test-shows-working) by `VRAM`, the card with the ports by `COM`, `LPT` and `FDC`, a floppy drive by `FDC` as `DETAIL_FDC` tells it, and a memory card by `RAM` and `RAMSYS`, `DETAIL_RAM` says how much of the memory above 1 MiB the RAM test reached, as `15156K XMS`, and `DETAIL_RTC` whether a clock that failed had lost what its battery keeps (`battery flat`, `clock halted`, `oscillator off`, or the CMOS's power or checksum lost) |
| `MODE`, `PASSES`, `ELAPSED` | `ONCE` or `SOAK`, and for a soak how many passes in how long |
| `CPU`, `CPUVENDOR`, `CPUSIG`, `CPUKHZ`, `FPU` | the processor, its maker where it says, its CPUID signature (family, model and stepping, as four hex digits), its measured speed, and the maths coprocessor |
| `TOPBENCH` | the score TopBench gave the machine, a whole number, where the program ran TopBench |
| `RAMKB`, `EXTKB` | the conventional memory, and the memory above 1 MiB, in KiB |
| `EXTKB_FROM` | where `EXTKB` came from: `E801H` or `88H` (the BIOS's `INT 15h` calls), `CMOS`, or `XMS` (the XMS driver's free memory and the HMA, where the BIOS counted less or nothing) |
| `FLOPPY<n>` | a floppy drive as the BIOS has it: `360K`, `1.2M`, `720K`, `1.44M` or `2.88M` |
| `BIOSVENDOR`, `BIOSDATE` | the BIOS's maker and date |
| `SYSTEM_MAKER`, `SYSTEM_MODEL`, `SYSTEM_SERIAL` | what a later PC's BIOS says about the machine (SMBIOS), or for a new machine whose BIOS does not say, the make and model typed at the machine |
| `BOARD_MAKER`, `BOARD_MODEL`, `BOARD_SERIAL` | and what it says about the board, or for a new board whose BIOS does not say, the make and model typed at the machine |
| `DISK<n>_MODEL`, `DISK<n>_SERIAL`, `DISK<n>_KB`, `DISK<n>_CHS`, `DISK<n>_TYPE` | each drive: its name, serial number, capacity, geometry, and `ATA`, `ATAPI`, `CFA`, or `BIOS` for one seen only through the BIOS |
| `NIC_MAC`, `NIC_DRIVER`, `NIC_ROM` | the network card the survey ran through, its driver's name, and the segment of its boot ROM where the survey can tell |
| `VIDEO` | the video card, as the BIOS sees it: `MDA`, `HGC`, `HGCPLUS`, `INCOLOR`, `CGA`, `EGA`, `MCGA`, `VGA` or `PGA` |
| `VIDEO_CHIP` | a VGA chip that answered in its own registers, as its family and the ID it read (`TSENG 40`), on a VGA no card on the PCI bus speaks for |
| `COM<n>`, `LPT<n>` | each serial and parallel port, at its address, with a serial port's chip (`03F8 16550A`) and a parallel port's mode (`0378 ECP`, or `BIDIR`) where the program can tell |
| `SOUND`, `ADLIB`, `GUS`, `MPU` | a Sound Blaster's address and DSP version (`220 3.02`), an AdLib's address (`388`), a Gravis UltraSound's address and memory in KiB (`0240 1024`), and an MPU-401's address (`0330`) |
| `EMS_KB` | expanded memory, in KiB, through its card's driver |
| `PNP<n>`, `PNP<n>_ANSI`, `PNP<n>_IO` | a Plug and Play card's ID and serial number (`CTL0045 1A2B3C4D`), its own name, and the first address of each of its devices that is switched on (`0220 0330 0388`) |
| `PCI<n>` | a card on the PCI bus, as `vendor:device class` |
| `ROM<n>` | a ROM copied beside the report, as `segment size filename` |
| `OS` | the operating system on the first hard disk |
| `BOARD_ANSWER`, `DISK<n>_ANSWER`, `NIC_ANSWER`, `VIDEO_ANSWER`, `PCI<n>_ANSWER`, `ROM<n>_ANSWER`, `PORTS_ANSWER` | the answer given at the machine for that thing: a tag, `NEW`, `MACHINE`, `OUT`, or empty for later |
| `DISK<n>_MAKER`, `DISK<n>_MODEL`, `NIC_MAKER`, `VIDEO_MAKER`, `ROM<n>_MODEL` and so on | the make and model typed at the machine for a new part nobody could name. A disk with a model of its own is never asked, so `DISK<n>_MODEL` is the one or the other |

---

## 24. Housekeeping

### Derived values

Three things in the database are rendered caches, written from their source rows
on every change and never parsed back:

- `parts.specs` — the `Key: value | ...` string, over the typed spec tables
- `computers.installed_ram` / `installed_ram_kb` — over the memory tables
- `computers.variant` — over the catalogue identity tables

They drift only when something changes *underneath* them — most often when you
edit the machine catalogue (`api/app/machines.yaml`), whose words are read from
that file rather than from the record. Any item you edit fixes itself. To bring the whole database into step
in one pass:

```sh
docker compose exec api python -m app.resync
```

It prints what it would change before changing anything.

### Schema changes

Alembic manages the schema and the app runs `alembic upgrade head` on start, so
an upgrade needs no separate migration step. To make a schema change, edit
`api/app/models.py` and then:

```sh
docker compose exec api alembic revision --autogenerate -m "describe change"
docker compose exec api alembic upgrade head
```

The migrations are deliberately MariaDB-specific, and the test suite builds its
schema by running them from an empty database rather than from the models — so a
test run also proves the migrations reach head and match what the models say
(ADR-0008). There is no SQLite path.

### Backups

`tools/backup.sh` writes timestamped archives of the database, the photographs
and the files into `./backups`. Restore instructions are in the script's header
comment, and the whole subject is covered in [INSTALL.md](INSTALL.md#7-back-it-up).

### Tests

```sh
uv sync --project api --all-groups
uv run --project api pytest
uv run --project api ruff check .
uv run --project api ruff format --check .
```

The suite is in two halves: the pure functions where silent data corruption lives
(the specs string against the typed columns, drive parsing, memory arithmetic,
the quick-entry expanders), and the behaviour that has actually broken before
(typed columns taking form input, a menu keeping a value from outside its
vocabulary, links unlinking rather than dangling when their target is deleted,
derived strings never being written to directly). The drive cases are the real
notations this collection was recorded in, so a change that misreads them fails.

Both run in CI on every push and pull request.
