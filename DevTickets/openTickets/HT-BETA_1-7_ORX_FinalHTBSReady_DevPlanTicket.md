# FinalHTBSReady — what is left before HTBS pins ComplexGitSync

*Created: 2026-12-08*

*Branch: HT-BETA*

> **From the owner, 2026-12-08:** write 1-7 with what remains only, and close 1-6. [HtbsReady](../archive/20261208_HtbsReady_DevPlanTicket.md)
> is archived with the owner's `Dropped` banner, superseded by this ticket. Its three read-only runs (§1.5 and §1.6 there) are done
> and are not repeated here.

## Abstract — read this first

**The one-line version.** Every code ticket of the HTBS roadmap is archived and the read-only checks pass on tool 9.5.1. What is
left is the owner's: the checks that write to remotes, a release branch to pin, HTBS's own `.cgs`, and three missing records.

**What this document is.** The last ticket of the [HTBS roadmap](../Roadmap/HTBS_Roadmap.md): the list of what remains, in the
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
   `tag = "cawaqs-4.4.0"` and drops `default_branch` and `fallback_branch`. HTBS's `pixi.toml` `dev` environment is built from a
   release of 9.5.1 or later: a tree that runs 8.14.2 applies the pre-9.0.0 rule and its `checkout HT-BETA` fails on the
   repositories with no such branch.
2. **The release branch and the pin.** The owner creates `HT-BETA-v9.5.1` by hand (or a later one) and protects it. HTBS's file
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

## 2. Acceptance

- Items 1 to 3 pass on HTBS's real `.cgs`, and the commands with their output are written in the history ticket.
- The checks of item 2 pass, and item 4's checks pass, `sha256sum` matching file by file on `HT-BETA-1`.
- `pixi run check-tickets` names every ticket of the roadmap `ok`.
- `cgitsync status` shows `errors=0` on the release commit, and HTBS has the release branch to pin.

## 3. Decisions for the owner

- **FD1. Does reaching this ticket also merge `HT-BETA` into `CGS-ALPHA`?** Answered by the owner on 2026-12-08 (O1): **no**. It is
  a release decision of its own, after DataAcceptance's gate.
- **FD2. Which machine is the second machine?** Answered on 2026-12-08 (O2): `HT-BETA-1`, by `$HTB1`.
- **FD3. Which release branch?** `HT-BETA-v9.5.1`, or a later one if a PATCH lands before the owner runs item 2. Asked of the
  owner when item 2 starts.
- **FD4. Do F-C and F-D become tickets?** Asked at item 6. Recommended: F-C yes (the install from a State should say what the
  install from a `.cgs` says), F-D later.

## 4. Lanes

**One lane, the owner's (ORX).** No file of `src/`, `tests/` or `scripts/` is edited, so no worker is launched; if an item finds a
defect, it becomes a short ticket and its own plan.

| Lane | Owns (alone) |
|---|---|
| **ORX** | this ticket; `Roadmap/HTBS_Roadmap.md` §3 and §4; `dependencies/HTAS/`; the archive, in the change that closes it |

No interface is shared, and no two lanes edit the same file. Waves: item 1 first (HTBS's own space), then items 2 and 3 in any
order, item 4 last because it writes to remotes; items 5 and 6 can run at any time. The gate is the acceptance of §2.
