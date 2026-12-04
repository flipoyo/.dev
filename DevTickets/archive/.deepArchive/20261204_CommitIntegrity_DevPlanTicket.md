# CommitIntegrity — `cgitsync commit` refuses a repository nested in another that no `.gitmodules` declares

*Created: 2026-12-04*

*Branch: HT-BETA*

> **Implemented — 2026-12-04 (`cgitsync-9.3.0`), by two workers (lanes GUARD and STATUS) under one launched orchestrator; every
> decision was answered before the first edit.** The release is **MINOR** (CD4). `add`, `commit` and `release freeze` refuse
> a repository nested in another that no `.gitmodules` declares; `status` warns; `push` does not check (CD1). Two additions
> to the plan, both the owner's during the run: the guard also runs in `add` (nothing is staged when `release freeze`
> refuses), and `status_lines` lives in the guard module so `reporting.py` stays under its ceiling; the ceilings of `commit.py`
> (151) and `push.py` (297) were raised by the owner. The six `merge --strategy-option` tests that fail on `HT-BETA` before this
> change still fail (CiOnDemand S5).

> **From the owner, 2026-12-04** (short ticket [tree-integrity-ci](.closedUserTicket/20261204_tree-integrity-ci.md),
> written by `update agent` after AgentConduct §4.5). The owner chose a refusal in the product over a CI audit: CI runs only on
> `main` and has failed since 2026-10-30, and its future is [CiOnDemand](../openTickets/HT-BETA_2-10_CiOnDemand_DevPlanTicket.md). Placed on the
> [HTBS roadmap](../Roadmap/HTBS_Roadmap.md) as DEV2, **before TagPin**, which waits for it (both edit
> `tree/operations/push.py`) and whose five lanes run in worktrees. HtbsReady does not wait for it (no gate).

## Abstract — read this first

**The one-line version.** `cgitsync commit` and `release freeze` refuse, before anything is staged, a repository nested
inside another one that its `.gitmodules` does not declare, so a worker's working copy can never become a gitlink in a
commit again, with or without `--human`.

**What this document is.** The guard (C1), where it runs (C2), what `--human` does to it (C3), its `status` line (C4), the
docs (C5), the acceptance, the lanes and the owner's decisions, all answered.

**Why it exists.** Twice a stray repository entered a commit through `git add --all`. In LinkAtCGS (BD4, 2026-10-29) four
gitlinks under `.agent/` were removed by hand. In 9.1.0 and 9.2.0 (2026-12-03) the lanes of PairGateOwnerBypass and
HumanOverride left seven worktrees in `.claude/worktrees/`, and `cgitsync commit` recorded them as gitlinks: six pointed at
commits that existed on no remote, and `HT-BETA` was repaired by hand on 2026-12-04. `status` said `errors=0` both times. The
shared guard `tree_integrity.py` (AgentConduct §4.5) is a hook, and a hook is not cloned: a clone without it is unguarded.
`cgitsync commit` is the one way every project of every user commits, so the refusal belongs there.

**Who it is for.** DEV2, who implements it, and the orchestrator, who freezes the interface and quotes it.

**What you need to do with it.** Every decision of §6 is answered: implement it. C1 and C2 in one lane, C4 in another,
C5 by the lead after the merge.

```mermaid
graph LR
    I["9.1.0, 9.2.0: seven gitlinks<br/>to unpushed lane commits"] --> CI["CommitIntegrity<br/>YOU ARE HERE"]
    H["AgentConduct §4.5<br/>tree_integrity.py, a hook"] -->|"not cloned:<br/>the product must refuse"| CI
    CI --> C1["C1 StrayRepositoryGuard"]
    C1 --> C2["C2 commit, release freeze:<br/>refuse before staging"]
    C1 --> C4["C4 status warns,<br/>errors unchanged"]
    C2 --> C3["C3 --human skips<br/>the pair gate only"]
    CI -->|"waits for it"| TP["TagPin (1-4)"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class CI here;
```

---

## 1. Steps

- **C1. `StrayRepositoryGuard`**, a new `tree/operations/stray_repository_guard.py`, shaped like `EncryptionGuard` and
  `AddressGuard`: `assert_no_stray_repository(tree, git_runner, *, operation_name, scope, staging)` raises, and
  `diagnostics(tree, git_runner, *, scope)` returns one `PreflightDiagnostic` per finding. For each repository in scope it
  finds:
  1. an index entry of mode `160000` (a gitlink) at a path its own `.gitmodules` does not declare;
  2. when the command is about to stage everything, an untracked, not-ignored directory holding a `.git` (a worktree
     included), which `git add --all` would turn into case 1.

  A repository the `.cgs` declares gets no exception (CD2): `cgitsync` keeps its nested repositories out of the root
  through `.gitignore`, so a gitlink at such a path means that line is missing, and the message names it.

  It reads through `git_runner._query`, as `AddressGuard` does, and adds no `GitRunner` method: `git_runner.py` is at 1988
  lines, and TagPin's T2 needs what is left. A message names the repository, the path and the command that settles it
  (`git rm --cached <path>`, `git worktree remove <path>`, or ignoring the path), and never a bypass.
