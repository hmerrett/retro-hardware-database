"""ORM tables. One register of tags across computers, parts, locations and
projects (`register`, mapped as `Thing`), each kind's own table hanging off it, and
in it the one link that says where everything is: `inside_id`, what a thing is
directly inside (ADR-0036). Deleting a machine or a part deletes what is inside it;
deleting a location leaves what was in it inside nothing.

The column set began as a mirror of the flat-file system's CSV schema, where
everything was a string; quantities and dates are being given real types as the
data proves clean enough to convert."""

from datetime import date, datetime
from typing import TYPE_CHECKING

from sqlalchemy import (
    Boolean,
    Date,
    DateTime,
    ForeignKey,
    Integer,
    SmallInteger,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.dialects.mysql import MEDIUMTEXT
from sqlalchemy.orm import Mapped, MappedColumn, mapped_column

from .db import Base

if TYPE_CHECKING:
    # For the attributes filesdb hangs on a row of files, below: named for the type
    # checker, never imported at run time, since filesdb imports this module.
    from .filekinds import What
    from .filesdb import Chip, Linked


def _starting_tick() -> bool:
    """The Visible tick a new machine or part starts with: what Show locations says
    on the day it is made (ADR-0036). A default rather than something each form
    remembers to set, because a thing is made in half a dozen places -- the forms,
    the API, a duplicate, a board detached from its machine, an import -- and one
    that forgot would publish nothing, which is safe, but would be wrong about what
    the settings page promised. Imported when called, since settings reads this
    module."""
    from . import settings

    return settings.on("public_locations")


def _mapped(**args: str) -> dict[str, str]:
    """A kind's mapper arguments: which column says what a register row is, or which
    `what` a kind's rows carry. A call rather than a literal, so each class gets a
    dict of its own and nothing is shared between them to be changed by accident."""
    return dict(args)


class Thing(Base):
    """A tag in the register's one pool, and the one thing it is inside (ADR-0036).

    Every machine, part, location and project has a row here, and its own table
    hangs off it by `asset_id`: they are mapped as kinds of this, so a `Computer` is
    a row here and a row in `computers`, written and read together, and asking this
    table for a tag says what it is. The tag is the primary key, so the database
    refuses a second thing with a tag already taken -- the rule ids.py used to keep
    by asking four tables in turn -- and a deleted thing leaves its row behind as
    `Gone`, so no tag is ever issued twice: a label outlives the record it was
    printed for, and must never open somebody else's.

    `inside_id` is where everything is. The location a machine is kept in, the one a
    loose part is kept in, the machine a card is fitted in, the card a drive is
    mounted on, the location a box is in: one column, because they are one
    relation, and carrying the box carries everything in it by not touching any of
    it. Which kinds may hold which, and what a link means, is tree.py's; a path is
    read up these links when it is shown and never written down. SET NULL on delete
    is the belt to tree.py's brace: deleting a location leaves what was in it
    nowhere, and each of those things' histories says so before the row goes.

    `what` is which kind of thing a row is. Not `kind`, which a location already
    uses for building, box or bag.

    One trap. A flush inserts rows for classes that nothing relates to each other
    in the order of their names, and every kind is inserted under this class's
    name -- after ProjectTask, say, whose foreign key wants the project already
    there. So code that makes a thing and rows pointing at it in one go flushes the
    thing first, as making a part or a project does."""

    __tablename__ = "register"
    asset_id: Mapped[str] = mapped_column(String(16), primary_key=True)
    what: Mapped[str] = mapped_column(String(16), nullable=False)
    inside_id: Mapped[str | None] = mapped_column(
        String(16), ForeignKey("register.asset_id", ondelete="SET NULL"), index=True
    )

    __mapper_args__ = _mapped(polymorphic_on="what")


class Gone(Thing):
    """A tag whose thing was deleted, kept so that it is never issued again. It
    answers nothing: /items/<tag> finds no page, and nothing is inside it."""

    __mapper_args__ = _mapped(polymorphic_identity="deleted")


def _register_fk() -> MappedColumn[str]:
    """A kind's own `asset_id`: its primary key, and its row in the register."""
    return mapped_column(String(16), ForeignKey("register.asset_id"), primary_key=True)


def _part_fk() -> MappedColumn[str]:
    """part_id column referencing a part, cascading on delete."""
    return mapped_column(
        String(16), ForeignKey("parts.asset_id", ondelete="CASCADE"), primary_key=True
    )


def _part_fk_indexed() -> MappedColumn[str]:
    return mapped_column(
        String(16), ForeignKey("parts.asset_id", ondelete="CASCADE"), index=True, nullable=False
    )


class Computer(Thing):
    __tablename__ = "computers"
    asset_id: Mapped[str] = _register_fk()
    name: Mapped[str | None] = mapped_column(String(255), default="")
    manufacturer: Mapped[str | None] = mapped_column(String(255), default="")
    model: Mapped[str | None] = mapped_column(String(255), default="")
    year: Mapped[int | None] = mapped_column(SmallInteger)
    # What the maker stamped on this particular one, as against the model, which is
    # what it is one of. The only identity field that is never true of a second
    # object -- which is why a duplicate does not carry it across, and why it is
    # worth having: a machine can be looked up by the number on its own back, and a
    # warranty date, a factory or a production run can be read off it later by
    # somebody who knows how.
    # Not nullable: "" is the one spelling of a number nobody has written down, so
    # the column cannot hold the second one the API used to choke on (0034).
    serial: Mapped[str] = mapped_column(String(64), nullable=False, default="", server_default="")
    chassis: Mapped[str | None] = mapped_column(String(64), default="")
    os: Mapped[str | None] = mapped_column(String(255), default="")
    cpu: Mapped[str | None] = mapped_column(String(255), default="")
    # What this machine scores in TopBench, the DOS benchmark that puts a PC in
    # order against a table of known ones. It sits beside the CPU because that is
    # mostly what decides it, and it is the one measured number in a record that
    # otherwise says only what a machine was built as -- two 486DX2-66s with the
    # same score are the same machine, and the one that scores half is telling you
    # something (a cache disabled, a turbo button, a chipset set up wrong).
    #
    # Only an x86 machine has one: TopBench is a DOS program and there is no score
    # to be had for a Spectrum. NULL is a machine it has not been run on, which is
    # most of them, and no number is inferred from the CPU -- running it is the
    # whole point.
    topbench: Mapped[int | None] = mapped_column(Integer)
    installed_ram: Mapped[str | None] = mapped_column(String(255), default="")
    installed_ram_kb: Mapped[int | None] = mapped_column(Integer)
    installed_ram_note: Mapped[str] = mapped_column(
        String(255), nullable=False, default="", server_default=""
    )
    # The rendered cache of the catalogue rows, in the same relation to
    # asset_variant / asset_chip as installed_ram is to the memory tables:
    # written from them on every change, read by the page, the label, the search
    # index and the wire format, and never parsed back (see machinedb).
    variant: Mapped[str] = mapped_column(Text, nullable=False, default="", server_default="")
    drives: Mapped[str | None] = mapped_column(Text, default="")
    drives_note: Mapped[str] = mapped_column(
        String(255), nullable=False, default="", server_default=""
    )
    condition: Mapped[str | None] = mapped_column(String(64), default="")
    source: Mapped[str | None] = mapped_column(String(255), default="")
    acquired_date: Mapped[date | None] = mapped_column(Date)
    # Whether a visitor is told where this one is kept: the Visible tick beside its
    # Location (ADR-0036). Where it is kept is `inside_id`, on the register. The tick
    # starts as Show locations says and is this machine's own answer after that, so
    # turning the switch later publishes nothing already in the register. A part
    # fitted in it reads this tick rather than its own (tree.governor), because the
    # machine's is the one that says whether anybody may know which shelf it is on.
    location_public: Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=_starting_tick, server_default="0"
    )
    image: Mapped[str | None] = mapped_column(String(255), default="")
    url: Mapped[str | None] = mapped_column(Text, default="")
    summary: Mapped[str | None] = mapped_column(Text, default="")
    notes: Mapped[str | None] = mapped_column(Text, default="")
    disposed: Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=False, server_default="0"
    )
    disposed_at: Mapped[date | None] = mapped_column(Date)
    disposed_note: Mapped[str] = mapped_column(Text, nullable=False, default="", server_default="")
    # Might go: the step before disposal, and the owner's alone (ADR-0018). Kept off
    # a visitor's page, out of their search (common.OWNER_ONLY) and out of the API.
    for_sale: Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=False, server_default="0"
    )

    __mapper_args__ = _mapped(polymorphic_identity="computer")


