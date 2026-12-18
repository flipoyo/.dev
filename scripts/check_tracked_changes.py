"""check_tracked_changes — the machine check of PaperSpec R1, R2 and R3.

Run it from the root of the paper repository, with the interpreter in isolated mode::

    python3 -I .agent/.local/.dev/scripts/check_tracked_changes.py [--allow-preamble]

It compares the working tree with ``HEAD`` and exits 1 on any defect, 0 otherwise. Standard library only.

R1  Every changed ``.tex`` file, once the markup *added since HEAD* is rejected, is byte for byte the file at HEAD.
    Rejecting means: ``\\added{x}`` gives nothing, ``\\deleted{x}`` gives ``x``, ``\\replaced{a}{b}`` gives ``b``,
    ``\\comment{..}`` gives nothing and ``\\highlight{x}`` gives ``x``. Macros already at HEAD with another id than ``flipoyo``
    (the co-authors' own) stay as they are; the agent's own markup may be revised, and is rejected on both sides. Braces are parsed, not matched with a regular expression. A macro never spans a paragraph break. The
    ``.bib`` may only grow at its end. ``Figures/`` and new or removed ``.tex`` files are never touched. The package
    option ``final`` is never set.
R2  Every new macro carries ``[id=flipoyo]`` and no other id. A new ``\\definechangesauthor`` is refused.
R3  No word of the deny list in any tracked (or not yet ignored) file of the paper repository, in a file name, or in
    a staged ``.gitignore`` that names a mount. The deny list is ``deny_words.txt``, next to this script, outside the
    paper repository.

``--allow-preamble`` lets through the lines of the ticket ChangesTracking, and no others: the ``changes`` package load
(without ``final``), the ``\\definechangesauthor`` lines for ``flipoyo``, ``mtaki`` and ``dgoetz``, the two style lines (red strike-through for
deletions, yellow for highlights), and ``\\listofchanges``.
"""

from __future__ import annotations

import argparse
import difflib
import re
import subprocess
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[3]
DEFAULT_DENY_LIST = SCRIPT_DIR / "deny_words.txt"
DEFAULT_EXCLUDE = SCRIPT_DIR.parent / "config" / "exclude"

AGENT_ID = "flipoyo"
MACROS = {"added": 1, "deleted": 1, "replaced": 2, "comment": 1, "highlight": 1}  # name -> mandatory arguments
PROTECTED_DIRS = ("Figures/",)
SUBSTRING_TERMS = {"claude", "anthropic", "gpt", "openai", "copilot", "gemini", "mistral"}
# Files that are not R1-checked but only R3-checked: each is changed only for a ticket that names it.
R3_ONLY_FILES = ("pixi.toml", "pixi.lock", ".gitignore")

# The only preamble and end-of-document lines --allow-preamble lets through (whole lines).
ALLOWED_LINE_PATTERNS = (
    re.compile(r"^\\usepackage(\[(?![^\]]*\bfinal\b)[^\]\n]*\])?\{changes\}[ \t]*(%.*)?\n?$"),
    re.compile(r"^\\definechangesauthor\[[^\]\n]*\]\{(flipoyo|mtaki|dgoetz)\}[ \t]*(%.*)?\n?$"),
    re.compile(r"^\\listofchanges[ \t]*(%.*)?\n?$"),
)
FINAL_OPTION_RE = re.compile(r"\\usepackage\[[^\]]*\bfinal\b[^\]]*\]\{changes\}")
PARAGRAPH_BREAK_RE = re.compile(r"\n[ \t]*\n|\\par\b")
CONTROL_WORD_RE = re.compile(r"\\([A-Za-z@]+)")


class ParseError(ValueError):
    """The markup is malformed: unbalanced braces or brackets, or a missing argument."""


@dataclass
class Macro:
    name: str
    options: str | None
    args: list[str]
    src: str
    start: int
    end: int
    extra: dict = field(default_factory=dict)


# ----------------------------------------------------------------------------------------------------------------
# Parsing: balanced braces, never a regular expression


