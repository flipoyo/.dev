"""xos — the mechanics of inter-Operating-Space work in the project MetaDevSpace (repository protoTw, branch HT-BETA).

Every Operating Space (OSp) files its planning in the same shared repositories (.dev, .localSpec, .claude), each on its
own branch ``<project>_<line>``. MetaDevSpace mounts each of them once, on its own branch, and reaches the others
through git worktrees under ``<root>/.xos/<repo>/<OSp>/``: no mount ever changes branch. Its members (product
repositories of other OSps) sit on their own ``<line>``, read-only for cgitsync: ``xos members`` writes them with git.
Two ``[spaces]`` keys of xos.toml may name one OSp (a ``dependencies/`` folder alias, e.g. ``HTAS``): the first key
naming it is canonical, and only it is listed, scanned and given a worktree; the alias stays a folder name.

    pixi run xos spaces                           the known OSps, their planning branch, whether it exists
    pixi run xos list                             every dependency ticket waiting in every OSp
    pixi run xos roadmap --list                   every roadmap of every planning branch, numbered (no GOAL: same, and asks on a terminal)
    pixi run xos roadmap GOAL [--show]            where DevTickets/Roadmap/GOAL_Roadmap.md lives; --show prints it
    pixi run xos open OSP [--repo .dev]           a worktree of OSP's planning branch, to read and write it
    pixi run xos status                           the open worktrees, then every Operating Space: is all committed and pushed?
    pixi run xos commit OSP -m MSG [--push] [--dry-run]
                                                  commit everything OSP holds in the tree, with one checked message
    pixi run xos close OSP [--repo .dev]          remove a worktree (refused while it holds changes)
    pixi run xos transfer FROM TO NAME [--apply [--commit -m MSG [--push]]]
                                                  `transfer ticket` (AgentConduct §4.4) of one ticket
    pixi run xos members status|pull|push         every member on <line>: its state, `pull --ff-only`, push
    pixi run xos members pull --rebase [M ...]    replay the members' unpushed commits on top of origin's <line>
    pixi run xos members commit -m MSG [M ...]    DEPRECATED, replaced by `xos commit OSP`; removed in the next minor version

Apart from `commit`, `transfer --commit`, `members push` and `--push`, which the owner runs (`--push` only on the owner's word),
it never commits and never pushes. `commit` refuses before writing when a check fails: space, branch, no rebase or merge in
progress, message (``<project>-<version> ``, no quote, backtick or $, three lines at most), tree integrity
(.localSpec MetaDevSpace.md §2.1). Exit codes: 0 done, 1 refused or stopped (or, for `status`, something left), 2 usage.
It is the tool the owner command ``merge request`` calls (.localSpec AgenticManifest, .claude CLAUDE.md); the judgement stays the agent's.
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import shutil
import subprocess
import sys
import tomllib
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
CONFIG = HERE / "xos.toml"
REPOS = (".dev", ".localSpec", ".claude")
RANK_PREFIX = re.compile(r"^\d+-\d+_")

__version__ = "1.0.0"  # MetaDevSpace's release version, mirrored from pixi.toml by `pixi run bump-version`


def find_root(start: Path) -> Path:
    """MetaDevSpace's root: the nearest directory above *start* holding .config/protoTw.cgs."""
    for d in (start, *start.parents):
        if (d / ".config" / "protoTw.cgs").is_file():
            return d
    sys.exit("xos: no .config/protoTw.cgs above this script: run it inside the metaDevSpace")


def git(repo: Path, *args: str, check: bool = True) -> str:
    done = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    if check and done.returncode != 0:
        sys.exit(f"xos: git {' '.join(args)} failed in {repo}:\n{done.stderr.strip()}")
    return done.stdout


