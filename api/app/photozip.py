"""One item's photographs, all of them, in one ZIP file, without the watermark.

The watermark is only ever on a copy, made as a photograph is served; the file the
register keeps is never marked (photos.py). So the photographs without the mark are
simply the files on disk, and this is the one place they leave the register as they
are. That is why it is an administrator's: the gate keeps the address from visitors
and viewers (auth._public_page), and the route asks again.

Reference images are left out. They are somebody else's pictures of the model rather
than this collection's of this unit, and were never marked in the first place. The
photographs on the item's history go in a folder of their own, named for the day of
their entry, because the names they are stored under are the entry's row id and say
nothing to whoever opens the folder.
"""

from __future__ import annotations

import tempfile
import zipfile
from collections.abc import Iterator
from pathlib import Path
from typing import IO

from fastapi import HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from .common import IMAGES_DIR
from .models import Computer, Location, LogEntry, LogPhoto, Part
from .photos import detect_images, is_reference
from .register import get_or_404

HISTORY = "history"

# What is read off the temporary file at a time on the way out.
_CHUNK = 1 << 20


def contents(db: Session, kind: str, aid: str) -> list[tuple[str, Path]]:
    """(name in the ZIP, file on disk) for everything the item's ZIP holds, in order:
    the gallery's photographs in the order the page shows them, then the history's,
    oldest first."""
    own = [
        (Path(rel).name, IMAGES_DIR / rel)
        for rel in detect_images(kind, aid)
        if not is_reference(rel)
    ]
    rows = (
        db.query(LogEntry.created_at, LogPhoto.rel)
        .join(LogPhoto, LogPhoto.log_id == LogEntry.id)
        .filter(LogEntry.asset_id == aid)
        .order_by(LogEntry.created_at, LogEntry.id, LogPhoto.id)
        .all()
    )
    # Numbered within a day rather than by entry: two entries on one afternoon are
    # one afternoon's photographs to whoever is reading the folder.
    history: list[tuple[str, Path]] = []
    per_day: dict[str, int] = {}
    for created_at, rel in rows:
        if is_reference(rel):
            continue
        day = created_at.date().isoformat() if created_at else "undated"
        per_day[day] = per_day.get(day, 0) + 1
        name = f"{HISTORY}/{day}-{per_day[day]}{Path(rel).suffix.lower()}"
        history.append((name, IMAGES_DIR / rel))
    # A row whose file has gone is left out rather than failing the whole download.
    return [(name, path) for name, path in own + history if path.is_file()]


def zippable(db: Session, kind: str, aid: str) -> bool:
    """Whether the item's ZIP would hold anything, which is when the button is
    offered: an item photographed only in its history has one too."""
    return bool(contents(db, kind, aid))


def _write(entries: list[tuple[str, Path]], out: IO[bytes]) -> None:
    # Stored rather than deflated: a JPEG is already as small as deflate would make
    # it, so compressing would spend the server's time to save nothing.
    # strict_timestamps off, because a ZIP cannot date a file before 1980 and a
    # photograph restored from an old backup can claim to be older.
    with zipfile.ZipFile(out, "w", zipfile.ZIP_STORED, strict_timestamps=False) as z:
        for name, path in entries:
            z.write(path, name)


def _streamed(f: IO[bytes]) -> Iterator[bytes]:
    try:
        f.seek(0)
        while chunk := f.read(_CHUNK):
            yield chunk
    finally:
        f.close()


def download(
    db: Session,
    authed: bool,
    kind: str,
    model: type[Computer] | type[Part] | type[Location],
    aid: str,
) -> StreamingResponse:
    """The ZIP, for the route to hand back.

    Written to an anonymous temporary file and read back out, rather than held in
    memory: twenty photographs off a phone are a hundred megabytes. The file has no
    name to leak, and it goes when it is closed, which the stream does when it ends
    or when the browser gives up on it."""
    # The gate keeps this address from everybody else already; this is the second
    # lock, and it answers as though there were nothing here, before looking.
    if not authed:
        raise HTTPException(404)
    # The tag as the register holds it, not as it was typed: the photographs are
    # filed under that, and it is what the file is named for.
    aid = get_or_404(db, model, aid).asset_id
    entries = contents(db, kind, aid)
    if not entries:
        raise HTTPException(404, "no photographs to download")
    f = tempfile.TemporaryFile()  # noqa: SIM115 -- outlives this call: _streamed closes it
    try:
        _write(entries, f)
        size = f.tell()
    except BaseException:
        f.close()
        raise
    return StreamingResponse(
        _streamed(f),
        media_type="application/zip",
        headers={
            "Content-Disposition": f'attachment; filename="{aid}-photos.zip"',
            "Content-Length": str(size),
            # The photographs without the mark: nothing between here and the browser
            # is to keep a copy to hand to anybody else.
            "Cache-Control": "private, no-store",
        },
    )
