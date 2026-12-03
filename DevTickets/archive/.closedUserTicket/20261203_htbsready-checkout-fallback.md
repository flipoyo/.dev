# htbsready-checkout-fallback — on HTBS's real tree, `checkout` fails on the CaWaQS libraries that were cloned on their fallback

*Created: 2026-12-03*

*Raised by the run of HtbsReady §1.2 (cgitsync 9.2.0, `HT-BETA` 39b8a12), not by the owner. Not decided; HtbsReady stays open.*

**What was run.** From a clean directory, with the owner's account and HTBS's real file
`~/Programmes/DEV/HydrologicalTwinBetaSeries/.config/htbs-dev-beta.cgs` (nothing pushed):

1. `cgitsync bootstrap .config/htbs-dev-beta.cgs HydrologicalTwinBetaSeries` ended `READY`, `errors=0`, 30 repositories.
   ComplexGitSync was cloned on `HT-BETA` at 39b8a12 (9.2.0). The expected warnings about the four private/local repositories
   and the memory on their fallback appeared.
2. `cgitsync branch create htbsready-check --private` ended without an error, then printed the tree with the 19 CaWaQS
   repositories as `[FALLBACK_APPLIED] br=4X fb=main`.
3. `cgitsync checkout htbsready-check` failed: `Git command failed (git checkout 4X): error: pathspec '4X' did not match any file(s) known to git`.
   `cgitsync checkout HT-BETA` failed the same way. `status` went from `ready=true` to `ready=false unmeasured=5`.

**Why.** The libraries (`libap`, `libio`, `scripts` and the others, from `cawaqs/.config/cawaqs.cgs`) have no `4X` branch on their
remote, so they were cloned on `main`. The first `status` already said so: `tree is split across branches — ... is on 'main',
expected '4X'`. Whatever `checkout` moves tries `git checkout 4X` there, and git has no such branch. HtbsReady §1.2 expects
the libraries on `cawaqs_4X`; they are on `main`, and `4X` itself is not a branch they have.

**Checked with the owner's remark, 2026-12-03** (the owner thought `4X` was merged into `main` and perhaps deleted). `git ls-remote`
shows the data is intact and the cause is on the tool's side:
- The CaWaQS root still has `4X` (8d62be6) beside `main` (fc913d1): it was not deleted.
- A library (`libap`, `gitlab:gmanagement/libap`) has `cawaqs_4X` and `main` on the same commit (107f9686), plus `C365`. It has **no
  `4X`**, and never had to: `cawaqs/.config/cawaqs.cgs` says the libraries follow `cawaqs_4X`.
- So the branch they are meant to be on exists. In HTBS's tree the tool targets the bare `4X` for them (`br=4X`, `expected '4X'`),
  not `cawaqs_4X`: the shared-branch rule of SharedMainBranch (9.0.0, `<project>_<D>`) is not applied to the libraries of a
  nested `private = true` project, `cawaqs`, which HTBS declares `default_branch = "4X"`. Then the libraries fall back to `main`,
  and `checkout` runs `git checkout 4X` there.

**Owner, 2026-12-03:** `cawaqs_4X` is the `4X` branch of the libraries, and `cawaqs` on `4X` reads that way for every repository under it; the suspected fault is the nesting (it would give `htbs_4X`, the run found the bare `4X`), and a nested project perhaps should not discover its own `cawaqs.cgs`. Carried in HtbsReady §1.4 and TD1.

**Not decided.** Where the fix goes: in the derivation (a nested private project's shared repositories should be on
`cawaqs_4X`, with `cawaqs` as the project name), or in HTBS's `.cgs`. It is a candidate DEV2 ticket for HtbsReady to wait for; to
be confirmed by reproducing in a `cawaqs-dev-4X.cgs` tree, where it presumably works.

**Not run, and why.**
- A new install on a later `HT-BETA` commit, the nested `initialise` twice, and the branch started at the pinned version:
  HTBS's file declares the tool on `HT-BETA`, not on a release branch, and no `HT-BETA-v9.2.0` exists yet (the owner creates
  and protects it by hand; `HT-BETA-v9.0.2` is the only one).
- `ht-synthcase-1`'s steps F and G, the DVC remote on the HTBS VPS, and the `sha256sum` restore on a second machine: no
  `ht-synthcase-1` tree and no VPS access from here. The second machine is the owner's account on this machine (O2).
- Step 3 of the ticket (hand the version to HTBS, close the five `dependency/CGS/` tickets in HTAS): another Operating
  Space, so a dependency short ticket, never a write there.

**Answers kept.** O1: `HT-BETA` is not merged into `CGS-ALPHA` by this ticket. O2: a fresh account is not made; the owner's
own account is used.

Closed 2026-12-03: by the owner's answer, tags and a `.gts` that does not refer to branches; carried by [TagPin](../../openTickets/HT-BETA_1-4_DEV2_TagPin_DevPlanTicket.md) T6 and [HtbsReady](../../openTickets/HT-BETA_1-6_ORX_HtbsReady_DevPlanTicket.md) §1.4.
