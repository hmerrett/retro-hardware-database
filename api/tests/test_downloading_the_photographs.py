"""An item's photographs, all of them, in one ZIP file and without the watermark
(MANUAL §10, "Downloading them all").

The watermark is only ever on a copy made as a photograph is served, so what the
ZIP holds is the files the register keeps. That is the reason it is an
administrator's alone: these tests hold who is shown the button and who is let
through the address as firmly as they hold what is in the file."""

import io
import re
import zipfile
from datetime import datetime

import pytest
from PIL import Image

from app.common import IMAGES_DIR
from app.models import LogEntry, LogPhoto
from app.db import SessionLocal
from conftest import as_viewer, content, log_out

KINDS = ("computers", "parts", "locations")


def photograph(shade=0):
    buf = io.BytesIO()
    Image.new("RGB", (120, 80), (110, 90 + shade, 70)).save(buf, "JPEG", quality=92)
    return buf.getvalue()


def add_photos(client, kind, aid, n=1):
    for i in range(n):
        r = client.post(
            f"/{kind}/{aid}/photo",
            files={"photos": (f"shot{i}.jpg", photograph(i), "image/jpeg")},
            follow_redirects=False,
        )
        assert r.status_code in (200, 303), r.text
    return re.findall(r'data-rel="([^"]+)"', content(client.get(f"/{kind}/{aid}").text))


def add_history_photos(client, kind, aid, n=1, message="recapped it"):
    r = client.post(
        f"/{kind}/{aid}/note",
        data={"message": message},
        files=[("photos", (f"note{i}.jpg", photograph(10 + i), "image/jpeg")) for i in range(n)],
        follow_redirects=False,
    )
    assert r.status_code in (200, 303), r.text


def dated(aid, message, when):
    """Put the history entry carrying this message on another day."""
    with SessionLocal() as db:
        row = db.query(LogEntry).filter_by(asset_id=aid, message=message).one()
        row.created_at = when
        db.commit()


def zipped(client, kind, aid):
    r = client.get(f"/{kind}/{aid}/photos.zip")
    assert r.status_code == 200, r.text
    return r, zipfile.ZipFile(io.BytesIO(r.content))


@pytest.fixture
def item(client, computer, part):
    """A thing of each kind that has photographs, by kind."""

    def make(kind):
        if kind == "computers":
            return computer(model="PC1512")["asset_id"]
        if kind == "parts":
            return part(model="TVGA8900", type="video")["asset_id"]
        return client.post("/api/locations", json={"name": "Shelf", "kind": "shelf"}).json()[
            "asset_id"
        ]

    return make


# --- what is in the file -----------------------------------------------------


@pytest.mark.parametrize("kind", KINDS)
def test_an_administrator_gets_the_photographs_in_a_zip_named_for_the_tag(client, item, kind):
    aid = item(kind)
    add_photos(client, kind, aid, 2)
    r, z = zipped(client, kind, aid)
    assert r.headers["content-type"] == "application/zip"
    assert r.headers["content-disposition"] == f'attachment; filename="{aid}-photos.zip"'
    assert len(z.namelist()) == 2


def test_the_photographs_are_the_files_the_register_keeps_without_the_watermark(client, item):
    aid = item("computers")
    rels = add_photos(client, "computers", aid, 2)
    _, z = zipped(client, "computers", aid)
    for rel in rels:
        kept = (IMAGES_DIR / rel).read_bytes()
        assert z.read(rel.split("/")[-1]) == kept
        # And that is not what a page is served: the served copy carries the mark.
        assert client.get(f"/images/{rel}").content != kept


def test_a_crop_or_a_rotation_made_on_the_site_is_in_them(client, item):
    aid = item("parts")
    (rel,) = add_photos(client, "parts", aid)
    before = (IMAGES_DIR / rel).read_bytes()
    client.post(f"/parts/{aid}/photo-rotate", data={"image": rel, "dir": "cw"})
    _, z = zipped(client, "parts", aid)
    got = z.read(rel.split("/")[-1])
    assert got != before
    assert Image.open(io.BytesIO(got)).size == (80, 120)


def test_each_keeps_its_name_so_the_default_photo_is_named_for_the_tag_alone(client, item):
    aid = item("computers")
    add_photos(client, "computers", aid, 3)
    _, z = zipped(client, "computers", aid)
    assert z.namelist() == [f"{aid}.jpg", f"{aid}-2.jpg", f"{aid}-3.jpg"]


