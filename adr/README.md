# Architecture Decision Records

Short records of decisions that shape the project — why we chose something, so a
future reader (or a returning maintainer) doesn't have to reverse-engineer it.

## Convention

- One file per decision: `NNNN-kebab-title.md`, numbered in order.
- Each record has: **Status** (Proposed | Accepted | Superseded by ADR-XXXX),
  **Date** (ISO), **Context** (the forces/constraints), **Decision** (stated
  plainly), **Consequences** (what it makes easy or hard, and when to revisit).
- **Supersede, don't rewrite.** If a decision changes, add a new ADR and mark the
  old one *Superseded by ADR-XXXX* — the history is the point.
- Keep them short. An ADR is a paragraph or two per section, not an essay.

## Index

- [0001](0001-record-architecture-decisions.md) — Record architecture decisions —
  *Accepted*
- [0002](0002-migrations-must-not-assume-specific-data.md) — Migrations must not
  assume specific data — *Accepted*
- [0003](0003-work-is-noted-at-check-in.md) — Work is noted at check-in —
  *Accepted* (privacy default amended by [0004](0004-work-projects-are-public.md))
- [0004](0004-work-projects-are-public.md) — Work projects are public by default —
  *Accepted*
- [0005](0005-the-tuneup-is-conservative-and-takes-one-step-back.md) — The photo
  tuneup is conservative, and takes exactly one step back — *Accepted*
- [0006](0006-files-are-linked-to-what-they-are-for.md) — Files are linked to what
  they are for, not named after it — *Superseded in part by
  [0028](0028-a-file-is-linked-to-the-things-it-is-for-by-their-ids.md)* (privacy
  default amended by [0009](0009-a-file-is-published-by-hand.md))
- [0007](0007-the-register-records-what-is-owned.md) — The register records what is
  owned, not what it is made of — *Accepted*
- [0008](0008-the-suite-runs-on-mariadb.md) — The suite runs on MariaDB, and builds
  its schema from the migrations — *Accepted*
- [0009](0009-a-file-is-published-by-hand.md) — A file is published by hand —
  *Accepted* (default amended by
  [0029](0029-an-upload-starts-public-where-the-owner-says.md))
- [0010](0010-the-published-api-shape-is-kept-in-the-repository.md) — The published
  API shape is kept in the repository — *Accepted*
- [0011](0011-the-register-is-a-product-other-people-run.md) — The register is a
  product other people run — *Accepted*
- [0012](0012-run-alongside-an-existing-reverse-proxy.md) — Run alongside an
  existing reverse proxy — *Proposed*
- [0013](0013-stay-server-rendered-polish-through-design.md) — Stay server-rendered;
  polish comes from design, not a SPA — *Proposed*
- [0014](0014-accessibility-is-a-tested-standard.md) — Accessibility is a tested
  standard, not a set of habits — *Proposed*
