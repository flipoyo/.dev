# SharedMainFollowUps — the two parts of SharedMainBranch left undone: the install report of an old `<project>` branch, and the tutorials

*Created: 2026-12-02*

*Branch: HT-BETA*

> **Implemented — 2026-12-05 (`cgitsync-9.5.1`, PATCH), by two workers (lanes REPORT and TEXT) under one launched
> orchestrator; every decision was answered before the first edit.** FD1 was overtaken (the orchestrator decided the level:
> no stored format changed), FD2 yes (`pull` too), FD3 `cli/_shared.py` 618 -> 619 (approved up to 620). One thing changed
> from the plan in wave 0: `installer.py` prints no closing report. The end of `initialise`, `bootstrap`, `pull` and
> `release load` is `cli/_shared.py` `_run_with_logging`, so F1 is the new `cli/old_main_notice.py` and one call line there,
> and `installer.py` is not edited (its 758 to 775 raise was never needed). F3 shows the pin as MerkleRelease leaves it, a tag
> checked against its release root. Left as it was: tutorial 05's line "On main: everybody's" is true of the private-scope
> table only (optional rewording, not blocking). Not done: a test through the real `cgitsync pull` command (the wiring is
> proven through `_run_with_logging` with a stub runner).


> **Unblocked — 2026-12-05, ORX: [MerkleRelease](20261205_MerkleRelease_DevPlanTicket.md) is archived (9.5.0, gate G12)** (owner: it went
> first, rank 1-4). Its PIN lane edited `orchestre/installer.py` before REPORT does. F3's tutorial shows the pin as
> MerkleRelease leaves it: a `tag`, checked against the release root its tag carries.

> **Re-ranked — 2026-12-03, ORX: now `1-5`, before [HtbsReady](../openTickets/HT-BETA_1-6_ORX_HtbsReady_DevPlanTicket.md), which waits for
> it (gate G11), and after [TagPin](20261204_TagPin_DevPlanTicket.md)** (both edit `orchestre/installer.py`). The owner
> moved both DEV2 tickets ahead after the first run of HtbsReady §1.2 (short ticket
> [htbsready-checkout-fallback](.closedUserTicket/20261203_htbsready-checkout-fallback.md)). F2's tutorials also
> show what TagPin brings: a read-only dependency pinned by a `tag`, and the `.gts` that records it by tag and commit. Pile
> 2's note below is history.

> **From the owner, ORX, 2026-12-02**, before the commit of cgitsync 9.0.0: *"rappeler les deux écarts en 2-11"*. The
> orchestrator of [SharedMainBranch](20261202_SharedMainBranch_DevPlanTicket.md) judged both non-blocking.
> This ticket is pile 2, DEV2, after the goal of the [HTBS roadmap](../Roadmap/HTBS_Roadmap.md). HTBS does not need it.

## Abstract — read this first

**The one-line version.** Two things SharedMainBranch's plan asked for were not done in 9.0.0: the end-of-install report
does not name an old `<project>` branch, and the tutorials still show a library on `<project>`.

**What this document is.** The two steps, their acceptance, and their decisions.

**Why it exists.** A user who upgrades to 9.0.0 sees the old branch only if they run `status`. And a tutorial that shows
`cawaqs` as a library's branch on `main` teaches the rule that 9.0.0 reversed.

**Who it is for.** DEV2, and the orchestrator who quotes it.

**What you need to do with it.** Answer §3, then do F1 and F2. They touch different files, so they can be two lanes.

```mermaid
graph LR
    T["SharedMainFollowUps<br/>YOU ARE HERE"] --> F1["F1 the install report names<br/>an old project branch"]
    T --> F2["F2 the tutorials show a<br/>library on its own main"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class T here;
```

---

## 1. Steps

- **F3. The tutorials show a pinned dependency.** Once TagPin is archived: one passage, in the tutorial that installs a
  project with a read-only dependency, typing `tag` on its entry, and what `status` and the `.gts` then show (tag and
  commit, no branch).

- **F1. The install report names the old line.** `OldMainLine.lines` (`tree/old_main_line.py`) is printed by `status` only
  (`orchestre/reporting.py`). The closing report of `initialise`, `bootstrap`, `pull` and `release load` is not in
  `installer.py`: `installer.py` prints nothing. Every one of them ends in `cli/_shared.py` `_run_with_logging`, which
  calls `memory_prompt.offer_missing_branches`, `encryption_notice.announce` and `data_notice.announce` (the
  `missing_branches` block is *printed* by `cli/memory_prompt.py`, *collected* by `orchestre/client.py`). Add the same
  sentences there as one more notice of the same kind, once per repository, with the same `git` command, to stderr. Nothing
  is renamed, merged, deleted or pushed. A tree with no such branch prints nothing new.
- **F2. The tutorials.** Find every tutorial and example under `docs/Text/` (`worked_examples.tex`, `getting_started.tex`),
  `examples/` and the tutorials of the user guide that show a shared repository on `<project>` when the project is on
  `main`, or a `branch = ...` key on an entry, and rewrite them to 9.0.0's rule: the library is on its own `main`, a typed
  `default_branch` gives `main` or `<project>_<it>`. The PDFs are rebuilt.

## 2. Acceptance

- An integration test: a tree with a library holding an old `<project>` branch with a commit `main` lacks. The install's
  closing report names it with the command. The branch, `main` and the remote are unchanged afterwards.
- No tutorial or example text contains `<project>` as a library's branch on `main`, or the key `branch` on an entry.
  `grep` for both in `docs/Text/`, `examples/` and `tests/fixtures/` finds none (a `branch` in a Git command is not one).