def test_reference_images_are_left_out(client, item):
    aid = item("computers")
    rels = add_photos(client, "computers", aid, 2)
    client.post(f"/computers/{aid}/photo-reference", data={"image": rels[1], "set": "1"})
    _, z = zipped(client, "computers", aid)
    assert z.namelist() == [f"{aid}.jpg"]


def test_the_history_photographs_are_in_a_folder_named_for_the_day_of_their_entry(client, item):
    aid = item("parts")
    add_photos(client, "parts", aid)
    add_history_photos(client, "parts", aid, 2, message="before the recap")
    add_history_photos(client, "parts", aid, 1, message="found like this")
    dated(aid, "before the recap", datetime(2026, 3, 14, 9, 30))
    dated(aid, "found like this", datetime(2026, 1, 2, 18, 0))
    _, z = zipped(client, "parts", aid)
    assert z.namelist() == [
        f"{aid}.jpg",
        "history/2026-01-02-1.jpg",
        "history/2026-03-14-1.jpg",
        "history/2026-03-14-2.jpg",
    ]
    with SessionLocal() as db:
        first = db.query(LogPhoto).join(LogEntry).filter(LogEntry.message == "found like this")
        rel = first.one().rel
    assert z.read("history/2026-01-02-1.jpg") == (IMAGES_DIR / rel).read_bytes()


def test_the_photographs_go_uncompressed_since_a_jpeg_would_not_get_smaller(client, item):
    aid = item("computers")
    add_photos(client, "computers", aid)
    _, z = zipped(client, "computers", aid)
    assert {i.compress_type for i in z.infolist()} == {zipfile.ZIP_STORED}


def test_nothing_in_between_keeps_a_copy(client, item):
    aid = item("computers")
    add_photos(client, "computers", aid)
    r, _ = zipped(client, "computers", aid)
    assert r.headers["cache-control"] == "private, no-store"


# --- the button --------------------------------------------------------------


def button(client, kind, aid):
    return f'href="/{kind}/{aid}/photos.zip"' in content(client.get(f"/{kind}/{aid}").text)


@pytest.mark.parametrize("kind", KINDS)
def test_an_administrator_has_download_all_in_the_photographs_panel(client, item, kind):
    aid = item(kind)
    add_photos(client, kind, aid)
    page = content(client.get(f"/{kind}/{aid}").text)
    assert button(client, kind, aid)
    link = re.search(rf'<a [^>]*href="/{kind}/{aid}/photos.zip"[^>]*>(.*?)</a>', page, re.S)
    assert "Download all" in link[1]
    assert "title=" in link[0]


def test_an_item_with_no_photographs_has_no_button(client, item):
    aid = item("computers")
    assert not button(client, "computers", aid)
    assert client.get(f"/computers/{aid}/photos.zip").status_code == 404


def test_an_item_with_only_reference_images_has_no_button(client, item):
    aid = item("parts")
    (rel,) = add_photos(client, "parts", aid)
    client.post(f"/parts/{aid}/photo-reference", data={"image": rel, "set": "1"})
    assert not button(client, "parts", aid)
    assert client.get(f"/parts/{aid}/photos.zip").status_code == 404


def test_an_item_photographed_only_in_its_history_has_one_too(client, item):
    aid = item("computers")
    add_history_photos(client, "computers", aid)
    assert button(client, "computers", aid)
    _, z = zipped(client, "computers", aid)
    assert [n.split("/")[0] for n in z.namelist()] == ["history"]


# --- nobody else -------------------------------------------------------------


@pytest.mark.parametrize("kind", KINDS)
def test_a_visitor_is_not_shown_the_button_and_is_sent_to_log_in(client, item, kind):
    aid = item(kind)
    add_photos(client, kind, aid)
    # A location's page is the owner's unless Show locations is on, so a visitor
    # is let onto it here to see that the button is not.
    r = client.post("/settings/server", data={"public_locations": "1"}, follow_redirects=False)
    assert r.status_code == 303, r.text
    log_out(client)
    assert client.get(f"/{kind}/{aid}").status_code == 200
    assert not button(client, kind, aid)
    r = client.get(f"/{kind}/{aid}/photos.zip", follow_redirects=False)
    assert r.status_code == 303
    assert r.headers["location"].startswith("/login")


@pytest.mark.parametrize("kind", KINDS)
def test_a_viewer_is_not_shown_the_button_and_is_refused(client, item, kind):
    aid = item(kind)
    add_photos(client, kind, aid)
    as_viewer(client)
    assert not button(client, kind, aid)
    assert client.get(f"/{kind}/{aid}/photos.zip", follow_redirects=False).status_code == 403
