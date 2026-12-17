"""The pages of a machine: its own page, its form, its photographs, and what is
fitted inside it."""

from .. import machines, surveys
from ..assets import _bezel_ctx, _machine_ctx
from ..pages import _datalists


# --- detaching the board: the moment a description becomes an object ---------
#
# A machine the catalogue names is one object, and the board inside it is part of
# the description of that object: the board issue and the chips in its sockets are
# answers the machine gives about itself. Lift the board out and put it on a shelf
# and that stops being true -- it is now a thing that can be photographed, tagged,
# swapped into another machine and sold on its own, which is the register's whole
# test for what deserves an asset id. So this verb is the moment of physical
# separation written down, and nothing here happens speculatively: no machine grows
# a board object because the catalogue says it has one.
#
# What moves is exactly what stops being true of the machine. The board issue and
# the chips go, because they were always facts about the board. The model key is
# copied rather than moved -- the machine is still a Spectrum and the board is a
# Spectrum board -- and the style and the region stay behind, because a case and a
# market are facts about the assembled machine and a board has neither.
#
# One way only. Refitting a board, to this machine or to another, is setting
# computer_id like any other part: there is no re-absorb that would fold the object
# back into a description, because the object exists now and pretending otherwise
# would mean deleting a tagged, photographed thing.
#
# Two open questions, left open rather than guessed at:
#
#   * The memory tables (computer_ram_module, computer_ram_chip) are keyed to the
#     computer and stay there. DRAM soldered to the board arguably went with it,
#     but those rows count chips rather than identify them, they are half of how a
#     machine's installed RAM is rendered, and a machine that lost its memory
#     figure by having its board tagged would be a worse record than one whose
#     memory row is filed a level up. Deciding it needs a look at how a refitted
#     board should read, which nothing has asked for yet.
#   * A board detached and then unlinked leaves the machine looking detachable
#     again, and pressing it a second time would put a second object on the shelf
#     where there is one piece of hardware. The register cannot tell an empty case
#     from an unopened one -- both hold no board -- and the person holding the
#     machine can, so the guard below is the one it can make honestly and the
#     history says what happened either way.


# --- the GUI's delete, with its safety net ----------------------------------

from collections.abc import Sequence
from typing import TypedDict

from fastapi import APIRouter, Depends, File, HTTPException, Query, Request, Response, UploadFile
from fastapi.responses import HTMLResponse, RedirectResponse
from sqlalchemy.orm import Session

from .. import (
    drivedb,
    entry,
    filesdb,
    labels,
    locations,
    machinedb,
    photozip,
    printing,
    projects,
    settings,
    specdb,
    tree,
)
from ..assets import (
    COMPUTER_DIFF_FIELDS,
    COMPUTER_FIELDS,
    DERIVED_FIELDS,
    DUP_EXCLUDE,
    _attach_photos,
    _confirms_url,
    _delete_ctx,
    _do_photo_crop,
    _do_photo_revert,
    _do_photo_rotate,
    _do_photo_tuneup,
    _machine_from_form,
    _machine_page,
    _not_added,
    _require_disposed,
    _set_status,
    _work_from_form,
    add_photos,
    back_to,
    delete_computer,
    item_view,
    keep_item_layout,
    part_thumbs,
    place_from_form,
    refused,
    work_shown,
)
from ..common import to_dict
from ..db import get_db
from ..disposal import inside
from ..forms import Posted, _coerce, _field_diffs, posted, refusals, year_hint
from ..history import _history, add_log
from ..ids import next_asset_id
from ..models import AssetVariant, Computer, Part, StoredFile, Survey
from ..pages import _answers_given, _note_with_photos
from ..photos import (
    _chosen_photos,
    _delete_image,
    _fetch_reference_photo,
    _mark_reference,
    _photo_edit_redirect,
    _set_primary_photo,
    detect_images,
    reference_marks,
    tuned_photos,
)
from ..register import _change_token, get_or_404
from ..web import _dot, _jsonld, _og, _safe_next, png_label, templates

from .. import ramdb


def _board_out_of(db: Session, c: Computer) -> machinedb.Identity:
    """The machine's catalogue identity, if a board can be lifted out of it -- or a
    400 naming which of the two conditions it fails.

    It has to be a machine the catalogue names, because what this verb moves is the
    machine's catalogue answers and a PC has none: a PC's board is already an object
    with its own chipset and slot counts written on it.

    And nothing of type motherboard may be linked to it, because a machine has one
    board. Without that, the button is one press per object rather than one object
    per separation, which is the difference between recording what happened and
    inventing hardware."""
    v = machinedb.read(db, c)
    if not v["model_key"]:
        raise HTTPException(
            400,
            f"{c.asset_id} is not a catalogue machine, so it has no board "
            f"issue and no chips to move onto one. A PC's board is entered as "
            f"a part in the ordinary way.",
        )
    fitted = db.query(Part).filter(Part.inside_id == c.asset_id, Part.type == "motherboard").first()
    if fitted is not None:
        raise HTTPException(
            400,
            f"{c.asset_id} already has board {fitted.asset_id} linked to it. "
            f"A machine has one board.",
        )
    return v