- [0015](0015-a-work-project-is-called-what-the-item-is-called.md) — A work project
  is called what the item is called — *Accepted* (amends
  [0003](0003-work-is-noted-at-check-in.md)'s naming clause)
- [0016](0016-one-project-to-a-thing.md) — One project to a thing, and a job may
  name the thing — *Accepted* (changes the shape
  [0003](0003-work-is-noted-at-check-in.md) and
  [0004](0004-work-projects-are-public.md) assume)
- [0017](0017-a-page-of-photographs-shares-a-montage-of-them.md) — A page of
  photographs shares a montage of them — *Accepted*
- [0018](0018-a-sale-flag-is-the-owners-alone.md) — A sale flag is the owner's
  alone — *Accepted*
- [0019](0019-running-open-is-supported-but-never-silent.md) — Running open is
  supported, but never silent — *Superseded* by [0032](0032-accounts-roles-and-a-site-to-hold-them.md)
- [0020](0020-a-model-link-names-a-maker-and-a-model.md) — A model link names a
  maker and a model, not only a catalogue key — *Superseded by
  [0028](0028-a-file-is-linked-to-the-things-it-is-for-by-their-ids.md)*
- [0021](0021-the-content-security-policy-is-the-apps-and-the-suite-holds-it.md) —
  The Content-Security-Policy is the app's, and the suite holds it — *Accepted*
  (amended by [0030](0030-a-pdf-is-read-in-the-browser.md) and
  [0033](0033-the-traffic-report-runs-in-a-sandbox-of-its-own.md), each for one
  response with a policy of its own)
- [0022](0022-no-style-attribute-and-the-rules-that-are-data-are-generated.md) —
  No style attribute, and the rules whose values are data are generated —
  *Accepted*
- [0023](0023-a-preference-is-not-configuration.md) — A preference is not
  configuration, and the environment still wins — *Accepted*
- [0024](0024-a-label-is-laid-out-once-and-drawn-twice.md) — A label is laid out
  once and drawn twice — *Accepted* (amended by
  [0037](0037-each-label-is-set-up-for-its-job-and-the-stock-decides-its-shape.md))
- [0025](0025-a-print-agent-asks-and-is-never-called.md) — A print agent asks, and
  is never called — *Accepted*
- [0026](0026-the-print-button-is-a-link-until-a-device-says-otherwise.md) — The
  print button is a link until a device says otherwise — *Accepted* (amended by
  [0037](0037-each-label-is-set-up-for-its-job-and-the-stock-decides-its-shape.md))
- [0027](0027-a-remembered-vocabulary-is-deleted-when-it-is-turned-off.md) — A
  remembered vocabulary is deleted when it is turned off — *Superseded* by
  [0034](0034-a-location-is-a-record-in-the-register.md)
- [0028](0028-a-file-is-linked-to-the-things-it-is-for-by-their-ids.md) — A file is
  linked to the things it is for, by their asset ids — *Accepted* (supersedes
  [0020](0020-a-model-link-names-a-maker-and-a-model.md) and the model link and
  tags of [0006](0006-files-are-linked-to-what-they-are-for.md))
- [0029](0029-an-upload-starts-public-where-the-owner-says.md) — An upload starts
  public where the owner says so — *Accepted* (amends
  [0009](0009-a-file-is-published-by-hand.md)'s default)
- [0030](0030-a-pdf-is-read-in-the-browser.md) — A PDF is read in the browser, and
  everything else is still a download — *Accepted* (amends
  [0021](0021-the-content-security-policy-is-the-apps-and-the-suite-holds-it.md);
  amended by [0035](0035-a-text-file-is-read-as-a-page-of-the-register.md))
- [0031](0031-the-look-is-a-design-system-and-its-values-are-data.md) — The look is
  a design system, and its values are data — *Accepted*
- [0032](0032-accounts-roles-and-a-site-to-hold-them.md) — Accounts, roles, and a
  site to hold them — *Accepted* (supersedes
  [0019](0019-running-open-is-supported-but-never-silent.md))
- [0033](0033-the-traffic-report-runs-in-a-sandbox-of-its-own.md) — The traffic
  report runs in a sandbox of its own — *Accepted* (amends
  [0021](0021-the-content-security-policy-is-the-apps-and-the-suite-holds-it.md))
- [0034](0034-a-location-is-a-record-in-the-register.md) — A location is a record
  in the register — *Accepted* (supersedes
  [0027](0027-a-remembered-vocabulary-is-deleted-when-it-is-turned-off.md); amended
  by [0036](0036-where-a-thing-is-is-one-tree.md) and
  [0043](0043-a-survey-gives-everything-it-finds-one-of-three-answers.md))
- [0035](0035-a-text-file-is-read-as-a-page-of-the-register.md) — A text file is
  read as a page of the register — *Accepted* (amends
  [0030](0030-a-pdf-is-read-in-the-browser.md))
- [0036](0036-where-a-thing-is-is-one-tree.md) — Where a thing is, is one tree —
  *Accepted* (amends [0034](0034-a-location-is-a-record-in-the-register.md))
- [0037](0037-each-label-is-set-up-for-its-job-and-the-stock-decides-its-shape.md) — Each
  label is set up for its job, and the stock decides its shape — *Accepted* (amends
  [0024](0024-a-label-is-laid-out-once-and-drawn-twice.md) and
  [0026](0026-the-print-button-is-a-link-until-a-device-says-otherwise.md))
- [0038](0038-a-label-is-pictured-from-the-page-before-it-is-saved.md) — A label is
  pictured from the page before it is saved — *Accepted*
- [0039](0039-every-label-follows-its-list-and-makes-room-before-it-leaves-anything-off.md) —
  Every label follows its list, and makes room before it leaves anything off —
  *Accepted* (amends [0037](0037-each-label-is-set-up-for-its-job-and-the-stock-decides-its-shape.md))
- [0040](0040-a-barcode-takes-the-room-the-words-leave.md) — A barcode takes the room
  the words leave — *Accepted*
- [0041](0041-a-release-publishes-its-images.md) — A release publishes its images, and an
  installation pulls them — *Accepted*
- [0042](0042-a-file-row-carries-its-public-switch.md) — A file's row carries its
  Public switch, and nothing else — *Accepted* (amends
  [0028](0028-a-file-is-linked-to-the-things-it-is-for-by-their-ids.md))
- [0043](0043-a-survey-gives-everything-it-finds-one-of-three-answers.md) — A
  survey gives everything it finds one of three answers — *Accepted* (amends
  [0034](0034-a-location-is-a-record-in-the-register.md); amended by
  [0044](0044-a-survey-asks-the-make-and-model-of-what-nobody-can-name.md),
  [0045](0045-a-machine-with-no-motherboard-on-record-is-asked-about-one.md),
  [0046](0046-only-what-is-directly-on-a-bench-is-the-benchs.md),
  [0048](0048-a-survey-asks-about-every-drive-it-finds.md),
  [0049](0049-a-survey-offers-to-print-the-labels-of-what-it-makes.md),
  [0050](0050-a-survey-asks-about-what-it-could-not-see.md),
  [0051](0051-a-survey-asks-the-hardware-what-it-is.md),
  [0052](0052-a-survey-can-make-a-motherboard-on-its-own.md),
  [0054](0054-a-survey-corrects-a-memory-total-an-older-survey-wrote-short.md),
  [0055](0055-a-motherboard-whose-own-tests-pass-is-verified.md),
  [0057](0057-a-board-a-survey-verifies-is-marked-working.md),
  [0058](0058-a-surveys-topbench-score-is-the-machines.md),
  [0059](0059-a-survey-writes-what-a-part-says-about-itself.md),
  [0061](0061-a-part-its-own-test-shows-working-is-marked-working.md),
  [0064](0064-a-rom-read-again-is-the-file-already-kept.md) and
  [0065](0065-a-computer-whose-every-test-passed-is-marked-working.md))
- [0044](0044-a-survey-asks-the-make-and-model-of-what-nobody-can-name.md) — A
  survey asks the make and model of what nobody can name — *Accepted* (amends
  [0043](0043-a-survey-gives-everything-it-finds-one-of-three-answers.md); amended by
  [0047](0047-a-computer-makers-bios-names-the-board-and-the-machine.md))
- [0045](0045-a-machine-with-no-motherboard-on-record-is-asked-about-one.md) — A
  machine with no motherboard on record is asked about one — *Accepted* (amends
  [0043](0043-a-survey-gives-everything-it-finds-one-of-three-answers.md))
- [0046](0046-only-what-is-directly-on-a-bench-is-the-benchs.md) — Only what is
  directly on a bench is the bench's — *Accepted* (amends
  [0043](0043-a-survey-gives-everything-it-finds-one-of-three-answers.md))
- [0047](0047-a-computer-makers-bios-names-the-board-and-the-machine.md) — A
  computer maker's BIOS names the board and the machine — *Accepted* (amends
  [0044](0044-a-survey-asks-the-make-and-model-of-what-nobody-can-name.md))
