"""Bump MetaDevSpace's SemVer and sync it, all targets or none (DevSpec Versioning.md §6; fill-in ../Versioning.md).

    pixi run bump-version {major,minor,patch} [--pre STAGE] [--dry-run]

The reference is ``version`` in the root's ``pixi.toml`` ``[workspace]``; the mirror is ``__version__`` in
``scripts/xos.py``. Both texts are rewritten in memory first; the disk is written only when both succeeded.
The level is a judgement (Versioning.md §2): this script never chooses it.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
REFERENCE = REPO_ROOT / "pixi.toml"
TARGETS = {
    REFERENCE: re.compile(r'(?m)^(version\s*=\s*")([^"]+)(")'),
    REPO_ROOT / ".agent" / ".local" / ".dev" / "scripts" / "xos.py": re.compile(r'(?m)^(__version__\s*=\s*")([^"]+)(")'),
}
SEMVER = re.compile(r"^(\d+)\.(\d+)\.(\d+)(?:-([a-z]+)\.(\d+))?$")


def next_version(current: str, level: str, pre: str | None) -> str:
    m = SEMVER.match(current)
    if not m:
        sys.exit(f"bump-version: {current!r} in {REFERENCE.name} is not MAJOR.MINOR.PATCH[-stage.N]")
    major, minor, patch, stage, n = int(m[1]), int(m[2]), int(m[3]), m[4], m[5]
    if stage and level == "patch":
        base = (major, minor, patch)  # X.Y.Z-stage.N: the patch level releases or continues X.Y.Z
    elif level == "major":
        base = (major + 1, 0, 0)
    elif level == "minor":
        base = (major, minor + 1, 0)
    else:
        base = (major, minor, patch + 1)
    text = ".".join(map(str, base))
    if pre:
        same = stage == pre and (major, minor, patch) == base
        return f"{text}-{pre}.{int(n) + 1 if same else 1}"
    return text


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(prog="bump-version", description=__doc__.splitlines()[0])
    p.add_argument("level", choices=("major", "minor", "patch"))
    p.add_argument("--pre", metavar="STAGE", help="a pre-release: alpha, beta, rc")
    p.add_argument("--dry-run", action="store_true", help="say what would change; write nothing")
    a = p.parse_args(argv)
    texts = {}
    for path in TARGETS:
        if not path.is_file():
            sys.exit(f"bump-version: missing {path}: nothing changed")
        texts[path] = path.read_text(encoding="utf-8")
    current = TARGETS[REFERENCE].search(texts[REFERENCE])
    if not current:
        sys.exit(f"bump-version: no version field in {REFERENCE}: nothing changed")
    new = next_version(current[2], a.level, a.pre)
    rewritten = {}
    for path, pattern in TARGETS.items():
        out, count = pattern.subn(lambda m: f"{m[1]}{new}{m[3]}", texts[path], count=1)
        if count != 1:
            sys.exit(f"bump-version: no version field in {path}: nothing changed")
        rewritten[path] = out
    for path in TARGETS:
        print(f"{path.relative_to(REPO_ROOT)}: {current[2]} -> {new}")
    if a.dry_run:
        print("dry run: nothing written")
        return 0
    for path, out in rewritten.items():
        path.write_text(out, encoding="utf-8")
    print(f"MetaDevSpace-{new}: the commit message starts with it")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