def _computer_form_ctx(
    c: Computer | None, title: str, db: Session | None = None, like: Computer | None = None
) -> dict[str, object]:
    """The machine's form: editing `c`, or a new machine when it is None. `like` starts
    a new one from a machine already held (MANUAL §5, "A second of a model you already
    have"): what Duplicate copies, read off it, and the rest of the form a new
    machine's -- no location, no board parts, no board issue or chips."""
    # Where the memory, the drives and the catalogue model are read from.
    build = c if c is not None else like
    mods, chips = ramdb.read(db, build) if (build is not None and db is not None) else ([], [])
    free = build.installed_ram_note if build else ""
    if build is not None and not (mods or chips) and not free and build.installed_ram_kb:
        free = entry.fmt_kb(build.installed_ram_kb)
    drives = drivedb.read(db, build) if (build is not None and db is not None) else []
    blanks = max(2, MAX_DRIVE_ROWS - len(drives))
    machine = _machine_ctx(build, db)
    if like is not None:
        # The rule machinedb.duplicated_from keeps: the same model is the same model,
        # but the board issue, the style and the chips are found by opening this one.
        saved = machine["machine_saved"]
        key = saved["model_key"] if isinstance(saved, dict) else ""
        machine["machine_saved"] = dict(machinedb.BLANK) | {"model_key": key}
    return {
        # A transient copy for a new machine started from another, never added to the
        # session: the fields duplicating copies, and none of that one machine's own.
        "c": c if like is None else Computer(**_duplicated_fields(like)),
        "from_computer": like.asset_id if like is not None else "",
        # What a new machine could start from, for the line under the identity.
        "same_models": _same_models(db) if c is None and db is not None else None,
        # Whether the form makes a machine or edits one. Not simply "no c": a refused
        # new machine comes back drawn from the row its save wrote and rolled back.
        "new": c is None,
        "conditions": entry.CONDITIONS,
        "title": title,
        "ram_modules": entry.RAM_MODULES,
        "ram_mod_counts": dict(mods),
        "ram_chips": entry.RAM_CHIPS,
        "ram_counts": dict(chips),
        "ram_free": free,
        "drives": drives + [{}] * blanks,
        "drive_kinds": drivedb.KINDS,
        "drive_forms": drivedb.FORM_FACTORS,
        "drive_sizes": drivedb.SIZES,
        "drive_media": drivedb.MEDIA,
        "drive_speeds": drivedb.SPEEDS,
        **_bezel_ctx(),
        **machine,
        # The projects in hand, for the work box at the foot of the form.
        "work_projects": projects.open_projects(db) if db is not None else [],
        "dl": _datalists(db, computer=True) if db is not None else {},
        # What the Location box holds: the path to where the machine is kept, which
        # is what it offers too, so the box reads as one of its own suggestions.
        "location_text": (
            locations.tree(db).text(c.inside_id) if c is not None and db is not None else ""
        ),
        # And its Visible tick: this machine's, or for a new one, what Show locations
        # says a new thing starts with (ADR-0036).
        "location_tick": c.location_public if c is not None else settings.on("public_locations"),
        **_boardparts_ctx(db, c),
    }


def _duplicated_fields(src: Computer) -> dict[str, object]:
    """What a second machine of this one's model takes from it: what Duplicate copies
    and the new machine's form starts from alike, so the two cannot drift apart."""
    return {
        k: getattr(src, k)
        for k in COMPUTER_FIELDS
        if k not in DUP_EXCLUDE and k not in DERIVED_FIELDS
    }


class SameModels(TypedDict):
    # {catalogue key: asset id}, and {folded "maker|model": asset id}.
    catalogue: dict[str, str]
    named: dict[str, str]


def _same_models(db: Session) -> SameModels:
    """One machine of each model held, for a new machine to offer to start from (MANUAL
    §5). Keyed both ways the register calls two things one model, as the files' "the
    other 4 Polpo PicoGUS" are (filesdb._identity): by the catalogue's key, and by the
    maker and model folded. A named key wants both halves -- "Custom build" alone, or
    a model with no maker, is not a model anybody has two of.

    One still in the collection where there is one, so the offer is not to copy
    something sold years ago while its twin is on the shelf; otherwise the first by
    tag, so the same machine is offered every time."""
    keys = dict(
        db.query(AssetVariant.asset_id, AssetVariant.model_key)
        .join(Computer, Computer.asset_id == AssetVariant.asset_id)
        .all()
    )
    out: SameModels = {"catalogue": {}, "named": {}}
    rows = db.query(Computer.asset_id, Computer.manufacturer, Computer.model).order_by(
        Computer.disposed, Computer.asset_id
    )
    for aid, maker, model in rows:
        key = (keys.get(aid) or "").strip()
        if key:
            out["catalogue"].setdefault(key, aid)
        if filesdb.fold(maker) and filesdb.fold(model):
            out["named"].setdefault(filesdb.named_key(maker, model), aid)
    return out


