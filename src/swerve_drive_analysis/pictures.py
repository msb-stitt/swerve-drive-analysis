"""Where the vendors' pictures go: fetched into a folder git ignores, never committed."""

from __future__ import annotations

import subprocess
from pathlib import Path

# The fetched pictures' folder, relative to the repository's root.
PICTURES = Path("media/pictures")


def tracked(root: Path) -> list[str]:
    """The files git tracks under the pictures' folder; empty when none is committed."""
    out = subprocess.run(
        ["git", "ls-files", "--", str(PICTURES)],
        cwd=root,
        capture_output=True,
        text=True,
        check=True,
    )
    return out.stdout.split()


def ignored(root: Path, name: str) -> bool:
    """Whether git ignores a file of this name in the pictures' folder."""
    out = subprocess.run(
        ["git", "check-ignore", "-q", "--no-index", str(PICTURES / name)],
        cwd=root,
        check=False,
    )
    return out.returncode == 0