- [0048](0048-a-survey-asks-about-every-drive-it-finds.md) — A survey asks about
  every drive it finds — *Accepted* (amends
  [0043](0043-a-survey-gives-everything-it-finds-one-of-three-answers.md))
- [0049](0049-a-survey-offers-to-print-the-labels-of-what-it-makes.md) — A survey
  offers to print the labels of what it makes — *Accepted* (amends
  [0043](0043-a-survey-gives-everything-it-finds-one-of-three-answers.md))
- [0050](0050-a-survey-asks-about-what-it-could-not-see.md) — A survey asks about
  what it could not see — *Accepted* (amends
  [0043](0043-a-survey-gives-everything-it-finds-one-of-three-answers.md))
- [0051](0051-a-survey-asks-the-hardware-what-it-is.md) — A survey asks the
  hardware what it is — *Accepted* (amends
  [0043](0043-a-survey-gives-everything-it-finds-one-of-three-answers.md) and
  [0050](0050-a-survey-asks-about-what-it-could-not-see.md); amended by
  [0059](0059-a-survey-writes-what-a-part-says-about-itself.md))
- [0052](0052-a-survey-can-make-a-motherboard-on-its-own.md) — A survey can make
  a motherboard on its own — *Accepted* (amends
  [0043](0043-a-survey-gives-everything-it-finds-one-of-three-answers.md) and
  [0045](0045-a-machine-with-no-motherboard-on-record-is-asked-about-one.md); amended
  by [0058](0058-a-surveys-topbench-score-is-the-machines.md))
