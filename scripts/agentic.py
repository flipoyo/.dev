"""agentic — the owner commands an agent obeys in this project: list them, and check them.

``pixi run agentic --help`` prints one line per command: the command as the owner types it, what it does, and the section
that defines it. The list is the *Owner commands* table of the manifest; the orders are the ``## When the owner says``
sections of the session entry. ``--check`` exits 1 when the two differ, or when a command this project requires is missing.
It prints and checks; it runs no command.

Taken from the HT-BETA ``.dev`` and adapted for taki2026-essd, which mounts no DevSpec: its required commands are the
four of its CLAUDE.md (``implement``, ``implement "CORR: @agent-dev"``, ``write DevPlanTicket``, ``update agent``).
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
MANIFEST_PATH = ".agent/.local/.localSpec/AgenticManifest.md"
SESSION_PATH = ".agent/.local/.claude/CLAUDE.md"
TABLE_HEADING = "Owner commands"

#: The commands this project lists, by their first words (AgenticManifest.md, *Owner commands*).
REQUIRED_OWNER_COMMANDS = ("implement", "update agent", "write DevPlanTicket")
_ORDERS_HEADING_RE = re.compile(r"^## When the owner says `(.+)`\s*$", re.MULTILINE)


def parse_owner_commands(manifest_text: str) -> list[tuple[str, str, str]]:
    """The rows of the manifest's *Owner commands* table: ``(command, what it does, where it is defined)``."""
    rows: list[tuple[str, str, str]] = []
    in_section = False
    for line in manifest_text.splitlines():
        if line.startswith("## "):
            in_section = line[3:].strip() == TABLE_HEADING
            continue
        stripped = line.strip()
        if in_section and stripped.startswith("|") and not re.fullmatch(r"[|\s:\-]+", stripped):
            cells = [cell.strip() for cell in stripped.strip("|").split("|")]
            if len(cells) == 3:
                rows.append((cells[0].strip("`"), cells[1], cells[2]))
    return rows[1:]  # the first row is the header


def run_check_owner_commands(manifest_text: str, session_text: str) -> list[str]:
    """The commands the manifest lists and the orders the session entry states are the same set, and the required ones are all there."""
    listed = [command for command, _, _ in parse_owner_commands(manifest_text)]
    ordered = _ORDERS_HEADING_RE.findall(session_text)
    failures = [f"owner command '{c}' is listed in {MANIFEST_PATH} but has no 'When the owner says' orders in {SESSION_PATH}" for c in listed if c not in ordered]
    failures += [f"owner command '{c}' has orders in {SESSION_PATH} but is not listed in {MANIFEST_PATH}" for c in ordered if c not in listed]
    failures += [
        f"owner command '{c}' is required here and missing from {MANIFEST_PATH}"
        for c in REQUIRED_OWNER_COMMANDS
        if not any(one == c or one.startswith(c + " ") for one in listed)
    ]
    return failures


def main(argv: list[str]) -> int:
    manifest = (REPO_ROOT / MANIFEST_PATH).read_text(encoding="utf-8")
    if "--check" in argv:
        failures = run_check_owner_commands(manifest, (REPO_ROOT / SESSION_PATH).read_text(encoding="utf-8"))
        for failure in failures:
            print(f"  - {failure}")
        print("Owner commands and orders agree." if not failures else "\nOWNER COMMAND FAILURES")
        return 1 if failures else 0
    rows = parse_owner_commands(manifest)
    width = max((len(command) for command, _, _ in rows), default=0)
    print("Owner commands: say one to the agent in a session. It prints; it runs nothing.\n")
    for command, does, defined in rows:
        print(f"  {command.ljust(width)}  {does}  [{defined}]")
    print(f"\nThe orders of each are in the session entry; the list is {MANIFEST_PATH}.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