class Part(Thing):
    __tablename__ = "parts"
    asset_id: Mapped[str] = _register_fk()
    type: Mapped[str | None] = mapped_column(String(32), default="")
    manufacturer: Mapped[str | None] = mapped_column(String(255), default="")
    model: Mapped[str | None] = mapped_column(String(255), default="")
    name: Mapped[str | None] = mapped_column(String(255), default="")
    year: Mapped[int | None] = mapped_column(SmallInteger)
    # The number on this one, for the reason a machine has one (see Computer.serial).
    # A part is where it matters most often: two identical SIMMs are told apart by
    # nothing else, and a drive's own label is the only place its date code lives.
    serial: Mapped[str] = mapped_column(String(64), nullable=False, default="", server_default="")
    specs: Mapped[str | None] = mapped_column(Text, default="")
    # The rendered cache of the catalogue rows, in exactly the relation to
    # asset_variant / asset_chip that computers.variant is: written from them on
    # every change and never parsed back. Only a board ever has one -- a catalogue
    # identity is something a machine or the board out of one can answer to, and a
    # SIMM cannot -- so on every other part this stays the empty string it starts as.
    variant: Mapped[str] = mapped_column(Text, nullable=False, default="", server_default="")
    condition: Mapped[str | None] = mapped_column(String(64), default="")
    source: Mapped[str | None] = mapped_column(String(255), default="")
    acquired_date: Mapped[date | None] = mapped_column(Date)
    # See Computer.location_public. Read only while the part is kept somewhere of its
    # own: fitted in something, it is wherever that is, and told or not as the
    # outermost thing it is in says.
    location_public: Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=_starting_tick, server_default="0"
    )
    image: Mapped[str | None] = mapped_column(String(255), default="")
    url: Mapped[str | None] = mapped_column(Text, default="")
    summary: Mapped[str | None] = mapped_column(Text, default="")
    notes: Mapped[str | None] = mapped_column(Text, default="")
    disposed: Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=False, server_default="0"
    )
    disposed_at: Mapped[date | None] = mapped_column(Date)
    disposed_note: Mapped[str] = mapped_column(Text, nullable=False, default="", server_default="")
    # See Computer.for_sale. The same flag on the other half of the register,
    # because a spare card is as likely to be the thing going as a whole machine.
    for_sale: Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=False, server_default="0"
    )
    # A network card's own address, as a survey reads it off the card (ADR-0043). The
    # owner's alone, like the sale flag: kept off a visitor's page, out of their search
    # (common.OWNER_ONLY), off the spec line and so off the label, and out of every
    # history line, because it is what a network knows a machine by.
    ethernet_address: Mapped[str] = mapped_column(
        String(17), nullable=False, default="", server_default=""
    )

    __mapper_args__ = _mapped(polymorphic_identity="part")
    disk_image: Mapped[str | None] = mapped_column(String(255), default="")


# --- normalised spec tables ------------------------------------------------
# One typed row per part for each type that has a fixed set of attributes, plus
# child tables for the genuinely list-shaped motherboard/io fields. These are the
# read path for structured spec data (filtering, faceting, form repopulation);
# parts.specs holds the rendered string for display and for the REST/MCP wire
# format, refreshed from these on every write (see specdb.write).
#
# Quantities are stored as numbers in a fixed small unit named by the column
# suffix (_kb, _khz, _ns, _rpm) so they sort and compare properly; specstruct
# renders them back to friendly units for display. A value that will not parse
# as a number is preserved verbatim as a PartAttribute rather than being lost.


class MotherboardSpec(Base):
    __tablename__ = "motherboard_spec"
    part_id: Mapped[str] = _part_fk()
    chipset: Mapped[str | None] = mapped_column(String(255))
    cpu_family: Mapped[str | None] = mapped_column(String(255))
    form_factor: Mapped[str | None] = mapped_column(String(64))
    onboard_ram: Mapped[str | None] = mapped_column(String(64))
    cache_kb: Mapped[int | None] = mapped_column(Integer)
    bios: Mapped[str | None] = mapped_column(String(255))
    onboard_video: Mapped[str | None] = mapped_column(String(255))


class CpuSpec(Base):
    __tablename__ = "cpu_spec"
    part_id: Mapped[str] = _part_fk()
    socket: Mapped[str | None] = mapped_column(String(64))
    # kHz, not MHz: the 8088's 4.77 MHz would not survive an integer MHz column.
    speed_khz: Mapped[int | None] = mapped_column(Integer)
    fsb_khz: Mapped[int | None] = mapped_column(Integer)
    cores: Mapped[int | None] = mapped_column(Integer)
    cache_kb: Mapped[int | None] = mapped_column(Integer)


class RamSpec(Base):
    __tablename__ = "ram_spec"
    part_id: Mapped[str] = _part_fk()
    ram_type: Mapped[str | None] = mapped_column(String(64))
    size_kb: Mapped[int | None] = mapped_column(Integer)
    # Module access time (70, 60, ...). SDRAM clock speeds belong in ram_type.
    speed_ns: Mapped[int | None] = mapped_column(Integer)


class VideoSpec(Base):
    __tablename__ = "video_spec"
    part_id: Mapped[str] = _part_fk()
    chip: Mapped[str | None] = mapped_column(String(255))
    interface: Mapped[str | None] = mapped_column(String(64))
    connector: Mapped[str | None] = mapped_column(String(255))
    memory_kb: Mapped[int | None] = mapped_column(Integer)
    video_type: Mapped[str | None] = mapped_column(String(64))