def _skip_group(text: str, i: int, open_c: str, close_c: str) -> int:
    """``text[i]`` is ``open_c``. Return the index after its matching ``close_c``. ``\\x`` pairs and ``%`` comments are skipped."""
    depth = 0
    n = len(text)
    j = i
    while j < n:
        c = text[j]
        if c == "\\":
            j += 2
            continue
        if c == "%":
            nl = text.find("\n", j)
            j = n if nl < 0 else nl
            continue
        if c == open_c:
            depth += 1
        elif c == close_c:
            depth -= 1
            if depth == 0:
                return j + 1
        j += 1
    raise ParseError(f"unbalanced '{open_c}' opened at offset {i}")


def parse_macro(text: str, i: int) -> Macro | None:
    """If ``text[i:]`` starts a ``changes`` macro, parse it, else return None. Raise ParseError if it is malformed."""
    m = CONTROL_WORD_RE.match(text, i)
    if not m or m.group(1) not in MACROS:
        return None
    name = m.group(1)
    j = m.end()
    options = None
    if j < len(text) and text[j] == "[":
        k = _skip_group(text, j, "[", "]")
        options = text[j + 1 : k - 1]
        j = k
    args = []
    for _ in range(MACROS[name]):
        if j >= len(text) or text[j] != "{":
            raise ParseError(f"\\{name} at offset {i} lacks a '{{' argument right after the command")
        k = _skip_group(text, j, "{", "}")
        args.append(text[j + 1 : k - 1])
        j = k
    return Macro(name, options, args, text[i:j], i, j)


def _walk(text: str, old: Counter, new_macros: list[Macro] | None, reject: bool) -> str:
    """One pass over ``text``. A macro whose source is in ``old`` (HEAD's own) is kept whole. Any other macro is new:
    it is recorded in ``new_macros``, and with ``reject`` it is replaced by what rejecting it leaves."""
    out: list[str] = []
    i = 0
    n = len(text)
    while i < n:
        c = text[i]
        if c == "%":
            nl = text.find("\n", i)
            j = n if nl < 0 else nl
            out.append(text[i:j])
            i = j
            continue
        if c != "\\":
            out.append(c)
            i += 1
            continue
        macro = parse_macro(text, i)
        if macro is None:
            m = CONTROL_WORD_RE.match(text, i)
            j = m.end() if m else min(i + 2, n)
            out.append(text[i:j])
            i = j
            continue
        i = macro.end
        if old[macro.src] > 0:
            old[macro.src] -= 1
            out.append(macro.src)
            continue
        if new_macros is not None:
            new_macros.append(macro)
        inner = [_walk(a, old, new_macros, reject) for a in macro.args]
        if not reject:
            continue
        if macro.name == "deleted" or macro.name == "highlight":
            out.append(inner[0])
        elif macro.name == "replaced":
            out.append(inner[1])
        # added and comment leave nothing
    return "".join(out)


def _top_level_sources(text: str, agent_markup_is_revisable: bool = True) -> list[str]:
    """Sources of the top-level macros. With ``agent_markup_is_revisable`` the macros of id ``flipoyo`` are left out: the
    agent may revise its own markup before the authors accept it, so it is rejected on both sides of the comparison."""
    sources = []
    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if c == "%":
            nl = text.find("\n", i)
            i = n if nl < 0 else nl
            continue
        if c != "\\":
            i += 1
            continue
        macro = parse_macro(text, i)
        if macro is None:
            m = CONTROL_WORD_RE.match(text, i)
            i = m.end() if m else min(i + 2, n)
            continue
        if macro_id(macro.options) != AGENT_ID or not agent_markup_is_revisable:
            sources.append(macro.src)
        i = macro.end
    return sources


def reject_new_markup(new_text: str, head_text: str) -> tuple[str, list[Macro]]:
    """Reject the markup added since HEAD. Returns the text left and the new macros found (nested ones included)."""
    try:
        old = Counter(_top_level_sources(head_text))
    except ParseError:
        old = Counter()
    found: list[Macro] = []
    return _walk(new_text, old, found, reject=True), found