class Spaces:
    def __init__(self, root: Path) -> None:
        cfg = tomllib.loads(CONFIG.read_text(encoding="utf-8"))
        self.root = root
        self.line: str = cfg["line"]
        self.self_branch: str = cfg["self_branch"]
        self.spaces: dict[str, str] = cfg.get("spaces", {})
        self.hosted: dict[str, str] = cfg.get("hosted", {})
        # key -> canonical key: the first [spaces] key naming the same project (an alias such as HTAS maps to it)
        first: dict[str, str] = {}
        self.canon: dict[str, str] = {k: first.setdefault(v, k) for k, v in self.spaces.items()}

    def canonical(self, osp: str) -> str:
        """The canonical key of *osp*: itself unless it is a [spaces] alias of an earlier key."""
        return self.canon.get(osp, osp)

    def canonical_spaces(self) -> list[str]:
        return [k for k in self.spaces if self.canon[k] == k]

    def aliases(self, osp: str) -> list[str]:
        return [k for k, c in self.canon.items() if c == osp and k != osp]

    def mount(self, repo: str) -> Path:
        return self.root / ".agent" / ".local" / repo

    def branch(self, osp: str) -> str:
        """The planning branch of OSp *osp* (a dependencies/ folder name), or MetaDevSpace's own for a hosted one."""
        if osp in self.spaces:
            return f"{self.spaces[osp]}_{self.line}"
        if osp in self.hosted or osp in ("MetaDevSpace", "protoTw"):
            return self.self_branch
        sys.exit(f"xos: '{osp}' is in neither [spaces] nor [hosted] of {CONFIG.name}: never guessed (AgentConduct §4.4 "
                 f"step 2). Ask the owner which Operating Space it is, and add it there.")

    def member(self, key: str) -> Path | None:
        """The clone of the member *key* on the line (a [spaces] key, written or not by cgitsync), or None."""
        cgs = tomllib.loads((self.root / ".config" / "protoTw.cgs").read_text(encoding="utf-8"))
        for e in cgs["repos"]:
            if e.get("relative_path") == key and e.get("private") and e.get("default_branch") == self.line:
                return self.root / key if (self.root / key / ".git").exists() else None
        return None

    def project(self, osp: str) -> str:
        """The project name of *osp* in a commit message: its [spaces] value, MetaDevSpace's own otherwise."""
        return self.spaces.get(self.canonical(osp), "MetaDevSpace")

    def version(self, osp: str) -> str | None:
        """The version of *osp*'s member pixi.toml ([workspace], else [project]), the root's for MetaDevSpace; None if unreadable."""
        folder = self.member(self.canonical(osp)) if self.canonical(osp) in self.spaces else self.root
        try:
            cfg = tomllib.loads((folder / "pixi.toml").read_text(encoding="utf-8"))
        except (OSError, tomllib.TOMLDecodeError, TypeError):
            return None
        return next((str(cfg[k]["version"]) for k in ("workspace", "project") if isinstance(cfg.get(k), dict) and cfg[k].get("version")), None)

    def label(self, path: Path) -> str:
        return "." if path == self.root else str(path.relative_to(self.root))

    def short_dir(self, osp: str) -> str:
        return f"{self.hosted[osp]}/shortTickets" if osp in self.hosted else "DevTickets/shortTickets"

    def fetch(self, repo: str = ".dev") -> None:
        git(self.mount(repo), "fetch", "-q", "origin", "+refs/heads/*:refs/remotes/origin/*")

    def remote_has(self, repo: str, branch: str) -> bool:
        return bool(git(self.mount(repo), "rev-parse", "--verify", "-q", f"refs/remotes/origin/{branch}", check=False).strip())

    def worktree(self, osp: str, repo: str = ".dev", *, create: bool = True) -> Path:
        """Where OSp *osp*'s planning branch of *repo* is checked out: the mount itself if it is on it, else .xos/."""
        mount, branch = self.mount(repo), self.branch(osp)
        if git(mount, "branch", "--show-current").strip() == branch:
            return mount
        path = self.root / ".xos" / repo / self.canonical(osp)
        if path.exists() or not create:
            return path
        if not self.remote_has(repo, branch):
            sys.exit(f"xos: {repo} has no branch {branch} on its remote: {osp} has no planning branch yet")
        local = git(mount, "rev-parse", "--verify", "-q", f"refs/heads/{branch}", check=False).strip()
        if local:
            git(mount, "worktree", "add", "-q", str(path), branch)
            behind = git(mount, "rev-list", "--count", f"{branch}..origin/{branch}").strip()
            if behind != "0":
                print(f"warning: local {branch} is {behind} commit(s) behind origin: pull it in {path} before writing")
        else:
            git(mount, "worktree", "add", "-q", "--track", "-b", branch, str(path), f"origin/{branch}")
        return path


def cmd_spaces(s: Spaces, _: argparse.Namespace) -> None:
    s.fetch()
    print(f"line {s.line}; MetaDevSpace's own planning branch: {s.self_branch}\n")
    for osp in [*s.spaces, *s.hosted]:
        b = s.branch(osp)
        kind = "hosted" if osp in s.hosted else "space"
        if s.canonical(osp) != osp:
            print(f"  {osp:30} alias  of {s.canonical(osp)}")
            continue
        state = "exists" if s.remote_has(".dev", b) else ("not pushed yet (MetaDevSpace's own)" if b == s.self_branch else "MISSING on .dev")
        print(f"  {osp:30} {kind:6} {b:40} {state}")