class SoundSpec(Base):
    __tablename__ = "sound_spec"
    part_id: Mapped[str] = _part_fk()
    chip: Mapped[str | None] = mapped_column(String(255))
    interface: Mapped[str | None] = mapped_column(String(64))
    fm: Mapped[str | None] = mapped_column(String(255))
    ports: Mapped[str | None] = mapped_column(String(255))


class NetworkSpec(Base):
    __tablename__ = "network_spec"
    part_id: Mapped[str] = _part_fk()
    chip: Mapped[str | None] = mapped_column(String(255))
    interface: Mapped[str | None] = mapped_column(String(64))
    connector: Mapped[str | None] = mapped_column(String(255))


class IoSpec(Base):
    __tablename__ = "io_spec"
    part_id: Mapped[str] = _part_fk()
    chip: Mapped[str | None] = mapped_column(String(255))
    interface: Mapped[str | None] = mapped_column(String(64))


class StorageSpec(Base):
    __tablename__ = "storage_spec"
    part_id: Mapped[str] = _part_fk()
    kind: Mapped[str | None] = mapped_column(String(64))
    interface: Mapped[str | None] = mapped_column(String(64))
    protocol: Mapped[str | None] = mapped_column(String(64))
    capacity_kb: Mapped[int | None] = mapped_column(Integer)
    chs_c: Mapped[int | None] = mapped_column(Integer)
    chs_h: Mapped[int | None] = mapped_column(Integer)
    chs_s: Mapped[int | None] = mapped_column(Integer)
    media: Mapped[str | None] = mapped_column(String(255))
    speed_rpm: Mapped[int | None] = mapped_column(Integer)
    # The other sort of drive speed: the × rating of an optical drive, where 1× is
    # the 150 KB/s a CD player runs at. Its own column because 48× and 5400 rpm are
    # different quantities and one column could not sort or compare both; they
    # share the Speed spec key, and the unit written in the value says which is
    # meant (see specstruct.ALT_COLS).
    speed_x: Mapped[int | None] = mapped_column(Integer)
    role: Mapped[str | None] = mapped_column(String(255))
    # The same two things a machine's drive rows record about the same plastic (see
    # ComputerDrive), so a drive on the shelf and one fitted are described alike.
    colour: Mapped[str | None] = mapped_column(String(32))
    yellowing: Mapped[str | None] = mapped_column(String(32))


class DisplaySpec(Base):
    """A screen: a monitor, a fitted panel, the tube out of an all-in-one.

    Two fields describe the picture-making rather than one. `tech` is CRT or LCD or
    OLED, and `panel` is how that technology is arranged -- a shadow mask, an
    aperture grille, TN or IPS. A Trinitron is a CRT with a grille in it, and filing
    one under a single field would mean it stopped counting as a CRT; kept apart,
    "every CRT" and "every aperture grille" are both answerable.

    `picture` is what colour comes out. A green screen and an amber one are
    different things to own, so the phosphor is named rather than the absence of
    colour being noted.

    The two numbers are stored the way every other quantity here is -- as plain
    integers in a small unit, so they sort and compare in SQL, with specstruct
    rendering them back to the units a person writes. A screen size is in tenths of
    an inch because a 13.3" panel exists and a whole-inch column could not hold it;
    a dot pitch is in micrometres because 0.28 mm is not an integer and the pitch is
    what separates a good tube from a tired one.

    `resolution` is text, deliberately. A fixed panel has one native resolution and
    could be two numbers, but a multisync CRT does 640x480 through 1280x1024 and
    picking one of those to store would be inventing a fact: what goes here is what
    the monitor claims, in its own words.

    `refresh` and `sync` are text for the reason `interface` is: a screen answers
    them more than once. A refresh rate was a whole-Hz integer while it was the one
    highest figure, and stopped being able to be when a screen was allowed to say it
    does 50 Hz and 85 Hz both -- which is the answer that matters on hardware driven
    at television rates, and the answer an integer holding the highest would drop.

    The same goes for the line rate. A tube that locks to 15 kHz and to 31 kHz has two rates and nothing
    between them, while a multiscan quotes a range instead -- an Acorn AKF18 is
    15-38 kHz -- and a single kHz integer could hold neither. So the rates are
    stored as they are given, comma-separated or as the range the monitor claims,
    and "every 15 kHz monitor" is asked of the string.

    `colour` and `yellowing` are the same two the drive rows and storage parts hold,
    from entry.BEZEL_COLOURS and entry.YELLOWING. A monitor's front is the largest
    piece of beige plastic in most collections and it yellows like everything else,
    so it is described in the words the register already uses for plastic."""

    __tablename__ = "display_spec"
    part_id: Mapped[str] = _part_fk()
    tech: Mapped[str | None] = mapped_column(String(64))
    panel: Mapped[str | None] = mapped_column(String(64))
    screen_in_tenths: Mapped[int | None] = mapped_column(Integer)
    aspect: Mapped[str | None] = mapped_column(String(16))
    resolution: Mapped[str | None] = mapped_column(String(64))
    refresh: Mapped[str | None] = mapped_column(String(255))
    sync: Mapped[str | None] = mapped_column(String(255))
    dot_pitch_um: Mapped[int | None] = mapped_column(Integer)
    interface: Mapped[str | None] = mapped_column(String(255))
    picture: Mapped[str | None] = mapped_column(String(32))
    colour: Mapped[str | None] = mapped_column(String(32))
    yellowing: Mapped[str | None] = mapped_column(String(32))


class PartSlot(Base):
    __tablename__ = "part_slot"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    part_id: Mapped[str] = _part_fk_indexed()
    bus: Mapped[str | None] = mapped_column(String(64))
    count: Mapped[int | None] = mapped_column(Integer, default=1)


class PartRamSlot(Base):
    __tablename__ = "part_ram_slot"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    part_id: Mapped[str] = _part_fk_indexed()
    slot_type: Mapped[str | None] = mapped_column(String(64))
    count: Mapped[int | None] = mapped_column(Integer, default=1)


class PartPort(Base):
    __tablename__ = "part_port"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    part_id: Mapped[str] = _part_fk_indexed()
    port: Mapped[str | None] = mapped_column(String(64))
    count: Mapped[int | None] = mapped_column(Integer, default=1)


class PartAttribute(Base):
    __tablename__ = "part_attribute"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    part_id: Mapped[str] = _part_fk_indexed()
    akey: Mapped[str | None] = mapped_column(String(128), default="")
    avalue: Mapped[str | None] = mapped_column(Text, default="")


def _computer_fk() -> MappedColumn[str]:
    return mapped_column(
        String(16), ForeignKey("computers.asset_id", ondelete="CASCADE"), index=True, nullable=False
    )