- **C2. Where it runs.** In `CommitOperation.commit_tree` (`tree/operations/commit.py`) and
  `PushOperation._prepare_release` (`tree/operations/push.py`), **before** `git_runner.stage_all`, so one refusal stages
  and commits nothing in any repository. With `--no-stage` it checks the index only (case 1). `push` does not check
  (CD1).
- **C3. `--human` does not skip it.** `commit --human` skips the pair gate only (HumanOverride). This guard runs on every
  commit, like `EncryptionGuard` and `AddressGuard`, and has no option of its own that skips it.
- **C4. `status`** names each finding as a **warning** (CD3): the repository, the path and the command that settles it,
  as a `warning:` line like the orphaned-branch one. `errors` is unchanged, so step 3 still reads `errors=0`; `commit`
  is the refusal. A stray repository is no longer silent before the commit that would carry it.
- **C5. Docs**, by the lead after the merge: the refusal in the user guide's `commit` and `release freeze` passages;
  `AdditionalSpecs.md`, *Responsibility boundaries*, one line naming the guard; a line in the digest; `CHANGELOG.md`.

## 2. Acceptance

- A worktree added inside the root (`git worktree add .claude/worktrees/x`): `cgitsync commit` is refused by name,
  nothing is staged in any repository, and the message names `git worktree remove`.
- A gitlink staged by hand, then `cgitsync commit --no-stage`: refused, naming `git rm --cached`.
- The same with `--human`: still refused.
- `release freeze` on the same tree: refused before its first commit.
- A submodule declared in `.gitmodules`: committed as before.
- A tree whose nested repositories are ignored, as every tree `cgitsync` installs: unchanged, byte for byte.
- A repository the `.cgs` declares whose `.gitignore` line was removed: refused, naming the line (CD2).
- `status` prints a warning naming the stray repository, and `errors` is unchanged (CD3).
- `tree_integrity.py --rev HEAD` is clean on the release commit. Lint, test, `check-ceilings`, `check-oo`,
  `check-spectree`, `status` with `errors=0`.

## 3. Risks

- `commit.py` and `push.py` are under ceilings (`check-ceilings`). C2 adds two calls each; a raise is asked of the owner.
- A tree whose `.gitignore` lacks a nested repository's path is refused where it was accepted. That is the defect this
  ticket exists for, but the message must say how to ignore the path.
- One more `git ls-files` per repository per commit. A data directory is ignored and costs nothing.

## 4. Lanes

| Lane | Steps | Owns (alone) |
|---|---|---|
| **GUARD** | C1, C2, C3 | `tree/operations/stray_repository_guard.py` (new), `tree/operations/commit.py`, `tree/operations/push.py`, `tests/unit/test_stray_repository_guard.py` (new), `tests/integration/test_commit_stray_repository.py` (new) |
| **STATUS** | C4 | `orchestre/reporting.py` and the code that prints `status` warnings, their tests |

**Shared interface**, frozen by the orchestrator in `AdditionalSpecs.md` before any lane starts:
`StrayRepositoryGuard.diagnostics(tree, git_runner, *, scope) -> list[PreflightDiagnostic]` and the wording of a finding;
STATUS prints each as a warning (CD3). STATUS calls it and owns none of it. **Waves:** W0, the orchestrator freezes the interface; W1, GUARD and
STATUS in parallel, STATUS with a stub; W2, the lead merges, removes both worktrees (AgentConduct §4.5) and the orchestrator
quotes the whole; then the lead writes C5. No file is edited by both lanes.

## 5. What this ticket does not do

- CI: [CiOnDemand](../openTickets/HT-BETA_2-10_CiOnDemand_DevPlanTicket.md), from the short ticket `ci-scope`.
- The shared hook and its orders: done in DevSpec (AgentConduct §4.5) and this project's local level on 2026-12-04.

## 6. Decisions for the owner

Answered by the owner, 2026-12-04, in `write DevPlanTicket`:

| # | Question | Answer |
|---|---|---|
| — | Where the guard lives | **In `cgitsync commit`**, on every commit, `--human` included; not a CI audit |
| — | CI | **A separate short ticket**, `ci-scope`: what CI is meant to do, what the agentic flow does, what remains, and what must remain for `commit --human` |
| — | Branch and place | **`HT-BETA`, pile 1, DEV2**, before TagPin, which waits for it; **no gate** for HtbsReady |
| CD1 | Does `push` check too? | **No** (owner, 2026-12-04): what is pushed was already checked when it was added or committed |
| CD2 | A gitlink at the path of a repository the `.cgs` declares | **Refused like any other** (owner, 2026-12-04): the `.cgs` and the `.gts` already record it, a gitlink is a second, uncontrolled record; the message names the missing `.gitignore` line |
| CD3 | What `status` does with a finding | **A warning** (owner, 2026-12-04): named, `errors` unchanged; only `commit` and `release freeze` refuse |
| CD4 | The release level | **MINOR** (owner, 2026-12-04) |

Nothing is open.
