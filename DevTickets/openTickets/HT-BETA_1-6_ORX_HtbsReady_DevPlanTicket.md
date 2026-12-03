# HtbsReady — the gate that says `HT-BETA` is ready for HydrologicalTwinBetaSeries

*Created: 2026-11-27*

*Branch: HT-BETA*

> **Ticket update — 2026-12-03, ORX** (short ticket
> [human-override](../archive/.closedUserTicket/20261203_human-override.md)). This ticket also waits for
> [HumanOverride](../archive/20261203_HumanOverride_DevPlanTicket.md) (gate G9): HTBS pins a release whose commit flag is
> `--human`, not the `--owner-override` of 9.1.0. The checks are unchanged.

> **Ticket update — 2026-12-02, ORX** (short ticket
> [PairGateOwnerBypass](../archive/.closedUserTicket/20261202_PairGateOwnerBypass.md)). This ticket also waits for
> [PairGateOwnerBypass](../archive/20261203_PairGateOwnerBypass_DevPlanTicket.md) (gate G8): §1.2 runs `cgitsync push`,
> and a `push --all` that reports a push it did not make cannot be checked against. The checks are unchanged.

> **Ticket update — 2026-12-02, ORX** (short ticket
> [pin-tool-version](../archive/.closedUserTicket/20261202_pin-tool-version.md)). HTBS pins ComplexGitSync on a
> protected release branch, typed as `default_branch` on the tool's `private = true` entry, and its State records the
> exact commit. A `tag` on an entry is refused by name. That work is the DEV2 ticket
> [PinToolVersion](../archive/20261202_PinToolVersion_DevPlanTicket.md), and this ticket now waits for it too (gate G5).
> §1.2 gains the four pin checks, §1.3 names the release branch. Fixing `tag` is
> [TagPin](HT-BETA_2-10_DEV2_TagPin_DevPlanTicket.md), after the goal.

> **Ticket update — 2026-11-30, DEV1, with ORX's agreement.** DataSchema and DataBackendContract are archived, so
> §1.1 keeps only the check of their records. §1.2 names the decision its alias depends on, and says which test on
> another host it covers. The other checks, the rank and the role are unchanged.

> **From the owner, 2026-11-27** (short ticket [htbs-roadmap](../archive/.closedUserTicket/20261127_htbs-roadmap.md)):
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

**What you need to do with it.** Wait for gates G4, G5, G8 and G9 of the roadmap, then follow §1.

```mermaid
graph LR
    D2["DEV2: CheckoutBareTip,<br/>MergeDataEncrypt, NestedInstall,<br/>PinToolVersion, PairGateOwnerBypass,<br/>HumanOverride"] --> G["HtbsReady (ORX)<br/>YOU ARE HERE"]
    D1["DEV1: DvcBackend,<br/>DataRoundTrip"] --> G
    G --> P["HTBS pins ComplexGitSync<br/>on its release branch"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class G here;
```

---

## 1. Steps

1. **Bookkeeping, at any time before the end.**
   - [DataSchema](../archive/20261125_DataSchema_DevPlanTicket.md) and
     [DataBackendContract](../archive/20261125_DataBackendContract_DevPlanTicket.md) were archived on 2026-11-30.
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

## 2. Acceptance

- Every check of §1.2 passes and is written down, with the commands and their output, in the history ticket.
- The roadmap's table shows every ticket archived. `pixi run check-tickets` names all of them `ok`.
- `cgitsync status` shows `errors=0` on the release commit.

## 3. Decisions for the owner

- **O1. Does reaching HtbsReady also merge `HT-BETA` into `CGS-ALPHA`?** Recommended: no. That is a release
  decision of its own, after DataAcceptance's gate.
- **O2. Which machine is the "second machine" of §1.2?** Recommended: the VPS gate space, if it is installed by
  then. Otherwise a fresh user account on this machine.
