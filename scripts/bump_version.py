"""Bump sshKeyGen's SemVer and write it into every file that holds it, all or none.

Lives in the private ``.dev`` mount, not in the public ``sshKeyGen`` repository, so a
public-only checkout cannot cut a release (shared ``Versioning.md`` §6). The rule and the
choice of level are ``.dev/Versioning.md``; this script only writes.

``pyproject.toml`` is the reference. The same value goes to ``pixi.toml``,
``src/sshKeyGen/keygen.py``'s ``__version__`` and the README title (``# genkey v<semver>``).
``CHANGELOG.md`` is not a target: its entry is prose, written by the orchestrator.

Usage, from the repository root (``pixi run bump-version`` runs it there)::

    python .agent/.local/.dev/scripts/bump_version.py {major,minor,patch} [--dry-run]
    python .agent/.local/.dev/scripts/bump_version.py [major|minor|patch] --pre {alpha,beta,rc} [--dry-run]
    python .agent/.local/.dev/scripts/bump_version.py --release [--dry-run]

The last line printed is always ``<old> -> <new>``: ``cgitsync version bump`` reads it.
"""

from __future__ import annotations

import argparse
import re
import sys
import tomllib
from dataclasses import dataclass
from pathlib import Path

_SEMVER = re.compile(r"^(\d+)\.(\d+)\.(\d+)(?:-(alpha|beta|rc)\.(\d+))?$")
_STAGES = ("alpha", "beta", "rc")


@dataclass(frozen=True)
class ReleaseVersion:
    """One SemVer value, and the files of one checkout that must all carry it."""

    major: int
    minor: int
    patch: int
    stage: str | None = None
    number: int | None = None

    #: (file, pattern whose group 1 is the text before the version, group 2 the version)
    TARGETS = (
        ("pyproject.toml", r'(?m)^(version\s*=\s*")([^"]+)(")'),
        ("pixi.toml", r'(?m)^(version\s*=\s*")([^"]+)(")'),
        ("src/sshKeyGen/keygen.py", r'(?m)^(__version__\s*=\s*")([^"]+)(")'),
        ("README.md", r"(?m)\A(# genkey v)(\S+)()"),
    )

    @classmethod
    def parse(cls, text: str) -> ReleaseVersion:
        match = _SEMVER.match(text.strip())
        if not match:
            raise SystemExit(f"bump-version: {text!r} is not MAJOR.MINOR.PATCH[-alpha|beta|rc.N]; nothing changed.")
        major, minor, patch, stage, number = match.groups()
        return cls(int(major), int(minor), int(patch), stage, int(number) if number else None)

    @classmethod
    def current(cls, root: Path) -> ReleaseVersion:
        project = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))["project"]
        return cls.parse(project["version"])

    def __str__(self) -> str:
        base = f"{self.major}.{self.minor}.{self.patch}"
        return f"{base}-{self.stage}.{self.number}" if self.stage else base

    def bumped(self, level: str | None, pre: str | None, release: bool) -> ReleaseVersion:
        """The next version; exactly one of a level, ``--pre`` alone, or ``--release``."""
        if release:
            if level or pre or not self.stage:
                raise SystemExit("bump-version: --release alone finalises a pre-release; nothing changed.")
            return ReleaseVersion(self.major, self.minor, self.patch)
        if level:
            base = {
                "major": ReleaseVersion(self.major + 1, 0, 0),
                "minor": ReleaseVersion(self.major, self.minor + 1, 0),
                "patch": ReleaseVersion(self.major, self.minor, self.patch + 1),
            }[level]
            return ReleaseVersion(base.major, base.minor, base.patch, pre, 1) if pre else base
        if pre:
            if not self.stage:
                raise SystemExit("bump-version: --pre alone advances a pre-release; give a level to start one.")
            if _STAGES.index(pre) < _STAGES.index(self.stage):
                raise SystemExit(f"bump-version: {pre} comes before {self.stage}; nothing changed.")
            number = self.number + 1 if pre == self.stage else 1
            return ReleaseVersion(self.major, self.minor, self.patch, pre, number)
        raise SystemExit("bump-version: say major, minor or patch, --pre or --release; nothing changed.")

    def write(self, root: Path, old: ReleaseVersion, *, dry_run: bool) -> None:
        """Rewrite every target in memory first; only a complete set reaches the disk."""
        texts: dict[Path, str] = {}
        for name, pattern in self.TARGETS:
            path = root / name
            if not path.is_file():
                raise SystemExit(f"bump-version: {name} is missing; nothing changed.")
            text = path.read_text(encoding="utf-8")
            new_text, count = re.subn(pattern, lambda m: f"{m.group(1)}{self}{m.group(3)}", text, count=1)
            found = re.search(pattern, text)
            if count != 1 or found is None or found.group(2) != str(old):
                raise SystemExit(f"bump-version: {name} does not hold {old} where expected; nothing changed.")
            texts[path] = new_text
        if not dry_run:
            for path, text in texts.items():
                path.write_text(text, encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Bump sshKeyGen's version in every file that holds it.")
    parser.add_argument("level", nargs="?", choices=("major", "minor", "patch"))
    parser.add_argument("--pre", choices=_STAGES)
    parser.add_argument("--release", action="store_true")
    parser.add_argument("--dry-run", action="store_true", help="say what would move; write nothing")
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="the sshKeyGen checkout (default: here)")
    args = parser.parse_args(argv)
    old = ReleaseVersion.current(args.root)
    new = old.bumped(args.level, args.pre, args.release)
    new.write(args.root, old, dry_run=args.dry_run)
    if not args.dry_run:
        print("Now: write the CHANGELOG.md entry for this version, and the commit message sshKeyGen-" + str(new) + ".")
    print(f"{old} -> {new}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
