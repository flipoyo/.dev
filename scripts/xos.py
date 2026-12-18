"""xos — the mechanics of inter-Operating-Space work in the project MetaDevSpace (repository protoTw, branch HT-BETA).

Every Operating Space (OSp) files its planning in the same shared repositories (.dev, .localSpec, .claude), each on its
own branch ``<project>_<line>``. MetaDevSpace mounts each of them once, on its own branch, and reaches the others
through git worktrees under ``<root>/.xos/<repo>/<OSp>/``: no mount ever changes branch. Its members (product
repositories of other OSps) sit on their own ``<line>``, read-only for cgitsync: ``xos members`` writes them with git.
Two ``[spaces]`` keys of xos.toml may name one OSp (a ``dependencies/`` folder alias, e.g. ``HTAS``): the first key
naming it is canonical, and only it is listed, scanned and given a worktree; the alias stays a folder name.

    pixi run xos spaces                           the known OSps, their planning branch, whether it exists
    pixi run xos list                             every dependency ticket waiting in every OSp
    pixi run xos roadmap GOAL                     where DevTickets/Roadmap/GOAL_Roadmap.md lives
    pixi run xos open OSP [--repo .dev]           a worktree of OSP's planning branch, to read and write it
    pixi run xos status                           the open worktrees, and what each holds uncommitted
    pixi run xos close OSP [--repo .dev]          remove a worktree (refused while it holds changes)
    pixi run xos transfer FROM TO NAME [--apply]  `transfer ticket` (AgentConduct §4.4) of one ticket
    pixi run xos members status|pull|push         every member on <line>: its state, `pull --ff-only`, push
    pixi run xos members pull --rebase [M ...]    replay the members' unpushed commits on top of origin's <line>
    pixi run xos members commit -m MSG [M ...]    commit what changed in the members named (default: every dirty one)

Apart from `members commit` and `members push`, which the owner runs, it never commits and never pushes. It is the tool the owner
command ``merge request`` calls (.localSpec AgenticManifest, .claude CLAUDE.md); the judgement stays the agent's.
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import subprocess
import sys
import tomllib
from pathlib import Path

HERE = Path(__file__).resolve().parent
CONFIG = HERE / "xos.toml"
REPOS = (".dev", ".localSpec", ".claude")
RANK_PREFIX = re.compile(r"^\d+-\d+_")

__version__ = "0.4.0"  # MetaDevSpace's release version, mirrored from pixi.toml by `pixi run bump-version`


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
        known = "" if to in s.spaces or to in s.hosted else "   <- unknown target: ask the owner"
        print(f"  {osp:28} -> {to:28} {name}{known}")


def cmd_roadmap(s: Spaces, a: argparse.Namespace) -> None:
    s.fetch()
    target = f"DevTickets/Roadmap/{a.goal}_Roadmap.md"
    hits = [osp for osp in [*s.canonical_spaces(), "MetaDevSpace"] if s.remote_has(".dev", s.branch(osp))
            and git(s.mount(".dev"), "ls-tree", "--name-only", f"origin/{s.branch(osp)}", target).strip()]
    if not hits:
        sys.exit(f"xos: no {target} on any planning branch")
    for osp in hits:
        print(f"{osp}: origin/{s.branch(osp)}:{target}  (read: git -C .agent/.local/.dev show origin/{s.branch(osp)}:{target})")


def cmd_open(s: Spaces, a: argparse.Namespace) -> None:
    s.fetch(a.repo)
    print(s.worktree(a.osp, a.repo))


def cmd_status(s: Spaces, _: argparse.Namespace) -> None:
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


def cmd_close(s: Spaces, a: argparse.Namespace) -> None:
    path = s.root / ".xos" / a.repo / s.canonical(a.osp)
    if not path.exists():
        sys.exit(f"xos: no worktree {path}")
    if git(path, "status", "--short").strip():
        sys.exit(f"xos: {path} holds uncommitted changes: commit them (on the owner's word) or discard them first")
    git(s.mount(a.repo), "worktree", "remove", str(path))
    print(f"removed {path}")


def cmd_transfer(s: Spaces, a: argparse.Namespace) -> None:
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
    if not a.apply:
        print("\ndry run: nothing written. Again with --apply to write it in the two worktrees.")
        return
    src, dst = s.worktree(a.source), s.worktree(a.target)
    if src == dst and src_branch != dst_branch:
        sys.exit("xos: internal error, one worktree for two branches")
    (dst / dst_rel).parent.mkdir(parents=True, exist_ok=True)
    (dst / dst_rel).write_bytes((src / src_rel).read_bytes())  # unchanged
    git(dst, "add", dst_rel)
    (src / closed_rel).parent.mkdir(parents=True, exist_ok=True)
    git(src, "mv", src_rel, closed_rel)
    with open(src / closed_rel, "a", encoding="utf-8") as fh:
        fh.write(f"\n*Transferred {today:%Y-%m-%d} to {a.target}: `{dst_branch}`, `{dst_rel}` "
                 f"(`transfer ticket`, from MetaDevSpace).*\n")
    git(src, "add", closed_rel)
    msg = f"<{a.source}-x.y.z> transfer ticket {name.removesuffix('.md')} to {a.target}"
    print(f"\nwritten, staged, NOT committed. On the owner's word, one message for both sides (AgentConduct §4.4 step 5):")
    for path, branch in dict.fromkeys([(src, src_branch), (dst, dst_branch)]):
        print(f"  git -C {path} commit -m \"{msg}\" && git -C {path} push origin {branch}")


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


def pull_rebase(s: Spaces, m: Path) -> bool:
    """Replay *m*'s commits not yet on origin's line on top of it; on a conflict, abort and leave *m* as it was.

    Only commits that were never pushed move (``git pull --rebase`` replays what the upstream lacks); uncommitted
    changes are set aside and put back (``--autostash``). A conflict is never settled here: the rebase is aborted, the
    member is back where it was, and the files in conflict are named for the owner.
    """
    if rebase_in_progress(m):
        print(f"{m.name}: a rebase or a merge is already in progress: nothing done, settle it by hand")
        return False
    git(m, "fetch", "-q", "origin", s.line)
    local, incoming = git(m, "rev-list", "--left-right", "--count", f"HEAD...origin/{s.line}").split()
    if incoming == "0":
        print(f"{m.name}: up to date ({local} commit(s) to push)")
        return True
    done = subprocess.run(["git", "-C", str(m), "pull", "--rebase", "--autostash", "-q", "origin", s.line],
                          capture_output=True, text=True)
    if done.returncode == 0:
        print(f"{m.name}: {incoming} commit(s) from origin taken, {local} local commit(s) replayed on top")
        return True
    conflicts = git(m, "diff", "--name-only", "--diff-filter=U", check=False).split()
    if rebase_in_progress(m):
        git(m, "rebase", "--abort", check=False)
    named = f" in {', '.join(conflicts)}" if conflicts else f": {done.stderr.strip().splitlines()[-1] if done.stderr.strip() else 'git failed'}"
    print(f"{m.name}: conflict with origin{named}. Rebase aborted, {m.name} is as it was: settle it by hand")
    return False


def cmd_members(s: Spaces, a: argparse.Namespace) -> None:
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
    r = sub.add_parser("roadmap"); r.add_argument("goal"); r.set_defaults(fn=cmd_roadmap)
    for name, fn in (("open", cmd_open), ("close", cmd_close)):
        q = sub.add_parser(name); q.add_argument("osp"); q.add_argument("--repo", choices=REPOS, default=".dev"); q.set_defaults(fn=fn)
    sub.add_parser("status").set_defaults(fn=cmd_status)
    t = sub.add_parser("transfer")
    t.add_argument("source", help="the sending OSp (a [spaces] key, or MetaDevSpace)")
    t.add_argument("target", help="the receiving OSp: the folder under DevTickets/dependencies/")
    t.add_argument("name", help="the ticket's file under that folder, e.g. 0-2_cawaqsviz-to-htbs")
    t.add_argument("--apply", action="store_true", help="write it; without it, only say what would be written")
    t.set_defaults(fn=cmd_transfer)
    m = sub.add_parser("members", help="the member repositories on the line, written with git")
    m.add_argument("action", choices=("status", "pull", "commit", "push"))
    m.add_argument("names", nargs="*", help="members by folder name; default: every member")
    m.add_argument("-m", "--message")
    m.add_argument("--rebase", action="store_true",
                   help="with pull: replay unpushed commits on top of origin, abort and change nothing on a conflict")
    m.set_defaults(fn=cmd_members)
    a = p.parse_args(argv)
    a.fn(Spaces(find_root(HERE)), a)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