class ComputerDrive(Base):
    """A removable-media drive fitted in a machine: floppy, Gotek, optical, or a
    card standing in for one. Mechanical hard disks and tape are parts with their
    own asset tag, not rows here.

    size and form_factor hold the standard labels a person writes ('1.44MB',
    '5.25"') rather than a byte count: these are media designations, not measured
    quantities, and 1.44MB is 1475 KB only by convention. media and speed are the
    same sort of label for the drive that has no capacity to state -- an optical
    drive is known by the discs it takes ('CD-RW') and the rating on its front
    ('48×'), from entry.OPTICAL_MEDIA and entry.OPTICAL_SPEEDS.

    colour is the shade the bezel was made in and yellowing is how far it has gone
    since, from entry.BEZEL_COLOURS and entry.YELLOWING -- two fields because they
    answer different questions, and either can be known without the other. Both
    hold a label rather than a hex value: what is recorded is which shade and which
    stage, so the swatch that stands for one is free to be adjusted without
    rewriting anyone's data."""

    __tablename__ = "computer_drive"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    computer_id: Mapped[str] = _computer_fk()
    count: Mapped[int | None] = mapped_column(Integer, default=1)
    kind: Mapped[str] = mapped_column(String(32), nullable=False, default="")
    form_factor: Mapped[str] = mapped_column(String(16), nullable=False, default="")
    size: Mapped[str] = mapped_column(String(32), nullable=False, default="")
    media: Mapped[str] = mapped_column(String(32), nullable=False, default="", server_default="")
    speed: Mapped[str] = mapped_column(String(16), nullable=False, default="", server_default="")
    model: Mapped[str] = mapped_column(String(255), nullable=False, default="")
    colour: Mapped[str] = mapped_column(String(32), nullable=False, default="")
    yellowing: Mapped[str] = mapped_column(String(32), nullable=False, default="")


class ComputerRamModule(Base):
    """How many of each SIMM/SIPP module type are fitted in a machine. `module` is
    the stable slug from entry.RAM_MODULES, never the display label -- the label
    is free to change without orphaning anyone's data."""

    __tablename__ = "computer_ram_module"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    computer_id: Mapped[str] = _computer_fk()
    module: Mapped[str] = mapped_column(String(32), nullable=False)
    count: Mapped[int | None] = mapped_column(Integer, default=1)


class ComputerRamChip(Base):
    """How many of each DRAM chip are fitted directly on the board, keyed by part
    number (4164, 41256, ...)."""

    __tablename__ = "computer_ram_chip"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    computer_id: Mapped[str] = _computer_fk()
    chip: Mapped[str] = mapped_column(String(32), nullable=False)
    count: Mapped[int | None] = mapped_column(Integer, default=1)


class AssetVariant(Base):
    """Which catalogue machine an asset is, and which of that model's documented
    variations. One row per asset, and only for one the catalogue names -- a PC or
    a custom build has none, which is why this is a table of its own rather than
    four more columns on `computers`.

    Keyed by a plain asset_id from the shared register, the way log_entry is, and
    for the same reason: what answers a catalogue question is a machine or the
    board out of one, and both give the same sort of answer. A sealed Spectrum is
    a Spectrum; a bare Amiga 500 board on a shelf is an Amiga 500 board, and can
    say so with the same words rather than in free text. Which of the two is
    holding the identity is already known from which table the asset_id is in.

    model_key is the stable slug from machines.FAMILIES and is the only part of the
    catalogue stored here; the model's name, year, CPU and chip lists are read from
    the catalogue every time, so correcting an entry there corrects everything
    filed under it. The other three hold what was picked or typed, verbatim: the
    lists in the catalogue name what was commonly made, not everything that
    exists, so a value from outside one is kept as it was given.

    issue is the board as its make marked it -- Sinclair's Issue 6A, Commodore's
    ASSY 250425, an Amiga's Rev 6A, a Mega Drive's VA6 -- and is asked of a board
    as readily as of a machine, since it is the board it was always about.

    style and region are asked only of a machine. A case or keyboard style and the
    market a machine was built for are facts about an assembled computer in a box:
    a board out of a rubber-key Spectrum is the same board as one out of a moulded
    one, and a PAL machine's board is not a PAL board. So a part leaves both blank
    rather than the two moving to a table of their own."""

    __tablename__ = "asset_variant"
    asset_id: Mapped[str] = mapped_column(String(16), primary_key=True)
    model_key: Mapped[str] = mapped_column(
        String(64), nullable=False, default="", server_default=""
    )
    issue: Mapped[str] = mapped_column(String(64), nullable=False, default="", server_default="")
    style: Mapped[str] = mapped_column(String(64), nullable=False, default="", server_default="")
    region: Mapped[str] = mapped_column(String(32), nullable=False, default="", server_default="")


class AssetChip(Base):
    """Which variant of a chip is in one of an asset's sockets: the ULA under the
    heatsink, the SID, the CRTC type, the Kickstart in the ROM socket.

    One row per socket, keyed by the catalogue's stable role slug ('ula', 'sid',
    'crtc') with the part number or version as it is marked on the chip. A socket
    the catalogue no longer lists still reads back, under the role's own name --
    what was seen on the board is not wrong for having gone out of the catalogue.

    These are not parts: a chip soldered to a board is not tagged, photographed or
    shelved separately, and giving each one an asset id would say the collection
    holds forty more objects than it does. The memory chips are the exception that
    proves the rule -- they are counted, not identified, and so have their own
    table (see ComputerRamChip).

    Where the chips are read off is where they are recorded: a sealed machine
    answers for its own sockets, and a board lifted out of one answers for them
    afterwards, which is the whole of what detaching a board moves."""

    __tablename__ = "asset_chip"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    asset_id: Mapped[str] = mapped_column(String(16), index=True, nullable=False)
    role: Mapped[str] = mapped_column(String(32), nullable=False)
    variant: Mapped[str] = mapped_column(String(64), nullable=False, default="", server_default="")
    # Whether it sits in a socket or is soldered to the board -- the difference
    # between a chip that can be swapped to test a fault and one that means
    # desoldering forty pins. NULL is a chip recorded before the question was asked;
    # nothing claims a chip is soldered because nobody has said otherwise.
    socketed: Mapped[bool | None] = mapped_column(Boolean, nullable=True)


class StoredFile(Base):
    """A file kept beside the register: a driver disk, a manual, a ROM dump, the
    utility that came with a card, a receipt.

    It belongs to no one asset and is not a column on one: a driver disk is as much
    about the fourth card of a model as about the first. What it is for is the list
    of asset ids in `file_asset`, made by hand, and nothing else (ADR-0028) -- there
    were tags and model links once, and 0044 folded both into that list. filesdb
    owns the links and the bytes on disk.

    `stored` is the name on disk, which is generated: what was uploaded is kept in
    `filename` for the download to be called by, and never used as a path."""

    __tablename__ = "files"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    stored: Mapped[str] = mapped_column(String(72), nullable=False, unique=True)
    filename: Mapped[str] = mapped_column(String(255), nullable=False)
    size: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    note: Mapped[str] = mapped_column(String(255), nullable=False, default="", server_default="")
    created_at: Mapped[datetime | None] = mapped_column(DateTime, index=True)
    # Whether a visitor may see this one at all.
    #
    # The other way up from projects.private, and on purpose. A project is a piece
    # of writing about the collection and is worth reading by default; an upload is
    # whatever came out of a drawer, and the drawer holds receipts with an address
    # on them as readily as it holds a driver disk. So nothing is published until
    # somebody says it is, and the tick that says so is the only thing standing
    # between a scanned invoice and the open web (ADR-0009).
    public: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False, server_default="0")
    # The SHA-256 of the bytes, kept for the ROMs a survey copies, so that one read again
    # -- from this machine, or another of the same model -- is the file already kept,
    # linked to one more thing (ADR-0043). Empty for an upload, which nothing matches.
    digest: Mapped[str] = mapped_column(
        String(64), nullable=False, default="", server_default="", index=True
    )

    # Not columns. filesdb.with_links hangs these on the rows of a page so that a
    # list of files costs two queries and not two per file, and the templates read
    # them back. Declared for the type checker alone: SQLAlchemy never sees this
    # block, so nothing here is mapped, stored or migrated, and a row that has not
    # been through with_links does not have them.
    if TYPE_CHECKING:
        assets: list[str]
        linked: list[Linked]
        chips: list[Chip]
        unlinked: bool
        what: What


