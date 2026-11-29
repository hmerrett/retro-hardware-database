"""Test fixtures: the whole app against a MariaDB database.

The engine is built from DATABASE_URL when app.db is imported, so the environment
has to be set before anything from app is imported -- hence the assignments above
the imports. The suite runs on MariaDB, the engine production uses, and builds its
schema by running the real Alembic migrations, so every run also proves the
migrations reach head and match the models. Point DATABASE_URL at a MariaDB
database the tests may build and empty (CI provides one; locally, the compose db).
"""

import os
import re
import tempfile
from pathlib import Path

_TMP = Path(tempfile.mkdtemp(prefix="rhdb-test-"))
_DB_URL = os.environ.get("DATABASE_URL", "")
if not _DB_URL or _DB_URL.startswith("sqlite"):
    raise RuntimeError(
        "The test suite runs against MariaDB. Set DATABASE_URL to a MariaDB "
        "database the tests can build and empty, e.g. "
        "mysql+pymysql://root:pw@db:3306/retro_test"
    )
os.environ["RHDB_IMAGES_DIR"] = str(_TMP / "images")
# An empty branding directory, which is what an installation that has not put its
# own logo in has. It must exist before the app is imported: the static mount is
# built at start-up and only looks here if there is a here to look in.
(_TMP / "branding").mkdir(parents=True, exist_ok=True)
os.environ["RHDB_BRANDING_DIR"] = str(_TMP / "branding")
os.environ["RHDB_FILES_DIR"] = str(_TMP / "files")
# Where GoAccess writes its report, and nothing there: /traffic is walked with the
# rest of the pages as it is before the first report, which is the site's own page.
# A report left on the machine running the suite would put GoAccess's markup in the
# walk instead, and the report has tests of its own (ADR-0033).
os.environ["RHDB_STATS_DIR"] = str(_TMP / "stats")
os.environ["RHDB_BASE_URL"] = "https://example.test"
os.environ.pop("RHDB_AUTH_USER", None)
os.environ.pop("RHDB_AUTH_PASSWORD", None)
# And the print and survey agents, for the same reason and one more: a developer
# running the suite on the box the site is deployed on has real ones in their own
# .env, and a test about what agents exist would pass in CI and fail there -- or,
# worse, the other way round. The suite starts with none, and the tests that want
# one say so.
os.environ.pop("RHDB_PRINT_AGENTS", None)
os.environ.pop("RHDB_SURVEY_AGENTS", None)
os.environ.pop("RHDB_OPEN", None)
os.environ.pop("RHDB_API_TOKEN", None)

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy import event, text

from app import main, settings
from app.accounts import firstrun, store
from app.accounts.roles import ADMIN, SITE, VIEWER
from app.db import Base, SessionLocal, engine
from app.models import Membership, User

_ALEMBIC_INI = Path(__file__).resolve().parent.parent / "alembic.ini"


@event.listens_for(engine, "connect")
def _read_committed(dbapi_connection, _record):
    """Many tests hold the long-lived `db` fixture session and then make writes
    through the app's own session (the `client`). Under MariaDB's default
    REPEATABLE READ the `db` session keeps reading the snapshot its transaction
    opened with and never sees those writes. READ COMMITTED matches how the app
    actually behaves -- a fresh session per request -- so the observing session
    sees committed writes. SQLite's visibility model made this moot."""
    cur = dbapi_connection.cursor()
    cur.execute("SET SESSION TRANSACTION ISOLATION LEVEL READ COMMITTED")
    cur.close()


def _reset_and_migrate():
    """Empty the database, then bring it to head with the real migrations, so the
    schema under test is the one the migrations produce."""
    with engine.begin() as conn:
        conn.execute(text("SET FOREIGN_KEY_CHECKS=0"))
        for (name,) in conn.execute(text("SHOW TABLES")).all():
            conn.execute(text(f"DROP TABLE IF EXISTS `{name}`"))
        conn.execute(text("SET FOREIGN_KEY_CHECKS=1"))
    cfg = Config(str(_ALEMBIC_INI))
    # script_location is relative in alembic.ini and would otherwise resolve from
    # the working directory (the suite runs from the repo root, not api/).
    cfg.set_main_option("script_location", str(_ALEMBIC_INI.parent / "migrations"))
    command.upgrade(cfg, "head")


def served(client, page):
    """A page together with the static CSS/JS it links, so an assertion about a
    style or a script holds whether that content is inline or in a static file.
    Lets these tests keep checking what actually reaches the browser as the CSS
    and JS move out of the templates."""
    out = [page]
    for url in re.findall(r'(?:href|src)="(/static/[^"?#]+\.(?:css|js))', page):
        out.append(client.get(url).text)
    return "\n".join(out)