def dependency_tickets(s: Spaces) -> list[tuple[str, str, str]]:
    """``(from OSp, to folder, file)`` for every ticket under DevTickets/dependencies/ of every planning branch."""
    found = []
    for osp in [*s.canonical_spaces(), "MetaDevSpace"]:
        b = s.branch(osp)
        if not s.remote_has(".dev", b):
            continue
        for path in git(s.mount(".dev"), "ls-tree", "-r", "--name-only", f"origin/{b}", "DevTickets/dependencies").split():
            parts = path.split("/")
            if len(parts) == 4 and parts[3].endswith(".md"):
                found.append((osp, parts[2], parts[3]))
    return found


def cmd_list(s: Spaces, _: argparse.Namespace) -> None:
    s.fetch()
    rows = dependency_tickets(s)
    print(f"{len(rows)} dependency ticket(s) waiting for `transfer ticket`:\n")
    for osp, to, name in rows:
        if to in s.spaces or to in s.hosted or to in ("MetaDevSpace", "protoTw"):
            known = ""
        elif to == ".ticketing":
            known = "   <- no Operating Space: the owner applies it by hand, not transferred"
        else:
            known = "   <- unknown target: ask the owner"
        print(f"  {osp:28} -> {to:28} {name}{known}")


def roadmaps(s: Spaces) -> list[tuple[str, str, str, str, str]]:
    """Every roadmap on a planning branch of origin: (goal, OSp, branch, path, title), MetaDevSpace's own last."""
    found = []
    for osp in [*s.canonical_spaces(), "MetaDevSpace"]:
        branch = s.branch(osp)
        if not s.remote_has(".dev", branch):
            continue
        listed = git(s.mount(".dev"), "ls-tree", "--name-only", f"origin/{branch}", "DevTickets/Roadmap/", check=False)
        for path in sorted(listed.split()):
            if path.endswith("_Roadmap.md"):
                head = git(s.mount(".dev"), "show", f"origin/{branch}:{path}", check=False).strip().splitlines()[:1]
                title = head[0].lstrip("# ").strip() if head else ""
                found.append((Path(path).name.removesuffix("_Roadmap.md"), osp, branch, path, title))
    return found


def cmd_roadmap(s: Spaces, a: argparse.Namespace) -> None:
    """Where a roadmap is (and, with --show, the roadmap itself); --list, or no GOAL, lists them to choose from."""
    s.fetch()
    found = roadmaps(s)
    goal = a.goal
    if a.list or not goal:
        if not found:
            sys.exit("xos: no roadmap on any planning branch")
        for n, (g, osp, branch, _, title) in enumerate(found, 1):
            print(f"{n:>3}  {g:<20} {osp:<28} origin/{branch}\n       {title}")
        if a.list or not sys.stdin.isatty():
            print("\nread one: pixi run xos roadmap GOAL --show")
            return
        goal = input("\nnumber or goal (empty to stop): ").strip()
        if not goal:
            return
        if goal.isdigit() and 1 <= int(goal) <= len(found):
            goal = found[int(goal) - 1][0]
        a.show = True
    hits = [f for f in found if f[0] == goal]
    if not hits:
        sys.exit(f"xos: no {goal}_Roadmap.md on any planning branch; `pixi run xos roadmap --list` lists them")
    for _, osp, branch, path, _ in hits:
        print(f"{osp}: origin/{branch}:{path}  (read: git -C .agent/.local/.dev show origin/{branch}:{path})")
        if a.show:
            print(git(s.mount(".dev"), "show", f"origin/{branch}:{path}"))


def cmd_open(s: Spaces, a: argparse.Namespace) -> None:
    s.fetch(a.repo)
    print(s.worktree(a.osp, a.repo))


def cmd_status(s: Spaces, _: argparse.Namespace) -> int:
    for repo in REPOS:
        base = s.root / ".xos" / repo
        mounted = [s.mount(repo)] if s.mount(repo).is_dir() else []
        for path in mounted + (sorted(base.iterdir()) if base.is_dir() else []):
            dirty = git(path, "status", "--short").strip()
            ahead = git(path, "rev-list", "--count", "@{upstream}..HEAD", check=False).strip() or "?"
            label = f"{repo} (the mount)" if path == s.mount(repo) else f"{repo}/{path.name}"
            if path != s.mount(repo) and s.aliases(path.name):
                label += f" (also {', '.join(s.aliases(path.name))})"
            print(f"{label}: {git(path, 'branch', '--show-current').strip()}, {ahead} unpushed commit(s)"
                  + (f"\n{dirty}" if dirty else ", clean"))
    left = []
    for osp in ["MetaDevSpace", *s.canonical_spaces()]:
        repos = space_repos(s, osp)
        if not repos:
            continue
        print(f"\n{osp}")
        space_left = False
        for r in repos:
            branch = git(r.path, "branch", "--show-current").strip()
            git(r.path, "fetch", "-q", "origin", branch, check=False)
            changed = len(git(r.path, "status", "--porcelain").splitlines())
            counts = git(r.path, "rev-list", "--left-right", "--count", f"HEAD...origin/{branch}", check=False).split()
            push, pull = (int(counts[0]), int(counts[1])) if len(counts) == 2 else (0, 0)
            print(f"  {r.label:<40}{branch:<40}{changed} changed file(s), {push} to push, {pull} to pull")
            space_left = space_left or bool(changed or push or pull)
        if space_left:
            left.append(osp)
    print(f"\neverything committed and pushed: {'no (' + ', '.join(left) + ')' if left else 'yes'}")
    return 1 if left else 0


