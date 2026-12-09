# htbs-checkout-split-and-version-probe — six defects seen installing HTBS's dev tree

> **Dropped — 2026-12-09, owner's decision.**

*Created: 2026-12-09*

From HTBS's bootstrap of `htbs-dev-beta.cgs` (2026-12-09), written for the Operating Space of ComplexGitSync. The tree was built
by 8.14.2 (HTBS's stale pin, HTBS's own short ticket) and then run with 9.5.1.

1. **Libraries inherited private lose their project prefix.** `cawaqs.cgs` declares its libraries as non-private, and in cawaqs's own space they
   are on `cawaqs_HT-BETA`. Mounted under a private entry (`propagate_privacy`), they get the target `HT-BETA`, which does not exist.
   In 9.5.1, `behind_gate` returns `not entry.effective_private`, so we expect the same result. This was read in the code, not
   reproduced on a fresh 9.5.1 tree. A repository should keep the name its declaring project gives it, whatever privacy it inherits.
2. **`checkout` is not atomic and does not name the repository that failed.** It moved four private/local mounts, then stopped on a
   read-only private/distant library ("FALLBACK_APPLIED") with `git checkout HT-BETA: pathspec ... did not match`. The error and the
   log give no repository. A preflight should check that every target exists, and a private/distant repository should be left alone,
   as `BranchSource.PRIVATE_DISTANT` promises. Neither happened.
3. **A false "older build" warning.** `build_installed_from` reads `version` from the root's `pyproject.toml` in any nested tree. HTBS's
   is 0.1.0, so `checkout` warns "'HT-BETA' carries 0.1.0 and this is 9.5.1". It should check that the root *is* ComplexGitSync. Also,
   `installed < __version__` compares strings: "10.0.0" < "9.5.1" is true.
4. **A `.gts` from before 9.0.0 is loaded silently.** 9.5.1 reloaded the `CGS_VERSION = "8.14.2"` snapshot and used its pre-9.0.0
   `target_ref`s with no word. It should re-resolve them, or refuse by name and point to a re-bootstrap.
5. **Release tags.** The commit subjects announce `cgitsync-8.14.x` and `cgitsync-9.1.0` through `cgitsync-9.5.1`, but the remote holds only
   `ComplexGitSync-8.5.0` and `ComplexGitSync-9.0.2`. The prefix differs too (`cgitsync-` against `ComplexGitSync-`). With no tags, HTBS
   cannot pin the tool by tag in `pixi.toml` and has to follow a moving branch. HTBS needs `ComplexGitSync-9.5.1`.
6. **No way to start a private/local branch from nothing.** A private/local mount whose project branch does not exist yet is cloned
   on its `fallback_branch`, and `branch create --private` branches from it. When the fallback is another project's working branch
   (HTBS's `.dev`, `.localSpec` and `.claude` fall back to `ComplexGitSync_HT-BETA`), the new project inherits that project's tickets,
   specs and history under its own branch name. Only `memory reboot` makes an orphan branch. A seed that copies files without
   history, or an empty start, would keep each project's planning separate.
Smaller: the bootstrap hint offers `branch create HT-BETA` without the `--private` that the project's `.cgs` prescribes.
HTBS is not blocked. Its libraries' `cawaqs_HT-BETA` equals `main`, so the content is right and only the branch name is wrong.
