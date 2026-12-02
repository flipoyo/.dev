# CgsReleasePin — the `cgs` environment and the development `.cgs` follow ComplexGitSync's release branch `HT-BETA-v9.0.2`, and the merge plan is read again on it

*Created: 2026-12-02*

*Branch: 4X*

> **From the ComplexGitSync Operating Space, carried over by the owner** (short ticket
> [cgitsync-9.0.2-is-on-HT-BETA](../archive/.closedUserTicket/20261202_cgitsync-9.0.2-is-on-HT-BETA.md)):
> ComplexGitSync 9.0.2 is released on `HT-BETA` (`da22647`, tag `ComplexGitSync-9.0.2`) and on a release branch
> `HT-BETA-v9.0.2` that nobody moves. It includes SharedMainBranch (9.0.0) and MergeIntoOpenLine (9.0.1), which
> [MainMergeReadiness](../archive/20261202_MainMergeReadiness_DevPlanTicket.md) already used at 9.0.1, so its MR0
> and MR4 are done. What is left is the owner's own choice, item 3 of that note: fix the tool on the release branch.
> This is DEV1's ticket on the [Merge4XIntoMain roadmap](../Roadmap/Merge4XIntoMain_Roadmap.md), written with
> `write DevPlanTicket` (owner, 2026-12-02).

## Abstract — read this first

**The one-line version.** Move every place that names the tool from `HT-BETA` to `HT-BETA-v9.0.2`, so that the
rehearsal and the owner's merge run on a tool that nobody moves, and read the merge's dry run again on it.

**What this document is.** The steps (§1), the lanes (§2), the acceptance (§3), and the choices the owner made (§4).

**Why it exists.** `pixi.lock` already fixes a commit, but `pixi.toml` and the development `.cgs` follow `HT-BETA`,
which moves: the next `pixi update`, or a bootstrap on another machine, can take another tool than the one the dry
run was read on. The merge is a test of `cgitsync`; the tool must not change between the rehearsal and the merge.

**Who it is for.** DEV1, who implements it, and ORX, who reads the dry run at gate G2b.

**What you need to do with it.** Follow §1. The three places that name the tool must agree, and `status` must
show no `*` on the tool.

```mermaid
graph LR
    P["CP1 pixi.toml + lock<br/>on HT-BETA-v9.0.2"] --> C["CP2 .cgs tool entry<br/>and the hand clone"]
    C --> D["CP3 dry run again,<br/>compared with 9.0.1"]
    D --> G["CP4 gates, release"]
    G -->|"G2b"| R["MergeRehearsal"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class P here;
```

---

## 1. Steps