def cmd_close(s: Spaces, a: argparse.Namespace) -> None:
    path = s.root / ".xos" / a.repo / s.canonical(a.osp)
    if not path.exists():
        sys.exit(f"xos: no worktree {path}")
    if git(path, "status", "--short").strip():
        sys.exit(f"xos: {path} holds uncommitted changes: commit them (on the owner's word) or discard them first")
    git(s.mount(a.repo), "worktree", "remove", str(path))
    print(f"removed {path}")


def cmd_transfer(s: Spaces, a: argparse.Namespace) -> int:
    """AgentConduct §4.4 `transfer ticket`, steps 2 to 5, for one ticket: copy unchanged, close on the sending side."""
    s.fetch()
    src_branch, dst_branch = s.branch(a.source), s.branch(a.target)
    file = a.name if a.name.endswith(".md") else f"{a.name}.md"
    src_rel = f"DevTickets/dependencies/{a.target}/{file}"
    if not git(s.mount(".dev"), "ls-tree", "--name-only", f"origin/{src_branch}", src_rel).strip():
        sys.exit(f"xos: no {src_rel} on origin/{src_branch}")
    name = RANK_PREFIX.sub("", file)  # <step>-<rank>_ is a position in the sender's roadmap, not part of the name
    dst_rel = f"{s.short_dir(a.target)}/{name}"
    today = dt.date.today()
    closed_rel = f"DevTickets/archive/.closedUserTicket/{today:%Y%m%d}_{name}"
    print(f"transfer ticket {name}\n  from {a.source} ({src_branch}): {src_rel}\n    -> closed at {closed_rel}"
          f"\n  to   {a.target} ({dst_branch}): {dst_rel}")
    if s.remote_has(".dev", dst_branch) and git(s.mount(".dev"), "ls-tree", "--name-only", f"origin/{dst_branch}", dst_rel).strip():
        sys.exit(f"xos: {dst_rel} already exists on origin/{dst_branch}: stopped, ask the owner (AgentConduct §4.4 step 3)")
    project, version = s.project(a.target), s.version(a.target)
    if a.commit:  # the receiver's project and version head the one message (2.1.6)
        reason = check_message(a.message, project, version)
        if reason:
            print(f"refused: message: {reason}", file=sys.stderr)
            return 1
    if not a.apply:
        print("\ndry run: nothing written. Again with --apply to write it in the two worktrees.")
        return 0
    src, dst = s.worktree(a.source), s.worktree(a.target)
    if src == dst and src_branch != dst_branch:
        sys.exit("xos: internal error, one worktree for two branches")
    if a.commit:  # every check before any write
        refusals = []
        for path, branch in dict.fromkeys([(src, src_branch), (dst, dst_branch)]):
            on = git(path, "branch", "--show-current").strip()
            if on != branch:
                refusals.append(f"refused: {s.label(path)}: branch: on {on}, expected {branch}")
            elif rebase_in_progress(path):
                refusals.append(f"refused: {s.label(path)}: in progress: a rebase or a merge is under way")
        if not refusals:
            refusals = [f"refused: {s.label(p)}: integrity: {why}" for p in dict.fromkeys([src, dst])
                        if (why := integrity_problem(s, p))]
        if refusals:
            print("\n".join(refusals), file=sys.stderr)
            return 1
    (dst / dst_rel).parent.mkdir(parents=True, exist_ok=True)
    (dst / dst_rel).write_bytes((src / src_rel).read_bytes())  # unchanged
    git(dst, "add", dst_rel)
    (src / closed_rel).parent.mkdir(parents=True, exist_ok=True)
    git(src, "mv", src_rel, closed_rel)
    with open(src / closed_rel, "a", encoding="utf-8") as fh:
        fh.write(f"\n*Transferred {today:%Y-%m-%d} to {a.target}: `{dst_branch}`, `{dst_rel}` "
                 f"(`transfer ticket`, from MetaDevSpace).*\n")
    git(src, "add", closed_rel)
    sides: dict[tuple[Path, str], list[str]] = {}
    sides.setdefault((src, src_branch), []).extend([src_rel, closed_rel])
    sides.setdefault((dst, dst_branch), []).append(dst_rel)
    if not a.commit:
        msg = f"{project}-{version} transfer ticket {name.removesuffix('.md')} to {a.target}" if version else None
        print("\nwritten, staged, NOT committed. On the owner's word, one message for both sides (AgentConduct §4.4 step 5), "
              "or `xos transfer ... --apply --commit -m MSG`:" if msg else
              f"\nwritten, staged, NOT committed. {a.target} has no member to read a version from: write the one message "
              "yourself (AgentConduct §4.4 step 5), or use `xos commit` once it is mounted. Commit only the transfer's own paths:")
        for (path, branch), paths in sides.items():
            only = " ".join(paths)
            print(f"  git -C {path} commit -m \"{msg or '<message>'}\" -- {only} && git -C {path} push origin {branch}")
        return 0
    for (path, branch), paths in sides.items():
        git(path, "commit", "-q", "-m", a.message, "--", *paths)
        print(f"{s.label(path)}: committed {git(path, 'rev-parse', '--short', 'HEAD').strip()} on {branch}")
    if a.push:
        return 0 if all([push_repo(s, path, branch, s.label(path)) for path, branch in sides]) else 1
    return 0


