import unicodedata
from pathlib import Path, PurePosixPath

from cenotaph.names import record_name, record_path
from cenotaph.record import index_files

NFC = "Season 1/Tödliches Geheimnis S01E01.mkv"
NFD = unicodedata.normalize("NFD", NFC)


def test_record_spelling_is_nfc() -> None:
    assert NFD != NFC
    assert record_name(NFD) == NFC
    assert record_name(Path(NFD)) == NFC
    assert record_path(NFD) == PurePosixPath(NFC)
    assert record_name("Heat (1995)/Heat.mkv") == "Heat (1995)/Heat.mkv"


def test_index_files_prefers_the_entry_that_is_not_missing() -> None:
    missing = {"path": NFC, "size": 1, "mtime_ns": 1, "missing_since": "2026-12-11"}
    present = {"path": NFD, "size": 1, "mtime_ns": 2}
    expected = {NFC: {"path": NFC, "size": 1, "mtime_ns": 2}}

    assert index_files({"files": [missing, present]}) == expected
    assert index_files({"files": [present, missing]}) == expected
    assert index_files(None) == {}