class FileAsset(Base):
    """One thing a file is for, by its asset id: the card a driver drives, the
    machine a manual covers, the unit a receipt is for. A file has as many of these
    as it needs, and an item's page shows the files that name it (ADR-0028).

    `asset_id` is a plain column and not a foreign key, following ProjectAsset and
    for its reason: the register is two tables and what this names may be in
    either. Deleting the item takes the link with it and never the bytes -- a file
    left with no links is unlinked, which is a state the files page shows rather
    than a reason to delete anything."""

    __tablename__ = "file_asset"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    file_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("files.id", ondelete="CASCADE"), nullable=False, index=True
    )
    asset_id: Mapped[str] = mapped_column(String(16), nullable=False, index=True)
    __table_args__ = (UniqueConstraint("file_id", "asset_id", name="uq_file_asset_pair"),)


class LogEntry(Base):
    """A dated history entry for any asset (computer or part): automatic
    change records and free-text notes. asset_id is from the shared register, so
    it is a plain column rather than a foreign key to one table."""

    __tablename__ = "log_entry"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    asset_id: Mapped[str | None] = mapped_column(String(16), index=True)
    created_at: Mapped[datetime | None] = mapped_column(DateTime, index=True)
    kind: Mapped[str | None] = mapped_column(String(16), default="change")
    message: Mapped[str | None] = mapped_column(Text, default="")


class LogPhoto(Base):
    """A photograph hung on one history entry.

    The portrait on `computers.image` answers "which one is this?"; these answer
    "what happened to it?" -- the board before the recap, the crack in the case as
    it was found, the label under the lid that settled which revision it is. So
    they are not gallery photographs of the object and are never counted among
    them, and the entry's own message is their caption: a photograph of a repair
    with the repair written beside it needs nothing further said about it.

    Unlike log_entry's asset_id this is a real foreign key, because a log entry is
    a row in one table rather than an identity in the shared register, and the id
    here means nothing without it. The delete path still clears these by hand --
    it has to read `rel` before the rows go, since the files behind them cannot be
    rolled back.

    `rel` is the path under the images directory, and it lives in `log/` rather
    than in `computers/` or `parts/`. That is the whole of why this table can
    exist safely: those two folders are read by stem, so a photograph of a recap
    filed beside a part would be claimed as one of that part's gallery pictures
    and counted as its portrait.
    """

    __tablename__ = "log_photo"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    log_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("log_entry.id", ondelete="CASCADE"), nullable=False, index=True
    )
    rel: Mapped[str] = mapped_column(String(255), nullable=False)


# --- projects: the work, as against the things it is done to -----------------
# A machine is something owned and a project is something intended, and the two
# are described by different facts: a Spectrum has a board issue and a ULA, and
# "recap the +2A" has a state, a list of jobs and a pile of things on order. So
# these are tables of their own rather than more columns on `computers`.
#
# What they share is the register. A project takes an asset id from the same
# allocator the two asset tables draw from, which is what lets it keep a history
# without a line of new code: log_entry is keyed by a plain asset id precisely
# because no one table owns the register, and a project is now a third thing that
# id can mean.


class Project(Thing):
    """A piece of work: a repair, a build, a machine wanted and not yet found.

    It need own nothing. A project with no computers and no parts attached is the
    ordinary case at the start -- the idea comes before the hardware, and a plan to
    build a 486 exists for months before there is a 486 to point at. Which is why
    the assets are a table beside this one rather than columns in it, and why
    nothing here is required except the name.

    `status` is a slug from projects.STATUSES, not a label, for the reason
    ComputerRamModule.module is: the words on screen are free to be reworded
    without orphaning anybody's rows.

    Three dates, because they answer three questions and any of them can be
    unknown while the others are not. `started_at` is when work began, which is not
    when the project was thought of; `target_date` is when it is wanted by, which
    is a hope rather than a record; `finished_at` is when it was done, and is the
    only one that can be read off the history afterwards. A project can be finished
    without ever having been started -- the part turned up and it took an evening --
    and none of the three is inferred from another."""

    __tablename__ = "projects"
    asset_id: Mapped[str] = _register_fk()
    name: Mapped[str] = mapped_column(String(255), nullable=False, default="", server_default="")
    status: Mapped[str] = mapped_column(
        String(16), nullable=False, default="planned", server_default="planned"
    )
    summary: Mapped[str | None] = mapped_column(Text, default="")
    notes: Mapped[str | None] = mapped_column(Text, default="")
    started_at: Mapped[date | None] = mapped_column(Date)
    target_date: Mapped[date | None] = mapped_column(Date)
    finished_at: Mapped[date | None] = mapped_column(Date)
    # Whether this one is kept back from the public site.
    #
    # The register is a public catalogue with a login over the editing rather than
    # over the data, and a project is the one record here that can be either. What
    # is being built is worth reading about; what is wrong with a machine, in the
    # owner's own words, is not finished being decided and may never be. So it is a
    # property of the project rather than of the whole section, and a project can be
    # published later by clearing it.
    #
    # False by default, everywhere. The quick box used to set it true on the
    # argument that a line typed at a bench in five seconds has not been considered
    # for publication -- but the register is a public catalogue, what is wrong with
    # a machine is a good part of what is interesting about it, and that default was
    # undone by hand on nearly every project. So keeping one back is a decision now
    # rather than a starting point (ADR-0004); everything below is unchanged, and
    # is what a project that is meant to be unreadable still gets.
    #
    # This replaces the `project` / `project_note` pair that computers and parts
    # carried, which said the same thing about an item rather than about the work
    # (see migration 0031).
    private: Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=False, server_default="0"
    )

    __mapper_args__ = _mapped(polymorphic_identity="project")


