# MergeRehearsal — the whole merge of `4X` into `main`, rehearsed in a throwaway workspace, built and run

*Created: 2026-12-02*

*Branch: 4X*

> **Dropped — 2026-12-02, owner's decision.** The owner merged `4X` into `main` by hand, with plain `git`, without waiting for the rehearsal: root merge commit `9917ddc` taking the `4X` side of the five conflicting files, `scripts` fast-forwarded, and the 16 libraries and `libprint` already merged. The rehearsal has nothing left to check. Its resolution-guide question is answered in [Merge4XIntoMain](../archive/20261202_Merge4XIntoMain_DevPlanTicket.md), *Closing*.

> **From the owner, 2026-12-02** (short ticket
> [merge-4XintoMain](../archive/.closedUserTicket/20261202_merge-4XintoMain.md)): the owner resolves the root's
> conflicts during their own `cgitsync merge`, with DEV1's resolution guide. This ticket checks that guide before
> it is used. It is DEV1's second ticket on the [Merge4XIntoMain roadmap](20261202_Merge4XIntoMain_Roadmap.md)
> and waits for LibprintReconcile (gate G1).

> **Re-ranked — 2026-12-02, owner: `1-2` became `1-3`.** The practice merge now waits for
> [MainMergeReadiness](../archive/20261202_MainMergeReadiness_DevPlanTicket.md) (gate G2), so it runs on the tree the owner will
> merge, with the installers agreeing and the `cgs` pin on cgitsync 9.x. Its own gate is now G3. A library's target
> is its own `main`: `main` is shared and never prefixed (owner, ComplexGitSync's SharedMainBranch). Two intermediate
> versions of this note, the same day, named a `cawaqs` and then a `cawaqs_main` branch. Both are withdrawn.

> **Re-ranked again — 2026-12-02, owner: `1-3` became `1-4`.** The rehearsal also waits for
> [CgsReleasePin](../archive/20261202_CgsReleasePin_DevPlanTicket.md) (gate G2b), so it runs on the tool the owner will merge
> with, fixed on ComplexGitSync's release branch `HT-BETA-v9.0.2`.

## Abstract — read this first

**The one-line version.** Before the owner merges, DEV1 does the same merge with plain `git` in a workspace that
is thrown away afterwards, applies the guide of Merge4XIntoMain §2, builds the result and runs the regression
cases. The owner then merges a tree that is known to build.

**What this document is.** What the rehearsal does (§1), how its result is judged (§2), and the decisions left to
the owner (§3).

**Why it exists.** The owner's merge is a test of `cgitsync`. If it fails, the failure should be `cgitsync`'s, not
a conflict nobody had foreseen, or a tree that no longer builds. The trial merges of 2026-12-02 only listed the
conflicts. Nothing has built the merged tree yet.

**Who it is for.** DEV1, and ORX, who reads the report at gate G3.

**What you need to do with it.** Start when LibprintReconcile and MainMergeReadiness are archived. Answer §3, then follow §1.

```mermaid
graph LR
    G1["G1: libprint 1.26<br/>on cawaqs_4X"] --> W["throwaway workspace<br/>at the published tips"]
    W --> M["git merge, leaf first,<br/>root last, guide §2"]
    M --> B["build + regression cases"]
    B --> C["compare with main"]
    C --> Rep["report: tips, conflicts,<br/>build, results"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class M here;
```

---

## 1. Steps

- **R1. A workspace that is not the development one.** Outside the development workspace, at the published tips:
  every repository of `.config/cawaqs.cgs` (the root, 17 libraries, `scripts`), and no private mount (RD1). Record
  the commit of `origin/main` and of `4X` or `cawaqs_4X` in each
  repository.
- **R2. Merge in `cgitsync`'s order.** Leaf first, root last, as the dry run lists them. In each repository: check out
  `main` at `origin/main`, then `git merge --no-ff` its `4X` line. Every library but `libprint` must
  report nothing to merge, `libprint` must fast-forward (LibprintReconcile §3), and `scripts` must merge cleanly.
- **R3. Resolve the root with the guide** of Merge4XIntoMain §2, and nothing else. Every conflict the guide did
  not foresee, and every hunk where it was wrong, is written down with its file and the resolution taken.
- **R4. Build the merged tree.** `pixi run build` with the merged libraries, then `pixi run check-version`. Count
  the warnings against a build of `origin/main` alone: the merge adds none.
- **R5. Run the regression cases** (`cawaqs-dev.md`, step 1) on the merged build and on a build of `origin/main`
  alone. `4X` changed no model code, only versions and install, so the results must be those of `main` (RD2).
- **R6. Throw the workspace away.** Nothing from it is pushed.

## 2. Acceptance

- The history ticket holds the report: the tips of R1, the merge result of each repository, each conflict met and
  its resolution, the build and warning count, and the comparison of R5.
- The merged tree builds, `check-version` passes, and R5 matches as RD2 says.
- Where the guide was wrong, the report gives the corrected resolution, and ORX carries it into Merge4XIntoMain §2
  at G3 (only ORX edits that ticket's plan).
- The roadmap is updated in the change that archives this ticket: its node `done`, G3 dated. Merge4XIntoMain
  turns `ready`.

## 3. Decisions for the owner

- **RD1. How the workspace is made.** Recommended: `pixi run cgitsync bootstrap .config/cawaqs.cgs <name>` in a
  scratch directory, the user install with no private mount, then plain `git` in it. This is the closest to the
  owner's tree. The other choice is a local clone of each of the 19 repositories, which is faster but not built
  by the tool the owner will use.
- **RD2. What "the same results" means.** Recommended: each output file of the two cases is identical to
  `main`'s, except the log lines that print the version. The other choice is a tolerance on the numbers, which is
  only needed if the two builds' compiler flags differ, and they should not.
