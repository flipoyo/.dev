"""Tests of check_tracked_changes.py and of the commit-msg hook, on fixtures written to a temporary directory.

    python3 -I .agent/.local/.dev/scripts/tests/test_check_tracked_changes.py

Each test passes a good file and fails a bad one.
"""

from __future__ import annotations

import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1]


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


checker = _load("check_tracked_changes", SCRIPTS / "check_tracked_changes.py")

HEAD_TEX = (
    "\\documentclass{article}\n"
    "\\usepackage{xcolor}\n"
    "\\begin{document}\n"
    "The model reaches a KGE of 0.8 on the full set of basins.\n"
    "\n"
    "Second paragraph, with \\emph{emphasis} and a cite \\citep{key}.\n"
    "\\end{document}\n"
)
HEAD_BIB = "@article{a, title={A}}\n"
MOUNT_EXCLUDE = "# comment\n/.agent/\n/.omniscience/\n*.lgr\n/CLAUDE.md\n"
DENY = "# test list\nClaude\nOpenAI\nGPT\nagent\nagentic\n.agent\n"


class Repo:
    """A throwaway paper repository with one commit, plus a deny list and an exclude file outside it."""

    def __init__(self, tmp: Path):
        self.root = tmp / "paper"
        self.root.mkdir()
        self.deny = tmp / "deny.txt"
        self.deny.write_text(DENY, encoding="utf-8")
        self.exclude = tmp / "exclude"
        self.exclude.write_text(MOUNT_EXCLUDE, encoding="utf-8")
        for args in (["init", "-q", "-b", "main"], ["config", "user.name", "t"], ["config", "user.email", "t@example.org"]):
            self.git(*args)
        self.write("main.tex", HEAD_TEX)
        self.write("refs.bib", HEAD_BIB)
        self.write(".gitignore", "*.aux\n")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "init")

    def git(self, *args: str) -> str:
        return subprocess.run(["git", "-C", str(self.root), *args], capture_output=True, text=True, check=True).stdout

    def write(self, rel: str, text: str) -> None:
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")

    def edit(self, old: str, new: str, rel: str = "main.tex") -> None:
        text = (self.root / rel).read_text(encoding="utf-8")
        assert old in text, old
        self.write(rel, text.replace(old, new, 1))

    def defects(self, allow_preamble: bool = False) -> list[str]:
        return checker.run_checks(self.root, self.deny, self.exclude, allow_preamble)


class CheckerCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.repo = Repo(Path(self._tmp.name))

    def assertClean(self, defects):
        self.assertEqual([], defects)

    def assertDefect(self, rule: str, defects, fragment: str = ""):
        hits = [d for d in defects if d.startswith(rule) and fragment in d]
        self.assertTrue(hits, f"no {rule} defect containing {fragment!r} in {defects}")


