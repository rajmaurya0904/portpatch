"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import portpatch


def test_version_is_set() -> None:
    assert portpatch.__version__