def members(s: Spaces) -> list[Path]:
    """The members xos writes: the .cgs entries mounted private, not writable, outside .agent/, on the line."""
    cgs = tomllib.loads((s.root / ".config" / "protoTw.cgs").read_text(encoding="utf-8"))
    return [s.root / e["relative_path"] for e in cgs["repos"]
            if e.get("private") and not e.get("writable") and e.get("default_branch") == s.line
            and not e.get("relative_path", ".").startswith(".")]


def checked_members(s: Spaces, names: list[str]) -> list[Path]:
    """The members named (all when none), each refused unless it is a clone on the line: no branch is ever switched."""
    known = {m.name: m for m in members(s)}
    unknown = [n for n in names if n not in known]
    if unknown:
        sys.exit(f"xos: not a member written on {s.line}: {', '.join(unknown)} (members: {', '.join(known)})")
    chosen = [known[n] for n in names] if names else list(known.values())
    for m in chosen:
        on = git(m, "branch", "--show-current").strip() if (m / ".git").exists() else "(no clone)"
        if on != s.line:
            sys.exit(f"xos: {m.name} is on {on}, not {s.line}: stopped, nothing done (xos never switches a branch)")
    return chosen


def rebase_in_progress(m: Path) -> bool:
    """Whether *m* is stopped in a rebase or a merge: xos then touches nothing."""
    gitdir = Path(git(m, "rev-parse", "--absolute-git-dir").strip())
    return any((gitdir / name).exists() for name in ("rebase-merge", "rebase-apply", "MERGE_HEAD"))


def pull_rebase(s: Spaces, m: Path, branch: str | None = None, label: str | None = None, *, quiet: bool = False,
                exact: bool = False) -> bool:
    """Replay *m*'s commits not yet on origin's *branch* (default: the line) on top of it; on a conflict, abort.

    Works on any repository and branch: a member on the line, or a worktree on its planning branch. Only commits that
    were never pushed move (``git pull --rebase`` replays what the upstream lacks); uncommitted changes are set aside
    and put back (``--autostash``). A conflict is never settled here: the rebase is aborted, *m* is back where it was,
    and the files in conflict are named for the owner. *quiet* mutes the success lines, *exact* prints the conflict line
    of MetaDevSpace.md 2.1.4 and then the files on a line of their own.
    """
    branch, label = branch or s.line, label or m.name
    if rebase_in_progress(m):
        print(f"{label}: a rebase or a merge is already in progress: nothing done, settle it by hand")
        return False
    git(m, "fetch", "-q", "origin", branch)
    local, incoming = git(m, "rev-list", "--left-right", "--count", f"HEAD...origin/{branch}").split()
    if incoming == "0":
        if not quiet:
            print(f"{label}: up to date ({local} commit(s) to push)")
        return True
    done = subprocess.run(["git", "-C", str(m), "pull", "--rebase", "--autostash", "-q", "origin", branch],
                          capture_output=True, text=True)
    if done.returncode == 0:
        if not quiet:
            print(f"{label}: {incoming} commit(s) from origin taken, {local} local commit(s) replayed on top")
        return True
    conflicts = git(m, "diff", "--name-only", "--diff-filter=U", check=False).split()
    if rebase_in_progress(m):
        git(m, "rebase", "--abort", check=False)
    named = f" in {', '.join(conflicts)}" if conflicts else f": {done.stderr.strip().splitlines()[-1] if done.stderr.strip() else 'git failed'}"
    if exact:
        print(f"{label}: conflict with origin. Rebase aborted, {label} is as it was: settle it by hand")
        print(f"  {named.lstrip(': ') if not conflicts else 'in conflict: ' + ', '.join(conflicts)}")
    else:
        print(f"{label}: conflict with origin{named}. Rebase aborted, {label} is as it was: settle it by hand")
    return False


