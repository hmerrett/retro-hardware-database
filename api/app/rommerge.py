"""Folding the copies an older register kept of a ROM read again into the file they are
reads of (ADR-0064).

Before ADR-0064 a survey kept a new file for every copy of a ROM whose bytes were not
exactly those of a file already kept, and a BIOS read again seldom is: what the bus
floated over empty sockets, and what a BIOS writes into its own shadow copy, change from
one start to the next. This finds those copies by the rule a survey arriving now is
judged by (romreads), and folds each into the oldest file it is a read of. Each survey
that names the copy names that file instead, with the delta that turns the file back
into the copy; the copy's links go to the file; and the copy goes.

It prints what it would do and stops there. With --write it does it, keeping the bytes,
the rows and the links of every copy it folds in a folder beside the files first, with
what it changed written down there, and --undo puts all of that back.

    docker compose exec api python -m app.rommerge                    # report only
    docker compose exec api python -m app.rommerge --write            # fold them
    docker compose exec api python -m app.rommerge --undo <folder>    # put them back
"""

from __future__ import annotations

import json
import shutil
import sys
from collections import defaultdict
from datetime import UTC, datetime
from pathlib import Path
from typing import NamedTuple

from sqlalchemy.orm import Session

from . import filesdb, romreads
from .db import SessionLocal
from .models import FileAsset, StoredFile, Survey

# What --write writes down in its folder, for --undo to read.
MANIFEST = "folded.json"
# Survey ROM keys a fold rewrites, and --undo puts back as they were.
ROM_KEYS = ("file", "differs", "delta")


class Fold(NamedTuple):
    """One copy to fold, the file it is a read of, how many bytes they differ in, and the
    surveys naming the copy, as (survey id, which of its ROMs)."""

    copy: StoredFile
    into: StoredFile
    differs: int
    named_by: list[tuple[int, int]]


def _bytes(row: StoredFile) -> bytes | None:
    try:
        return filesdb.path_of(row).read_bytes()
    except OSError:
        return None


def _links(db: Session) -> dict[int, set[str]]:
    out: dict[int, set[str]] = defaultdict(set)
    for fid, aid in db.query(FileAsset.file_id, FileAsset.asset_id):
        out[fid].add(aid)
    return out


def _roms(s: Survey) -> list[dict[str, object]]:
    roms = json.loads(s.roms or "[]")
    return roms if isinstance(roms, list) else []


def _named_by(db: Session) -> dict[int, list[tuple[int, int]]]:
    out: dict[int, list[tuple[int, int]]] = defaultdict(list)
    for s in db.query(Survey).order_by(Survey.id):
        for n, rom in enumerate(_roms(s)):
            fid = rom.get("file")
            if isinstance(fid, int):
                out[fid].append((s.id, n))
    return out


def plan(db: Session) -> list[Fold]:
    """Every ROM a survey kept that is another such ROM read again, oldest kept first,
    and the file each folds into: the oldest of those it is a read of that shares an
    owner with it, and otherwise the fewest bytes apart."""
    links = _links(db)
    named = _named_by(db)
    kept: list[tuple[StoredFile, bytes]] = []
    folds: list[Fold] = []
    for row in db.query(StoredFile).filter(StoredFile.digest != "").order_by(StoredFile.id):
        data = _bytes(row)
        if data is None:
            continue
        best: tuple[tuple[bool, int, int], StoredFile, int] | None = None
        for other, other_data in kept:
            if other.size != row.size:
                continue
            apart = romreads.differs(other_data, data)
            if apart is None:
                continue
            rank = (not links[other.id] & links[row.id], apart, other.id)
            if best is None or rank < best[0]:
                best = (rank, other, apart)
        if best is None:
            kept.append((row, data))
        else:
            folds.append(Fold(row, best[1], best[2], named.get(row.id, [])))
    return folds


def _row(row: StoredFile) -> dict[str, object]:
    return {
        "id": row.id,
        "stored": row.stored,
        "filename": row.filename,
        "size": row.size,
        "note": row.note,
        "created_at": row.created_at.isoformat() if row.created_at else None,
        "public": row.public,
        "digest": row.digest,
    }