def content(page):
    """The page itself, without the chrome around it.

    An assertion that something is *not* shown has to say where it is not shown:
    the side rail carries the owner's recent items on every page, so a bare "this
    asset id is not in the response" now asks a question about the whole window
    rather than about the page in it. This is the page in it -- `<main>` -- which
    is what those assertions always meant.
    """
    return page.split("<main", 1)[1].split("</main>", 1)[0]


@pytest.fixture(scope="session", autouse=True)
def _schema():
    _reset_and_migrate()
    yield


@pytest.fixture(autouse=True)
def _clean_tables():
    """Every test starts with an empty register."""
    yield
    with engine.begin() as conn:
        for table in reversed(Base.metadata.sorted_tables):
            conn.execute(table.delete())


@pytest.fixture(autouse=True)
def _reset_login_limiter():
    """The login limiter is module-level, shared state; clear it so one test's
    failed logins don't count against another's."""
    # main.auth, not main: the gate and the login route read these from the auth
    # module's own globals, so that is the only place a patch or a reset bites.
    main.auth._login_limiter._hits.clear()
    yield


@pytest.fixture(autouse=True)
def _reset_settings_cache():
    """The settings are read once per process and kept (ADR-0023), and the tables
    are emptied between tests -- so without this a test inherits whatever the last
    one saved, from a cache whose rows have since been deleted."""
    settings.forget()
    yield
    settings.forget()


# Every account the suite makes has this password, hashed once for the whole run:
# argon2 is slow on purpose, and a hash per test would be a minute of the suite
# spent proving that. The tests about passwords make their own.
PASSWORD = "a password for the suite"
_HASH = store.hash_password(PASSWORD)


def account(username="owner", role=ADMIN, active=True):
    """An account, written straight to the tables. Returns its username."""
    with SessionLocal() as db:
        user = User(
            username=username,
            password_hash=_HASH,
            active=active,
            created_at=store._now(),
        )
        db.add(user)
        db.flush()
        db.add(Membership(user_id=user.id, site_id=SITE, role=role))
        db.commit()
    return username


def sign_in(client, username="owner"):
    """Give this client a session for an account that already exists."""
    with SessionLocal() as db:
        key = store.open_session(db, store.find(db, username))
    client.cookies.set(main.auth.COOKIE, key)
    return key


def log_out(client):
    """Everything after this is asked by somebody who is not signed in."""
    client.cookies.delete(main.auth.COOKIE)


def as_viewer(client, username="viewer"):
    """Everything after this is asked by a signed-in viewer."""
    with SessionLocal() as db:
        exists = store.find(db, username) is not None
    if not exists:
        account(username, VIEWER)
    sign_in(client, username)


@pytest.fixture(autouse=True)
def _reset_accounts():
    """Whether there are accounts is kept once it is true (firstrun), and the tables
    are emptied between tests, so each test starts by asking again."""
    firstrun.forget()
    yield
    firstrun.forget()


@pytest.fixture
def client():
    """The app, signed in as an administrator: most of the suite is about what the
    owner can do. `log_out` and `as_viewer` are the other two readers."""
    account("owner", ADMIN)
    with TestClient(main.app) as c:
        sign_in(c)
        yield c


@pytest.fixture
def fresh_client():
    """The app as a new installation meets it: no accounts at all."""
    with TestClient(main.app) as c:
        yield c


@pytest.fixture
def db():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture
def computer(client):
    """A saved computer, as the API creates one."""

    def make(**fields):
        body = {"manufacturer": "Acme", "model": "Test"} | fields
        r = client.post("/api/computers", json=body)
        assert r.status_code == 200, r.text
        return r.json()

    return make


@pytest.fixture
def part(client):
    def make(**fields):
        body = {"type": "other", "model": "Widget"} | fields
        r = client.post("/api/parts", json=body)
        assert r.status_code == 200, r.text
        return r.json()

    return make


