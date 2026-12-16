"""A ROM a survey sends again is the file already kept (MANUAL §23, "ROMs"; ADR-0064).

A copy of a BIOS holds more than the ROM: what the bus floated where nothing is fitted
below it, and what the BIOS wrote into its own shadow copy as it started. Neither is the
ROM changing, so a copy that differs from a kept ROM only there is that ROM read again,
and one burnt again (its checksum put right) is a ROM of its own.

The ROMs here are made up, with the shapes real ones were seen to have: a 5150's empty
sockets reading C2h with a stray or two, an Award BIOS's shadow copy a few hundred bytes
different from one start to the next, a disk table patched with the checksum put right.
"""

import json
import random

import pytest

from app import filesdb, rommerge, romreads
from app.models import Survey
from conftest import log_out
from survey_reports import AGENTS, survey

XT = 64 * 1024
XT_ROM = 40 * 1024  # F6000 to the top, as on a 5150: BASIC and the BIOS
SHADOWED = 128 * 1024


@pytest.fixture(autouse=True)
def agents(monkeypatch):
    monkeypatch.setenv("RHDB_SURVEY_AGENTS", AGENTS)


def burnt(size: int, seed: int = 1) -> bytes:
    """A ROM as it was burnt: anything at all, summing to zero."""
    body = bytearray(random.Random(seed).randbytes(size - 1))
    body.append(-sum(body) % 256)
    return bytes(body)


def checksum_put_right(rom: bytearray) -> bytes:
    rom[-1] = (rom[-1] - sum(rom)) % 256
    return bytes(rom)


def floated(size: int, byte: int = 0xC2, strays: int = 0, seed: int = 0) -> bytes:
    """What the bus floats to over empty sockets: one byte, and a stray or two."""
    out = bytearray([byte]) * size
    r = random.Random(seed)
    for _ in range(strays):
        out[r.randrange(size)] = 0x8E
    return bytes(out)


def xt_copy(seed: int, byte: int = 0xC2, rom: bytes | None = None) -> bytes:
    """A survey's copy of F000 on a 5150: 24K of empty sockets, then the ROM."""
    return floated(XT - XT_ROM, byte, strays=12, seed=seed) + (rom or burnt(XT_ROM))


def shadow_copy(writes: int = 0, seed: int = 0) -> bytes:
    """A BIOS run from shadow RAM, as a survey copies it: unpacked, so it never summed to
    zero, with what the BIOS wrote into it as it started."""
    out = bytearray(random.Random(7).randbytes(SHADOWED))
    if sum(out) % 256 == 0:
        out[0] ^= 1
    r = random.Random(seed)
    for at in r.sample(range(0x10000, 0x18000), writes):
        out[at] ^= 0x5A
    if sum(out) % 256 == 0:
        out[0x10000] ^= 1
    return bytes(out)


def apart(a: bytes, b: bytes) -> int:
    return sum(1 for x, y in zip(a, b, strict=True) if x != y)


def files(client) -> list[dict]:
    r = client.get("/api/files")
    assert r.status_code == 200, r.text
    return r.json()


def surveyed(client, machine: str, copy: bytes, segment: str = "F000") -> dict:
    name = f"BIOS.{segment[:3]}"
    return survey(client, roms=[(name, copy)], TAG=machine, ROM1=f"{segment} {len(copy)} {name}")