- **CP1. The `cgs` environment.** In `pixi.toml`, `branch = "HT-BETA-v9.0.2"` for `complexgitsync`, and the comment
  above it says why (a branch nobody moves, ComplexGitSync's PinToolVersion). `pixi update -e cgs complexgitsync`.
  `pixi run cgitsync --version` prints 9.0.2, and `pixi.lock` names commit `da22647`.
- **CP2. The development `.cgs` and the hand clone.** In `.config/cawaqs-dev-4X.cgs` the tool entry has
  `default_branch = "HT-BETA-v9.0.2"` and `fallback_branch = "HT-BETA-v9.0.2"`, still `private = true`; the two
  comments that name `HT-BETA` (the layout list and the entry) say the release branch. In the mount `ComplexGitSync/`,
  check out `HT-BETA-v9.0.2` (a local checkout, nothing written to the repository). `pixi run cgitsync status` then
  shows the tool clean and without the `*` of a recorded commit that differs; `recorded_mismatch=0`. If `status`
  asks for the State to be recorded again, run the command it names and say so in the history ticket. `install.sh`
  names `HT-BETA` in one comment: bring it in line. Nothing else in `install.sh` changes, and `.config/cawaqs.cgs`
  (the user install) has no tool entry.
- **CP3. The dry run again.** `pixi run cgitsync merge 4X --into main --dry-run`, from the root on `4X`. Local `main`
  already exists (MainMergeReadiness MR4). The plan must equal the one of 9.0.1: `scripts` and `libprint`
  fast-forward, the 16 other libraries have nothing to merge, the root `main <- 4X` refuses on `CITATION.cff`,
  `README.md`, `src/Makefile`, `src/input.y` and `src/param_caw.h`, and no private repository is listed. Copy the plan
  into the history ticket and say where it differs, if it does.
- **CP4. Gates and release.** `pixi run build`, `pixi run check-version`, `pixi run agentic --check`, and
  `pixi run cgitsync status` with `errors=0`. The orchestrator decides the version level; no library changes, so no
  `bump-build`.

## 2. Lanes

**One lane.** Every step edits or reads the same two files: `pixi.toml` with its `pixi.lock` (CP1), and the `.cgs`
state the tool entry changes (CP2); CP3 reads what both produce. A second lane would edit one of them as well. The
lane touches only the cawaqs root, but the mount `ComplexGitSync/` is a repository of its own, so the lane runs in the
lead's tree and not in a worktree (`implement`, step 7).

## 3. Acceptance

- `pixi run cgitsync --version` prints 9.0.2. `pixi.toml`, `pixi.lock`, `.config/cawaqs-dev-4X.cgs` and the mount
  `ComplexGitSync/` name the same release branch.
- The dry run of CP3 plans what the 9.0.1 one planned, and refuses nothing but the root's five files.
- `check-version`, `build`, `agentic --check` pass, `status` shows `errors=0`.
- The roadmap is updated in the change that archives this ticket: its node `done`, G2b dated, MergeRehearsal `ready`.

## 4. Decisions for the owner

Answered through `AskUserQuestion`, 2026-12-02, before this ticket was written; none is open.

- **CD1. The pin.** The release branch `HT-BETA-v9.0.2`, not `HT-BETA`. (The other choice was to move only the lock to
  9.0.2.) The branch exists on GitHub since the same day, at the same commit as `HT-BETA`.
- **CD2. The slot.** DEV1, before MergeRehearsal: MergeRehearsal became `4X_1-4` and Merge4XIntoMain `4X_1-5`, gate G2b.
- **CD3. The dry run** is read again on the new pin and compared (CP3).

---

## 5. Result — archived 2026-12-02, gate G2b reached

*Implemented 2026-12-02 as cawaqs 4.3.5 (patch). CP1 and the tool entry of CP2 were made by the owner, the rest by DEV1.*

- **CP1.** `pixi.toml`: `branch = "HT-BETA-v9.0.2"`. `pixi.lock`: complexgitsync 9.0.2, commit `da22647`. `cgitsync --version` prints 9.0.2.
- **CP2.** `.config/cawaqs-dev-4X.cgs`: the tool entry on `HT-BETA-v9.0.2` (default and fallback, `private = true`), two comments. `install.sh`: one comment. Mount `ComplexGitSync/`: checked out on `HT-BETA-v9.0.2`, clean, synced at `da22647e`. `recorded_mismatch=0`, `errors=0`.
- **CP3. Dry run** of `cgitsync merge 4X --into main` on 9.0.2: equal to the plan of 9.0.1.
  - `scripts`: `main <- cawaqs_4X`, fast-forward.
  - `libprint`: `main <- cawaqs_4X`, fast-forward.
  - The 16 other libraries: nothing to merge.
  - Root `main <- 4X`: conflicts in `CITATION.cff`, `README.md`, `src/Makefile`, `src/input.y`, `src/param_caw.h`.
  - No private repository listed.
- **CP4.** `build` exit 0, `check-version` 4.3.5 ok, `agentic --check` ok. Version level patch: the tool `install.sh` uses is now fixed; no command or interface changed.

**Open, reported.** `cgitsync status` prints `warning: tree is split across branches — ComplexGitSync is on HT-BETA-v9.0.2, expected HT-BETA`, and names `cgitsync checkout <branch>` to put it back. The expectation seems to come from the State recorded in the ledger, not from the `.cgs`. `checkout` would move the tool back to `HT-BETA`, so it was not run. The command that records the State again is not named by `status`. The warning does not raise `errors`. Filed for ComplexGitSync in `dependencies/ComplexGitSync/HT-BETA-20261202_ToolPinWarning.md`; the owner decides how to settle it before MergeRehearsal.
