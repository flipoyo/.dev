# SharedMainFollowUps — the two parts of SharedMainBranch left undone: the install report of an old `<project>` branch, and the tutorials

*Created: 2026-12-02*

*Branch: HT-BETA*

> **Unblocked — 2026-12-05, ORX: [MerkleRelease](../archive/20261205_MerkleRelease_DevPlanTicket.md) is archived (9.5.0, gate G12)** (owner: it went
> first, rank 1-4). Its PIN lane edited `orchestre/installer.py` before REPORT does. F3's tutorial shows the pin as
> MerkleRelease leaves it: a `tag`, checked against the release root its tag carries.

> **Re-ranked — 2026-12-03, ORX: now `1-5`, before [HtbsReady](HT-BETA_1-6_ORX_HtbsReady_DevPlanTicket.md), which waits for
> it (gate G11), and after [TagPin](../archive/20261204_TagPin_DevPlanTicket.md)** (both edit `orchestre/installer.py`). The owner
> moved both DEV2 tickets ahead after the first run of HtbsReady §1.2 (short ticket
> [htbsready-checkout-fallback](../archive/.closedUserTicket/20261203_htbsready-checkout-fallback.md)). F2's tutorials also
> show what TagPin brings: a read-only dependency pinned by a `tag`, and the `.gts` that records it by tag and commit. Pile
> 2's note below is history.

> **From the owner, ORX, 2026-12-02**, before the commit of cgitsync 9.0.0: *"rappeler les deux écarts en 2-11"*. The
> orchestrator of [SharedMainBranch](../archive/20261202_SharedMainBranch_DevPlanTicket.md) judged both non-blocking.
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
  (`orchestre/reporting.py`). `initialise`, `bootstrap` and `pull` end with a report block (the `missing_branches` one,
  `orchestre/installer.py`); add the same sentences there, once per repository, with the same `git` command. Nothing is
  renamed, merged, deleted or pushed. A tree with no such branch prints nothing new.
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

| Lane | Steps | Owns (alone) |
|---|---|---|
| **REPORT** | F1 | `orchestre/installer.py` (the closing report), `tree/old_main_line.py`, the integration test |
| **TEXT** | F2, F3 | `tutorials/`, `examples/`, `tests/fixtures/`; the lead writes `docs/Text/` after the merge |

No interface is shared. One wave, both lanes in parallel, after TagPin is merged (REPORT and TagPin's PUBLISHED both edit
`installer.py`).

## 4. Decisions for the owner

- **FD1 is overtaken:** 9.0.1 is gone. The orchestrator decides the level from the diff (a report line and text: PATCH).

- **FD1. The version.** Recommended: `9.0.1`, a patch (a report line and documentation, no change to any branch).
- **FD2. Does `pull` print F1's lines too?** Recommended: yes, since a pull can bring the old branch in. The other choice
  is the installs only, as the ticket reads.