class ProjectAsset(Base):
    """One computer or part that a project is about.

    `asset_id` is a plain column and not a foreign key, for the reason log_entry's
    is: it names something in the shared register, and the register is two tables.
    Which of them holds it is looked up, exactly as /items/<id> looks it up.

    `project_id` is a real foreign key, because a project is a row in one table and
    a membership means nothing without it -- the same split AssetVariant and
    LogPhoto make for the same reason.

    One project to a thing (ADR-0016), which is what the unique constraint on
    `asset_id` says. It was many-to-many, on the argument that the same PSU can be
    wanted by two projects -- but a thing being in two places at once is a question
    ("which of these is it actually on?") rather than an answer, and the work on a
    thing is the work on a thing whichever project it was raised from. A project
    still holds many things; it is only the other direction that is now one.

    Still a join table rather than a column on the item, because the register is
    two tables and this is the one place that is already handled: a column would
    have to be added to computers and to parts, and every query would then ask both.

    `note` is why this one is in this project -- 'donor for the keyboard', 'needs
    the recap' -- which is a fact about the pairing rather than about either end of
    it, and so has nowhere else to live."""

    __tablename__ = "project_asset"
    __table_args__ = (UniqueConstraint("asset_id", name="uq_project_asset_item"),)
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    project_id: Mapped[str] = mapped_column(
        String(16), ForeignKey("projects.asset_id", ondelete="CASCADE"), nullable=False, index=True
    )
    asset_id: Mapped[str] = mapped_column(String(16), nullable=False, index=True)
    note: Mapped[str] = mapped_column(String(255), nullable=False, default="", server_default="")


class ProjectTask(Base):
    """One job, and whether it is done.

    Deliberately only a sentence and a tick. A task list that asks for a priority,
    an estimate and an owner is a task list nobody writes anything in, and there is
    one person here. What a job needs is to be written down in the words it will be
    recognised by and ticked when it is over.

    `done_at` is a date rather than a timestamp: the history already holds the
    minute anything happened, and what a finished job is worth remembering by is
    the day.

    `asset_id` is the thing the job is about, where it is about one. Optional
    because plenty of a project's jobs are not about any single item on it --
    'order the caps', 'find a service manual' -- and a column that insisted would
    turn those into a lie. Where it is set, the asset is one of the project's own
    members, which is what lets an item's page show its own jobs rather than the
    whole project's.

    A plain column with no foreign key, like project_asset.asset_id and for the
    same reason: the register is two tables, so there is no one table to point at.
    The delete paths clear these by hand."""

    __tablename__ = "project_task"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    project_id: Mapped[str] = mapped_column(
        String(16), ForeignKey("projects.asset_id", ondelete="CASCADE"), nullable=False, index=True
    )
    asset_id: Mapped[str | None] = mapped_column(String(16), index=True)
    text: Mapped[str] = mapped_column(Text, nullable=False, default="")
    done: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False, server_default="0")
    done_at: Mapped[date | None] = mapped_column(Date)


class ProjectOrder(Base):
    """Something bought for a project, and whether it has turned up.

    This is the one place in the register that records money. Everything else here
    describes what a thing is; an order describes a transaction, and what it cost
    is most of what there is to say about one. `cost_p` is an integer of pence for
    the reason every other quantity in this schema is an integer in a small unit
    named by the column suffix (_kb, _khz, _ns, _rpm): so it sorts and adds up
    exactly, which a float of pounds does not. NULL is a cost not recorded, which
    is not the same as free.

    `qty` multiplies it. The cost is the cost of the line as paid -- four SIMMs for
    twelve pounds is qty 4 and 1200, not 300 -- because that is the figure on the
    receipt, and dividing it to store a unit price would be inventing a number that
    was never quoted.

    Delivery is a flag and a date rather than a state machine. What is wanted from a
    pile of ordered things is which of them are still coming, and a tick answers it.

    Nothing here links to a part. When the Gotek arrives it is added to the register
    the ordinary way, and this row is ticked -- which keeps an order a note about
    a purchase rather than a half-made asset, and keeps the register a list of
    things that exist."""

    __tablename__ = "project_order"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    project_id: Mapped[str] = mapped_column(
        String(16), ForeignKey("projects.asset_id", ondelete="CASCADE"), nullable=False, index=True
    )
    description: Mapped[str] = mapped_column(String(255), nullable=False, default="")
    supplier: Mapped[str] = mapped_column(
        String(255), nullable=False, default="", server_default=""
    )
    url: Mapped[str | None] = mapped_column(Text, default="")
    qty: Mapped[int] = mapped_column(Integer, nullable=False, default=1, server_default="1")
    cost_p: Mapped[int | None] = mapped_column(Integer)
    ordered_at: Mapped[date | None] = mapped_column(Date)
    expected_at: Mapped[date | None] = mapped_column(Date)
    delivered: Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=False, server_default="0"
    )
    delivered_at: Mapped[date | None] = mapped_column(Date)
    note: Mapped[str] = mapped_column(String(255), nullable=False, default="", server_default="")


class PrintJob(Base):
    """One label waiting to be printed by an agent somewhere else (ADR-0025).

    The register is a server and the label printer is behind a broadband router,
    so there is no route from here to there: the agent asks for its jobs, and this
    row is what it is told.

    It holds a request to print an item, not a copy of one -- the label is rendered
    when it is fetched, so a correction made in the two minutes before the agent
    picks the job up is on the label that comes out, and the queue never becomes a
    second place the register's data lives.

    `asset_id` is a plain column and not a foreign key, as `log_entry`'s is: it is
    an identity in the shared register, which is three tables. An item deleted
    before its label prints leaves the job pointing at nothing, which is answered
    when the agent asks for the label rather than by a cascade -- the agent has to
    be told that this one will never work, and a row vanishing tells it nothing.

    `claimed_at` is a lease and not a receipt. An agent that takes a job and stops
    existing lets it fall back to the queue (printing.LEASE_SECONDS), because a
    label printed twice is a label and a job lost in silence is somebody standing
    at a printer wondering."""

    __tablename__ = "print_job"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    agent: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    kind: Mapped[str] = mapped_column(String(16), nullable=False)
    asset_id: Mapped[str] = mapped_column(String(16), nullable=False, index=True)
    # Which of the two labels it is, whose code, details and face it carries; the
    # agent's stock decides its shape (ADR-0037). The first, for a job from before
    # there were two to choose between.
    label: Mapped[str] = mapped_column(
        String(8), nullable=False, default="small", server_default="small"
    )
    media: Mapped[str] = mapped_column(String(32), nullable=False)
    fmt: Mapped[str] = mapped_column(String(8), nullable=False)
    dpi: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")
    copies: Mapped[int] = mapped_column(Integer, nullable=False, default=1, server_default="1")
    state: Mapped[str] = mapped_column(
        String(16), nullable=False, default="queued", server_default="queued", index=True
    )
    error: Mapped[str] = mapped_column(String(255), nullable=False, default="", server_default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False, index=True)
    claimed_at: Mapped[datetime | None] = mapped_column(DateTime)
    finished_at: Mapped[datetime | None] = mapped_column(DateTime)