def reject_agent_markup(head_text: str) -> str:
    """HEAD with the agent's own markup rejected too. The co-authors' macros stay as they are."""
    try:
        return _walk(head_text, Counter(_top_level_sources(head_text)), None, reject=True)
    except ParseError:
        return head_text


# ----------------------------------------------------------------------------------------------------------------
# R1, R2 on one .tex file


_NO_MARKUP_IN_COMMENT = r"(?!.*\\(?:added|deleted|replaced|comment|highlight))"
_PACKAGE_RE = re.compile(r"^\\usepackage(\[(?![^\]]*\bfinal\b)[^\]\n]*\])?\{changes\}[ \t]*(%" + _NO_MARKUP_IN_COMMENT + r".*)?\n?$")
_AUTHOR_RE = re.compile(r"^\\definechangesauthor\[[^\]\n]*\]\{(flipoyo|mtaki|dgoetz)\}[ \t]*(%" + _NO_MARKUP_IN_COMMENT + r".*)?\n?$")
# The deletion style (owner, 2026-12-18): red strike-through, citations boxed. Exactly this line, once, in the preamble.
_DELETED_STYLE_LINE = '\\setdeletedmarkup{{\\let\\DelCitep\\citep\\let\\DelCitet\\citet\\let\\DelCitealp\\citealp\\renewcommand{\\citep}[1]{\\mbox{\\DelCitep{##1}}}\\renewcommand{\\citet}[1]{\\mbox{\\DelCitet{##1}}}\\renewcommand{\\citealp}[1]{\\mbox{\\DelCitealp{##1}}}\\textcolor{red}{\\sout{#1}}}}  % deletions in red strike-through; citations boxed so that ulem can strike them\n'
# The highlight style (owner, 2026-12-18): yellow, breakable (soul). Exactly this line, once, in the preamble.
_HIGHLIGHT_STYLE_LINE = '\\usepackage{soul}\\sethlcolor{yellow}\\sethighlightmarkup{\\hl{#1}}  % highlights in yellow; soul breaks them across lines\n'
_STYLE_LINES = (_DELETED_STYLE_LINE, _HIGHLIGHT_STYLE_LINE)
_LIST_RE = re.compile(r"^\\listofchanges[ \t]*(%" + _NO_MARKUP_IN_COMMENT + r".*)?\n?$")


def strip_allowed_preamble(text: str) -> tuple[str, int]:
    """Remove the lines --allow-preamble lets through, each at most once and each only where it belongs: the package
    and the authors before \\begin{document}, \\listofchanges right before \\end{document}. Returns the text left and
    the number of lines removed."""
    lines = text.splitlines(keepends=True)
    begin = next((i for i, ln in enumerate(lines) if ln.startswith("\\begin{document}")), len(lines))
    package_seen, styles_seen, authors_seen = False, set(), set()
    keep, removed = [], 0
    for i, line in enumerate(lines):
        drop = False
        if i < begin:
            if _PACKAGE_RE.match(line) and not package_seen:
                package_seen = drop = True
            elif line in _STYLE_LINES and line not in styles_seen:
                styles_seen.add(line)
                drop = True
            else:
                m = _AUTHOR_RE.match(line)
                if m and m.group(1) not in authors_seen:
                    authors_seen.add(m.group(1))
                    drop = True
        elif _LIST_RE.match(line):
            following = next((ln for ln in lines[i + 1 :] if ln.strip()), "")
            drop = following.startswith("\\end{document}") and not any(ln.strip() == "" for ln in lines[i + 1 : lines.index(following, i + 1)])
        removed += drop
        if not drop:
            keep.append(line)
    return "".join(keep), removed


def macro_id(options: str | None) -> str | None:
    if options is None:
        return None
    for part in options.split(","):
        key, _, value = part.partition("=")
        if key.strip() == "id":
            return value.strip()
    return None


def _first_difference(expected: str, got: str, limit: int = 12) -> str:
    diff = list(difflib.unified_diff(expected.splitlines(), got.splitlines(), "HEAD", "new text with the markup rejected", lineterm="", n=1))
    return "\n".join("      " + d for d in diff[:limit]) + ("\n      ..." if len(diff) > limit else "")


