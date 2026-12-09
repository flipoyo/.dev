# FinalHTBSReady — what is left before HTBS pins ComplexGitSync

*Created: 2026-12-08*

*Branch: HT-BETA*

> **From the owner, 2026-12-08:** write 1-7 with what remains only, and close 1-6. [HtbsReady](20261208_HtbsReady_DevPlanTicket.md)
> is archived with the owner's `Dropped` banner, superseded by this ticket. Its three read-only runs (§1.5 and §1.6 there) are done
> and are not repeated here.

> **Dropped — 2026-12-09, owner's decision.** Closed with its goal; the tool is ready: `ComplexGitSync-9.6.0` is frozen (`28a271e`, with a release root)
> and HTBS starts its own plan, HtbsPixiRebalance, from it. The goal of the [HTBS roadmap](20261209_HTBS_Roadmap.md) is reached by
> the owner's decision, not by every item of §1: what was not run (the remote-writing checks, DEV1's three records, the
> bookkeeping) moved to the short ticket `shortTickets/htbs-owner-runs-left.md`. Item 3 was proven on a scratch copy (§1.7).

> **From the owner, 2026-12-09 (second update):** the tool is **tagged, not branched**: `ComplexGitSync-9.6.0` is frozen
> (`cgitsync release freeze`, no GitHub release wanted). HTBS's own plan,
> [HtbsPixiRebalance](../../../../../../HydrologicalTwinBetaSeries-20261209145631/.agent/.local/.dev/DevTickets/openTickets/HT-BETA_1-1_HtbsPixiRebalance_DevPlanTicket.md)
> (HTBS space, read only from here), runs **first** and changes items 1, 2 and 4 below: see §1.8, which prevails over the text of
> those items.

## Abstract — read this first

**The one-line version.** Every code ticket of the HTBS roadmap is archived and the read-only checks pass on tool 9.5.1. What is
left is the owner's: the checks that write to remotes, a release branch to pin, HTBS's own `.cgs`, and three missing records.

**What this document is.** The last ticket of the [HTBS roadmap](20261209_HTBS_Roadmap.md): the list of what remains, in the
order it can be done, and the acceptance that closes the goal.

**Why it exists.** HtbsReady grew five dated updates and three runs, and its steps no longer said what was left. A reader
should find only open work here.

**Who it is for.** ORX (the owner), who runs it, and DEV1, who owes three records.

**What you need to do with it.** Follow §1 in order. Nothing here changes `src/`: if a step finds a defect, it becomes its own
short ticket and this one waits for it.

```mermaid
graph LR
    A["1.1 HTBS's .cgs<br/>types the tag"] --> B["1.2 release branch<br/>and the pin checks"]
    A --> C["1.3 §1.4 on the real .cgs"]
    B --> D["1.4 owner-run remote checks<br/>and HT-BETA-1 restore"]
    E["1.5 DEV1 records"] --> G["acceptance"]
    C --> G
    D --> G
    F["1.6 bookkeeping"] --> G
    G --> P["HTBS pins ComplexGitSync"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class G here;
```

---

## 1. What remains

**What is done and is not repeated:** every DEV ticket of the roadmap is archived (last: SharedMainFollowUps, 9.5.1); on a copy of
HTBS's `htbs-dev-beta.cgs` typing `tag = "cawaqs-4.4.0"`, `bootstrap` ends `READY` with `errors=0`, `branch create` then
`checkout` and back to `HT-BETA` succeed, and the 19 pinned repositories stay at the tag (2026-12-05 and 2026-12-08).

1. **HTBS types the tag on `cawaqs`** (HTBS's own change, outside this tree). Its `htbs-dev-beta.cgs` still has
   `fallback_branch = "main"` and no `tag`, so the libraries land on `main` (what the owner saw on 2026-12-08). The entry becomes
   `tag = "cawaqs-4.4.2"` (the release tag the owner named on 2026-12-09, successor of `cawaqs-4.4.0`) and drops `default_branch`
   and `fallback_branch`. HTBS's `pixi.toml` `dev` environment is built from a
   release of 9.5.1 or later: a tree that runs 8.14.2 applies the pre-9.0.0 rule and its `checkout HT-BETA` fails on the
   repositories with no such branch.
2. **The release branch and the pin.** The owner creates `HT-BETA-v9.6.0` by hand (FD3) and protects it. HTBS's file
   then types it as `default_branch` on the tool's `private = true` entry. With HTBS's real file:
   - after `HT-BETA` has moved on, a new install gets the same tool commit, and the State records it;
   - nested `initialise` ends `READY` with no fallback on the tool, and so does a second run;
   - `checkout` to a new branch and back leaves the tool at the same commit;
   - in a ComplexGitSync development workspace, a new branch started at the pinned version can be committed and pushed.
3. **§1.4's acceptance on the real `.cgs`**, once item 1 is done: from a clean directory `bootstrap` ends `READY`,
   `errors=0`, the libraries of `cawaqs` detached at the tag; `branch create <new> --private`, `checkout <new>` and
   `checkout HT-BETA` end `READY`.
4. **The owner-run checks that write to a remote**, on `ht-synthcase-1`'s shape: the TwinLaunch report's steps F and G as
   `cgitsync push`, `initialise`, `release freeze` and `release load`, with the DVC remote named by its alias and no `dvc` typed;
   then the restore on **`HT-BETA-1`** (`$HTB1`, the owner's alias; the owner's answer O2, 2026-12-08): `cgitsync bootstrap
   <State>`, the DVC restore, and `sha256sum` file by file against the first machine's list. Also the nested `initialise` of the
   tool in a development workspace. Optional: `cgitsync release freeze` in CaWaQS so `cawaqs-4.4.0` (or its successor) carries a
   release root and HTBS's State records `pinned_root` (finding F-B, CaWaQS's decision).