class TestR1(CheckerCase):
    def test_clean_tree_passes(self):
        self.assertClean(self.repo.defects())

    def test_added_replaced_deleted_comment_highlight_pass(self):
        r = self.repo
        r.edit("of basins.", "of basins\\added[id=flipoyo]{ in Europe}.")
        r.edit("KGE of 0.8", "KGE of \\replaced[id=flipoyo]{0.81}{0.8}")
        r.edit("Second paragraph, with", "\\deleted[id=flipoyo]{Second paragraph, with}\\comment[id=flipoyo]{why?}")
        self.assertClean(r.defects())

    def test_highlight_passes(self):
        self.repo.edit("full set", "\\highlight[id=flipoyo]{full set}")
        self.assertClean(self.repo.defects())

    def test_edit_outside_markup_fails(self):
        self.repo.edit("0.8", "0.9")
        self.assertDefect("R1", self.repo.defects(), "rejecting the new markup")

    def test_reflowed_line_fails(self):
        self.repo.edit("KGE of 0.8 on the full set", "KGE of 0.8\non the full set")
        self.assertDefect("R1", self.repo.defects())

    def test_a_space_left_outside_the_macro_fails(self):
        # "basins \added{x}." gives "basins ." once rejected, not "basins.": the space belongs inside the macro.
        self.repo.edit("of basins.", "of basins \\added[id=flipoyo]{in Europe}.")
        self.assertDefect("R1", self.repo.defects())

    def test_replaced_with_wrong_old_text_fails(self):
        self.repo.edit("KGE of 0.8", "KGE of \\replaced[id=flipoyo]{0.81}{0.79}")
        self.assertDefect("R1", self.repo.defects())

    def test_deleted_text_must_be_verbatim(self):
        self.repo.edit("full set", "\\deleted[id=flipoyo]{whole set}")
        self.assertDefect("R1", self.repo.defects())

    def test_macro_across_a_paragraph_break_fails(self):
        self.repo.edit("basins.\n\nSecond", "basins.\\added[id=flipoyo]{\n\nNew paragraph.}\n\nSecond")
        self.assertDefect("R1", self.repo.defects(), "paragraph break")

    def test_unbalanced_markup_fails(self):
        self.repo.edit("full set", "\\added[id=flipoyo]{full set")
        self.assertDefect("R1", self.repo.defects(), "does not parse")

    def test_braces_inside_the_argument_are_parsed(self):
        self.repo.edit("of basins.", "of basins\\added[id=flipoyo]{ with $\\mathrm{KGE}_{\\mathrm{d}}$ and \\emph{x}}.")
        self.assertClean(self.repo.defects())

    def test_old_macros_of_a_co_author_stay(self):
        r = self.repo
        r.edit("0.8", "\\added[id=mtaki]{0.8}")
        r.git("commit", "-q", "-am", "co-author edit")
        r.edit("full set", "\\added[id=flipoyo]{very }full set")
        self.assertClean(r.defects())

    def test_changing_a_co_author_macro_fails(self):
        r = self.repo
        r.edit("0.8", "\\added[id=mtaki]{0.8}")
        r.git("commit", "-q", "-am", "co-author edit")
        r.edit("\\added[id=mtaki]{0.8}", "\\added[id=mtaki]{0.7}")
        self.assertDefect("R1", r.defects())

    def test_the_agents_own_markup_may_be_revised(self):
        r = self.repo
        r.edit("of basins.", "of basins\\comment[id=flipoyo]{first wording}.")
        r.git("commit", "-q", "-am", "own comment")
        r.edit("first wording", "second wording, longer")
        self.assertClean(r.defects())
        r.edit("KGE of 0.8", "KGE of \\deleted[id=flipoyo]{0.8}")
        r.git("commit", "-q", "-am", "own deletion")
        r.edit("\\deleted[id=flipoyo]{0.8}", "\\deleted[id=flipoyo]{0.9}")
        self.assertDefect("R1", r.defects())

    def test_new_tex_file_fails(self):
        self.repo.write("extra.tex", "hello\n")
        self.assertDefect("R1", self.repo.defects(), "extra.tex")

    def test_figure_change_fails(self):
        self.repo.write("Figures/f.png", "x")
        self.assertDefect("R1", self.repo.defects(), "Figures/")

    def test_bib_append_passes_and_edit_fails(self):
        self.repo.write("refs.bib", HEAD_BIB + "@article{b, title={B}}\n")
        self.assertClean(self.repo.defects())
        self.repo.write("refs.bib", HEAD_BIB.replace("{A}", "{Changed}") + "@article{b, title={B}}\n")
        self.assertDefect("R1", self.repo.defects(), "refs.bib")

    def test_crlf_change_fails(self):
        text = (self.repo.root / "main.tex").read_bytes().replace(b"\n", b"\r\n")
        (self.repo.root / "main.tex").write_bytes(text)
        self.assertDefect("R1", self.repo.defects())

    def test_other_file_types_fail_but_pixi_and_gitignore_do_not(self):
        self.repo.write("extra.cls", "x\n")
        self.assertDefect("R1", self.repo.defects(), "extra.cls")
        (self.repo.root / "extra.cls").unlink()
        self.repo.write("pixi.toml", "[tasks]\n")
        self.assertClean(self.repo.defects())

    def test_final_option_fails_even_with_allow_preamble(self):
        self.repo.edit("\\usepackage{xcolor}", "\\usepackage{xcolor}\n\\usepackage[final]{changes}")
        self.assertDefect("R1", self.repo.defects(allow_preamble=True), "final")


