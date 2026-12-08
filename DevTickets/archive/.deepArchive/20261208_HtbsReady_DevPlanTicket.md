# HtbsReady — the gate that says `HT-BETA` is ready for HydrologicalTwinBetaSeries

*Created: 2026-11-27*

*Branch: HT-BETA*

> **Dropped — 2026-12-08, owner's decision.** Superseded by
> [FinalHTBSReady](../openTickets/HT-BETA_1-7_ORX_FinalHTBSReady_DevPlanTicket.md), which holds only what remains. Nothing here was
> left unbuilt for lack of work: the read-only runs of §1.2 are written down in §1.5 (2026-12-05) and §1.6 (2026-12-08), and
> §1.4's finding is fixed by TagPin. What the owner has to run, and the bookkeeping, moved to 1-7.

> **Ticket update — 2026-12-05, ORX: a pin is checked against its release root.** The owner placed
> [MerkleRelease](20261205_MerkleRelease_DevPlanTicket.md) (DEV2, gate G12) before this ticket, which waits for it:
> a release tag `<project>-M.m.p` carries the project's MerkleRoot, seeded by its name over each repository's commit, and a
> pinned dependency is refused when its commits do not hash to it. §1.2's pin checks add one: HTBS's `cawaqs` pin installs
> verified, or, if `cawaqs-4.4.0` carries no root, with the warning MerkleRelease MR4 decides. Whether that tag has a
> root is checked on CaWaQS's remote at MerkleRelease M3.

> **Ticket update — 2026-12-03, ORX: the fix is by tags, not branches.** The owner: *"the problem cannot be solved with
> branch. We must use tags instead and gts that do not refer to branch."* [TagPin](20261204_TagPin_DevPlanTicket.md)
> (gate G10) and [SharedMainFollowUps](20261205_SharedMainFollowUps_DevPlanTicket.md) (gate G11) move to pile 1,
> DEV2, before this ticket, which waits for both. TagPin gains T6 (a `.gts` that records a tagged dependency by tag and
> commit, never by a branch) and carries §1.4's fix and acceptance. The short ticket is closed. No separate fix ticket is
> written. §1.2's pin checks run on HTBS's `.cgs` with the CaWaQS libraries pinned by tag.

> **Ticket update — 2026-12-03, ORX, after the first run of §1.2** (short ticket
> [htbsready-checkout-fallback](.closedUserTicket/20261203_htbsready-checkout-fallback.md)). §1.2 was run from a clean directory on HTBS's
> real `htbs-dev-beta.cgs` with the tool at 9.2.0: `bootstrap` ends `READY`, `errors=0`, and `checkout` to a new branch and back
> **fails** (§1.4). The ticket stays open until that is fixed and §1.2 is run again. The owner's reading, which this ticket keeps
> as the rule to implement: `cawaqs_4X` **is** the `4X` branch of the CaWaQS libraries, and a repository whose entry is
> `cawaqs` on `4X` reads as `cawaqs` + `4X` for every repository under it, whoever nests it. The first fault suspected is
> the nesting: with `cawaqs` nested in HTBS, the libraries' branch must be `cawaqs_4X`, not `HydrologicalTwinBetaSeries_4X`
> and not the bare `4X` the run found; and a nested project should perhaps not discover its own `cawaqs.cgs` at all (TD1).

> **Ticket update — 2026-12-03, ORX** (short ticket
> [human-override](.closedUserTicket/20261203_human-override.md)). This ticket also waits for
> [HumanOverride](20261203_HumanOverride_DevPlanTicket.md) (gate G9): HTBS pins a release whose commit flag is
> `--human`, not the `--owner-override` of 9.1.0. The checks are unchanged.

> **Ticket update — 2026-12-02, ORX** (short ticket
> [PairGateOwnerBypass](.closedUserTicket/20261202_PairGateOwnerBypass.md)). This ticket also waits for
> [PairGateOwnerBypass](20261203_PairGateOwnerBypass_DevPlanTicket.md) (gate G8): §1.2 runs `cgitsync push`,
> and a `push --all` that reports a push it did not make cannot be checked against. The checks are unchanged.