def _detach_ctx(db: Session, c: Computer, v: machinedb.Identity) -> dict[str, object]:
    """What lifting the board out will do, for the page that asks first.

    Read through the catalogue's current words, exactly as _machine_page reads the
    panel this was picked from, so the page names what is about to move in the same
    language it was recorded in."""
    return {
        "c": c,
        "aid": c.asset_id,
        "name": entry.display_name(to_dict(c)),
        "model": machines.full_name(v["model_key"]),
        "issue_label": machines.ISSUE_KEY,
        "issue": v["issue"],
        "chips": [
            {
                "label": machines.chip_label(v["model_key"], role),
                "variant": variant,
                "socketed": v["sockets"].get(role),
            }
            for role, variant in v["chips"].items()
        ],
        "staying": [
            (label, value)
            for label, value in (
                (machines.STYLE_KEY, v["style"]),
                (machines.REGION_KEY, v["region"]),
            )
            if value
        ],
        "noindex": True,
    }


def _drives_from_form(form: Posted) -> list[drivedb.Drive]:
    """[drive dict] from the numbered drive rows, skipping the empty ones -- so
    clearing a row's fields is how a drive is removed."""
    out: list[drivedb.Drive] = []
    for i in range(MAX_DRIVE_ROWS):
        # The eight text answers on their own, because whether the row was filled in
        # at all is read off them: a count is one whether anybody typed it or not.
        said = {
            k: (form.get(f"drive{i}_{k}", "") or "").strip()
            for k in (
                "kind",
                "form_factor",
                "size",
                "media",
                "speed",
                "model",
                "colour",
                "yellowing",
            )
        }
        if not any(said.values()):
            continue
        count = (form.get(f"drive{i}_count", "") or "").strip()
        out.append(
            drivedb.Drive(
                count=int(count) if count.isdigit() and int(count) > 0 else 1,
                kind=said["kind"],
                form_factor=said["form_factor"],
                size=said["size"],
                media=said["media"],
                speed=said["speed"],
                model=said["model"],
                colour=said["colour"],
                yellowing=said["yellowing"],
            )
        )
    return out


def _ram_from_form(
    form: Posted,
) -> tuple[list[tuple[str, int]], list[tuple[str, int]], str, int | None]:
    """A computer's memory as the form gives it: the SIMM/SIPP module grid, the
    direct-DRAM-chip grid, and the free-text box read as a total or kept as a
    note. Nothing is parsed back out of a rendered string."""
    mods = _grid_counts(form, "rammod", entry.RAM_MODULES)
    chips = _grid_counts(form, "ramchip", entry.RAM_CHIPS)
    total_kb, note = ramdb.from_string(form.get("installed_ram", ""))
    return mods, chips, note, total_kb


MAX_DRIVE_ROWS = 8


def _boardparts_ctx(db: Session | None, c: Computer | None) -> dict[str, object]:
    """The motherboard and parts sections, for the edit form of the one machine
    whose own page does not carry them: a catalogue machine with nothing fitted.

    Empty for every other machine, because the page it is read on already has them
    and offering the same two sections twice would be two places to add the same
    drive. The queries are the page's own, and only run for the machine that needs
    them."""
    if c is None or db is None or not machinedb.read(db, c)["model_key"]:
        return {}
    if db.query(Part).filter(Part.inside_id == c.asset_id).first() is not None:
        return {}
    boards, others = _spares(db)
    return {
        "boardparts": True,
        "motherboard": None,
        "parts": [],
        "card_steps": entry.CARD_STEPS,
        "free_boards": boards,
        "link_candidates": others,
    }


def _spares(db: Session) -> tuple[list[Part], list[Part]]:
    """What could be fitted in a machine: the boards, and the other parts, that are
    in no machine and on no card and still in the collection -- kept somewhere, or
    nowhere recorded. One read of the tree for both lists."""
    r = tree.load(db)
    loose = [
        p
        for p in db.query(Part).filter(Part.disposed.is_(False)).order_by(Part.type, Part.asset_id)
        if r.what(r.holder(p.asset_id.upper())) not in (tree.COMPUTER, tree.PART)
    ]
    boards = sorted((p for p in loose if p.type == "motherboard"), key=lambda p: p.asset_id)
    return boards, [p for p in loose if p.type != "motherboard"]


def _grid_counts(
    form: Posted, prefix: str, items: Sequence[tuple[str, int, str]]
) -> list[tuple[str, int]]:
    """[(key, n), ...] for the count-grid inputs '<prefix>:<key>' that hold a
    positive integer."""
    out: list[tuple[str, int]] = []
    for key, *_ in items:
        raw = (form.get(f"{prefix}:{key}", "") or "").strip()
        if raw.isdigit() and int(raw) > 0:
            out.append((key, int(raw)))
    return out


router = APIRouter()

# The boxes on the machine's form that take one shape of answer (forms.SHAPES).
SHAPED = ("year", "topbench", "acquired_date")