- [0053](0053-search-engines-are-given-the-items-as-a-list.md) — Search engines
  are given the items as a list, and leave the shuffle alone — *Accepted*
- [0054](0054-a-survey-corrects-a-memory-total-an-older-survey-wrote-short.md) — A
  survey corrects a memory total an older survey wrote short — *Accepted* (amends
  [0043](0043-a-survey-gives-everything-it-finds-one-of-three-answers.md))
- [0055](0055-a-motherboard-whose-own-tests-pass-is-verified.md) — A motherboard
  whose own tests pass is verified — *Accepted* (amends
  [0043](0043-a-survey-gives-everything-it-finds-one-of-three-answers.md); amended by
  [0056](0056-verified-leaves-out-the-clocks-battery-and-is-a-blue-check.md),
  [0057](0057-a-board-a-survey-verifies-is-marked-working.md) and
  [0060](0060-verified-lets-128k-of-the-memory-go-untested.md))
- [0056](0056-verified-leaves-out-the-clocks-battery-and-is-a-blue-check.md) —
  Verified leaves out the clock's battery, and is a blue check — *Accepted* (amends
  [0055](0055-a-motherboard-whose-own-tests-pass-is-verified.md); amended by
  [0062](0062-whatever-a-surveys-tests-show-working-has-the-blue-check.md))
- [0057](0057-a-board-a-survey-verifies-is-marked-working.md) — A board a survey
  verifies is marked Working — *Accepted* (amends
  [0043](0043-a-survey-gives-everything-it-finds-one-of-three-answers.md) and
  [0055](0055-a-motherboard-whose-own-tests-pass-is-verified.md); amended by
  [0065](0065-a-computer-whose-every-test-passed-is-marked-working.md))
- [0058](0058-a-surveys-topbench-score-is-the-machines.md) — A survey's TopBench
  score is the machine's — *Accepted* (amends
  [0043](0043-a-survey-gives-everything-it-finds-one-of-three-answers.md) and
  [0052](0052-a-survey-can-make-a-motherboard-on-its-own.md))
- [0059](0059-a-survey-writes-what-a-part-says-about-itself.md) — A survey writes
  what a part says about itself, in the form's own words — *Accepted* (amends
  [0043](0043-a-survey-gives-everything-it-finds-one-of-three-answers.md) and
  [0051](0051-a-survey-asks-the-hardware-what-it-is.md))
- [0060](0060-verified-lets-128k-of-the-memory-go-untested.md) — Verified lets
  128K of the memory above 1 MiB go untested — *Accepted* (amends
  [0055](0055-a-motherboard-whose-own-tests-pass-is-verified.md))
- [0061](0061-a-part-its-own-test-shows-working-is-marked-working.md) — A part its
  own test shows working is marked Working — *Accepted* (amends
  [0043](0043-a-survey-gives-everything-it-finds-one-of-three-answers.md); amended by
  [0062](0062-whatever-a-surveys-tests-show-working-has-the-blue-check.md),
  [0063](0063-the-floppy-test-is-the-machines-one-floppy-controllers.md) and
  [0065](0065-a-computer-whose-every-test-passed-is-marked-working.md))
- [0062](0062-whatever-a-surveys-tests-show-working-has-the-blue-check.md) —
  Whatever a survey's tests show working has the blue check — *Accepted* (amends
  [0056](0056-verified-leaves-out-the-clocks-battery-and-is-a-blue-check.md) and
  [0061](0061-a-part-its-own-test-shows-working-is-marked-working.md))
- [0063](0063-the-floppy-test-is-the-machines-one-floppy-controllers.md) — The
  floppy test is the machine's one floppy controller's — *Accepted* (amends
  [0061](0061-a-part-its-own-test-shows-working-is-marked-working.md))
- [0064](0064-a-rom-read-again-is-the-file-already-kept.md) — A ROM read again is
  the file already kept — *Accepted* (amends
  [0043](0043-a-survey-gives-everything-it-finds-one-of-three-answers.md))
- [0065](0065-a-computer-whose-every-test-passed-is-marked-working.md) — A
  computer whose every test passed is marked Working — *Accepted* (amends
  [0043](0043-a-survey-gives-everything-it-finds-one-of-three-answers.md),
  [0057](0057-a-board-a-survey-verifies-is-marked-working.md) and
  [0061](0061-a-part-its-own-test-shows-working-is-marked-working.md))