> **Ticket update — 2026-12-02, ORX** (short ticket
> [pin-tool-version](.closedUserTicket/20261202_pin-tool-version.md)). HTBS pins ComplexGitSync on a
> protected release branch, typed as `default_branch` on the tool's `private = true` entry, and its State records the
> exact commit. A `tag` on an entry is refused by name. That work is the DEV2 ticket
> [PinToolVersion](20261202_PinToolVersion_DevPlanTicket.md), and this ticket now waits for it too (gate G5).
> §1.2 gains the four pin checks, §1.3 names the release branch. Fixing `tag` is
> [TagPin](20261204_TagPin_DevPlanTicket.md), now before this ticket (2026-12-03).

> **Ticket update — 2026-11-30, DEV1, with ORX's agreement.** DataSchema and DataBackendContract are archived, so
> §1.1 keeps only the check of their records. §1.2 names the decision its alias depends on, and says which test on
> another host it covers. The other checks, the rank and the role are unchanged.

> **From the owner, 2026-11-27** (short ticket [htbs-roadmap](.closedUserTicket/20261127_htbs-roadmap.md)):
> the data class and DVC serving are developed by a collaborator, DEV1; DEV2 holds the other mandatory work; ORX
> holds the sync of the DevPlanTickets towards the goal. This is ORX's ticket. It is the last step of the
> [HTBS roadmap](../Roadmap/HTBS_Roadmap.md), and it waits for every DEV1 and DEV2 ticket on it.

## Abstract — read this first

**The one-line version.** When the six DEV tickets of the HTBS roadmap are archived, ORX checks the result
against HTBS's real trees, gives HTBS a ComplexGitSync version to pin, and closes the dependencies HTBS filed.

**What this document is.** The acceptance of the whole roadmap, and the bookkeeping only ORX does: checking the
records of the two archived data tickets, and closing the dependency short tickets on HTBS's side.

**Why it exists.** Each DEV ticket proves its own part, mostly on local bare remotes and synthetic data. None
proves that HTBS's own `.cgs` files install and run end to end. That is the claim HTBS relies on when it moves its
pin.

**Who it is for.** ORX, and DEV1 and DEV2, who learn here what their work is finally measured against.

**What you need to do with it.** Wait for gates G4, G5, G8, G9, G10, G11 and G12 of the roadmap, then follow §1.

```mermaid
graph LR
    D2["DEV2: CheckoutBareTip,<br/>MergeDataEncrypt, NestedInstall,<br/>PinToolVersion, PairGateOwnerBypass,<br/>HumanOverride, TagPin,<br/>MerkleRelease,<br/>SharedMainFollowUps"] --> G["HtbsReady (ORX)<br/>YOU ARE HERE"]
    D1["DEV1: DvcBackend,<br/>DataRoundTrip"] --> G
    G --> P["HTBS pins ComplexGitSync<br/>on its release branch"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class G here;
```

---

## 1. Steps

1. **Bookkeeping, at any time before the end.**
   - [DataSchema](20261125_DataSchema_DevPlanTicket.md) and
     [DataBackendContract](20261125_DataBackendContract_DevPlanTicket.md) were archived on 2026-11-30.
     On that day their orchestrator's records were still pending on DEV1's machine. Once DEV1 has published them
     (roadmap §6, rule 5), check that `pixi run check-tickets` names both `ok` on ORX's machine.
   - After each DEV ticket is archived, re-rank the pile and update the roadmap's table (status column).
2. **Check HTBS's trees on the last `HT-BETA` release**, from clean directories:
   - `bootstrap .config/htbs-dev-beta.cgs` ends `READY` with `errors=0`. The CaWaQS libraries are on `cawaqs_4X`
     (HtbsFirstSpecs §7.1, step 4).
   - A nested `.cgs` that declares ComplexGitSync installs without deleting it, and its States record its commit
     (NestedInstall).
   - On `ht-synthcase-1`'s shape: the TwinLaunch report's steps F and G run as `cgitsync push`, `initialise`,
     `release freeze` and `release load`, with the DVC remote named by its alias, and no `dvc` typed. The alias is
     the proposed answer to DataArchitecture §7 C2; if NF answers otherwise, this check follows that answer. The
     remote is on the HTBS VPS, so this is also the check with a remote on another host (DataAcceptance D4). A
     restore on a second machine matches `sha256sum` file by file (HtbsFirstSpecs step G).
   - **The pin** (PinToolVersion), with HTBS's real `.cgs` declaring the tool `private = true` on its release branch:
     - after `HT-BETA` has moved on, a new install gets the same tool commit, and the State records it;
     - nested `initialise` ends `READY` with no fallback on the tool, and so does a second run;
     - `checkout` to a new branch and back leaves the tool at the same commit;
     - in a ComplexGitSync development workspace, a new branch started at the pinned version can be committed and
       pushed.