@router.get("/computers/new", response_class=HTMLResponse, include_in_schema=False)
def gui_new_computer(
    request: Request,
    db: Session = Depends(get_db),
    source: str = Query("", alias="from"),
    survey: int = 0,
) -> HTMLResponse:
    """The new machine's form. `from` starts it filled in from a machine already held,
    as the new part's form does from a part: what Duplicate copies, with nothing saved
    until Save, which is the difference between the two.

    With a session, because the catalogue's pickers offer what other machines have
    already been found to have as well as what the catalogue names -- and the form for
    a machine being entered for the first time is where that matters most."""
    like = db.get(Computer, source.strip().upper()) if source.strip() else None
    ctx = _computer_form_ctx(None, "New computer", db, like=like)
    # From a survey that waits for a machine (MANUAL §23, "The Surveys page"): the form
    # starts with what the survey found, and saving it files the survey against it.
    found = db.get(Survey, survey) if survey else None
    if found is not None and found.waiting == surveys.FOR_MACHINE:
        said = surveys.prefill(found)
        ctx["c"] = Computer(
            **{
                k: v
                for k, v in said.items()
                if k in ("cpu", "topbench", "os", "manufacturer", "model", "serial")
            }
        )
        ctx["ram_free"] = said["installed_ram"]
        ctx["from_survey"] = found.id
    return templates.TemplateResponse(request, "computer_form.html", ctx)


@router.post("/computers/new", include_in_schema=False)
async def gui_create_computer(request: Request, db: Session = Depends(get_db)) -> Response:
    form = await posted(request)
    photos = _chosen_photos(form)
    errors = refusals(form, SHAPED)
    # Everything the child tables render is left to them, as the edit path does: the
    # form's own installed_ram and drive fields are read by ramdb and drivedb below.
    data = {
        k: _coerce(k, form[k]) for k in COMPUTER_FIELDS if k in form and k not in DERIVED_FIELDS
    }
    for f in ("manufacturer", "model"):
        # _coerce hands these two back as the text they were typed as; the check
        # is for the type checker, which sees every column's type at once.
        if isinstance(text := data.get(f), str):
            data[f] = entry.deshout(text)
    obj = Computer(asset_id=next_asset_id(db), **data)
    db.add(obj)
    db.flush()
    ramdb.write(db, obj, *_ram_from_form(form))
    drivedb.write(db, obj, _drives_from_form(form), (form.get("drives_note", "") or "").strip())
    if (mach := _machine_from_form(form)) is not None:
        machinedb.write(db, obj, **mach)
    add_log(db, obj.asset_id, "created", "created")
    if (no := place_from_form(db, obj, form, request.state.principal.username)) is not None:
        errors.append(no)
    # After the flush above, because a membership is refused for an asset that is not
    # in the register yet -- and this one is being entered as we speak.
    _work_from_form(db, obj, form)
    if errors:
        ctx = _computer_form_ctx(obj, "New computer", db) | {"new": True}
        return refused(request, db, "computer_form.html", ctx, form, errors)
    filed = surveys.file_new(
        db, form.get("survey", "") or "", obj.asset_id, request.state.principal.username
    )
    db.commit()
    if filed is not None and (agent := surveys.agents().get(filed[0].agent)) is not None:
        surveys.labels_for(db, agent, filed[1].made)
    if photos:
        _attach_photos(db, obj, "computers", photos)
        db.commit()
    # Land on the build walk so the next step (motherboard) is front and centre.
    return RedirectResponse(f"/computers/{obj.asset_id}?build=1", status_code=303)


