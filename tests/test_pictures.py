"""No vendor picture is committed: they are fetched into a folder git ignores."""

from pathlib import Path

from swerve_drive_analysis import pictures

ROOT = Path(__file__).resolve().parents[1]


def test_no_picture_is_committed() -> None:
    assert pictures.tracked(ROOT) == []


def test_the_pictures_folder_is_ignored() -> None:
    assert pictures.ignored(ROOT, "module.png")