class TestR2(CheckerCase):
    def test_missing_id_fails(self):
        self.repo.edit("of basins.", "of basins\\added{ in Europe}.")
        self.assertDefect("R2", self.repo.defects(), "no id")

    def test_foreign_id_fails(self):
        self.repo.edit("of basins.", "of basins\\added[id=someone]{ in Europe}.")
        self.assertDefect("R2", self.repo.defects(), "id=someone")

    def test_id_among_other_options_passes(self):
        self.repo.edit("of basins.", "of basins\\added[comment={ok}, id=flipoyo]{ in Europe}.")
        self.assertClean(self.repo.defects())

    def test_new_author_definition_fails(self):
        self.repo.edit("\\usepackage{xcolor}", "\\usepackage{xcolor}\n\\definechangesauthor[name={x}, color=red]{x}")
        self.assertDefect("R2", self.repo.defects(), "definechangesauthor")


class TestPreamble(CheckerCase):
    PREAMBLE = (
        "\\usepackage{xcolor}\n"
        "\\usepackage[markup=bfit,ulem={normalem}]{changes}\n"
        "\\definechangesauthor[name={flipoyo}, color=orange]{flipoyo}\n"
        "\\definechangesauthor[name={mtaki}, color=violet]{mtaki}\n"
        "\\definechangesauthor[name={dgoetz}, color=olive]{dgoetz}\n"
    )

    def test_preamble_edit_is_refused_without_the_flag(self):
        self.repo.edit("\\usepackage{xcolor}\n", self.PREAMBLE)
        self.assertDefect("R1", self.repo.defects())

    def test_preamble_edit_passes_with_the_flag(self):
        self.repo.edit("\\usepackage{xcolor}\n", self.PREAMBLE)
        self.repo.edit("\\end{document}", "\\listofchanges\n\\end{document}")
        self.assertClean(self.repo.defects(allow_preamble=True))

    def test_the_flag_lets_nothing_else_through(self):
        self.repo.edit("\\usepackage{xcolor}\n", self.PREAMBLE)
        self.repo.edit("KGE of 0.8", "KGE of 0.9")
        self.assertDefect("R1", self.repo.defects(allow_preamble=True))

    def test_the_flag_is_strict(self):
        self.repo.edit("\\usepackage{xcolor}\n", self.PREAMBLE)
        self.repo.edit("\\end{document}", "\\listofchanges\n\\end{document}")
        base = (self.repo.root / "main.tex").read_text()
        cases = {
            "listofchanges in the body": base.replace("The model", "\\listofchanges\nThe model"),
            "second package line": base.replace(self.PREAMBLE, self.PREAMBLE + "\\usepackage[markup=nocolor]{changes}\n"),
            "duplicate author": base.replace(self.PREAMBLE, self.PREAMBLE + "\\definechangesauthor[name={flipoyo}, color=red]{flipoyo}\n"),
            "markup in a comment": base.replace("\\listofchanges\n", "\\listofchanges % \\added{evil}\n"),
        }
        for name, text in cases.items():
            self.repo.write("main.tex", text)
            self.assertTrue(self.repo.defects(allow_preamble=True), name)

    def test_the_deletion_style_line_passes_once_and_only_as_written(self):
        line = checker._DELETED_STYLE_LINE
        self.repo.edit("\\usepackage{xcolor}\n", self.PREAMBLE + line)
        self.assertClean(self.repo.defects(allow_preamble=True))
        self.repo.edit(line, line + line)
        self.assertTrue(self.repo.defects(allow_preamble=True), "twice")
        self.repo.edit(line + line, line.replace("red", "blue"))
        self.assertTrue(self.repo.defects(allow_preamble=True), "altered")

    def test_the_highlight_style_line_passes_once(self):
        line = checker._HIGHLIGHT_STYLE_LINE
        self.repo.edit("\\usepackage{xcolor}\n", self.PREAMBLE + line)
        self.assertClean(self.repo.defects(allow_preamble=True))
        self.repo.edit(line, line + line)
        self.assertTrue(self.repo.defects(allow_preamble=True), "twice")

    def test_the_flag_refuses_a_foreign_author(self):
        self.repo.edit("\\usepackage{xcolor}\n", "\\usepackage{xcolor}\n\\definechangesauthor[name={x}, color=red]{x}\n")
        self.assertDefect("R1", self.repo.defects(allow_preamble=True))