3. **Hand the version over.** Tell HTBS the release branch to pin (PinToolVersion PD1, for example
   `release-9.0.1`), and that its hand clone of the tool uses the same branch: in a nested install `initialise`
   never moves the tool. If §1.2 needed a fix, the fix gets a new release branch and HTBS pins that one. Then close the five
   `dependency/CGS/` short tickets in HTAS's `DevTickets/`. That is done in HTAS's own development space, with
   HtbsFirstSpecs' dependency table updated there.

4. **The blocking finding of the first run (§1.4) is fixed, and §1.2 is run again from a clean directory.**

### 1.4 The blocking finding — the libraries of a nested `cawaqs` and `checkout`

Run on 2026-12-03, owner's account, nothing pushed, HTBS's `.config/htbs-dev-beta.cgs`, tool `HT-BETA` 39b8a12 (9.2.0):

| Check | Result |
|---|---|
| `bootstrap .config/htbs-dev-beta.cgs HydrologicalTwinBetaSeries` | `READY`, `errors=0`, 30 repositories, the tool cloned on `HT-BETA` at 9.2.0 |
| Libraries of `cawaqs` (nested, `private = true`, `default_branch = "4X"`) | cloned on `main`, `status` says `expected '4X'`, and the remote has no `4X` there: it has `cawaqs_4X` (same commit as `main`) |
| `branch create <new> --private`, then `checkout <new>` and `checkout HT-BETA` | **both fail**: `git checkout 4X: pathspec '4X' did not match`; `status` goes `ready=false`, `unmeasured=5` |

What the owner knows about the data: the CaWaQS `4X` branch was merged into `main` and still exists on the root (8d62be6);
the libraries never had a `4X`, they follow `cawaqs_4X`. So the data is right, and the tool derives the wrong branch for them.

**Rule to implement (owner, 2026-12-03).** For a repository whose entry is `cawaqs` on branch `4X`, the branch of every
repository declared under it by its own `cawaqs.cgs` is `cawaqs_4X`, as in a standalone `cawaqs` install. Nesting `cawaqs` in
another project does not rename that line. The same holds for the data's own naming (SharedMainBranch: `main` is shared and
never prefixed, any other line is `<project>_<D>`).

**Where the code is.** Not yet traced. The candidates are `git_repo/git_branch.py` (derivation of the shared branch) and
`orchestre/installer.py` and `tree/discovery.py` (nested `.cgs` discovery, which gives the nested project the parent's name or
branch). The orchestrator of the fix traces it before the first edit. A reproduction on `cawaqs-dev-4X.cgs` (standalone,
presumably `cawaqs_4X`) against HTBS's file (nested) is the first test.

**It is fixed by [TagPin](20261204_TagPin_DevPlanTicket.md)** (owner, 2026-12-03): the libraries are pinned by
tag and the `.gts` records them by tag and commit, so no branch is derived for them. TagPin's acceptance is this run, passing.

### 1.5 The second run — 2026-12-05, tool 9.5.1 (`9a0cee8`), HTBS's `htbs-dev-beta.cgs` at `03d5517`

Run from clean scratch directories on the owner's account; nothing pushed, HTBS's own tree only read. HTBS's file does not type
`tag` on the `cawaqs` entry yet (it types `default_branch = "4X"`), so the run used a **copy** with the one line
`{ repository = "gitlab:cawaqs/cawaqs", relative_path = "cawaqs", tag = "cawaqs-4.4.0", private = true, nested_config = ".config/cawaqs.cgs" }`.