@router.get("/computers/{aid}", response_class=HTMLResponse, include_in_schema=False)
def gui_computer(
    aid: str,
    request: Request,
    build: int = 0,
    imgerr: int = 0,
    notadded: str = "",
    fileerr: int = 0,
    fiterr: int = 0,
    db: Session = Depends(get_db),
) -> HTMLResponse:
    c = get_or_404(db, Computer, aid)
    aid = c.asset_id
    r = tree.load(db)
    # Everything in the machine, however far down (ADR-0036): what is fitted in it
    # is the list, and what is mounted on those is drawn under its card.
    below = inside(db, aid, r)
    parts = [p for p in below if r.holder(p.asset_id.upper()) == aid.upper()]
    parts.sort(key=lambda p: (entry.type_sort_key(p.type or ""), entry.display_name(to_dict(p))))
    motherboard = next((p for p in parts if p.type == "motherboard"), None)
    # Spare boards and parts that could be fitted in this machine.
    free_boards, link_candidates = _spares(db) if request.state.authed else ([], [])
    images = detect_images("computers", aid)
    blurb = c.summary or _dot(
        " ".join(x for x in (c.manufacturer, c.model, str(c.year or "")) if x), c.cpu, c.condition
    )
    # Form factor is a property of the board, shown on the machine -- which is
    # what the part form promises ("the computer's form factor is taken from
    # here"). Read it from the typed column rather than re-parsing the string.
    form_factor = specdb.scalars(db, motherboard).get("form_factor", "") if motherboard else ""
    # Whether a board can be lifted out of this machine, worked out from what the
    # page has already read rather than by asking again: a machine the catalogue
    # names, with no board linked to it yet. _board_out_of is the same two conditions
    # at the door, so the button and the route cannot disagree.
    machine = _machine_page(db, c)
    detachable = bool(request.state.authed and machine and machine["key"] and motherboard is None)
    # Where it is kept, for whoever is told -- this machine's own tick, for a visitor
    # (ADR-0036): worked out only for a reader the row will be drawn for.
    told = bool(request.state.sees_private or c.location_public)
    where = locations.where_row(db, c, r, locations.tree(db)) if told else None
    on_project = projects.project_for(db, aid, request.state.sees_private)
    item_tasks = projects.tasks_for_asset(db, aid, request.state.sees_private)
    project_tasks = (
        projects.project_wide_tasks(db, on_project.asset_id) if on_project is not None else []
    )
    work = work_shown(request.state.authed, item_tasks, project_tasks, on_project)
    response = templates.TemplateResponse(
        request,
        "computer.html",
        {
            **item_view(request, work),
            "work": work,
            "machine": machine,
            "detachable": detachable,
            "where": where,
            # Each step of the path is a link while the locations themselves are open
            # to this reader, and a name while they are not.
            "where_links": locations.shown(request.state.sees_private),
            "item": (cdict := to_dict(c)),
            "kind": "computers",
            **filesdb.panel(db, cdict, request.state.authed, request.state.sees_private),
            "fileerr": bool(fileerr),
            "dl_filenotes": _answers_given(db, StoredFile.note),
            "on_project": on_project,
            "item_tasks": item_tasks,
            "project_tasks": project_tasks,
            # For the picker in that panel, which only an owner is shown -- so a
            # visitor's page does not ask the question at all.
            "work_projects": (projects.open_projects(db) if request.state.authed else []),
            "c": c,
            "parts": [p for p in parts if p is not motherboard],
            "motherboard": motherboard,
            # A machine whose every test passed, or whose board is part of its own
            # record, is verified itself (ADR-0062); one with a verified motherboard
            # fitted in it shows the board's (ADR-0056). Each part a survey has verified
            # says so on its card.
            "verified": surveys.machine_verification(db, aid),
            "verified_parts": surveys.verified(db, [p.asset_id for p in below]),
            "mounted": tree.mounted_on(r, aid, below),
            "form_factor": form_factor,
            # A picture for each of them, read once for the page rather than per card.
            "thumbs": part_thumbs(db, below),
            "free_boards": free_boards,
            "link_candidates": link_candidates,
            "images": images,
            # The drawing to stand in for a photograph nobody has taken yet -- the same
            # one the gallery card for this item is already wearing, so the two places
            # it appears agree about what it is a picture of.
            "placeholder": entry.placeholder_for("computer"),
            "ref_marks": reference_marks("computers", aid),
            "tuned": tuned_photos("computers", aid),
            # Asked only for whoever is offered the button (photozip).
            "zippable": request.state.authed and photozip.zippable(db, "computers", aid),
            "card_steps": entry.CARD_STEPS,
            "build": bool(build),
            "imgerr": bool(imgerr),
            "notadded": _not_added(request, notadded),
            "fiterr": bool(fiterr),
            "log": _history(db, aid, kept=told),
            "live_aid": aid,
            "live_v": _change_token(db, aid),
            "og": (
                og := _og(
                    request, entry.display_name(to_dict(c)), blurb, images[0] if images else None
                )
            ),
            "jsonld": _jsonld(og, c.asset_id, c.manufacturer, "Vintage computer"),
        },
    )
    keep_item_layout(request, response)
    return response


@router.get("/computers/{aid}/edit", response_class=HTMLResponse, include_in_schema=False)
def gui_edit_computer(aid: str, request: Request, db: Session = Depends(get_db)) -> HTMLResponse:
    c = get_or_404(db, Computer, aid)
    ctx = _computer_form_ctx(c, f"Edit {aid}", db) | {"year_hint": year_hint(c.year)}
    return templates.TemplateResponse(request, "computer_form.html", ctx)