class Setting(Base):
    """One thing the owner prefers, as against one thing that is true of the
    collection (ADR-0023).

    A key and a value rather than a column apiece, because the page they are edited
    on is expected to grow and a migration per preference would be a tax on exactly
    the thing it is meant to make cheap. What each key means -- its label, its
    default, the kind of control it is asked with, the environment variable that
    pins it -- is in `settings.py`, which is also the only thing that writes here.

    An absent row is not a missing value: every setting has a default in that
    module, so an empty table is a working site and nothing has to be seeded
    (ADR-0002).

    `name` rather than `key`: KEY is reserved in MariaDB, and a column that has to
    be quoted everywhere it is named is a column that will one day be named
    somewhere that forgets."""

    __tablename__ = "setting"
    name: Mapped[str] = mapped_column(String(64), primary_key=True)
    value: Mapped[str] = mapped_column(Text, nullable=False)
    updated_at: Mapped[datetime | None] = mapped_column(DateTime)


class Location(Thing):
    """Somewhere things are kept: a building, a room, a rack, a shelf, a box, a bag
    (ADR-0034).

    A thing in the register like a machine or a part, with a tag from the same pool
    (ids.py), because what it is for is the same: a page of its own, a label to
    stick on it, and a history. The register's fourth table, and the second that is
    not something owned -- a project was the first.

    What it is inside is its `inside_id` in the register, as for anything else, and
    that is all it knows about where it is. The path -- Workshop, Rack 3, Shelf 2,
    Box 14 -- is read up those links when it is shown (tree.Tree) and never written
    down, so moving the box is one write and its contents are somewhere new at that
    moment.

    `kind` is a slug from locations.KINDS and describes the location without ruling
    on it: a bag may hold a box if that is how somebody's loft is. `image` is the
    default photograph, as a computer's is."""

    __tablename__ = "locations"
    asset_id: Mapped[str] = _register_fk()
    name: Mapped[str] = mapped_column(String(255), nullable=False, default="", server_default="")
    kind: Mapped[str] = mapped_column(
        String(16), nullable=False, default="other", server_default="other"
    )
    notes: Mapped[str] = mapped_column(Text, nullable=False, default="", server_default="")
    image: Mapped[str] = mapped_column(String(255), nullable=False, default="", server_default="")

    __mapper_args__ = _mapped(polymorphic_identity="location")


class Move(Base):
    """One change in what a thing or a location is inside: kept in a location,
    fitted in a machine, mounted on a part, or taken out of one (ADR-0036).

    A row and not only a line of history, because "where was this before it went to
    the workshop?" is a question a sentence cannot be asked. Both ends are kept as a
    tag and as the path as it read at the time: the tag for the link, and the words
    because a location renamed or deleted since should not rewrite what the history
    says happened.

    `who` is the username as it was, not a key to the account -- an account can go,
    and what it did should not go with it. `how` is `edit`, `scan`, `api` or `undo`.
    `log_id` is the history line the move is drawn as, and the move goes with it if
    the owner deletes that line."""

    __tablename__ = "moves"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    asset_id: Mapped[str] = mapped_column(String(16), nullable=False, index=True)
    from_id: Mapped[str | None] = mapped_column(String(16))
    from_path: Mapped[str] = mapped_column(
        String(1024), nullable=False, default="", server_default=""
    )
    to_id: Mapped[str | None] = mapped_column(String(16))
    to_path: Mapped[str] = mapped_column(
        String(1024), nullable=False, default="", server_default=""
    )
    moved_at: Mapped[datetime] = mapped_column(DateTime, nullable=False, index=True)
    who: Mapped[str] = mapped_column(String(64), nullable=False, default="", server_default="")
    how: Mapped[str] = mapped_column(String(8), nullable=False)
    log_id: Mapped[int | None] = mapped_column(
        Integer, ForeignKey("log_entry.id", ondelete="CASCADE"), index=True
    )


class StockCheck(Base):
    """A round of the audit: from the first scan to `finish` (ADR-0034).

    One person's, and at most one of theirs is open at a time -- the one
    `finished_at` is still empty on. Kept on the server so that a phone locking, a
    page reloading or a battery dying in the loft loses nothing: the audit opened
    again carries on where it was."""

    __tablename__ = "stock_checks"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("users.id", ondelete="CASCADE"), index=True, nullable=False
    )
    started_at: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    finished_at: Mapped[datetime | None] = mapped_column(DateTime)


class StockCheckScan(Base):
    """One scan in a round, and what it did.

    The round's state is read off these rather than kept beside them: what is open
    is the location or machine the latest `opened` row names, unless a `closed` row
    came after it. `code` is what the scanner typed, kept as typed so a scan nobody
    recognised can be read back. `at_id` is what was open when it arrived. `said` is
    what the panel said about it, so a page reloaded -- or drawn by a browser running
    no script -- says the same.

    What a moved thing was taken out of is the `from_id` of its move, so an undo
    reads it there and puts a card back in its machine as readily as on its shelf."""

    __tablename__ = "stock_check_scans"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    check_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("stock_checks.id", ondelete="CASCADE"), index=True, nullable=False
    )
    scanned_at: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    code: Mapped[str] = mapped_column(String(255), nullable=False, default="", server_default="")
    asset_id: Mapped[str | None] = mapped_column(String(16))
    at_id: Mapped[str | None] = mapped_column(String(16))
    result: Mapped[str] = mapped_column(String(16), nullable=False)
    said: Mapped[str] = mapped_column(String(255), nullable=False, default="", server_default="")
    move_id: Mapped[int | None] = mapped_column(
        Integer, ForeignKey("moves.id", ondelete="SET NULL"), index=True
    )
    undone: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False, server_default="0")


class User(Base):
    """Somebody who may sign in (ADR-0032).

    What they may do once signed in is not here: it is their membership's role,
    because a role is held on a site and this row is the person, whatever sites
    there may one day be.

    `username` is unique under MariaDB's case-folding collation, so `Ada` and
    `ada` are one account and a lookup by either finds it. `active` is how an account is switched off without being forgotten:
    its sessions and tokens stop working, and switching it back on restores it."""

    __tablename__ = "users"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String(64), unique=True, nullable=False)
    # argon2's own encoded string: the parameters and the salt travel with the hash,
    # so raising the cost later re-hashes on the next sign-in rather than needing a
    # migration.
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    last_login_at: Mapped[datetime | None] = mapped_column(DateTime)


class Membership(Base):
    """A user's role on a site.

    There is one site, `accounts.roles.SITE`, and no table of them: the column is
    the seam a second collection would open, and until there is one it holds the
    same number in every row (ADR-0032)."""

    __tablename__ = "memberships"
    user_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key=True
    )
    site_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    role: Mapped[str] = mapped_column(String(16), nullable=False)


class UserSession(Base):
    """A browser that has signed in.

    The cookie holds a random key and this row holds its SHA-256 digest, never the
    key: a copy of the table is not a copy of anybody's login. Deleting the row is
    logging out, from the server's side, which a signed cookie could never be."""

    __tablename__ = "sessions"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    digest: Mapped[str] = mapped_column(String(64), unique=True, nullable=False)
    user_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("users.id", ondelete="CASCADE"), index=True, nullable=False
    )
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    expires_at: Mapped[datetime] = mapped_column(DateTime, nullable=False, index=True)
    last_seen_at: Mapped[datetime | None] = mapped_column(DateTime)