@dataclass
class Repo:
    """One repository an `xos commit` or `xos status` call reaches: where, how it is named, and its expected branch."""
    path: Path
    label: str
    branch: str | None  # None: no branch check of xos's own (cgitsync's)


def space_repos(s: Spaces, osp: str) -> list[Repo]:
    """The repositories of Operating Space *osp* that exist in the tree (MetaDevSpace.md 2.1.1), from xos.toml and the .cgs."""
    if osp in ("MetaDevSpace", "protoTw"):
        paths = [s.root, *(s.mount(r) for r in REPOS), s.root / ".omniscience"]
        return [Repo(p, s.label(p), None) for p in paths if (p / ".git").exists()]
    canon = s.canonical(osp)
    found = [Repo(m, s.label(m), s.line) for m in [s.member(canon)] if m]
    for repo in REPOS:
        wt = s.root / ".xos" / repo / canon
        if (wt / ".git").exists():
            found.append(Repo(wt, s.label(wt), f"{s.spaces[canon]}_{s.line}"))
    return found


def check_message(message: str | None, project: str, version: str | None) -> str | None:
    """Why *message* breaks AgentConduct §4.4 step 8 (MetaDevSpace.md 2.1.2 check 4), or None. One check, shared."""
    if not message:
        return "needs -m MESSAGE"
    if re.search(r"['\"`$]", message):
        return "holds a quote, a backtick or a $"
    if len(message.strip("\n").splitlines()) > 3:
        return "has more than three lines"
    if version is None:
        return f"no readable version for {project}: its pixi.toml has no [workspace] or [project] version"
    if not message.startswith(f"{project}-{version} "):
        return f"must start with '{project}-{version} ' (project, version of its pixi.toml, one space)"
    return None


def integrity_problem(s: Spaces, path: Path) -> str | None:
    """The first line tree_integrity.py (AgentConduct §4.5) says against *path*, or None when it passes."""
    script = s.root / ".agent" / ".distant" / "dev-sync" / "scripts" / "tree_integrity.py"
    done = subprocess.run([sys.executable, "-I", str(script), "--repo", str(path)], capture_output=True, text=True)
    if done.returncode == 0:
        return None
    return (done.stdout.strip() or done.stderr.strip() or "tree_integrity.py failed").splitlines()[0]


def push_repo(s: Spaces, path: Path, branch: str, label: str) -> bool:
    """`--push` for one repository: pull --rebase on its branch, then push it there. False if it stopped."""
    git(path, "fetch", "-q", "origin", branch, check=False)
    known = bool(git(path, "rev-parse", "--verify", "-q", f"refs/remotes/origin/{branch}", check=False).strip())
    if known and not pull_rebase(s, path, branch, label, quiet=True, exact=True):
        return False
    ahead = int(git(path, "rev-list", "--count", f"origin/{branch}..HEAD" if known else "HEAD").strip())
    if not ahead:
        print(f"{label}: nothing to push")
        return True
    done = subprocess.run(["git", "-C", str(path), "push", "-q", "origin", f"HEAD:refs/heads/{branch}"], capture_output=True, text=True)
    if done.returncode != 0:
        print(f"{label}: push failed: {done.stderr.strip().splitlines()[-1] if done.stderr.strip() else 'git failed'}")
        return False
    print(f"{label}: pushed {ahead} commit(s) to {branch}")
    return True