@router.post("/computers/{aid}/edit", include_in_schema=False)
async def gui_save_computer(aid: str, request: Request, db: Session = Depends(get_db)) -> Response:
    c = get_or_404(db, Computer, aid)
    form = await posted(request)
    # Read before the form is written onto the row: what is on file is let off the
    # shapes, and a refused form names the year on file rather than the one typed.
    old = {k: getattr(c, k) for k in COMPUTER_FIELDS}
    errors = refusals(form, SHAPED, old)
    for k in COMPUTER_FIELDS:
        if k not in form:
            continue
        if k in DERIVED_FIELDS:
            continue
        v = _coerce(k, form[k])
        if k in ("manufacturer", "model") and isinstance(v, str):
            v = entry.deshout(v)
        setattr(c, k, v)
    mods, chips, note, total_kb = _ram_from_form(form)
    ramdb.write(db, c, mods, chips, note, total_kb)
    drivedb.write(db, c, _drives_from_form(form), (form.get("drives_note", "") or "").strip())
    if (mach := _machine_from_form(form)) is not None:
        machinedb.write(db, c, **mach)
    diff = _field_diffs(old, {k: getattr(c, k) for k in COMPUTER_FIELDS}, COMPUTER_DIFF_FIELDS)
    if diff:
        add_log(db, aid, diff)
    if (no := place_from_form(db, c, form, request.state.principal.username)) is not None:
        errors.append(no)
    _work_from_form(db, c, form)
    if errors:
        ctx = _computer_form_ctx(c, f"Edit {aid}", db) | {"year_hint": year_hint(old["year"])}
        return refused(request, db, "computer_form.html", ctx, form, errors)
    db.commit()
    return back_to(request, f"/computers/{aid}")


@router.post("/computers/{aid}/link-motherboard", include_in_schema=False)
async def gui_link_motherboard(
    aid: str, request: Request, db: Session = Depends(get_db)
) -> RedirectResponse:
    get_or_404(db, Computer, aid)
    form = await posted(request)
    pid = form.get("part_id", "") or ""
    if not pid:
        return back_to(request, f"/computers/{aid}", build=1)
    board = get_or_404(db, Part, pid)
    if board.type != "motherboard":
        raise HTTPException(400, f"{pid} is not a motherboard")
    try:
        tree.put(db, board, aid, tree.EDIT, request.state.principal.username)
    except tree.Refused:
        db.rollback()
        return back_to(request, f"/computers/{aid}", fiterr=1)
    db.commit()
    return back_to(request, f"/computers/{aid}", build=1)


@router.post("/computers/{aid}/link-part", include_in_schema=False)
async def gui_link_part(
    aid: str, request: Request, db: Session = Depends(get_db)
) -> RedirectResponse:
    """Fit a part already in the register into this machine: a move, out of
    wherever it was kept or fitted before (ADR-0036)."""
    get_or_404(db, Computer, aid)
    form = await posted(request)
    pid = form.get("part_id", "") or ""
    if not pid:
        return back_to(request, f"/computers/{aid}")
    part = get_or_404(db, Part, pid)
    try:
        tree.put(db, part, aid, tree.EDIT, request.state.principal.username)
    except tree.Refused:
        db.rollback()
        return back_to(request, f"/computers/{aid}", fiterr=1)
    db.commit()
    return back_to(request, f"/computers/{aid}")


@router.get("/computers/{aid}/detach-board", response_class=HTMLResponse, include_in_schema=False)
def gui_detach_board_form(
    aid: str, request: Request, db: Session = Depends(get_db)
) -> HTMLResponse:
    c = get_or_404(db, Computer, aid)
    return templates.TemplateResponse(
        request, "detach.html", _detach_ctx(db, c, _board_out_of(db, c))
    )


@router.post("/computers/{aid}/detach-board", include_in_schema=False)
async def gui_detach_board(
    aid: str, request: Request, db: Session = Depends(get_db)
) -> RedirectResponse:
    """Make the board in this machine an object of its own.

    The identity move is a rewrite inside the two catalogue tables rather than a
    copy between a machine's and a part's, which is what keying them by a plain
    asset id bought: read the machine's answers, write the board's, blank the two
    the machine has stopped being able to answer. No schema knows this verb exists.

    The machine keeps its asset id, its model, its style, its region and every line
    of its history. It is still the machine on the shelf; what has changed is that
    one of the things it is made of is now on the shelf beside it.

    The photographs come with the form for the reason they do on any create form --
    there is no asset tag to file them under until the part exists -- but here they
    are also the point of the page. A board is photographable at the moment it is
    out and before it goes back in, and that moment does not come round again."""
    c = get_or_404(db, Computer, aid)
    v = _board_out_of(db, c)
    form = await posted(request)
    photos = _chosen_photos(form)
    # The maker and the model come across because the maker of the machine made the
    # board and it is the board for that model -- the same carry the duplicate
    # button makes, and without it the board is an asset id with no name in a list.
    # Nothing else does: the condition of a board out of a working machine, where it
    # came from and what it cost are its own answers now, and the machine's history
    # is where it came from.
    # Born inside the machine it came out of, so it is wherever the machine is.
    board = Part(
        asset_id=next_asset_id(db),
        type="motherboard",
        inside_id=c.asset_id,
        manufacturer=c.manufacturer,
        model=c.model,
    )
    db.add(board)
    db.flush()
    specdb.write(db, board)
    machinedb.write(
        db,
        board,
        model_key=v["model_key"],
        issue=v["issue"],
        chips=v["chips"],
        sockets=v["sockets"],
    )
    # Blanked, not cleared: clear() would take the model with it, and this machine is
    # still a Spectrum. The style and the region are not touched at all -- the form
    # never asked them of the board and the case did not go anywhere.
    machinedb.write(db, c, issue="", chips={})
    # The board's history opens with where it came from, because that is its birth:
    # it was not created out of nothing, it was taken out of RH-xxxx.
    add_log(db, board.asset_id, f"detached from computer {aid}", kind="created")
    add_log(db, aid, f"board detached as {board.asset_id}, and linked back in")
    db.commit()
    if photos:
        _attach_photos(db, board, "parts", photos)
        db.commit()
    return RedirectResponse(f"/parts/{board.asset_id}", status_code=303)