class ApiToken(Base):
    """A program's key to the API, acting as the account it was made for.

    Kept as a digest for the reason a session is, and shown once when it is made.
    `name` is what it was made for -- "tool server", "print desk" -- so the list
    says which one to revoke."""

    __tablename__ = "api_tokens"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    digest: Mapped[str] = mapped_column(String(64), unique=True, nullable=False)
    user_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("users.id", ondelete="CASCADE"), index=True, nullable=False
    )
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    last_used_at: Mapped[datetime | None] = mapped_column(DateTime)


# --- surveys: a machine's report of itself (ADR-0043) -----------------------------
# A survey program on the machine tests it and writes a report; an agent beside it
# sends the report, and the register files it against the machine. Kept as a row of
# its own rather than as a history line or a file, because it is read back -- its
# findings are answered on its page, sometimes days later -- and because a report a
# week for every machine would bury the files that want attention.
#
# The lists a survey carries (what it found, what it filled in, what differed, the
# ROMs and the text in them) are JSON in text columns, read and written whole by
# surveys.py: nothing queries inside them, and a column for each would be a table for
# each with nothing to join it to.


class Survey(Base):
    """One survey, as an agent sent it and as the register filed it.

    `taken` is the agent's clock, not the machine's: a machine's clock is often wrong,
    and `clock` keeps what it said, which is how a flat battery is found. `machine` is
    the computer, or the bare motherboard, it was filed against, and `waiting` is what
    it is waiting for: a machine, an answer, or nothing. `board` and `board_result` are
    what its board tests said, and of which board (ADR-0055)."""

    __tablename__ = "surveys"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    agent: Mapped[str] = mapped_column(String(64), nullable=False, default="", server_default="")
    taken: Mapped[datetime] = mapped_column(DateTime, nullable=False, index=True)
    clock: Mapped[str] = mapped_column(String(32), nullable=False, default="", server_default="")
    report: Mapped[str] = mapped_column(MEDIUMTEXT, nullable=False)
    keys: Mapped[str] = mapped_column(MEDIUMTEXT, nullable=False)
    machine: Mapped[str | None] = mapped_column(String(16), index=True)
    how: Mapped[str] = mapped_column(String(16), nullable=False, default="", server_default="")
    by: Mapped[str] = mapped_column(String(128), nullable=False, default="", server_default="")
    waiting: Mapped[str | None] = mapped_column(String(16), index=True)
    reason: Mapped[str] = mapped_column(String(255), nullable=False, default="", server_default="")
    result: Mapped[str] = mapped_column(String(16), nullable=False, default="", server_default="")
    bench_card: Mapped[str | None] = mapped_column(String(16))
    findings: Mapped[str] = mapped_column(MEDIUMTEXT, nullable=False)
    filled: Mapped[str] = mapped_column(Text, nullable=False)
    differs: Mapped[str] = mapped_column(Text, nullable=False)
    # What it changed that was already recorded, which is neither of the two above: the
    # one memory total an older survey wrote short (ADR-0054), and a TopBench score it
    # wrote over an older one (ADR-0058, marked `how: updated`). Empty for every survey
    # taken before there was such a thing.
    corrected: Mapped[str] = mapped_column(Text, nullable=False, server_default="[]")
    # The motherboard its board tests were of, and what they said: PASS, FAIL, or empty
    # where it did not run them all (ADR-0055). A board's Verified is read from these,
    # the newest survey that decided, rather than kept on the board, so deleting a
    # survey or changing its answer for the board changes what the board is told.
    # `board` is the board filed against, the one fitted in the machine, or the machine
    # itself where its board is part of its record; NULL while the survey waits for its
    # machine, or where the machine has no board on record.
    board: Mapped[str | None] = mapped_column(String(16), index=True)
    board_result: Mapped[str] = mapped_column(
        String(8), nullable=False, default="", server_default=""
    )
    missing: Mapped[str] = mapped_column(Text, nullable=False)
    roms: Mapped[str] = mapped_column(MEDIUMTEXT, nullable=False)
    # The history line the survey wrote, so the line can link back to it. SET NULL,
    # because the owner may delete the line and the survey is still the survey.
    log_id: Mapped[int | None] = mapped_column(
        Integer, ForeignKey("log_entry.id", ondelete="SET NULL"), index=True
    )


class SurveyVerdict(Base):
    """What a survey's tests said of one thing, other than by its board tests
    (ADR-0062): a part whose own tests passed or failed (ADR-0061), or the computer the
    survey was filed against, where every test passed or one failed. A survey that
    decided nothing about a thing has no row for it, and no motherboard has one: a
    board's verdict is `surveys.board_result`.

    The blue check is read from these and from the board's, the newest survey that
    decided, rather than kept on the thing, as Verified is (ADR-0055). So deleting a
    survey takes its rows with it, and an answer given on its page writes its rows
    again, which moves what it said to the part given."""

    __tablename__ = "survey_verdicts"
    survey_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("surveys.id", ondelete="CASCADE"), primary_key=True
    )
    asset_id: Mapped[str] = mapped_column(String(16), primary_key=True, index=True)
    # PASS or FAIL.
    result: Mapped[str] = mapped_column(String(8), nullable=False)


class SurveySeen(Base):
    """A serial number or an Ethernet address a survey has read, recorded the first
    time and moved on by every survey that reads it again (ADR-0043).

    What it belongs to is `answer` and `asset_id`: a part of its own, the machine it is
    part of, or nothing at all, which is what left out and not yet answered both are.
    So nothing is new twice: a disk left out is known the next time, wherever it turns
    up. `kind` is disk, mac, system or board."""

    __tablename__ = "survey_seen"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    kind: Mapped[str] = mapped_column(String(8), nullable=False)
    value: Mapped[str] = mapped_column(String(128), nullable=False)
    answer: Mapped[str | None] = mapped_column(String(8))
    asset_id: Mapped[str | None] = mapped_column(String(16), index=True)
    first_seen: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    last_seen: Mapped[datetime] = mapped_column(DateTime, nullable=False, index=True)
    last_in: Mapped[str | None] = mapped_column(String(16))
    last_survey: Mapped[int | None] = mapped_column(
        Integer, ForeignKey("surveys.id", ondelete="SET NULL"), index=True
    )
    __table_args__ = (UniqueConstraint("kind", "value", name="uq_survey_seen_kind_value"),)


class SurveyAnswer(Base):
    """An answer given for a thing that cannot say which one it is -- a VGA card, the
    ports, a disk seen only through the BIOS -- kept for the machine it was found in
    (ADR-0043). `thing` is what it says it is (its kind and what the report names it
    by), and `nth` which of the same it is, since two in one machine are counted."""

    __tablename__ = "survey_answers"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    machine: Mapped[str] = mapped_column(String(16), nullable=False)
    thing: Mapped[str] = mapped_column(String(191), nullable=False)
    nth: Mapped[int] = mapped_column(SmallInteger, nullable=False, default=0, server_default="0")
    answer: Mapped[str] = mapped_column(String(8), nullable=False)
    part: Mapped[str | None] = mapped_column(String(16))
    __table_args__ = (UniqueConstraint("machine", "thing", "nth", name="uq_survey_answer"),)
