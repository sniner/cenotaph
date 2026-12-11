"""How the record spells the paths of titles and files.

A name with accents reaches cenotaph in different Unicode forms depending on the
mount: gvfs on Linux passes the names as the NAS stores them, the SMB client of macOS
returns NFC or NFD, and not the same form in every run. The record spells every path
in NFC, so runs through any mount compare equal. Files in the source are still opened
under the name the mount returned.
"""

import unicodedata
from pathlib import PurePath, PurePosixPath


def record_path(path: PurePath | str) -> PurePosixPath:
    """Return a relative path as the record spells it: POSIX form, Unicode NFC."""
    text = path.as_posix() if isinstance(path, PurePath) else path
    return PurePosixPath(unicodedata.normalize("NFC", text))


def record_name(path: PurePath | str) -> str:
    """Return record_path(path) as a string, the key of a file in a manifest."""
    return record_path(path).as_posix()