@pytest.fixture
def a_page_of_everything(client, computer, part, monkeypatch):
    """One machine with a part on it, so the forms, the item pages and the lists
    all render the controls they only have when there is something to show."""
    made = computer(manufacturer="Amstrad", model="PC1512")
    card = part(
        manufacturer="Trident", model="TVGA8900", type="video", computer_id=made["asset_id"]
    )
    # A file on the card, so the list has a row and the file has a page of its own:
    # the one page with every control a file has (ADR-0028).
    client.post(
        "/files",
        files={"uploads": ("tvga8900.img", b"\0" * 1_474_560)},
        data={"aid": card["asset_id"], "note": "DOS drivers"},
        follow_redirects=False,
    )
    fid = client.get("/api/files").json()[0]["id"]
    # And a Markdown file and a plain one, read as pages of the register (ADR-0035):
    # a table, a link out, a picture and some HTML, each of which the page has to
    # draw without a style attribute, a fetch or an unnamed control.
    for name, body in (
        (
            "README.md",
            b"# Setup\n\n| Jumper | Port |\n|:--|--:|\n| JP1 | 240 |\n\n"
            b"![The card](card.jpg) [VOGONS](https://www.vogons.org/) <b>bold</b>\n\n"
            b"```\npgusinit /p240\n```\n",
        ),
        ("README.TXT", b"JP1  1-2  Port 240h\nSee www.vogons.org\n"),
        # And a ROM, whose page shows the words in it: a panel that scrolls sideways,
        # so a region the Tab key has to reach and something has to name.
        ("BIOS.BIN", b"\xea\x5b\xe0\0\xf0Award Modular BIOS v4.51PG\0" + b"\xff" * 256),
    ):
        client.post(
            "/files",
            files={"uploads": (name, body)},
            data={"aid": card["asset_id"]},
            follow_redirects=False,
        )
    texts = {f["filename"]: f["id"] for f in client.get("/api/files").json()}
    with SessionLocal() as db:
        owner = store.find(db, "owner")
        store.make_token(db, owner, "tool server")
        owner_id = owner.id
    # Where the machine is kept: a shelf in a room, so the location page has a path
    # to draw and something in it, and a round of the audit that found the machine
    # there, for the report (ADR-0034).
    room = client.post("/api/locations", json={"name": "Workshop", "kind": "room"}).json()
    shelf = client.post(
        "/api/locations", json={"name": "Shelf 2", "kind": "shelf", "parent": room["asset_id"]}
    ).json()
    client.patch(f"/api/computers/{made['asset_id']}", json={"location": shelf["asset_id"]})
    for code in (shelf["asset_id"], made["asset_id"], "NOT-A-TAG"):
        client.post("/audit/scan", data={"code": code}, follow_redirects=False)
    report = client.post("/audit/finish", follow_redirects=False).headers["location"]
    # Two surveys, so the Surveys pages are walked with the rest (ADR-0043): one filed
    # against the machine with a disk nobody answered for, which draws the answer
    # forms and the bench menu, and one that waits for a machine, which draws File.
    client.post("/api/locations", json={"name": "Bench 1", "kind": "bench"})
    monkeypatch.setenv("RHDB_SURVEY_AGENTS", "walk:key-walk")
    surveyed = []
    for tag, serial in ((made["asset_id"], "WALK-1"), ("", "WALK-2")):
        text = (
            f"DIAG 1.0\r\n\r\n[RHDB]\r\nTAG={tag}\r\nRESULT=PASS\r\nTESTS=1\r\n"
            f"TEST_CPU=PASS\r\nDISK1_MODEL=QUANTUM FIREBALL\r\nDISK1_SERIAL={serial}\r\n"
            "DISK1_TYPE=ATA\r\nVIDEO=VGA\r\nCOM1=03F8 16550A IRQ4\r\n"
        )
        sent = client.post(
            "/api/survey/agent/surveys",
            files={"report": ("RH.TXT", text.encode(), "text/plain")},
            headers={"Authorization": "Bearer key-walk"},
        )
        surveyed.append(f"/surveys/{sent.json()['surveys'][0]['id']}")
    return [
        "/",
        "/items",
        "/machines",
        "/machines/vic-20",
        "/projects",
        "/projects/new",
        "/files",
        f"/files/{fid}",
        f"/files/{texts['README.md']}/view/README.md",
        f"/files/{texts['README.TXT']}/view/README.TXT",
        f"/files/{texts['BIOS.BIN']}",
        "/stats",
        # Before GoAccess has written a report: the site's own page, saying so.
        "/traffic",
        "/for-sale",
        f"/computers/{made['asset_id']}",
        f"/computers/{made['asset_id']}/edit",
        "/computers/new",
        "/parts/new",
        f"/parts/{card['asset_id']}",
        f"/parts/{card['asset_id']}/edit",
        "/locations",
        f"/locations/{shelf['asset_id']}",
        f"/locations/{shelf['asset_id']}/edit",
        "/locations/new",
        "/audit",
        report,
        # The account pages, with a token on the list so its revoke button is drawn.
        "/settings/users",
        f"/settings/users/{owner_id}",
        "/settings/account",
        "/surveys",
        "/surveys/seen",
        *surveyed,
        # The item pages a tab at a time, which choosing tabs keeps for the rest of
        # this client's walk: last, so every page above is read as one page.
        *[
            f"/{kind}/{aid}?layout=tabs&tab={tab}"
            for kind, aid in (("computers", made["asset_id"]), ("parts", card["asset_id"]))
            for tab in ("details", "work", "files", "history")
        ],
    ]