def cmd_commit(s: Spaces, a: argparse.Namespace) -> int:
    """`xos commit OSP -m MSG [--push] [--dry-run]` (MetaDevSpace.md 2.1): every repository of one space, one checked message."""
    def refuse(lines: list[str]) -> int:
        print("\n".join(f"refused: {line}" for line in lines), file=sys.stderr)
        return 1

    osp = a.osp
    meta = osp in ("MetaDevSpace", "protoTw")
    if osp in s.hosted:
        return refuse([f"space: {osp} is hosted: its tickets are MetaDevSpace's .dev, use xos commit MetaDevSpace"])
    if not meta and osp not in s.spaces:
        return refuse([f"space: {osp} is in neither [spaces] nor [hosted] of {CONFIG.name}: unknown"])
    canon = "MetaDevSpace" if meta else s.canonical(osp)
    repos = space_repos(s, canon)
    if not meta and not s.member(canon):
        return refuse([f"space: {osp} has no member in the tree: mount it first (short ticket cawaqs-mount), nothing written"])
    project, version = s.project(canon), s.version(canon)
    dirty = {r.label: len(git(r.path, "status", "--porcelain").splitlines()) for r in repos}
    stray: list[Repo] = []
    if meta:  # cgitsync commit --all would also sweep a dirty member into this message: that is that member's own commit
        stray = [Repo(m, s.label(m), s.line) for m in (s.member(k) for k in s.canonical_spaces()) if m]
        stray = [r for r in stray if git(r.path, "status", "--porcelain").strip()]
    checks: list[list[str]] = [
        [f"{r.label}: branch: on {on}, expected {r.branch}" for r in repos if r.branch
         and (on := git(r.path, "branch", "--show-current").strip()) != r.branch],
        [f"{r.label}: in progress: a rebase or a merge is under way" for r in repos if rebase_in_progress(r.path)],
        [f"message: {why}"] if (why := check_message(a.message, project, version)) else [],
        [f"{r.label}: integrity: {why}" for r in repos if dirty[r.label] and (why := integrity_problem(s, r.path))],
    ]
    first = [f"{r.label}: space: dirty, and cgitsync commit --all would sweep it into this message: run xos commit "
             f"{r.path.name} first" for r in stray]
    bad = next((c for c in [first, *checks] if c), [])
    if bad:
        return refuse(bad)
    todo = [r for r in repos if dirty[r.label]]
    on = {r.label: git(r.path, "branch", "--show-current").strip() for r in repos}
    if a.dry_run:
        for r in repos:
            print(f"would commit {r.label} on {on[r.label]}: {dirty[r.label]} changed file(s)" if dirty[r.label]
                  else f"{r.label}: clean, skipped")
        if not todo:
            print(f"nothing to commit in {osp}")
        print("dry run: nothing written")
        return 0
    code = 0
    if not todo:
        for r in repos:
            print(f"{r.label}: clean, skipped")
        print(f"nothing to commit in {osp}")
    elif meta:
        before = {r.label: git(r.path, "rev-parse", "HEAD", check=False).strip() for r in repos}
        cgit = [shutil.which("cgitsync")] if shutil.which("cgitsync") else ["pixi", "run", "cgitsync"]
        done = subprocess.run([*cgit, "commit", "-m", a.message, "--all"], cwd=s.root)
        for r in repos:
            now = git(r.path, "rev-parse", "HEAD", check=False).strip()
            print(f"{r.label}: committed {git(r.path, 'rev-parse', '--short', 'HEAD').strip()} on {on[r.label]}"
                  if now != before[r.label] else f"{r.label}: clean, skipped")
        if done.returncode != 0:
            print(f"cgitsync commit stopped with exit {done.returncode}: see its output above", file=sys.stderr)
            code = 1
    else:
        for r in repos:
            if not dirty[r.label]:
                print(f"{r.label}: clean, skipped")
                continue
            git(r.path, "add", "-A")
            git(r.path, "commit", "-q", "-m", a.message)
            print(f"{r.label}: committed {git(r.path, 'rev-parse', '--short', 'HEAD').strip()} on {on[r.label]}")
    if a.push and code == 0:
        if meta:
            code = subprocess.run([*([shutil.which("cgitsync")] if shutil.which("cgitsync") else ["pixi", "run", "cgitsync"]),
                                   "push", "--all"], cwd=s.root).returncode
        else:
            code = 0 if all([push_repo(s, r.path, on[r.label], r.label) for r in repos]) else 1
    return code