def check_tex(path: str, head_text: str, new_text: str, allow_preamble: bool = False) -> list[str]:
    defects: list[str] = []
    if allow_preamble:
        head_text, head_removed = strip_allowed_preamble(head_text)
        new_text, new_removed = strip_allowed_preamble(new_text)
        if new_removed < head_removed:
            defects.append(f"R1 {path}: a line of the ChangesTracking preamble that is at HEAD was removed or moved")
    if FINAL_OPTION_RE.search(new_text) and not FINAL_OPTION_RE.search(head_text):
        defects.append(f"R1 {path}: the package `changes` is loaded with the option `final`: accepting changes is the authors' act alone")
    if new_text.count("\\definechangesauthor") > head_text.count("\\definechangesauthor"):
        defects.append(f"R2 {path}: a new \\definechangesauthor: an agent never defines an author")
    try:
        rejected, new_macros = reject_new_markup(new_text, head_text)
    except ParseError as exc:
        return defects + [f"R1 {path}: the markup does not parse: {exc}"]
    for macro in new_macros:
        line = new_text.count("\n", 0, macro.start) + 1
        got = macro_id(macro.options)
        if got != AGENT_ID:
            shown = "no id" if got is None else f"id={got}"
            defects.append(f"R2 {path}:{line}: \\{macro.name} has {shown}; every macro carries [id={AGENT_ID}] and no other id")
        for arg in macro.args:
            if PARAGRAPH_BREAK_RE.search(arg):
                defects.append(f"R1 {path}:{line}: \\{macro.name} spans a paragraph break; split it, one macro per paragraph")
                break
    expected = reject_agent_markup(head_text)
    if rejected != expected:
        defects.append(f"R1 {path}: rejecting the new markup does not give back HEAD (something changed outside the macros):\n{_first_difference(expected, rejected)}")
    return defects


def check_bib(path: str, head_text: str, new_text: str) -> list[str]:
    if new_text.startswith(head_text):
        return []
    return [f"R1 {path}: an existing entry changed; an agent may only append new entries at the end of the file"]


# ----------------------------------------------------------------------------------------------------------------
# R3


def load_deny_patterns(deny_list: Path) -> list[tuple[str, re.Pattern]]:
    patterns = []
    for raw in deny_list.read_text(encoding="utf-8").splitlines():
        term = raw.strip()
        if not term or term.startswith("#"):
            continue
        if term.startswith("."):
            body = re.escape(term)
        elif term.lower() in SUBSTRING_TERMS:  # names of models and vendors: ChatGPT, GPTs, Claude's ...
            body = re.escape(term)
        else:  # a whole word, with an optional plural: "agent" hits "agents", not "reagent"
            body = rf"(?<![A-Za-z0-9]){re.escape(term)}s?(?![A-Za-z0-9])"
        patterns.append((term, re.compile(body, re.IGNORECASE)))
    if not patterns:
        raise SystemExit(f"error: the deny list {deny_list} holds no word, so R3 cannot be checked")
    return patterns


def deny_hits(text: str, patterns: list[tuple[str, re.Pattern]]) -> list[str]:
    return [term for term, rx in patterns if rx.search(text)]


def load_mount_tokens(exclude: Path) -> list[str]:
    if not exclude.is_file():
        return []
    tokens = []
    for raw in exclude.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if line and not line.startswith(("#", "*", "!")):
            tokens.append(line.strip("/"))
    return tokens


# ----------------------------------------------------------------------------------------------------------------
# git


def git(repo: Path, *args: str, check: bool = True) -> str:
    """Output decoded without any newline translation, so a CRLF change is seen."""
    done = subprocess.run(["git", "-C", str(repo), *args], capture_output=True)
    if check and done.returncode != 0:
        raise SystemExit(f"error: git {' '.join(args)} failed: {done.stderr.decode('utf-8', 'replace').strip()}")
    return done.stdout.decode("utf-8", errors="replace")


