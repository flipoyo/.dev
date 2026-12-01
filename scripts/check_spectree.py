#!/usr/bin/env python3
"""Spec-tree check of atCGS: ComplexGitSync's own checker, run on atCGS's tree.

    pixi run check-spectree     # --check --check-digest: exit 1 on a broken link, an orphan,
                                # a missing *Fills in:* line, or a stale digest citation
    python .agent/.local/.dev/scripts/check_spectree.py --flatten   # the tree, depth-first

ComplexGitSync's `scripts/spec_tree.py` (the SpecTree ticket) reads the same layout atCGS has:
`.agent/.local/.claude/CLAUDE.md` as the root, `.localSpec/AgenticManifest.md` as the list of
specs, `.localSpec/digest.md` as the digest. Only two constants are its own: the tree's root and
its development `.cgs`. This script loads that checker from the read-only `./ComplexGitSync`
mount with atCGS's two values, so atCGS keeps no copy of it. It lives in the private `.dev`
mount: a tree without the agentic mounts has nothing to check.
"""

from __future__ import annotations

import re
import sys
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]  # .agent/.local/.dev/scripts/ -> the atCGS root
CHECKER = ROOT / "ComplexGitSync" / "scripts" / "spec_tree.py"
DEV_CGS = ".config/cgs-dev-beta.cgs"


def load_checker(root: Path = ROOT, checker: Path = CHECKER, dev_cgs: str = DEV_CGS) -> types.ModuleType:
    """ComplexGitSync's spec_tree module, with *root* and *dev_cgs* in place of its own."""
    source = checker.read_text(encoding="utf-8")
    for name, value in (("REPO_ROOT", f"Path({str(root)!r})"), ("DEV_CGS_PATH", repr(dev_cgs))):
        source, count = re.subn(rf"^{name} = .*$", f"{name} = {value}", source, count=1, flags=re.MULTILINE)
        if count != 1:
            raise RuntimeError(f"{checker}: no {name} constant; the checker changed, adapt this script")
    module = types.ModuleType("spec_tree")
    module.__file__ = str(checker)
    sys.modules["spec_tree"] = module  # dataclasses look their module up by name
    exec(compile(source, str(checker), "exec"), module.__dict__)
    return module


def main(argv: list[str] | None = None) -> int:
    if not CHECKER.is_file():
        print(f"check-spectree: {CHECKER} is missing: run it in the workspace (.config/cgs-dev-beta.cgs)",
              file=sys.stderr)
        return 2
    return load_checker().main(argv)


if __name__ == "__main__":
    sys.exit(main())
