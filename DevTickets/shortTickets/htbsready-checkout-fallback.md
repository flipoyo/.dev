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

**Not decided.** Whether this is a defect of the tool (a `checkout` should not stop on a repository whose declared branch
does not exist and whose fallback is applied) or of the data (the libraries lack the line, and HTBS's `.cgs` should not
declare it). It decides whether HtbsReady needs a ticket for DEV2 before it can be archived.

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