def write(db: Session, folds: list[Fold], folder: Path) -> list[dict[str, object]]:
    """Fold them, keeping what --undo needs in `folder` first: each copy's bytes under its
    stored name, and MANIFEST. The bytes of the copies leave the files only once the
    database has committed. Returns what MANIFEST says."""
    folder.mkdir(parents=True, exist_ok=False)
    links = _links(db)
    surveys = {s.id: s for s in db.query(Survey)}
    done: list[dict[str, object]] = []
    for fold in folds:
        copy_data, into_data = _bytes(fold.copy), _bytes(fold.into)
        if copy_data is None or into_data is None:
            continue
        shutil.copy2(filesdb.path_of(fold.copy), folder / fold.copy.stored)
        added = sorted(links[fold.copy.id] - links[fold.into.id])
        renamed: list[dict[str, object]] = []
        for sid, n in fold.named_by:
            s = surveys.get(sid)
            roms = _roms(s) if s is not None else []
            if s is None or n >= len(roms):
                continue
            rom = roms[n]
            renamed.append({"survey": sid, "rom": n, "was": {k: rom.get(k) for k in ROM_KEYS}})
            kept_delta = rom.get("delta")
            read = (
                romreads.rebuilt(copy_data, kept_delta)
                if isinstance(kept_delta, str) and kept_delta
                else copy_data
            )
            rom["file"] = fold.into.id
            rom.pop("differs", None)
            rom.pop("delta", None)
            if read != into_data:
                rom["differs"] = sum(1 for a, b in zip(into_data, read, strict=True) if a != b)
                rom["delta"] = romreads.delta(into_data, read)
            s.roms = json.dumps(roms)
        for aid in added:
            filesdb.link(db, fold.into.id, aid)
        links[fold.into.id] |= set(added)
        db.query(FileAsset).filter(FileAsset.file_id == fold.copy.id).delete(
            synchronize_session=False
        )
        db.delete(fold.copy)
        done.append(
            {
                "file": _row(fold.copy),
                "into": fold.into.id,
                "differs": fold.differs,
                "links": sorted(links[fold.copy.id]),
                "added": added,
                "surveys": renamed,
            }
        )
    (folder / MANIFEST).write_text(json.dumps({"folded": done}, indent=1))
    db.commit()
    for item in done:
        file = item["file"]
        assert isinstance(file, dict)
        (filesdb.FILES_DIR / str(file["stored"])).unlink(missing_ok=True)
    return done


def undo(db: Session, folder: Path) -> int:
    """Put back what one --write folded, from its folder: each copy's row with its own id,
    its bytes, its links, and every survey ROM it renamed as it was, and take away the
    links the fold gave the file it went into. A copy that is back already is left as it
    is. Returns how many it put back."""
    done = json.loads((folder / MANIFEST).read_text())["folded"]
    back = 0
    for item in done:
        f = item["file"]
        if db.get(StoredFile, f["id"]) is not None:
            continue
        shutil.copy2(folder / f["stored"], filesdb.FILES_DIR / f["stored"])
        db.add(
            StoredFile(
                id=f["id"],
                stored=f["stored"],
                filename=f["filename"],
                size=f["size"],
                note=f["note"],
                created_at=datetime.fromisoformat(f["created_at"]) if f["created_at"] else None,
                public=f["public"],
                digest=f["digest"],
            )
        )
        db.flush()
        for aid in item["links"]:
            filesdb.link(db, f["id"], aid)
        for aid in item["added"]:
            filesdb.unlink(db, item["into"], aid)
        for renamed in item["surveys"]:
            s = db.get(Survey, renamed["survey"])
            roms = _roms(s) if s is not None else []
            if s is None or renamed["rom"] >= len(roms):
                continue
            rom = roms[renamed["rom"]]
            for k in ROM_KEYS:
                rom.pop(k, None)
                if renamed["was"].get(k) is not None:
                    rom[k] = renamed["was"][k]
            s.roms = json.dumps(roms)
        back += 1
    db.commit()
    return back


def _line(fold: Fold, links: dict[int, set[str]]) -> str:
    owners = ", ".join(sorted(links[fold.copy.id])) or "nothing"
    surveys = ", ".join(str(sid) for sid, _ in fold.named_by) or "none"
    return (
        f"#{fold.copy.id} {fold.copy.filename} ({owners}), {fold.copy.size} bytes"
        f" -> #{fold.into.id} {fold.into.filename}: {fold.differs} bytes apart;"
        f" surveys {surveys}"
    )


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    db = SessionLocal()
    try:
        if argv[:1] == ["--undo"]:
            if len(argv) != 2:
                print("--undo wants the folder a --write made, by its name.")
                return 2
            # A folder beside the files, by its name alone, whatever path it came with.
            back = undo(db, filesdb.FILES_DIR / Path(argv[1]).name)
            print(f"Put back {back} file(s).")
            return 0
        folds = plan(db)
        links = _links(db)
        for fold in folds:
            print(_line(fold, links))
        if not folds:
            print("No ROM a survey kept is another one read again.")
            return 0
        freed = sum(fold.copy.size for fold in folds)
        into = len({fold.into.id for fold in folds})
        if "--write" in argv:
            stamp = datetime.now(UTC).strftime("%Y%m%d-%H%M%S")
            folder = filesdb.FILES_DIR / f"folded-{stamp}"
            done = write(db, folds, folder)
            print(f"\nFolded {len(done)} copies into {into} file(s), {freed} bytes.")
            print(f"Undo with: python -m app.rommerge --undo {folder.name}")
        else:
            print(
                f"\n{len(folds)} copies would fold into {into} file(s), {freed} bytes."
                " Re-run with --write to fold them."
            )
    finally:
        db.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