@router.post("/computers/{aid}/status", include_in_schema=False)
async def gui_computer_status(
    aid: str, request: Request, db: Session = Depends(get_db)
) -> RedirectResponse:
    return await _set_status(db, Computer, aid, request)


@router.get("/computers/{aid}/delete", response_class=HTMLResponse, include_in_schema=False)
def gui_delete_computer_form(
    aid: str, request: Request, db: Session = Depends(get_db)
) -> HTMLResponse:
    c = get_or_404(db, Computer, aid)
    _require_disposed(c, "computer")
    return templates.TemplateResponse(
        request, "delete.html", _delete_ctx(request, db, "computers", c)
    )


@router.post("/computers/{aid}/delete", include_in_schema=False)
async def gui_delete_computer(
    aid: str, request: Request, db: Session = Depends(get_db)
) -> Response:
    c = get_or_404(db, Computer, aid)
    _require_disposed(c, "computer")
    form = await posted(request)
    if not _confirms_url(form.get("confirm", ""), "computers", c.asset_id):
        # Back to the page rather than an error: a paste that went wrong is the
        # ordinary way to arrive here.
        return templates.TemplateResponse(
            request,
            "delete.html",
            _delete_ctx(request, db, "computers", c, error="That is not this item's URL."),
            status_code=400,
        )
    # Everything inside it goes too, all the way down: the page listed it (ADR-0036).
    delete_computer(db, c)
    return RedirectResponse("/", status_code=303)


@router.post("/computers/{aid}/note", include_in_schema=False)
async def gui_computer_note(
    aid: str, request: Request, db: Session = Depends(get_db)
) -> RedirectResponse:
    get_or_404(db, Computer, aid)
    _note_with_photos(db, aid, await posted(request))
    return back_to(request, f"/computers/{aid}")


@router.post("/computers/{aid}/photo", include_in_schema=False)
async def gui_computer_photo(
    aid: str,
    request: Request,
    photos: list[UploadFile] = File(default=[]),
    db: Session = Depends(get_db),
) -> Response:
    c = get_or_404(db, Computer, aid)
    return add_photos(request, db, "computers", c, photos, f"/computers/{c.asset_id}")


@router.post("/computers/{aid}/fetch-image", include_in_schema=False)
def gui_computer_fetch_image(
    aid: str, request: Request, db: Session = Depends(get_db)
) -> RedirectResponse:
    c = get_or_404(db, Computer, aid)
    rel = _fetch_reference_photo("computers", aid, c.url or "") if c.url else None
    if rel:
        if not c.image:
            c.image = rel
        add_log(db, aid, "fetched a photo from the reference")
        db.commit()
    return back_to(request, f"/computers/{aid}", **({} if rel else {"imgerr": 1}))


@router.post("/computers/{aid}/primary-photo", include_in_schema=False)
async def gui_computer_primary(
    aid: str, request: Request, db: Session = Depends(get_db)
) -> RedirectResponse:
    c = get_or_404(db, Computer, aid)
    form = await posted(request)
    c.image = _set_primary_photo("computers", aid, form.get("image", ""))
    add_log(db, aid, "changed the default photo")
    db.commit()
    # From the full-size view, back to the photograph still open, as a rotate comes
    # back: under its new name, because the default is the file named for the item.
    if form.get("next"):
        return back_to(request, f"/computers/{aid}", photo=c.image)
    return back_to(request, f"/computers/{aid}")


@router.post("/computers/{aid}/photo-delete", include_in_schema=False)
async def gui_computer_photo_delete(
    aid: str, request: Request, db: Session = Depends(get_db)
) -> RedirectResponse:
    c = get_or_404(db, Computer, aid)
    form = await posted(request)
    was_primary, new_primary = _delete_image("computers", aid, form.get("image", ""))
    if was_primary:
        c.image = new_primary or ""
    add_log(db, aid, "deleted a photo")
    db.commit()
    return back_to(request, f"/computers/{aid}")


@router.post("/computers/{aid}/photo-reference", include_in_schema=False)
async def gui_computer_photo_reference(
    aid: str, request: Request, db: Session = Depends(get_db)
) -> RedirectResponse:
    c = get_or_404(db, Computer, aid)
    form = await posted(request)
    rel = form.get("image", "")
    if rel not in detect_images("computers", aid):
        raise HTTPException(404, "no such photo for this item")
    on = form.get("set", "1") == "1"
    _mark_reference(rel, on, (form.get("note", "") or "").strip(), c.url or "")
    add_log(
        db, aid, "flagged a photo as a reference image" if on else "unflagged a reference photo"
    )
    db.commit()
    # From the full-size view, back to the same photograph still open.
    if form.get("next"):
        return RedirectResponse(_safe_next(form.get("next", "")), status_code=303)
    return back_to(request, f"/computers/{aid}")


