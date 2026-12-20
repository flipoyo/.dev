"""Tests of `xos commit`, `xos status` and `xos transfer --commit`, against MetaDevSpace.md section 2.1.

Run: pixi run test-xos
Every test builds a scratch MetaDevSpace in a temporary directory (a root, its mounts, three members, a bare
remote for each, a stub `cgitsync` on PATH) and runs a COPY of the real xos.py there. No network, no member of the
real tree, nothing is ever written outside the temporary directory.
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

REAL_ROOT = Path(__file__).resolve().parents[4]
REAL_SCRIPTS = REAL_ROOT / ".agent" / ".local" / ".dev" / "scripts"
REAL_INTEGRITY = REAL_ROOT / ".agent" / ".distant" / "dev-sync" / "scripts" / "tree_integrity.py"

XOS_TOML = """\
line = "HT-BETA"
self_branch = "MetaDevSpace_HT-BETA"
[spaces]
adminSys = "adminSys"
HydrologicalTwinAlphaSeries = "HydrologicalTwinAlphaSeries"
HTAS = "HydrologicalTwinAlphaSeries"
atCGS = "cgs"
cawaqs = "cawaqs"
[hosted]
ht-synthcase-1 = "DevTickets/hosted/ht-synthcase-1"
cawaqsviz = "DevTickets/hosted/cawaqsviz"
"""
MEMBERS = {"adminSys": "0.3.0", "atCGS": "2.5.0", "HydrologicalTwinAlphaSeries": "1.0.0"}
ROOT_VERSION = "0.4.1"
PROTO_CGS = "project = { name = \"MetaDevSpace\", default_branch = \"HT-BETA\" }\nrepos = [\n" + "".join(
    f'  {{ repository = "github:x/{m}", relative_path = "{m}", default_branch = "HT-BETA", '
    f'fallback_branch = "HT-BETA", private = true, nested_config = "disabled" }},\n' for m in MEMBERS) + "]\n"
BAD_CHARS = {"single quote": "it's", "double quote": 'say "x"', "backtick": "run `x`", "dollar": "cost $5"}


class Scratch(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="xos-test-")).resolve()
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.env = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_SYSTEM": os.devnull,
                    "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
                    "GIT_COMMITTER_EMAIL": "t@t", "GIT_TERMINAL_PROMPT": "0", "HOME": str(self.tmp)}
        self.remotes = self.tmp / "remotes"
        self.root = self.tmp / "MetaDevSpace"
        self.cgit_log = self.tmp / "cgitsync.log"
        bindir = self.tmp / "bin"
        bindir.mkdir()
        stub = bindir / "cgitsync"
        stub.write_text(f"#!{sys.executable}\nimport os, sys\n"
                        f"open({str(self.cgit_log)!r}, 'a').write(repr((os.getcwd(), sys.argv[1:])) + '\\n')\n")
        stub.chmod(0o755)
        self.env["PATH"] = f"{bindir}{os.pathsep}{self.env['PATH']}"
        self.build()

    # ---- scratch construction -------------------------------------------------------------------
    def git(self, repo: Path, *args: str, check: bool = True) -> str:
        done = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, env=self.env)
        if check and done.returncode:
            raise AssertionError(f"git {args} in {repo}: {done.stderr}")
        return done.stdout.strip()

    def make_repo(self, path: Path, branch: str, files: dict[str, str], name: str) -> Path:
        path.mkdir(parents=True, exist_ok=True)
        bare = self.remotes / f"{name}.git"
        subprocess.run(["git", "init", "-q", "--bare", str(bare)], check=True, env=self.env)
        self.git(path, "init", "-q", "-b", branch)
        for rel, text in files.items():
            (path / rel).parent.mkdir(parents=True, exist_ok=True)
            (path / rel).write_text(text)
        self.git(path, "add", "-A")
        self.git(path, "commit", "-q", "-m", "seed")
        self.git(path, "remote", "add", "origin", str(bare))
        self.git(path, "push", "-q", "-u", "origin", branch)
        return path

    def build(self) -> None:
        r = self.root
        scripts = r / ".agent/.local/.dev/scripts"
        scripts.mkdir(parents=True)
        shutil.copy(REAL_SCRIPTS / "xos.py", scripts / "xos.py")
        (scripts / "xos.toml").write_text(XOS_TOML)
        integ = r / ".agent/.distant/dev-sync/scripts"
        integ.mkdir(parents=True)
        shutil.copy(REAL_INTEGRITY, integ / "tree_integrity.py")
        # the .dev mount holds the scripts; its other mounts and .omniscience are small repositories
        self.git(r / ".agent/.local/.dev", "init", "-q", "-b", "MetaDevSpace_HT-BETA")
        (r / ".agent/.local/.dev/DevTickets").mkdir()
        (r / ".agent/.local/.dev/DevTickets/keep.md").write_text("k\n")
        bare = self.remotes / "dev.git"
        subprocess.run(["git", "init", "-q", "--bare", str(bare)], check=True, env=self.env)
        d = r / ".agent/.local/.dev"
        self.git(d, "add", "-A"); self.git(d, "commit", "-q", "-m", "seed")
        self.git(d, "remote", "add", "origin", str(bare)); self.git(d, "push", "-q", "-u", "origin", "MetaDevSpace_HT-BETA")
        self.dev = d
        for repo in (".localSpec", ".claude"):
            self.make_repo(r / ".agent/.local" / repo, "MetaDevSpace_HT-BETA", {"a.md": "a\n"}, repo.strip("."))
        self.make_repo(r / ".omniscience", "MetaDevSpace_HT-BETA", {"a.md": "a\n"}, "omni")
        for m, v in MEMBERS.items():
            self.make_repo(r / m, "HT-BETA", {"pixi.toml": f'[workspace]\nname = "{m}"\nversion = "{v}"\n', "f.txt": "f\n"}, m)
        # the planning branches of two receivers, with one ticket waiting on adminSys' side
        for br, files in (("adminSys_HT-BETA", {"DevTickets/dependencies/atCGS/1-1_tick.md": "# tick\n"}),
                          ("cgs_HT-BETA", {"DevTickets/keep2.md": "k\n"})):
            self.git(d, "checkout", "-q", "-b", br, "MetaDevSpace_HT-BETA")
            for rel, text in files.items():
                (d / rel).parent.mkdir(parents=True, exist_ok=True); (d / rel).write_text(text)
            self.git(d, "add", "-A"); self.git(d, "commit", "-q", "-m", br)
            self.git(d, "push", "-q", "-u", "origin", br)
            self.git(d, "checkout", "-q", "MetaDevSpace_HT-BETA")
        (r / ".config").mkdir()
        (r / ".config/protoTw.cgs").write_text(PROTO_CGS)
        (r / "pixi.toml").write_text(f'[workspace]\nname = "protoTw"\nversion = "{ROOT_VERSION}"\n')
        (r / ".gitignore").write_text("/.agent/\n/.xos/\n/.omniscience/\n/.cgitsync/\n" + "".join(f"/{m}/\n" for m in MEMBERS))
        self.git(r, "init", "-q", "-b", "HT-BETA")
        self.git(r, "add", "-A"); self.git(r, "commit", "-q", "-m", "seed")
        rb = self.remotes / "root.git"
        subprocess.run(["git", "init", "-q", "--bare", str(rb)], check=True, env=self.env)
        self.git(r, "remote", "add", "origin", str(rb)); self.git(r, "push", "-q", "-u", "origin", "HT-BETA")

    # ---- helpers -----------------------------------------------------------------------------------
    def xos(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, "-I", str(self.root / ".agent/.local/.dev/scripts/xos.py"), *args],
                              capture_output=True, text=True, env=self.env, cwd=self.root)

    def msg(self, member: str) -> str:
        proj = {"atCGS": "cgs"}.get(member, member)
        return f"{proj}-{MEMBERS[member]} change something"

    def dirty(self, member: str, name: str = "new.txt") -> None:
        (self.root / member / name).write_text("changed\n")

    def head(self, member: str) -> str:
        return self.git(self.root / member, "rev-parse", "HEAD")

    def cgit_calls(self) -> list[str]:
        return self.cgit_log.read_text().splitlines() if self.cgit_log.exists() else []

    def open_worktree(self, osp: str) -> Path:
        done = self.xos("open", osp)
        self.assertEqual(done.returncode, 0, done.stderr)
        return Path(done.stdout.strip().splitlines()[-1])

    def assertRefused(self, done: subprocess.CompletedProcess, key: str) -> None:
        self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
        self.assertRegex(done.stderr, rf"(?m)^refused: (?:[^\n]*?: )?{re.escape(key)}")


class TestCommitChecks(Scratch):
    """One test per check of 2.1.2, in order."""

    def test_check1_unknown_space(self):
        self.dirty("adminSys")
        done = self.xos("commit", "nowhere", "-m", "x-1 y")
        self.assertRefused(done, "space:")
        self.assertEqual(self.git(self.root / "adminSys", "log", "--oneline").count("\n"), 0)

    def test_check1_cawaqs_refused_nothing_written(self):
        self.dirty("adminSys")
        before = self.head("adminSys")
        done = self.xos("commit", "cawaqs", "-m", "cawaqs-1.0.0 x")
        self.assertRefused(done, "space:")
        self.assertIn("mount", done.stderr)
        self.assertEqual(self.head("adminSys"), before)
        self.assertEqual(self.cgit_calls(), [])

    def test_check1_hosted_refused_and_points_to_metadevspace(self):
        for hosted in ("ht-synthcase-1", "cawaqsviz"):
            with self.subTest(hosted=hosted):
                self.dirty("adminSys")
                done = self.xos("commit", hosted, "-m", "x-1.0.0 y")
                self.assertRefused(done, "space:")
                self.assertIn("MetaDevSpace", done.stderr)
                self.assertNotIn("committed", done.stdout)

    def test_check2_wrong_branch_refused_and_nothing_committed(self):
        self.dirty("adminSys"); self.dirty("atCGS")
        self.git(self.root / "adminSys", "checkout", "-q", "-b", "other")
        before = self.head("adminSys")
        done = self.xos("commit", "adminSys", "-m", self.msg("adminSys"))
        self.assertRefused(done, "branch:")
        self.assertEqual(self.head("adminSys"), before)

    def test_check2_worktree_wrong_branch_refused_and_member_untouched(self):
        wt = self.open_worktree("adminSys")
        (wt / "x.md").write_text("x\n")
        self.git(wt, "checkout", "-q", "--detach")
        self.dirty("adminSys")
        before = self.head("adminSys")
        done = self.xos("commit", "adminSys", "-m", self.msg("adminSys"))
        self.assertRefused(done, "branch:")
        self.assertEqual(self.head("adminSys"), before)

    def test_check3_merge_in_progress(self):
        m = self.root / "adminSys"
        self.git(m, "checkout", "-q", "-b", "side")
        (m / "s.txt").write_text("s\n"); self.git(m, "add", "-A"); self.git(m, "commit", "-q", "-m", "side")
        self.git(m, "checkout", "-q", "HT-BETA")
        (m / "h.txt").write_text("h\n"); self.git(m, "add", "-A"); self.git(m, "commit", "-q", "-m", "h")
        self.git(m, "merge", "--no-commit", "--no-ff", "side")
        self.assertTrue((m / ".git" / "MERGE_HEAD").exists())
        before = self.head("adminSys")
        done = self.xos("commit", "adminSys", "-m", self.msg("adminSys"))
        self.assertRefused(done, "in progress:")
        self.assertEqual(self.head("adminSys"), before)

    def test_check3_rebase_in_progress(self):
        # a real stopped rebase detaches HEAD, which check 2 refuses first; so the state git leaves is faked on the branch
        m = self.root / "adminSys"
        (m / ".git" / "rebase-merge").mkdir()
        before = self.head("adminSys")
        self.dirty("adminSys")
        done = self.xos("commit", "adminSys", "-m", self.msg("adminSys"))
        self.assertRefused(done, "in progress:")
        self.assertEqual(self.head("adminSys"), before)

    def test_check4_message_forbidden_characters(self):
        self.dirty("adminSys")
        before = self.head("adminSys")
        for label, tail in BAD_CHARS.items():
            with self.subTest(label):
                done = self.xos("commit", "adminSys", "-m", f"adminSys-0.3.0 {tail}")
                self.assertRefused(done, "message:")
                self.assertEqual(self.head("adminSys"), before)

    def test_check4_message_more_than_three_lines(self):
        self.dirty("adminSys")
        ok = self.xos("commit", "adminSys", "-m", "adminSys-0.3.0 a\nb\nc", "--dry-run")
        self.assertEqual(ok.returncode, 0, ok.stderr)
        done = self.xos("commit", "adminSys", "-m", "adminSys-0.3.0 a\nb\nc\nd")
        self.assertRefused(done, "message:")

    def test_check4_message_prefix(self):
        self.dirty("atCGS")
        for label, bad in {"wrong project (folder name, not [spaces] value)": "atCGS-2.5.0 x",
                           "wrong version": "cgs-9.9.9 x", "no space after version": "cgs-2.5.0x",
                           "no prefix": "just words", "empty": ""}.items():
            with self.subTest(label):
                self.assertRefused(self.xos("commit", "atCGS", "-m", bad), "message:")
        self.assertEqual(self.xos("commit", "atCGS", "-m", "cgs-2.5.0 x", "--dry-run").returncode, 0)

    def test_check4_member_without_version_refused(self):
        (self.root / "adminSys" / "pixi.toml").write_text('[workspace]\nname = "adminSys"\n')
        self.git(self.root / "adminSys", "commit", "-q", "-am", "drop version")
        self.dirty("adminSys")
        self.assertRefused(self.xos("commit", "adminSys", "-m", "adminSys-0.3.0 x"), "message:")

    def test_check4_project_section_version_is_read(self):
        (self.root / "adminSys" / "pixi.toml").write_text('[project]\nname = "adminSys"\nversion = "7.7.7"\n')
        self.git(self.root / "adminSys", "commit", "-q", "-am", "project table")
        self.dirty("adminSys")
        self.assertEqual(self.xos("commit", "adminSys", "-m", "adminSys-7.7.7 x", "--dry-run").returncode, 0)

    def test_check4_metadevspace_uses_root_version(self):
        (self.root / "note.md").write_text("n\n")
        self.assertRefused(self.xos("commit", "MetaDevSpace", "-m", "MetaDevSpace-9.9.9 x"), "message:")
        self.assertEqual(self.cgit_calls(), [])

    def test_check5_integrity_failure_refuses_and_writes_nothing_anywhere(self):
        self.dirty("adminSys")
        wt = self.open_worktree("adminSys")
        (wt / "stray").mkdir(); self.git(wt / "stray", "init", "-q")  # an embedded repository
        m_before, wt_before = self.head("adminSys"), self.git(wt, "rev-parse", "HEAD")
        done = self.xos("commit", "adminSys", "-m", self.msg("adminSys"))
        self.assertRefused(done, "integrity:")
        self.assertEqual(self.head("adminSys"), m_before)
        self.assertEqual(self.git(wt, "rev-parse", "HEAD"), wt_before)

    def test_usage_errors_are_exit_2(self):
        self.assertEqual(self.xos("commit", "adminSys").returncode, 2)
        self.assertEqual(self.xos("commit", "-m", "x").returncode, 2)
        self.assertEqual(self.xos("commit", "adminSys", "-m", "x", "--nope").returncode, 2)


class TestCommit(Scratch):
    def test_member_committed_with_label_hash_and_branch(self):
        self.dirty("adminSys")
        before = self.head("adminSys")
        done = self.xos("commit", "adminSys", "-m", self.msg("adminSys"))
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertRegex(done.stdout, r"(?m)^adminSys: committed [0-9a-f]{4,40} on HT-BETA$")
        self.assertNotEqual(self.head("adminSys"), before)
        self.assertEqual(self.git(self.root / "adminSys", "log", "-1", "--format=%s"), self.msg("adminSys"))
        self.assertEqual(self.git(self.root / "adminSys", "status", "--porcelain"), "")
        self.assertEqual(self.git(self.root / "atCGS", "log", "--oneline").count("\n"), 0)  # others untouched

    def test_clean_member_skipped_and_nothing_to_commit(self):
        done = self.xos("commit", "adminSys", "-m", self.msg("adminSys"))
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn("adminSys: clean, skipped", done.stdout)
        self.assertIn("nothing to commit in adminSys", done.stdout)

    def test_alias_resolves_to_canonical_member(self):
        self.dirty("HydrologicalTwinAlphaSeries")
        done = self.xos("commit", "HTAS", "-m", self.msg("HydrologicalTwinAlphaSeries"))
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertRegex(done.stdout, r"(?m)^HydrologicalTwinAlphaSeries: committed [0-9a-f]+ on HT-BETA$")

    def test_dirty_worktree_of_the_space_is_committed_too(self):
        wt = self.open_worktree("adminSys")
        (wt / "DevTickets").mkdir(exist_ok=True); (wt / "DevTickets/w.md").write_text("w\n")
        self.dirty("adminSys")
        done = self.xos("commit", "adminSys", "-m", self.msg("adminSys"))
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertRegex(done.stdout, r"(?m)^\S*adminSys: committed [0-9a-f]+ on HT-BETA$")
        self.assertRegex(done.stdout, r"(?m)^\.xos/\S*: committed [0-9a-f]+ on adminSys_HT-BETA$")
        self.assertEqual(self.git(wt, "status", "--porcelain"), "")

    def test_metadevspace_goes_through_cgitsync(self):
        (self.root / "note.md").write_text("n\n")
        msg = f"MetaDevSpace-{ROOT_VERSION} a note"
        done = self.xos("commit", "MetaDevSpace", "-m", msg)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        calls = self.cgit_calls()
        self.assertTrue(any("'commit'" in c and "'--all'" in c and msg in c for c in calls), calls)

    def test_protoTw_is_an_alias_of_metadevspace(self):
        (self.root / "note.md").write_text("n\n")
        done = self.xos("commit", "protoTw", "-m", f"MetaDevSpace-{ROOT_VERSION} a note", "--dry-run")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)


class TestDryRun(Scratch):
    def test_dry_run_prints_plan_and_writes_nothing(self):
        self.dirty("adminSys"); self.dirty("adminSys", "second.txt")
        before = self.head("adminSys")
        status_before = self.git(self.root / "adminSys", "status", "--porcelain")
        done = self.xos("commit", "adminSys", "-m", self.msg("adminSys"), "--dry-run")
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertRegex(done.stdout, r"(?m)^would commit adminSys on HT-BETA: 2 changed file\(s\)$")
        self.assertEqual(done.stdout.strip().splitlines()[-1], "dry run: nothing written")
        self.assertEqual(self.head("adminSys"), before)
        self.assertEqual(self.git(self.root / "adminSys", "status", "--porcelain"), status_before)

    def test_dry_run_names_clean_repository(self):
        done = self.xos("commit", "adminSys", "-m", self.msg("adminSys"), "--dry-run")
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn("adminSys: clean, skipped", done.stdout)
        self.assertEqual(done.stdout.strip().splitlines()[-1], "dry run: nothing written")

    def test_dry_run_still_runs_the_checks(self):
        self.dirty("adminSys")
        self.assertRefused(self.xos("commit", "adminSys", "-m", "bad message", "--dry-run"), "message:")

    def test_dry_run_with_push_pushes_nothing_and_commits_nothing(self):
        self.dirty("adminSys")
        remote_before = self.git(self.remotes / "adminSys.git", "rev-parse", "HT-BETA")
        done = self.xos("commit", "adminSys", "-m", self.msg("adminSys"), "--dry-run", "--push")
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(self.git(self.remotes / "adminSys.git", "rev-parse", "HT-BETA"), remote_before)
        self.assertEqual(self.git(self.root / "adminSys", "log", "--oneline").count("\n"), 0)

    def test_dry_run_metadevspace_does_not_call_cgitsync(self):
        (self.root / "note.md").write_text("n\n")
        done = self.xos("commit", "MetaDevSpace", "-m", f"MetaDevSpace-{ROOT_VERSION} x", "--dry-run")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertEqual(self.cgit_calls(), [])
        self.assertEqual(done.stdout.strip().splitlines()[-1], "dry run: nothing written")


class TestPush(Scratch):
    def test_push_sends_the_commit_to_the_remote(self):
        self.dirty("adminSys")
        done = self.xos("commit", "adminSys", "-m", self.msg("adminSys"), "--push")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertRegex(done.stdout, r"(?m)^adminSys: pushed 1 commit\(s\) to HT-BETA$")
        self.assertEqual(self.git(self.remotes / "adminSys.git", "rev-parse", "HT-BETA"), self.head("adminSys"))

    def test_push_with_nothing_to_push(self):
        done = self.xos("commit", "adminSys", "-m", self.msg("adminSys"), "--push")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("adminSys: nothing to push", done.stdout)

    def test_push_rebases_onto_origin_when_origin_moved(self):
        other = self.tmp / "other-clone"
        subprocess.run(["git", "clone", "-q", "-b", "HT-BETA", str(self.remotes / "adminSys.git"), str(other)], check=True, env=self.env)
        (other / "theirs.txt").write_text("t\n"); self.git(other, "add", "-A"); self.git(other, "commit", "-q", "-m", "theirs"); self.git(other, "push", "-q")
        self.dirty("adminSys")
        done = self.xos("commit", "adminSys", "-m", self.msg("adminSys"), "--push")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertEqual(self.git(self.remotes / "adminSys.git", "rev-parse", "HT-BETA"), self.head("adminSys"))
        self.assertTrue((self.root / "adminSys" / "theirs.txt").exists())

    def test_push_conflict_leaves_repository_as_it_was(self):
        other = self.tmp / "other-clone"
        subprocess.run(["git", "clone", "-q", "-b", "HT-BETA", str(self.remotes / "adminSys.git"), str(other)], check=True, env=self.env)
        (other / "f.txt").write_text("theirs\n"); self.git(other, "commit", "-q", "-am", "theirs"); self.git(other, "push", "-q")
        (self.root / "adminSys" / "f.txt").write_text("mine\n")
        done = self.xos("commit", "adminSys", "-m", self.msg("adminSys"), "--push")
        self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
        self.assertIn("adminSys: conflict with origin. Rebase aborted, adminSys is as it was: settle it by hand", done.stdout)
        self.assertFalse((self.root / "adminSys/.git/rebase-merge").exists())
        self.assertEqual((self.root / "adminSys/f.txt").read_text(), "mine\n")


class TestStatus(Scratch):
    LAST = re.compile(r"everything committed and pushed: (yes|no \(([^)]*)\))")

    def last(self, done: subprocess.CompletedProcess) -> str:
        return done.stdout.strip().splitlines()[-1]

    def test_clean_tree_says_yes_and_exits_0(self):
        done = self.xos("status")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertEqual(self.last(done), "everything committed and pushed: yes")

    def test_blocks_one_line_per_repository_with_counts(self):
        done = self.xos("status")
        self.assertRegex(done.stdout, r"(?m)^adminSys$")
        self.assertRegex(done.stdout, r"(?m)^  adminSys +HT-BETA +0 changed file\(s\), 0 to push, 0 to pull$")
        self.assertRegex(done.stdout, r"(?m)^MetaDevSpace$")

    def test_alias_is_not_listed_as_its_own_block(self):
        done = self.xos("status")
        self.assertNotRegex(done.stdout, r"(?m)^HTAS$")
        self.assertRegex(done.stdout, r"(?m)^HydrologicalTwinAlphaSeries$")

    def test_changed_file_says_no_names_the_space_and_exits_1(self):
        self.dirty("adminSys")
        done = self.xos("status")
        self.assertEqual(done.returncode, 1)
        self.assertEqual(self.last(done), "everything committed and pushed: no (adminSys)")
        self.assertRegex(done.stdout, r"(?m)^  adminSys +HT-BETA +1 changed file\(s\), 0 to push, 0 to pull$")

    def test_unpushed_commit_says_no(self):
        self.dirty("atCGS")
        self.git(self.root / "atCGS", "add", "-A"); self.git(self.root / "atCGS", "commit", "-q", "-m", "local")
        done = self.xos("status")
        self.assertEqual(done.returncode, 1)
        self.assertEqual(self.last(done), "everything committed and pushed: no (atCGS)")
        self.assertRegex(done.stdout, r"(?m)^  atCGS +HT-BETA +0 changed file\(s\), 1 to push, 0 to pull$")

    def test_commit_to_pull_says_no(self):
        other = self.tmp / "other-clone"
        subprocess.run(["git", "clone", "-q", "-b", "HT-BETA", str(self.remotes / "adminSys.git"), str(other)], check=True, env=self.env)
        (other / "t.txt").write_text("t\n"); self.git(other, "add", "-A"); self.git(other, "commit", "-q", "-m", "t"); self.git(other, "push", "-q")
        done = self.xos("status")
        self.assertEqual(done.returncode, 1)
        self.assertEqual(self.last(done), "everything committed and pushed: no (adminSys)")
        self.assertRegex(done.stdout, r"(?m)^  adminSys +HT-BETA +0 changed file\(s\), 0 to push, 1 to pull$")

    def test_several_spaces_named_in_block_order(self):
        self.dirty("atCGS"); self.dirty("adminSys")
        done = self.xos("status")
        self.assertEqual(done.returncode, 1)
        self.assertEqual(self.last(done), "everything committed and pushed: no (adminSys, atCGS)")

    def test_dirty_root_names_metadevspace_first(self):
        (self.root / "note.md").write_text("n\n"); self.dirty("adminSys")
        done = self.xos("status")
        self.assertEqual(self.last(done), "everything committed and pushed: no (MetaDevSpace, adminSys)")


class TestTransfer(Scratch):
    TITLE = "cgs-2.5.0 transfer ticket tick to atCGS"

    def args(self, *extra: str) -> tuple[str, ...]:
        return ("transfer", "adminSys", "atCGS", "1-1_tick", *extra)

    def test_without_commit_the_printed_commands_have_no_placeholder(self):
        done = self.xos(*self.args("--apply"))
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertNotIn("x.y.z", done.stdout)
        self.assertIsNone(re.search(r"<[^>\s]*-[x\d.]+>", done.stdout))
        self.assertIn("git -C", done.stdout)

    def test_commit_without_apply_is_a_usage_error(self):
        self.assertEqual(self.xos(*self.args("--commit", "--message", self.TITLE)).returncode, 2)

    def test_commit_commits_only_its_own_paths_on_both_sides(self):
        src, dst = self.open_worktree("adminSys"), self.open_worktree("atCGS")
        for wt in (src, dst):
            (wt / "unrelated.md").write_text("u\n")
            self.git(wt, "add", "unrelated.md")
        done = self.xos(*self.args("--apply", "--commit", "--message", self.TITLE))
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertEqual(len(re.findall(r"(?m)^\S+: committed [0-9a-f]+ on (adminSys|cgs)_HT-BETA$", done.stdout)), 2, done.stdout)
        for wt in (src, dst):
            changed = self.git(wt, "show", "--name-only", "--format=", "HEAD").splitlines()
            self.assertNotIn("unrelated.md", changed)
            self.assertTrue(changed, "an empty commit")
            self.assertEqual(self.git(wt, "log", "-1", "--format=%B").strip(), self.TITLE)
            self.assertIn("A  unrelated.md", self.git(wt, "status", "--short").splitlines())  # still staged, uncommitted
        self.assertIn("DevTickets/shortTickets/tick.md", self.git(dst, "show", "--name-only", "--format=", "HEAD").splitlines())
        src_changed = self.git(src, "show", "--name-only", "--format=", "HEAD").splitlines()
        self.assertIn("DevTickets/dependencies/atCGS/1-1_tick.md", src_changed)
        self.assertTrue(any(p.startswith("DevTickets/archive/.closedUserTicket/") and p.endswith("_tick.md") for p in src_changed))

    def test_commit_message_is_checked_like_a_commit_message(self):
        src, dst = self.open_worktree("adminSys"), self.open_worktree("atCGS")
        heads = [self.git(w, "rev-parse", "HEAD") for w in (src, dst)]
        for bad in ("atCGS-2.5.0 x", "cgs-9.9.9 x", "cgs-2.5.0 it's"):
            with self.subTest(bad):
                self.assertRefused(self.xos(*self.args("--apply", "--commit", "--message", bad)), "message:")
        self.assertEqual([self.git(w, "rev-parse", "HEAD") for w in (src, dst)], heads)
        self.assertFalse((dst / "DevTickets/shortTickets/tick.md").exists())  # a failed check writes nothing

    def test_commit_with_push_reaches_both_remotes(self):
        done = self.xos(*self.args("--apply", "--commit", "--push", "--message", self.TITLE))
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        for br in ("adminSys_HT-BETA", "cgs_HT-BETA"):
            self.assertEqual(self.git(self.remotes / "dev.git", "log", "-1", "--format=%s", br), self.TITLE)


class TestListLabels(Scratch):
    def test_list_labels_targets(self):
        d = self.dev
        self.git(d, "checkout", "-q", "adminSys_HT-BETA")
        for tgt in ("MetaDevSpace", "protoTw", ".ticketing", "nowhere"):
            f = d / "DevTickets/dependencies" / tgt / "1-1_x.md"
            f.parent.mkdir(parents=True, exist_ok=True); f.write_text("x\n")
        self.git(d, "add", "-A"); self.git(d, "commit", "-q", "-m", "targets")
        self.git(d, "push", "-q", "origin", "adminSys_HT-BETA")
        self.git(d, "checkout", "-q", "MetaDevSpace_HT-BETA")
        done = self.xos("list")
        self.assertEqual(done.returncode, 0, done.stderr)
        rows = {m.group(1): m.group(2) for m in re.finditer(r"(?m)^  \S+\s+-> (\S+)\s+\S+\.md(.*)$", done.stdout)}
        self.assertEqual(rows["atCGS"], "")
        self.assertEqual(rows["MetaDevSpace"], "")
        self.assertEqual(rows["protoTw"], "")
        self.assertIn("no Operating Space: the owner applies it by hand, not transferred", rows[".ticketing"])
        self.assertNotIn("unknown", rows[".ticketing"])
        self.assertIn("unknown target: ask the owner", rows["nowhere"])


class TestRoadmapList(Scratch):
    def test_list_goal_show(self):
        d = self.dev
        self.git(d, "checkout", "-q", "adminSys_HT-BETA")
        f = d / "DevTickets/Roadmap/TowardsX_Roadmap.md"
        f.parent.mkdir(parents=True, exist_ok=True); f.write_text("# TowardsX \u2014 a goal\n\nbody line\n")
        self.git(d, "add", "-A"); self.git(d, "commit", "-q", "-m", "roadmap")
        self.git(d, "push", "-q", "origin", "adminSys_HT-BETA")
        self.git(d, "checkout", "-q", "MetaDevSpace_HT-BETA")
        for args in (("roadmap", "--list"), ("roadmap",)):  # no GOAL and no terminal: the list, not a prompt
            done = self.xos(*args)
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertRegex(done.stdout, r"(?m)^\s+1\s+TowardsX\s+adminSys\s+origin/adminSys_HT-BETA$")
            self.assertIn("TowardsX \u2014 a goal", done.stdout)
            self.assertNotIn("body line", done.stdout)
        done = self.xos("roadmap", "TowardsX")
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn("adminSys: origin/adminSys_HT-BETA:DevTickets/Roadmap/TowardsX_Roadmap.md", done.stdout)
        self.assertNotIn("body line", done.stdout)
        self.assertIn("body line", self.xos("roadmap", "TowardsX", "--show").stdout)
        done = self.xos("roadmap", "Nope")
        self.assertEqual(done.returncode, 1)
        self.assertIn("roadmap --list", done.stderr)


if __name__ == "__main__":
    unittest.main()
