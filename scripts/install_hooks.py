"""install_hooks — put the commit-msg hook in the paper repository and in each writable private mount.

    python3 -I .agent/.local/.dev/scripts/install_hooks.py [--dry-run] [--force]

What it writes is a one-line shim in ``<repo>/.git/hooks/commit-msg``, which calls ``hooks/commit-msg`` of this folder with
its absolute path. Nothing is tracked: a ``.git/hooks`` directory is never part of a repository. The paper repository
gets the full check, the mounts (``--trailers-only``) only the trailer check. The read-only mounts under
``.agent/.distant/`` and the encrypted memory are never touched. A hook that is already there and is not this shim is
left alone unless ``--force``.
"""

from __future__ import annotations

import argparse
import os
import stat
import subprocess
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[3]
HOOK = SCRIPT_DIR / "hooks" / "commit-msg"
MARKER = "# shim written by install_hooks.py"


def writable_mounts(root: Path) -> list[Path]:
    """The private, writable mounts: the folders of ``.agent/.local`` and ``.omniscience`` that are repositories."""
    candidates = sorted((root / ".agent" / ".local").glob("*")) + [root / ".omniscience"]
    return [c for c in candidates if (c / ".git").exists()]


def hooks_dir(repo: Path) -> Path:
    out = subprocess.run(["git", "-C", str(repo), "rev-parse", "--git-path", "hooks"], capture_output=True, text=True, check=True).stdout.strip()
    path = Path(out)
    return path if path.is_absolute() else repo / path


def shim(trailers_only: bool) -> str:
    flag = " --trailers-only" if trailers_only else ""
    return f'#!/bin/sh\n{MARKER}\nexec python3 -I "{HOOK}"{flag} "$@"\n'


def install(repo: Path, trailers_only: bool, dry_run: bool, force: bool) -> str:
    target = hooks_dir(repo) / "commit-msg"
    if target.exists() and MARKER not in target.read_text(encoding="utf-8", errors="replace") and not force:
        return f"left alone (a different commit-msg hook is there): {target}"
    if not dry_run:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(shim(trailers_only), encoding="utf-8")
        os.chmod(target, target.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    return f"{'would install' if dry_run else 'installed'} ({'trailers only' if trailers_only else 'full check'}): {target}"


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Install the commit-msg hook (PaperSpec R3).")
    parser.add_argument("--root", type=Path, default=REPO_ROOT)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--force", action="store_true", help="replace a commit-msg hook that is not this shim")
    args = parser.parse_args(argv)
    print(install(args.root, trailers_only=False, dry_run=args.dry_run, force=args.force))
    for mount in writable_mounts(args.root):
        print(install(mount, trailers_only=True, dry_run=args.dry_run, force=args.force))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