- `pixi run lint`, `pixi run test`, and `cgitsync status` with `errors=0`.

## 3. Lanes

*Settled by the orchestrator, wave 0, 2026-12-05 (the real code read).*

| Lane | Steps | Owns (alone) |
|---|---|---|
| **REPORT** | F1, FD2 | new `src/ComplexGitSync/cli/old_main_notice.py` (`announce(client, command_name)`, modelled on `cli/data_notice.py`: `NOTICED = ("initialise", "bootstrap", "pull", "release-load")`, prints `OldMainLine.lines(client.get_dependency_registry(), client.git_runner)` to stderr, one line each); `src/ComplexGitSync/cli/_shared.py` (one import added to the existing `from . import ...` line and one call line after `data_notice.announce`); a new `tests/integration/test_old_main_notice.py`. Not edited: `tree/old_main_line.py`, `orchestre/installer.py`, `orchestre/reporting.py` |
| **TEXT** | F2, F3 | `tutorials/*.md` (`03_onboarding_a_real_build_tree.md`, `05_private_repos.md`), `examples/*.cgs`, `tests/fixtures/` (none needs a change today). The lead writes `docs/Text/` after the merge |

No interface is shared. One wave, both lanes in parallel (TagPin and MerkleRelease are archived, so `installer.py` is free,
and REPORT does not touch it).

**Ceilings (`scripts/ceiling_baseline.json`, measured by `check_module_ceilings.py`).** `cli/_shared.py` is recorded at 618
LOC: the call line is +1, so REPORT first tries to keep the file at 618, else stops and reports the measured number (the
lead edits the baseline, never a lane; see FD3). The new module is small and born under the hard ceiling. The owner's
`installer.py` raise (758 up to 775) is not needed and stays unused.

**Where each command prints.** All four end through `_run_with_logging` (`command_name` `initialise`, `bootstrap`, `pull`,
`release-load`), which is the one place; `status` keeps its own line in `reporting.py`.

**Acceptance test (REPORT).** Extend the pattern of `tests/integration/test_shared_main_branch_trees.py` (fixture `caw`, its
`_seed`, `_git`, `IDENT`, the `OldMainLine.lines` test at line 96): in the new file, a tree installed by `bootstrap`, then in
the library `git branch <project> main`, a commit on it, back to `main`. Then (a) `old_main_notice.announce(client,
"bootstrap")` and `"initialise"` with `capsys`: stderr names the library, `holds 1 commit on '<project>'` and the
`git -C ... checkout main && git -C ... merge <project>` command, once; (b) `client.pull(...)` then `announce(client, "pull")`
prints the same; (c) a command not in the list prints nothing; (d) a tree with no old branch, or one `main` already
holds, prints nothing; (e) after each, the `<project>` tip, `main` tip, the working tree and the remote's refs
(`git ls-remote`) are unchanged. A branch only on the remote (never local) is not reported, as in `status`.

**F2/F3 scope found (TEXT lane for `tutorials/`, lead for `docs/Text/`).** grep finds no `branch =` key on an entry in
`tutorials/`, `examples/`, `tests/fixtures/` or `docs/Text/` (`default_branch`, `fallback_branch` and `git` commands only),
and `examples/cawaqs.cgs` already states the 9.0.0 rule. What contradicts it:
- `tutorials/03_onboarding_a_real_build_tree.md` lines ~54-56 and ~155-157 (a library goes on `my-feature-branch` where it
  exists and on `main` where it does not), and ~114-121 (the quoted `cawaqs` README convention): say a library is on
  `cawaqs_<branch>` and on its own `main` when the project is on `main`, and that the quote is `cawaqs`'s own scripts.
- `tutorials/05_private_repos.md` line ~67 ("project repos follow your project's branch") and ~106: a project repository
  that others share is on `<project>_<D>`, never the bare branch; only the root is on the project's branch.
- F3, `tutorials/05_private_repos.md` after line ~267 (the read-only `cawaqs` mount): type `tag = "cawaqs-4.4.0"` on the
  entry; `status` and the `.gts` then show tag and commit and no branch; a tag made by `release freeze` is verified against
  the release root its annotated body carries, a tag made by hand installs with an unverified warning.
- Lead, `docs/Text/` after the merge: `getting_started.tex` ~109-110, `c_cgs.tex` ~453 ("follow the project's branch" for
  project repos), `worked_examples.tex` ~114-129 (the 19-repository checkout, same text as tutorial 3), and, if wanted, one
  sentence in `user_guide.tex` (branch-naming contract, ~3522, and the pinned dependency passage ~178) that the install and
  `pull` now name an old `<project>` branch. PDFs rebuilt after.

## 4. Decisions for the owner

- **FD1 (answered 2026-12-05): overtaken.** No version is fixed. The orchestrator decides the level from the diff at the end:
  PATCH is expected (a report line and text); a stored-format change would be MAJOR, and there is none here.
- **FD2 (answered 2026-12-05): YES.** `pull` prints F1's lines too, after `initialise`, `bootstrap` and `release load`; once
  per repository, same sentences, same git command, nothing renamed, merged, deleted or pushed; a tree with no such branch
  prints nothing new.
- **FD3 (answered 2026-12-05): raise `cli/_shared.py` by one line, up to 620 at most.** *(Asked as: found in wave 0.)* The closing report is printed from `cli/_shared.py`, not `installer.py`, so the
  `installer.py` raise is unused. The one call line makes `cli/_shared.py` 619 LOC against a recorded 618. May the
  baseline be raised by 1 (at most 2)? REPORT tries a zero-line way first.