def read_exact(path: Path) -> str:
    return path.read_bytes().decode("utf-8", errors="replace")


def git_show_head(repo: Path, path: str) -> str:
    return git(repo, "show", f"HEAD:{path}")


def run_checks(repo: Path, deny_list: Path = DEFAULT_DENY_LIST, exclude: Path = DEFAULT_EXCLUDE, allow_preamble: bool = False) -> list[str]:
    defects: list[str] = []

    # R1 and R2: every file changed since HEAD.
    changed: list[tuple[str, str]] = []
    out = git(repo, "diff", "--name-status", "--no-renames", "-z", "HEAD")
    fields = out.split("\0")
    for k in range(0, len(fields) - 1, 2):
        changed.append((fields[k][0], fields[k + 1]))
    for path in git(repo, "ls-files", "--others", "--exclude-standard", "-z").split("\0"):
        if path:
            changed.append(("A", path))
    for status, path in changed:
        if path.startswith(PROTECTED_DIRS):
            defects.append(f"R1 {path}: files under Figures/ are never changed by an agent")
        elif path.endswith(".tex"):
            if status != "M":
                defects.append(f"R1 {path}: a .tex file is {'added' if status == 'A' else 'removed'}; only a ticket that names it may do that")
                continue
            defects += check_tex(path, git_show_head(repo, path), read_exact(repo / path), allow_preamble)
        elif path.endswith(".bib"):
            if status != "M":
                defects.append(f"R1 {path}: a .bib file is {'added' if status == 'A' else 'removed'}; only appending an entry to the existing one is allowed")
                continue
            defects += check_bib(path, git_show_head(repo, path), read_exact(repo / path))
        elif path not in R3_ONLY_FILES:
            defects.append(f"R1 {path}: a file that is not main text, .bib, pixi.toml, pixi.lock or .gitignore is changed (class, style, new file); only a ticket that names it may do that")

    # R3: the words of the deny list, in every file of the paper and in its file names.
    patterns = load_deny_patterns(deny_list)
    paths = git(repo, "ls-files", "-z").split("\0") + git(repo, "ls-files", "--others", "--exclude-standard", "-z").split("\0")
    for path in sorted({p for p in paths if p}):
        for term in deny_hits(path, patterns):
            defects.append(f"R3 {path}: the file name holds '{term}'")
        full = repo / path
        if full.is_symlink() or not full.is_file():
            continue
        data = full.read_bytes()
        if b"\0" in data[:8000]:
            continue
        for number, line in enumerate(data.decode("utf-8", errors="replace").splitlines(), 1):
            for term in deny_hits(line, patterns):
                defects.append(f"R3 {path}:{number}: '{term}'")

    # R3: a staged .gitignore must not name a mount.
    tokens = load_mount_tokens(exclude)
    for line in git(repo, "diff", "--cached", "-U0", "--", ".gitignore", check=False).splitlines():
        if line.startswith("+") and not line.startswith("+++"):
            for token in tokens:
                if token in line:
                    defects.append(f"R3 .gitignore: the staged line '{line[1:].strip()}' names a mount ('{token}'); run git checkout -- .gitignore")
    return defects


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Check PaperSpec R1 (changes only), R2 (id flipoyo) and R3 (no agent name) of the working tree against HEAD.")
    parser.add_argument("--repo", type=Path, default=REPO_ROOT, help="the paper repository (default: the root of this tree)")
    parser.add_argument("--deny-list", type=Path, default=DEFAULT_DENY_LIST)
    parser.add_argument("--exclude", type=Path, default=DEFAULT_EXCLUDE, help="the exclude block that names the mounts")
    parser.add_argument("--allow-preamble", action="store_true", help="let the preamble lines of the ticket ChangesTracking through, and no other use")
    args = parser.parse_args(argv)
    defects = run_checks(args.repo, args.deny_list, args.exclude, args.allow_preamble)
    for defect in defects:
        print(defect)
    print("R1, R2 and R3 hold." if not defects else f"\n{len(defects)} DEFECT(S)")
    return 1 if defects else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