5. **DEV1's three records.** `pixi run check-tickets` names `DataOnRoot`, `DataRoundTrip` and `DvcBackend` `MISSING`: DEV1 publishes
   them with `cgitsync push --private` (roadmap §6, rule 5). ORX checks that all three read `ok`.
6. **Bookkeeping.**
   - `transfer ticket` for `dependencies/HTAS/htas-stray-gitlink.md` (finding F-A), and the closing of the HTAS dependency
     short tickets in HTAS's own development space, with HtbsFirstSpecs' table updated there.
   - Decide, as short tickets if wanted: F-C (a tree installed from a State is `PARTIAL` where the install from the `.cgs` says
     so and gives the command) and F-D (`unmeasured` counts detached pins).
   - Tell HTBS the release branch to pin (item 2) and that its hand clone of the tool uses the same branch.
   - Roadmap §3 and §4 updated, and this ticket archived in the change that reaches the acceptance.

### 1.7 Update 2026-12-09: item 3 on a scratch copy, tool 9.6.0

Owner: release tag of CaWaQS is `cawaqs-4.4.2` (it exists on `gitlab:cawaqs/cawaqs`, and `cawaqs-4.4.0` too). Run on a **copy** of
HTBS's `htbs-dev-beta.cgs` in the scratchpad, the `cawaqs` entry typed `tag = "cawaqs-4.4.2"` with no `default_branch` and no
`fallback_branch`; HTBS's own file was not written. Tool 9.6.0 (this tree).

| Step | Result |
|---|---|
| `cgitsync bootstrap htbs-dev-beta.cgs HydrologicalTwinBetaSeries` | `READY ready=true complete=true`; the 17 libraries and `scripts` `ALIGNED`, `current_ref_kind=tag`, `cawaqs-4.4.2`, no fallback; the State written and the ledger appended |
| `cgitsync status` | `errors=0`; every `cawaqs/src/*` row `detached`, `clean`; `cawaqs` at `e279312`, `git describe` = `cawaqs-4.4.2` |
| `branch create fsr-test --private`, `checkout fsr-test`, `checkout HT-BETA` | each `READY`; the libraries stay at the tag (`libio` at `8d6cc449` before and after); the new branch exists locally only (`git ls-remote` empty) |

Observed, not a defect of this ticket: the pin verifier warns that `cawaqs-4.4.2` **carries no release root** (made by hand or
before release roots), so its commits are unverified: `cgitsync release freeze` in CaWaQS clears it (the optional step of item 4,
CaWaQS's decision). `status` also repeats F-A, the stray gitlink in HTAS (item 6). The scratch workspace (created by the tool
beside this tree, under `~/.cgs/`) was removed after the run.

Item 3 is therefore **proven on tool 9.6.0 with the tag `cawaqs-4.4.2`**; it stays open until HTBS's real `.cgs` types it (item 1).

### 1.8 Update 2026-12-09 (second): HTBS's own plan changes the picture

Read from HTBS's open ticket `HT-BETA_1-1_HtbsPixiRebalance` (its decisions D1 to D8 are answered). It is HTBS's, and nothing was
written there. What it changes here:

| Was in this ticket | Now |
|---|---|
| Item 1: HTBS types `tag = "cawaqs-4.4.0"`, later `4.4.2` | HTBS types **`tag = "cawaqs-4.4.3"`** (its D6, wave 3): annotated, on `36a6c91`, made with cgitsync 9.6.0, **with a `release_root`** `f514cd94…`, checked against the 19 commits. `cawaqs-4.4.2` has none: the warning seen in §1.7 does not occur on 4.4.3. The `htbs-dev-beta.cgs` entry drops `default_branch` and `fallback_branch` |
| Item 2: a protected release branch `HT-BETA-v9.x`, typed as `default_branch` on the tool's `.cgs` entry (FD3) | **No release branch, no `.cgs` entry for the tool** (its D7): the tool is pinned once, by `rev` (or `tag`) in HTBS's `pixi.toml` (`[feature.dev.pypi-dependencies]`), recorded in `pixi.lock`; `ComplexGitSync/` leaves the GitTree. The owner froze **`ComplexGitSync-9.6.0`** in the cgitsync sense: annotated, pushed, on `28a271e` (the `cgitsync-9.6.0` commit), with a `release_root` `f236e4cf…` |
| Item 2's checks (same commit on a new install, nested `initialise` of the tool, `checkout` leaves it, a branch started at the pinned version can be pushed) | **Void for HTBS**: there is no tool mount to check. They hold only for a tool pinned by a tag or branch in a `.cgs`, which HTBS no longer does. The nested `initialise` of the tool in a development workspace (item 4) goes with them. HTAS leaves the GitTree for pixi as well (its D1) |
| Item 6: "tell HTBS the release branch to pin, and its hand clone uses the same branch" | Tell HTBS the **commit** (and tag) of the tool: input 1 of its §3.1 |
| FD3 (answered `HT-BETA-v9.6.0`, earlier today) | **Withdrawn**: no release branch is created. The pin is the tag `ComplexGitSync-9.6.0` / commit `28a271e43748…` |

**Order (owner).** HTBS's plan runs first. Its waves 2 (HTAS) and 3 (cawaqs tag) do not wait for this ticket. Its wave 1 waits for
input 1 of its §3.1: the tool commit "of the release that ends FinalHTBSReady" (its D8, which says "not 9.6.0"). This ticket changes
only `.dev` and writes no line of `src/`, so unless an item finds a defect, **the release that ends it is `ComplexGitSync-9.6.0`,
`28a271e`**. The owner confirms that to HTBS; a defect found by item 4 or 5 would move the pin to a PATCH.

**What stays in this ticket.** Item 3 on HTBS's real `.cgs` (typing `cawaqs-4.4.3`: §1.7's run, repeated by HTBS's own wave 4, which
needs `status` `errors=0`, no unverified-pin warning, 28 repositories); item 4's checks that write to a remote, on `ht-synthcase-1`,
and the `HT-BETA-1` restore; item 5 (DEV1's records); item 6's bookkeeping, less the release branch.

## 2. Acceptance

- Item 3 passes on HTBS's real `.cgs` typing `cawaqs-4.4.3` (§1.8), and the commands with their output are written in the history ticket.
- HTBS pins the tool by `rev` or `tag` in `pixi.lock` (§1.8). Item 2's checks do not apply; item 4's remote checks pass, `sha256sum` matching file by file on `HT-BETA-1`.
- `pixi run check-tickets` names every ticket of the roadmap `ok`.
- `cgitsync status` shows `errors=0` on the release commit, and HTBS is told the tool commit and tag to pin: `28a271e`, `ComplexGitSync-9.6.0`.

## 3. Decisions for the owner

- **FD1. Does reaching this ticket also merge `HT-BETA` into `CGS-ALPHA`?** Answered by the owner on 2026-12-08 (O1): **no**. It is
  a release decision of its own, after DataAcceptance's gate.
- **FD2. Which machine is the second machine?** Answered on 2026-12-08 (O2): `HT-BETA-1`, by `$HTB1`.
- **FD3. Which release branch?** Answered on 2026-12-09, then **withdrawn** the same day (§1.8): no release branch. The tool
  is pinned by tag `ComplexGitSync-9.6.0` (frozen, `28a271e`) through HTBS's `pixi.toml`.
- **FD4. Do F-C and F-D become tickets?** Answered on 2026-12-09: **F-C yes**, written as the short ticket
  `shortTickets/state-install-partial.md`; **F-D later** (a line in the roadmap, no ticket).

## 4. Lanes

**One lane, the owner's (ORX).** No file of `src/`, `tests/` or `scripts/` is edited, so no worker is launched; if an item finds a
defect, it becomes a short ticket and its own plan.

| Lane | Owns (alone) |
|---|---|
| **ORX** | this ticket; `Roadmap/HTBS_Roadmap.md` §3 and §4; `dependencies/HTAS/`; the archive, in the change that closes it |

No interface is shared, and no two lanes edit the same file. Waves: item 1 first (HTBS's own space), then items 2 and 3 in any
order, item 4 last because it writes to remotes; items 5 and 6 can run at any time. The gate is the acceptance of §2.