def cmd_members(s: Spaces, a: argparse.Namespace) -> None:
    if a.action == "commit":
        print("xos members commit is replaced by xos commit <OSp>; it will be removed in the next minor version", file=sys.stderr)
    chosen = checked_members(s, a.names)
    if a.rebase and a.action != "pull":
        sys.exit("xos: --rebase goes with members pull only")
    if a.action == "status":
        for m in chosen:
            git(m, "fetch", "-q", "origin", s.line)
            ahead, behind = git(m, "rev-list", "--left-right", "--count", f"HEAD...origin/{s.line}").split()
            dirty = len(git(m, "status", "--porcelain").splitlines())
            print(f"  {m.name:30} {s.line}  {dirty} changed file(s), {ahead} to push, {behind} to pull")
    elif a.action == "pull" and a.rebase:
        failed = [m.name for m in chosen if not pull_rebase(s, m)]
        if failed:
            sys.exit(f"xos: not rebased: {', '.join(failed)}")
    elif a.action == "pull":
        for m in chosen:
            print(f"{m.name}: {git(m, 'pull', '--ff-only', '-q', 'origin', s.line).strip() or 'up to date'}")
    elif a.action == "commit":
        if not a.message:
            sys.exit("xos: members commit needs -m MESSAGE")
        dirty = [m for m in chosen if git(m, "status", "--porcelain").strip()]
        if not dirty:
            print("nothing to commit in the members named")
        for m in dirty:
            git(m, "add", "-A")
            git(m, "commit", "-q", "-m", a.message)
            print(f"{m.name}: committed {git(m, 'rev-parse', '--short', 'HEAD').strip()} on {s.line}")
    elif a.action == "push":
        behind_ones = []
        for m in chosen:
            git(m, "fetch", "-q", "origin", s.line)
            ahead, behind = git(m, "rev-list", "--left-right", "--count", f"HEAD...origin/{s.line}").split()
            if behind != "0":
                behind_ones.append(m.name)
                print(f"{m.name}: origin has {behind} commit(s) this clone lacks: not pushed, "
                      f"run pixi run xos members pull --rebase {m.name} first")
            elif ahead != "0":
                git(m, "push", "-q", "origin", f"HEAD:refs/heads/{s.line}")
                print(f"{m.name}: pushed {ahead} commit(s) to {s.line}")
        if behind_ones:
            sys.exit(f"xos: not pushed: {', '.join(behind_ones)}")


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(prog="xos", description=__doc__.split("\n\n")[0])
    p.add_argument("--version", action="version", version=f"xos (MetaDevSpace) {__version__}")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("spaces").set_defaults(fn=cmd_spaces)
    sub.add_parser("list").set_defaults(fn=cmd_list)
    r = sub.add_parser("roadmap", help="where a roadmap is; --list to choose among them")
    r.add_argument("goal", nargs="?", help="the goal, e.g. TowardsHTBS; omitted, the roadmaps are listed")
    r.add_argument("--list", action="store_true", help="list every roadmap of every planning branch, numbered")
    r.add_argument("--show", action="store_true", help="print the roadmap itself")
    r.set_defaults(fn=cmd_roadmap)
    for name, fn in (("open", cmd_open), ("close", cmd_close)):
        q = sub.add_parser(name); q.add_argument("osp"); q.add_argument("--repo", choices=REPOS, default=".dev"); q.set_defaults(fn=fn)
    sub.add_parser("status", help="worktrees, then every Operating Space: is all committed and pushed? (exit 1 if not)").set_defaults(fn=cmd_status)
    c = sub.add_parser("commit", help="commit everything one Operating Space holds in the tree, with one checked message")
    c.add_argument("osp", help="MetaDevSpace (or protoTw), or a [spaces] key that is a member in the tree")
    c.add_argument("-m", "--message", required=True, help="'<project>-<version> ...', at most three lines, no quote, backtick or $")
    c.add_argument("--push", action="store_true", help="then pull --rebase and push; only on the owner's word")
    c.add_argument("--dry-run", action="store_true", help="run every check, print the plan, write nothing")
    c.set_defaults(fn=cmd_commit)
    t = sub.add_parser("transfer")
    t.add_argument("source", help="the sending OSp (a [spaces] key, or MetaDevSpace)")
    t.add_argument("target", help="the receiving OSp: the folder under DevTickets/dependencies/")
    t.add_argument("name", help="the ticket's file under that folder, e.g. 0-2_cawaqsviz-to-htbs")
    t.add_argument("--apply", action="store_true", help="write it; without it, only say what would be written")
    t.add_argument("--commit", action="store_true", help="with --apply: commit only the transfer's own paths in both worktrees, with --message")
    t.add_argument("-m", "--message", help="with --commit: the one message, '<receiver project>-<version> ...'")
    t.add_argument("--push", action="store_true", help="with --commit: then pull --rebase and push both worktrees; only on the owner's word")
    t.set_defaults(fn=cmd_transfer)
    m = sub.add_parser("members", help="the member repositories on the line, written with git (commit: deprecated, use `xos commit`)")
    m.add_argument("action", choices=("status", "pull", "commit", "push"))
    m.add_argument("names", nargs="*", help="members by folder name; default: every member")
    m.add_argument("-m", "--message")
    m.add_argument("--rebase", action="store_true",
                   help="with pull: replay unpushed commits on top of origin, abort and change nothing on a conflict")
    m.set_defaults(fn=cmd_members)
    a = p.parse_args(argv)
    if a.cmd == "transfer":
        if a.commit and not a.apply:
            t.error("--commit goes with --apply")
        if a.commit and not a.message:
            t.error("--commit needs -m MESSAGE")
        if (a.message or a.push) and not a.commit:
            t.error("-m and --push go with --commit")
    return a.fn(Spaces(find_root(HERE)), a) or 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