class TestR3(CheckerCase):
    def test_name_in_a_percent_comment_fails(self):
        self.repo.edit("The model", "% written with Claude\nThe model")
        self.assertDefect("R3", self.repo.defects(), "main.tex:4")

    def test_word_in_a_pixi_task_fails(self):
        self.repo.write("pixi.toml", "[tasks]\ncheck = \"python .agent/x.py\"\n")
        self.assertDefect("R3", self.repo.defects(), "pixi.toml")

    def test_name_in_a_file_name_fails(self):
        self.repo.write("notes_openai.txt", "plain\n")
        self.assertDefect("R3", self.repo.defects(), "file name")

    def test_a_longer_word_is_not_a_hit(self):
        self.repo.edit("of basins.", "of basins\\added[id=flipoyo]{ The reagent.}.")
        self.assertClean(self.repo.defects())

    def test_plural_and_model_names_inside_words_fail(self):
        self.repo.edit("of basins.", "of basins\\comment[id=flipoyo]{the agents}.")
        self.assertDefect("R3", self.repo.defects())
        self.repo.edit("the agents", "ChatGPT says")
        self.assertDefect("R3", self.repo.defects(), "GPT")

    def test_name_in_an_added_macro_fails(self):
        self.repo.edit("of basins.", "of basins\\comment[id=flipoyo]{asked Claude}.")
        self.assertDefect("R3", self.repo.defects())

    def test_staged_gitignore_naming_a_mount_fails(self):
        self.repo.write(".gitignore", "*.aux\n/.omniscience/\n")
        self.repo.git("add", ".gitignore")
        self.assertDefect("R3", self.repo.defects(), "names a mount")

    def test_a_plain_gitignore_change_passes(self):
        self.repo.write(".gitignore", "*.aux\n*.log\n")
        self.repo.git("add", ".gitignore")
        self.assertClean(self.repo.defects())


class TestHook(unittest.TestCase):
    def run_hook(self, message: str, trailers_only: bool = False) -> tuple[int, str]:
        with tempfile.TemporaryDirectory() as tmp:
            msg = Path(tmp) / "MSG"
            msg.write_text(message, encoding="utf-8")
            args = [sys.executable, "-I", str(SCRIPTS / "hooks" / "commit-msg")] + (["--trailers-only"] if trailers_only else []) + [str(msg)]
            done = subprocess.run(args, capture_output=True, text=True)
            return done.returncode, done.stderr

    def test_plain_message_passes(self):
        self.assertEqual(0, self.run_hook("Add the package changes to the preamble\n")[0])

    def test_co_authored_by_is_refused(self):
        code, err = self.run_hook("Fix\n\nCo-Authored-By: Someone <a@b.c>\n")
        self.assertEqual(1, code)
        self.assertIn("Co-Authored-By", err)

    def test_generated_with_is_refused(self):
        self.assertEqual(1, self.run_hook("Fix\n\n🤖 Generated with a tool\n")[0])

    def test_an_agent_signed_off_by_is_refused_but_the_owners_is_not(self):
        self.assertEqual(1, self.run_hook("Fix\n\nSigned-off-by: Claude <c@d.e>\n")[0])
        self.assertEqual(0, self.run_hook("Fix\n\nSigned-off-by: Jane Doe <jane@example.org>\n")[0])

    def test_a_denied_word_is_refused_in_the_paper(self):
        self.assertEqual(1, self.run_hook("Update agent files\n")[0])

    def test_trailers_only_allows_the_word_but_not_the_trailer(self):
        self.assertEqual(0, self.run_hook("Update agent files\n", trailers_only=True)[0])
        self.assertEqual(1, self.run_hook("Update agent files\n\nCo-Authored-By: X <x@y.z>\n", trailers_only=True)[0])

    def test_git_comment_lines_are_ignored(self):
        self.assertEqual(0, self.run_hook("Fix the preamble\n# Co-Authored-By is only in this comment\n")[0])


if __name__ == "__main__":
    unittest.main(verbosity=1)