@router.get("/computers/{aid}/edit-photo", response_class=HTMLResponse, include_in_schema=False)
def gui_computer_edit_photo(aid: str, image: str = "") -> RedirectResponse:
    return _photo_edit_redirect("computers", aid, image)


@router.post("/computers/{aid}/photo-rotate", include_in_schema=False)
async def gui_computer_photo_rotate(
    aid: str, request: Request, db: Session = Depends(get_db)
) -> RedirectResponse:
    form = await posted(request)
    _do_photo_rotate(db, Computer, "computers", aid, form)
    return RedirectResponse(_safe_next(form.get("next") or f"/computers/{aid}"), status_code=303)


@router.post("/computers/{aid}/photo-tuneup", include_in_schema=False)
async def gui_computer_photo_tuneup(
    aid: str, request: Request, db: Session = Depends(get_db)
) -> RedirectResponse:
    form = await posted(request)
    _do_photo_tuneup(db, Computer, "computers", aid, form)
    return RedirectResponse(_safe_next(form.get("next") or f"/computers/{aid}"), status_code=303)


@router.post("/computers/{aid}/photo-revert", include_in_schema=False)
async def gui_computer_photo_revert(
    aid: str, request: Request, db: Session = Depends(get_db)
) -> RedirectResponse:
    form = await posted(request)
    _do_photo_revert(db, Computer, "computers", aid, form)
    return RedirectResponse(_safe_next(form.get("next") or f"/computers/{aid}"), status_code=303)


@router.post("/computers/{aid}/photo-crop", include_in_schema=False)
async def gui_computer_photo_crop(
    aid: str, request: Request, db: Session = Depends(get_db)
) -> RedirectResponse:
    form = await posted(request)
    _do_photo_crop(db, Computer, "computers", aid, form)
    return RedirectResponse(_safe_next(form.get("next") or f"/computers/{aid}"), status_code=303)


@router.get("/computers/{aid}/photos.zip", include_in_schema=False)
def gui_computer_photos_zip(aid: str, request: Request, db: Session = Depends(get_db)) -> Response:
    """Its photographs, all of them, in one ZIP and without the watermark (photozip)."""
    return photozip.download(db, request.state.authed, "computers", Computer, aid)


@router.get("/computers/{aid}/label.png", include_in_schema=False)
def gui_computer_label_png(
    aid: str, media: str = "", dpi: int = 0, small: int = 1, db: Session = Depends(get_db)
) -> Response:
    """A machine's label as a bitmap. The first label by default, unlike the PDF: a
    6x4 is printed on a sheet and a bitmap is asked for by the printers that take
    one, which are the small-label printers."""
    source = printing.source_of(db, get_or_404(db, Computer, aid))
    return png_label(
        source.row,
        labels.COMPUTER,
        media,
        dpi,
        parts=source.parts,
        form_factor=source.form_factor,
        small=bool(small),
    )


@router.get("/computers/{aid}/label.pdf", include_in_schema=False)
def gui_computer_label(aid: str, small: int = 0, db: Session = Depends(get_db)) -> Response:
    source = printing.source_of(db, get_or_404(db, Computer, aid))
    pdf = labels.render_pdf(
        source.row,
        source.parts,
        labels.COMPUTER,
        small=bool(small),
        form_factor=source.form_factor,
    )
    return Response(
        pdf,
        media_type="application/pdf",
        headers={"Content-Disposition": f'inline; filename="{aid}{"-small" if small else ""}.pdf"'},
    )


@router.post("/computers/{aid}/duplicate", include_in_schema=False)
def gui_duplicate_computer(aid: str, db: Session = Depends(get_db)) -> RedirectResponse:
    """A second machine of the same model. Its memory and drives come across --
    they describe the build -- but its parts do not: those are tagged objects
    fitted to the original, and the copy starts as an empty chassis to fill. The
    catalogue model comes across for the same reason the model field does; the
    board issue and the chips do not, because those are found by opening this
    machine rather than the one it was copied from."""
    src = get_or_404(db, Computer, aid)
    obj = Computer(asset_id=next_asset_id(db), **_duplicated_fields(src))
    db.add(obj)
    db.flush()
    mods, chips = ramdb.read(db, src)
    ramdb.write(db, obj, mods, chips, src.installed_ram_note or "", src.installed_ram_kb)
    drivedb.write(db, obj, drivedb.read(db, src), src.drives_note or "")
    machinedb.duplicated_from(db, src, obj)
    add_log(db, obj.asset_id, f"created as a duplicate of {aid}", kind="created")
    add_log(db, aid, f"duplicated to {obj.asset_id}", kind="duplicate")
    db.commit()
    return RedirectResponse(f"/computers/{obj.asset_id}", status_code=303)