| Check | Command | Result |
|---|---|---|
| Valid | `cgitsync validate pinned.cgs` | `DECLARED`, ok |
| Fresh install | `cgitsync bootstrap pinned.cgs htbs-check --cgs-path <scratch>` | **`READY`**, 30 repositories, `errors=0`; the tool cloned on `HT-BETA` at `9a0cee8` (9.5.1); `cawaqs` and its 18 libraries detached at `cawaqs-4.4.0`; the tag **carries no release root, so its commits are unverified** (MerkleRelease MR4 warning), and the fallback notice of the five private repositories |
| §1.4, the finding of the first run | `branch create htbs-check-x --private`, `checkout htbs-check-x`, `checkout HT-BETA`, each from inside the workspace | **all three succeed**, `ready=true`, `errors=0`, the 19 pinned repositories `ALIGNED` at `cawaqs-4.4.0` throughout. **Fixed** |
| The State | the `.gts` written | schema `1.4`; 19 entries with `pinned_tag` and `commit_sha`, no `default_branch`, `fallback_branch` or `fallback_applied`; no `pinned_root` (the tag has none) |
| A pin survives a fetch | `cgitsync fetch` | 30 fetched, the pins unmoved, `errors=0` |
| A second install from that State | `cgitsync bootstrap state.gts htbs-check2 --cgs-path <scratch2>` | prints `READY`; the 19 pinned repositories at the same commits; **but `status` then says `PARTIAL`**, see F-C |

Findings of this run, none of them hidden:

- **F-A. HTAS holds a stray gitlink.** `status` warns (9.3.0's guard): `ComplexGitSync` is recorded as a gitlink in
  HydrologicalTwinAlphaSeries (`HT-BETA`, since `4eb5d42`) and its `.gitmodules` does not declare it. It is a warning (`errors=0`).
  A short ticket for HTAS waits in `dependencies/HTAS/htas-stray-gitlink.md`; `transfer ticket` copies it.
- **F-B. `cawaqs-4.4.0` has no release root.** It installs with MR4's warning. Remaking it with `cgitsync release freeze` in
  CaWaQS gives it one, and HTBS's State then records `pinned_root`. That is CaWaQS's decision.
- **F-C. A tree installed from a State is `PARTIAL` while the same install from the `.cgs` is not announced as split.** Both leave the five
  private repositories (`omniscience`, `.memory`, `.dev`, `.localSpec`, `.claude`) on their fallback branches, because `HT-BETA`
  does not exist for them yet. The install from the `.cgs` says so and gives the command; the install from the State ends `READY` and
  `status` then reads `PARTIAL` (`tree is split across branches`). `cgitsync branch create HT-BETA && cgitsync checkout HT-BETA &&
  cgitsync push` settles both. The cause seen: the State records the five on their derived branches, which `checkout HT-BETA` made only in the first workspace and nobody pushed, so the second install clones the fallback and `status` marks `BRANCH-DRIFT`; the install from the State prints no fallback notice, unlike the install from the `.cgs`. Not diagnosed further, and not shown to be a regression of 9.4.0 to 9.5.1; a candidate short ticket.
- **F-D. `unmeasured` counts pinned entries.** A detached pin has no upstream by design, so 19 of 30 repositories read `unmeasured` (24 in the first workspace, where the five private repositories also have no remote branch yet).
  Not wrong, but a reader may take it for a problem. A candidate polish.
- **F-E. HTBS's `.cgs` must type the tag** on the `cawaqs` entry (and drop `default_branch = "4X"`, `fallback_branch = "4X"`):
  HTBS's own change, outside this tree.

**Not run, and why.**

- The TwinLaunch steps F and G (`push`, `initialise`, `release freeze`, `release load` with the DVC remote by its alias) write to
  remotes and to a data remote: they are the owner's to run.
- The restore on the second machine, **HT-BETA-1**, reached by `$HTB1` (the owner's alias, kept out of this session): the commands are
  `cgitsync bootstrap <State>`, the DVC restore, then `sha256sum` file by file against the first machine's list.
- The tool's pin on a release branch (§1.2): `HT-BETA-v9.5.1` does not exist yet (the owner creates it by hand), and HTBS's file still
  types `default_branch = "HT-BETA"` for the tool.
- The nested `initialise` of the tool in a development workspace, and the closing of the dependency tickets in HTAS's own space.

### 1.6 The third run — 2026-12-08, tool 9.5.1 (`9a0cee8`), a copy of HTBS's `htbs-dev-beta.cgs` at `8abf29f`

Read-only, from a clean scratch directory, the owner's answers O1 = no merge into `CGS-ALPHA`, O2 = the second machine is `HT-BETA-1` by `$HTB1`, scope = read-only checks. The copy types `tag = "cawaqs-4.4.0"` on the `cawaqs` entry and drops its `fallback_branch`.

| Check | Result |
|---|---|
| `bootstrap pinned.cgs htbs-check` | `READY`, `errors=0`, 30 repositories; `cawaqs` and its 18 libraries detached at `cawaqs-4.4.0` (`ALIGNED`, no fallback); the tool on `HT-BETA` at `9a0cee8`; MR4's warning that the tag carries no release root; the fallback notice of the four private/local repositories with `cgitsync branch create HT-BETA && cgitsync checkout HT-BETA && cgitsync push` |
| `branch create htbs-check-x --private`, `checkout htbs-check-x`, `checkout HT-BETA` | all three `READY`, `errors=0`; the libraries still at `cawaqs-4.4.0`. §1.4 stays fixed |
| `status` | `errors=0`, `unmeasured=23` (F-D); the stray gitlink of HTAS is still warned (F-A) |
| Bookkeeping, `pixi run check-tickets` | `DataOnRoot`, `DataRoundTrip` and `DvcBackend` are `MISSING`: DEV1's records are not published yet (§1.1) |

**What the owner saw on 2026-12-08 in `HydrologicalTwinBetaSeries-20261208135600`, and its cause.** Two things, neither a defect of 9.5.1: (1) HTBS's real `htbs-dev-beta.cgs` still types no `tag` on `cawaqs` (F-E), so the libraries fall to `main` by the fallback chain; (2) the tool that tree ran was **8.14.2**, the build its own pixi environment installed, so `status` applied the pre-9.0.0 rule (bare `HT-BETA` for every repository) and `checkout HT-BETA` failed on the repositories that have no such branch. The fix is HTBS's: type the tag, and build its `dev` environment from a 9.5.1 or later release.

**Still not run (the owner's):** TwinLaunch F and G (`push`, `initialise`, `release freeze`, `release load`, the DVC alias), the restore and `sha256sum` on `HT-BETA-1`, the pin on a release branch (`HT-BETA-v9.5.1` is not created), the nested `initialise` of the tool in a development workspace, and the closing of the five dependency tickets in HTAS's own space. The ticket therefore stays open.

## 2. Acceptance

- The §1.4 finding is fixed: `checkout` to a new branch and back ends `READY` on HTBS's real `.cgs`, the libraries of `cawaqs` on
  `cawaqs_4X`.
- Every check of §1.2 passes and is written down, with the commands and their output, in the history ticket.
- The roadmap's table shows every ticket archived. `pixi run check-tickets` names all of them `ok`.
- `cgitsync status` shows `errors=0` on the release commit.

## 3. Decisions for the owner

**Answered by the owner, 2026-12-03:** TD1 (a): keep the discovery through `nested_config`. TD2: an autonomous DEV2 ticket
before this one, released as **MINOR by a third owner exception**. **Held by the owner:** which project names the libraries'
branch (the tree's, as SharedMainBranch says, or the one whose `.cgs` declares them, `cawaqs_4X`). The owner wants a fuller
analysis of the derivation rules first. **Later the same day the owner answered by another road:** tags, and a `.gts` that
does not refer to branches, in TagPin (T6). The derivation rule for a nested project on a branch stays as it is, and open. **The reference for that rule (owner, 2026-12-03): CaWaQS's own tree**, its libraries on `cawaqs_4X` and its agentic
mounts (`cawaqs-dev-4X.cgs`). Whatever rule is written later must give, for a tree that nests `cawaqs` on `4X`, the branches
CaWaQS's own install gives.

- **TD1. A nested project and its own `.cgs`.** The owner's suggestion: if `cawaqs` is nested in HTBS, it should perhaps not
  discover its own `cawaqs.cgs`. Two ways: (a) keep the discovery and give the libraries `<nested project>_<D>`, the same
  branch as a standalone `cawaqs` (recommended: HTBS needs the libraries, and the entry `nested_config = ".config/cawaqs.cgs"`
  asks for it); (b) refuse a nested project's own `.cgs`, and HTBS declares the libraries itself. (b) is a MAJOR change.
- **TD2. Where the fix lands.** A DEV2 ticket on `HT-BETA` before this one (recommended), and a release `9.2.x` or `9.3.0`, with
  the release branch the owner creates by hand for HTBS to pin.

- **O1. Does reaching HtbsReady also merge `HT-BETA` into `CGS-ALPHA`?** Recommended: no. That is a release
  decision of its own, after DataAcceptance's gate.
- **O2. Which machine is the "second machine" of §1.2?** Recommended: the VPS gate space, if it is installed by
  then. Otherwise a fresh user account on this machine.