class TestTheRule:
    def test_the_same_bytes_are_the_same_rom(self):
        assert romreads.differs(xt_copy(1), xt_copy(1)) == 0

    def test_what_the_bus_floated_below_the_rom_is_not_rom(self):
        """A stray here, another byte altogether there: the ROM above it is the same."""
        assert romreads.differs(xt_copy(1), xt_copy(2)) == apart(xt_copy(1), xt_copy(2)) > 0
        assert romreads.differs(xt_copy(1), xt_copy(2, byte=0xCF)) == XT - XT_ROM

    def test_a_gap_inside_a_rom_is_rom(self):
        """IBM filled the gaps in its PS/2 BIOS with CCh. Patched there, it is a change."""
        rom = bytearray(burnt(XT))
        rom[0x8000:0xA000] = b"\xcc" * 0x2000
        kept = checksum_put_right(rom)
        rom[0x8100:0x8110] = bytes(range(16))
        assert romreads.differs(kept, checksum_put_right(rom)) is None

    def test_erased_space_below_the_rom_is_rom(self):
        """FF is what an erased chip holds, and a module written into it is a change."""
        rom = bytearray(burnt(XT))
        rom[:0x6000] = b"\xff" * 0x6000
        kept = checksum_put_right(rom)
        rom[0x100:0x140] = bytes(range(64))
        assert romreads.differs(kept, checksum_put_right(rom)) is None

    def test_a_copy_the_firmware_wrote_into_is_the_same_rom(self):
        kept, read = shadow_copy(), shadow_copy(writes=373)
        assert romreads.differs(kept, read) == apart(kept, read) >= 373

    def test_a_rom_burnt_again_is_another_rom(self):
        """A disk table patched, and the checksum put right so the BIOS starts."""
        rom = bytearray(burnt(XT))
        kept = bytes(rom)
        rom[0xE6E1:0xE6E4] = b"\xab\x02\x10"
        assert romreads.differs(kept, checksum_put_right(rom)) is None

    def test_another_revision_of_the_chip_is_another_rom(self):
        """Two 5150s, their BIOSes one byte of a part number and the checksum apart, the
        empty sockets below each floating as they please."""
        rom = bytearray(burnt(XT_ROM))
        kept = xt_copy(1, rom=bytes(rom))
        rom[0x8015] ^= 3
        assert romreads.differs(kept, xt_copy(2, rom=checksum_put_right(rom))) is None

    def test_more_than_the_firmware_writes_is_another_rom(self):
        assert romreads.differs(shadow_copy(), shadow_copy(writes=SHADOWED // 64 + 1)) is None

    def test_another_size_is_another_rom(self):
        assert romreads.differs(burnt(XT), burnt(XT)[: XT // 2]) is None

    def test_a_copy_of_nothing_but_the_bus_is_no_rom(self):
        assert romreads.differs(floated(XT), floated(XT, byte=0xCF)) is None

    def test_the_copy_as_it_was_read_comes_back_from_the_file_and_its_delta(self):
        kept, read = shadow_copy(), shadow_copy(writes=373)
        kept_delta = romreads.delta(kept, read)
        assert romreads.rebuilt(kept, kept_delta) == read
        assert len(kept_delta) < 2048

    def test_a_delta_for_a_file_of_another_size_is_refused(self):
        kept_delta = romreads.delta(burnt(XT), burnt(XT, seed=2))
        with pytest.raises(ValueError):
            romreads.rebuilt(burnt(XT // 2), kept_delta)


class TestASurveySendingItAgain:
    def test_a_bios_read_again_is_the_one_file_whatever_the_bus_floated(self, client, computer):
        machine = computer()["asset_id"]
        first = surveyed(client, machine, xt_copy(1))
        again = surveyed(client, machine, xt_copy(2, byte=0xCF))
        (kept,) = files(client)
        assert first["roms"][0]["file"] == again["roms"][0]["file"] == kept["id"]
        assert again["roms"][0]["differs"] == XT - XT_ROM

    def test_one_the_bios_wrote_into_is_the_one_file_too(self, client, computer):
        machine = computer()["asset_id"]
        surveyed(client, machine, shadow_copy(writes=10, seed=1), "E000")
        surveyed(client, machine, shadow_copy(writes=300, seed=2), "E000")
        assert len(files(client)) == 1

    def test_a_rom_burnt_again_is_a_file_of_its_own(self, client, computer):
        machine = computer()["asset_id"]
        rom = bytearray(burnt(XT))
        surveyed(client, machine, bytes(rom))
        rom[0xE6E1:0xE6E4] = b"\xab\x02\x10"
        surveyed(client, machine, checksum_put_right(rom))
        assert len(files(client)) == 2

    def test_another_machine_of_the_same_model_reads_the_one_file_too(self, client, computer):
        first, second = computer()["asset_id"], computer()["asset_id"]
        surveyed(client, first, xt_copy(1))
        surveyed(client, second, xt_copy(2))
        (kept,) = files(client)
        assert sorted(kept["assets"]) == sorted([first, second])

    def test_its_page_says_it_was_read_again(self, client, computer):
        machine = computer()["asset_id"]
        surveyed(client, machine, xt_copy(1))
        again = surveyed(client, machine, xt_copy(2))
        page = client.get(f"/surveys/{again['id']}").text
        assert "The same ROM as the file, read again" in page
        assert f"differs from it in {apart(xt_copy(1), xt_copy(2))} bytes" in page
        assert f'href="/surveys/{again["id"]}/roms/1"' in page

    def test_a_copy_that_is_the_file_says_nothing_of_the_sort(self, client, computer):
        first = surveyed(client, computer()["asset_id"], xt_copy(1))
        assert "read again" not in client.get(f"/surveys/{first['id']}").text

    def test_the_copy_as_it_was_read_is_handed_over_byte_for_byte(self, client, computer):
        machine = computer()["asset_id"]
        first = surveyed(client, machine, xt_copy(1))
        again = surveyed(client, machine, xt_copy(2, byte=0xCF))
        for made, copy in ((first, xt_copy(1)), (again, xt_copy(2, byte=0xCF))):
            r = client.get(f"/surveys/{made['id']}/roms/1")
            assert r.status_code == 200
            assert r.content == copy
            assert r.headers["content-disposition"] == 'attachment; filename="BIOS.F00"'

    def test_a_rom_it_kept_no_file_of_is_not_there(self, client, computer):
        made = surveyed(client, computer()["asset_id"], xt_copy(1))
        assert client.get(f"/surveys/{made['id']}/roms/2").status_code == 404

    def test_a_visitor_is_handed_no_copy(self, client, computer):
        machine = computer()["asset_id"]
        surveyed(client, machine, xt_copy(1))
        again = surveyed(client, machine, xt_copy(2))
        log_out(client)
        r = client.get(f"/surveys/{again['id']}/roms/1", follow_redirects=False)
        assert r.status_code != 200 and xt_copy(2) not in r.content

    def test_its_delta_stays_out_of_the_api(self, client, computer):
        machine = computer()["asset_id"]
        surveyed(client, machine, xt_copy(1))
        again = surveyed(client, machine, xt_copy(2))
        assert "delta" not in again["roms"][0]


@pytest.fixture
def older_register(monkeypatch):
    """The register as it was before ADR-0064, keeping a file for every copy whose bytes
    are not a kept file's exactly."""
    monkeypatch.setattr(filesdb, "_read_again", lambda db, data, owner: None)


def roms_by_survey(db) -> dict[int, list[dict]]:
    db.expire_all()
    return {s.id: json.loads(s.roms) for s in db.query(Survey).order_by(Survey.id)}


class TestFoldingWhatAnOlderRegisterKept:
    @pytest.fixture
    def kept(self, client, computer, older_register):
        """A 5150 surveyed three times, another 5150 once, and a board whose BIOS was
        burnt again between its two surveys, as an older register kept them."""
        machine, other, patched = (computer()["asset_id"] for _ in range(3))
        copies = [xt_copy(1), xt_copy(2), xt_copy(3, byte=0xCF)]
        made = [surveyed(client, machine, copy) for copy in copies]
        made.append(surveyed(client, other, xt_copy(4)))
        rom = bytearray(burnt(XT, seed=9))
        made.append(surveyed(client, patched, bytes(rom)))
        rom[0xE6E1:0xE6E4] = b"\xab\x02\x10"
        made.append(surveyed(client, patched, checksum_put_right(rom)))
        assert len(files(client)) == 6
        return {
            "made": made,
            "copies": [*copies, xt_copy(4)],
            "machines": (machine, other),
        }

    def test_it_finds_each_copy_and_the_file_it_is_a_read_of(self, db, kept):
        ids = [made["roms"][0]["file"] for made in kept["made"]]
        folds = rommerge.plan(db)
        assert [(f.copy.id, f.into.id) for f in folds] == [
            (ids[1], ids[0]),
            (ids[2], ids[0]),
            (ids[3], ids[0]),
        ]
        assert [f.named_by for f in folds] == [[(m["id"], 0)] for m in kept["made"][1:4]]

    def test_on_its_own_it_only_reports(self, client, kept, capsys):
        assert rommerge.main([]) == 0
        assert "3 copies would fold into 1 file(s)" in capsys.readouterr().out
        assert len(files(client)) == 6

    def test_folding_leaves_one_file_that_every_survey_of_it_names(
        self, client, db, kept, tmp_path
    ):
        rommerge.write(db, rommerge.plan(db), tmp_path / "folded")
        assert len(files(client)) == 3
        first = kept["made"][0]["roms"][0]["file"]
        for made, copy in zip(kept["made"][:4], kept["copies"], strict=True):
            again = client.get(f"/api/surveys/{made['id']}").json()
            assert again["roms"][0]["file"] == first
            assert client.get(f"/surveys/{made['id']}/roms/1").content == copy

    def test_the_file_takes_the_links_the_copies_had(self, client, db, kept, tmp_path):
        rommerge.write(db, rommerge.plan(db), tmp_path / "folded")
        first = kept["made"][0]["roms"][0]["file"]
        (folded,) = [f for f in files(client) if f["id"] == first]
        assert sorted(folded["assets"]) == sorted(kept["machines"])

    def test_what_it_folds_is_kept_in_its_folder_first(self, db, kept, tmp_path):
        folds = rommerge.plan(db)
        stored = [f.copy.stored for f in folds]
        rommerge.write(db, folds, tmp_path / "folded")
        manifest = json.loads((tmp_path / "folded" / rommerge.MANIFEST).read_text())
        assert [item["file"]["stored"] for item in manifest["folded"]] == stored
        assert all((tmp_path / "folded" / name).is_file() for name in stored)
        assert not any((filesdb.FILES_DIR / name).exists() for name in stored)

    def test_undo_puts_back_every_file_link_and_survey(self, client, db, kept, tmp_path):
        before_files = sorted(
            ((f["id"], f["filename"], tuple(sorted(f["assets"]))) for f in files(client))
        )
        before_roms = roms_by_survey(db)
        rommerge.write(db, rommerge.plan(db), tmp_path / "folded")
        assert rommerge.undo(db, tmp_path / "folded") == 3
        after_files = sorted(
            ((f["id"], f["filename"], tuple(sorted(f["assets"]))) for f in files(client))
        )
        assert after_files == before_files
        assert roms_by_survey(db) == before_roms
        for made, copy in zip(kept["made"][:4], kept["copies"], strict=True):
            fid = made["roms"][0]["file"]
            assert client.get(f"/files/{fid}/BIOS.F00").content == copy

    def test_a_file_put_back_already_is_left_as_it_is(self, db, kept, tmp_path):
        rommerge.write(db, rommerge.plan(db), tmp_path / "folded")
        rommerge.undo(db, tmp_path / "folded")
        assert rommerge.undo(db, tmp_path / "folded") == 0

    def test_nothing_to_fold_is_said_so(self, client, computer, capsys):
        surveyed(client, computer()["asset_id"], xt_copy(1))
        assert rommerge.main([]) == 0
        assert "No ROM a survey kept is another one read again." in capsys.readouterr().out
