# HTBS Roadmap — how DEV1, DEV2 and ORX bring `HT-BETA` to HydrologicalTwinBetaSeries

*Created: 2026-11-27*

> **Closed — 2026-12-09, owner's decision.** The goal is reached: HTBS can pin ComplexGitSync, as the tag `ComplexGitSync-9.6.0`
> (`28a271e`, release root) through its pixi, no release branch. [FinalHTBSReady](20261209_FinalHTBSReady_DevPlanTicket.md) is
> archived with what it left to the owner (`shortTickets/htbs-owner-runs-left.md`). Pile 2 (DEV1's DataArchitecture and its three
> tickets) stays open and is on no roadmap now.

## Abstract — read this first

**What this document is.** The coordination plan between the people working towards one goal: a ComplexGitSync
`HT-BETA` that HydrologicalTwinBetaSeries (HTBS) can pin. It says who holds which ticket, who waits for whom, and
the few working rules that keep two developers on one branch from colliding. It holds no design. Each ticket holds
its own.

**Why it exists.** The owner does not develop the data class and DVC serving. A collaborator does (owner,
2026-11-27). Two developers working in parallel need one place that says where their work meets. The
`data-encrypt` line showed what happens without it: two lines released 8.10.x and 8.11.x for different work, and
the merge has to untangle it.

**What you will find.** §1 the roles. §2 how to read a ticket's name. §3 the tickets, in order, with what each
waits for. §4 the gates where ORX syncs the plan. §5 the files both developers touch. §6 the working rules.
§7 what is still open.

**Who it is for.** DEV1 and DEV2, and ORX, who keeps this file true.

**What you need to do with it.** Find your role's lane in §3. Start the first ticket whose *Waits for* column is
satisfied. Follow §6 at every commit.

```mermaid
graph LR
    subgraph DEV2["DEV2 — mandatory, non-data"]
        C["1-1 CheckoutBareTip"] --> M["1-2 MergeDataEncrypt"] --> N["1-3 NestedInstall"]
        N --> D["1-3 SharedMainBranch<br/>main shared, else P_D<br/>(9.0.0)"]
        D --> O["1-4 MergeIntoOpenLine<br/>refusal names branch create"]
        O --> T["1-5 PinToolVersion<br/>release branch, tag refused"]
        T --> B["1-5 PairGateOwnerBypass<br/>owner commit, gate says why,<br/>merge --into private, push count,<br/>branch drift refused, branch adopt"]
        B --> U["1-5 HumanOverride<br/>commit --human [REASON]"]
        U --> CI["1-3 CommitIntegrity<br/>commit refuses a stray<br/>nested repository"]
        CI --> TP["1-4 TagPin<br/>tags, a .gts with no branch<br/>for a tagged dependency"]
        TP --> MR["1-4 MerkleRelease<br/>release tag linked to<br/>the MerkleRoot, pin checked"]
        MR --> SF["1-5 SharedMainFollowUps<br/>install report, tutorials"]
    end
    subgraph DEV1["DEV1 — data class and its coupling"]
        V["1-4 DvcBackend<br/>Part A: A1 to A4<br/>Part B: S1 to S5"] --> R["1-5 DataRoundTrip"]
    end
    M -->|"G2: git-crypt on HT-BETA"| V
    T -->|"G5"| H["1-6 HtbsReady (ORX)<br/>archived, dropped"]
    B -->|"G8"| H
    U -->|"G9"| H
    TP -->|"G10"| H
    SF -->|"G11"| H
    MR -->|"G12"| H
    R --> H
    H -->|"superseded<br/>2026-12-08"| F["1-7 FinalHTBSReady (ORX)<br/>archived 2026-12-09"]
    F -->|"G4"| P["HTBS pins ComplexGitSync<br/>on its release branch"]

    classDef done fill:#2E7D32,color:#fff,stroke:#111,stroke-width:2px;
    classDef ready fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    classDef waiting fill:#E0E0E0,color:#222,stroke:#777,stroke-width:1px;
    class C,M,N,V,R,D,O,T,B done;
    class U done;
    class CI,TP,MR,SF done;
    class H done;
    class F done;
    class P done;
```

**Colors.** Green: archived. Blue: ready, every ticket it waits for is archived, so someone can start it now.
Grey: waiting. Whoever archives a roadmap ticket recolors its node and updates the *Status* column of §3 in the same
change (TICKETLIFECYCLE §8). *As of 2026-12-03: CheckoutBareTip, MergeDataEncrypt, NestedInstall, DvcBackend and
DataRoundTrip (cgitsync 8.18.1) are archived, and so is SharedMainBranch (cgitsync 9.0.0, DEV2, added the same day from the
owner's request main-is-shared: `main` is shared and never prefixed). MergeIntoOpenLine (short ticket SharedMainLine, from
CaWaQS) is archived too (cgitsync 9.0.1), and so is PinToolVersion (short ticket pin-tool-version, cgitsync 9.0.2: release branch
`HT-BETA-v9.0.2`, protected, and the immutable pre-release `ComplexGitSync-9.0.2`). HTBS can pin `HT-BETA-v9.0.2`. PairGateOwnerBypass (DEV2, added 2026-12-02 from CaWaQS's hand merge, with the short tickets PairGateOwnerBypass and TreeBranchDrift) is archived too (cgitsync 9.1.0, MINOR by the owner's exception: gate G8 reached). HumanOverride (DEV2, added 2026-12-03 from the owner's short ticket human-override: `--owner-override` becomes `commit --human [REASON]`) is placed before HtbsReady by the owner, so HumanOverride is archived too (cgitsync 9.2.0, MINOR by a second owner exception: gate G9 reached). HtbsReady's first run of its checks on HTBS's real `.cgs` (2026-12-03) found `checkout` failing on the CaWaQS libraries; the owner answered with tags, not branches, and moved **TagPin** and **SharedMainFollowUps** (DEV2) from pile 2 to pile 1, before HtbsReady (gates G10 and G11). On 2026-12-04 the owner placed **CommitIntegrity** (DEV2, from the short ticket tree-integrity-ci, after the lanes of 9.1.0 and 9.2.0 left seven gitlinks on `HT-BETA`) before TagPin, with no gate for HtbsReady: CommitIntegrity is archived (cgitsync 9.3.0, MINOR), so **TagPin is archived too (9.4.0, MINOR by a third owner exception: gate G10 reached), so SharedMainFollowUps was the one ticket ready**. On 2026-12-05 the owner placed **MerkleRelease** (DEV2, rank 1-4, from the short ticket merkle-release-tag, closing merkleroot-pin) first, before SharedMainFollowUps and HtbsReady (gate G12), **and MerkleRelease is archived too (cgitsync 9.5.0, MINOR by a fourth owner exception: gate G12 reached). SharedMainFollowUps is archived as well (cgitsync 9.5.1, PATCH: gate G11 reached), so HtbsReady, the last ticket, is now ready**: a release tag `<project>-M.m.p` carries the project's MerkleRoot and a pin is checked against it. CaWaQS's Merge4XIntoMain roadmap can move its `cgs` pin (a dependency ticket for it was transferred to its shortTickets on 2026-12-02). StrictDerivedBranch, briefly in SharedMainBranch's place, is dropped. On 2026-12-08 the owner closed **HtbsReady** (1-6, archived with the `Dropped` banner after three read-only runs, §1.5 and §1.6 there) and opened **FinalHTBSReady** (1-7, ORX) with only what remains: HTBS's own `.cgs`, the release branch, the checks that write to remotes, DEV1's three records and the bookkeeping. A color counts tickets, not decisions or checks.*

---

## 1. The roles

| Role | Holds | Who |
|---|---|---|
| **ORX** | The sync of the DevPlanTickets towards the goal: ticket reviews, ranks, this roadmap, the gates of §4, archiving, the final check (HtbsReady), and the answers to decisions that change a shared rule (§6) | the owner |
| **DEV1** | The data class and its coupling in ComplexGitSync: everything under DataArchitecture | the collaborator |
| **DEV2** | The other mandatory work for HTBS: branch derivation (and its rule: `main` shared, every other line `<project>_<D>`), the `data-encrypt` merge, nested installs, the pin of the tool's version | — |

A role is a lane, not a person. One person can hold two, but each ticket names one.

## 2. How to read a ticket's name

```
openTickets/<branch>_<priority>-<rank>_<ROLE>_<Name>_DevPlanTicket.md
            HT-BETA_1-4_DEV1_DvcBackend_DevPlanTicket.md
```

- `<branch>`, `<priority>` and `<rank>` are TICKETLIFECYCLE §2's: where the work lands, now or stand-by, and the
  position in the pile.
- `<ROLE>` is `ORX`, `DEV1` or `DEV2`. It is TICKETLIFECYCLE §2.4, only for tickets on a roadmap. A ticket without one is on no roadmap.
- **Reading order:** within a role, the rank is the order of work. Between roles, the rank says nothing about
  waiting. The *Waits for* column of §3 does.
- When a ticket is archived, the role goes with the branch and the rank:
  `archive/YYYYMMDD_<Name>_DevPlanTicket.md`.

## 3. The tickets, and who waits for whom

| Ticket | Role | Status | Waits for | Unblocks | Serves HTBS step |
|---|---|---|---|---|---|
| [CheckoutBareTip](20261127_CheckoutBareTip_DevPlanTicket.md) | DEV2 | done | — (**archived 2026-11-27, cgitsync 8.15.1: gate G1 reached**) | MergeDataEncrypt | every space (stable derived branches) |
| [MergeDataEncrypt](20261127_MergeDataEncrypt_DevPlanTicket.md) | DEV2 | done | CheckoutBareTip (**archived and committed 2026-11-27, cgitsync 8.16.0: gate G2 reached**) | NestedInstall; DvcBackend S3 and S2's locked hint (G2) | the gate space (encrypted server addresses) |
| [NestedInstall](20261127_NestedInstall_DevPlanTicket.md) | DEV2 | done | MergeDataEncrypt (both edit `orchestre/installer.py`) | HtbsReady | P1, C1, D3 |
| [DvcBackend](20261201_DvcBackend_DevPlanTicket.md) | DEV1 | done | — (**archived 2026-12-01, cgitsync 8.17.1: gate G3 reached**) | DataRoundTrip | G, C1, gate |
| [DataRoundTrip](20261201_DataRoundTrip_DevPlanTicket.md) | DEV1 | done | DvcBackend (**archived 2026-12-01, cgitsync 8.18.1**) | HtbsReady | G, C1, E1 |
| [SharedMainBranch](20261202_SharedMainBranch_DevPlanTicket.md) | DEV2 | done | — (**added and archived 2026-12-02, cgitsync 9.0.0: gate G6 reached**; the owner's request main-is-shared; replaces StrictDerivedBranch, dropped) | MergeIntoOpenLine; CaWaQS's MainMergeReadiness (external) | every space: `main` shared by every project, so HTBS pins a release whose rule no longer changes (9.0.0) |
| [MergeIntoOpenLine](20261202_MergeIntoOpenLine_DevPlanTicket.md) | DEV2 | done | SharedMainBranch, archived (**archived 2026-12-02, cgitsync 9.0.1: gate G7 reached**; **added 2026-12-02** from CaWaQS's short ticket SharedMainLine) | PinToolVersion; CaWaQS's merge (external) | none for HTBS. CaWaQS's merge into `main` is opened by one command |
| [PinToolVersion](20261202_PinToolVersion_DevPlanTicket.md) | DEV2 | done | MergeIntoOpenLine, archived (**archived 2026-12-02, cgitsync 9.0.2: gate G5 reached**; release branch `HT-BETA-v9.0.2`, release `ComplexGitSync-9.0.2`; lane order; NestedInstall, archived (P3 extends its user-guide passage). **Added 2026-12-02** from the short ticket pin-tool-version | HtbsReady (G5) | P1, C1: HTBS pins the tool on a protected release branch |
| [PairGateOwnerBypass](20261203_PairGateOwnerBypass_DevPlanTicket.md) | DEV2 | done | (**archived 2026-12-03, cgitsync 9.1.0, MINOR by the owner's exception: gate G8 reached**) PinToolVersion, archived. **Added 2026-12-02** from the short tickets PairGateOwnerBypass and TreeBranchDrift (CaWaQS's hand merge into `main`); changes the `.gts` schema to 1.2 | HtbsReady (G8, reached) | every space: `push --all` reports only what it pushed, a tree whose branches drifted is refused and taken back by `branch adopt`, the owner can commit past the pair gate |
| [HumanOverride](20261203_HumanOverride_DevPlanTicket.md) | DEV2 | done | (**archived 2026-12-03, cgitsync 9.2.0: gate G9 reached**) PairGateOwnerBypass, archived. **Added 2026-12-03** from the owner's short ticket human-override, placed before HtbsReady by the owner | HtbsReady (G9) | every space: a person commits past the pair gate with `--human`, met in the first tutorials |
| [HT-BETA_1-3 CommitIntegrity](20261204_CommitIntegrity_DevPlanTicket.md) | DEV2 | done | HumanOverride, archived (**archived 2026-12-04, cgitsync 9.3.0, MINOR**). **Added 2026-12-04** from the short ticket tree-integrity-ci, placed before TagPin by the owner, no gate for HtbsReady | TagPin | every space: no worker working copy, and no stray repository, ever enters a commit, `--human` included |
| [HT-BETA_1-4 TagPin](20261204_TagPin_DevPlanTicket.md) | DEV2 | done | HumanOverride, archived, and CommitIntegrity, archived (**TagPin archived 2026-12-04, cgitsync 9.4.0, MINOR by a third owner exception: gate G10 reached**; both edit `tree/operations/push.py`, owner 2026-12-04). **Moved from pile 2 on 2026-12-03** (owner: tags, not branches), with T6, a `.gts` that records a tagged dependency by tag and commit | SharedMainFollowUps; HtbsReady (G10) | every space: HTBS pins its read-only dependencies (CaWaQS) by tag, and `checkout` never derives a branch for them |
| [HT-BETA_1-4 MerkleRelease](20261205_MerkleRelease_DevPlanTicket.md) | DEV2 | done | TagPin, archived (**archived 2026-12-05, cgitsync 9.5.0, MINOR by a fourth owner exception: gate G12 reached**). Placed first by the owner, rank 1-4. **Added 2026-12-05** from the owner's short ticket merkle-release-tag, as an update of TagPin (9.4.0); it closes merkleroot-pin | SharedMainFollowUps; HtbsReady (G12) | every space: a release `<project>-M.m.p` is linked to its MerkleRoot, and HTBS's `cawaqs` pin is checked against it |
| [HT-BETA_1-5 SharedMainFollowUps](20261205_SharedMainFollowUps_DevPlanTicket.md) | DEV2 | done | TagPin (**9.4.0**) and MerkleRelease (**9.5.0**), both archived (**archived 2026-12-05, cgitsync 9.5.1, PATCH: gate G11 reached**). **Moved from pile 2 on 2026-12-03** | HtbsReady (G11) | the install report and the tutorials, a pinned dependency included |
| [HT-BETA_1-6 HtbsReady](20261208_HtbsReady_DevPlanTicket.md) | ORX | done | (**archived 2026-12-08, dropped by the owner, superseded by FinalHTBSReady**) the five above (G4), PinToolVersion (G5), PairGateOwnerBypass (G8), HumanOverride (G9), TagPin (G10), MerkleRelease (G12) and SharedMainFollowUps (G11). Three read-only runs on tool 9.5.1 passed (its §1.5, §1.6) | FinalHTBSReady | all |
| [HT-BETA_1-7 FinalHTBSReady](20261209_FinalHTBSReady_DevPlanTicket.md) | ORX | done | HtbsReady, archived. **Added 2026-12-08** by the owner: only what remains, the owner-run checks that write to remotes, HTBS's `.cgs` typing the tag, the tool pinned by the tag `ComplexGitSync-9.6.0` through HTBS's pixi, no release branch (2026-12-09, see §1.8 there; HTBS's own plan HtbsPixiRebalance runs first), the CaWaQS tag `cawaqs-4.4.3` (item 3 run on a scratch copy with 4.4.2, tool 9.6.0, `errors=0`, see §1.7 there), DEV1's three records, the HTAS dependency tickets | HTBS's pin | all |

**After the goal (pile 2, not needed by HTBS):** DEV1's DataWorkspace, DataPublication, DataAcceptance, under
[DataArchitecture](../openTickets/HT-BETA_2-6_DEV1_DataArchitecture_DevPlanTicket.md). DEV2's TagPin and SharedMainFollowUps
were here until 2026-12-03, when the owner moved them to pile 1, before HtbsReady. **Done before this roadmap:**
[DataSchema](20261125_DataSchema_DevPlanTicket.md) (8.14.1) and
[DataBackendContract](20261125_DataBackendContract_DevPlanTicket.md) (8.14.2), both archived on
2026-11-30. What is left to check about their records is in HtbsReady §1.1.

**The two lanes were planned to run side by side.** DEV2's first three tickets touched no data file and are
archived. SharedMainBranch, MergeIntoOpenLine and PinToolVersion, DEV2's fourth to sixth, touch no data file either
(`git_repo/git_branch.py`, `tree/git_tree_branch.py`, `tree/operations/merge_target.py`, `tree/cgs_format.py`, the
user guide). No
DvcBackend step waits for DEV2 any more. What holds steps back now is their order and the decisions of §7.1.

## 4. The gates — where ORX syncs the plan

| Gate | When | ORX does |
|---|---|---|
| **G0** | This roadmap is accepted | DEV1 gets access (§7), the §7 points are settled (those of §7.1 are settled before the steps they block) |
| **G1** (reached 2026-11-27) | CheckoutBareTip archived | Confirm a fresh `checkout` of every branch is stable. DEV1 pulls |
| **G2** (reached 2026-11-27, 8.16.0) | MergeDataEncrypt archived | Tell DEV1 that no ticket holds S3 back any more (it needs SD1 and SD3). `data-encrypt` is closed (its D4) |
| **G3** (reached 2026-12-01, 8.17.1) | DvcBackend archived | DataRoundTrip may start |
| **G4** (reached 2026-12-01, 8.18.1) | NestedInstall and DataRoundTrip archived | HtbsReady may start once G5 is reached too |
| **G5** (reached 2026-12-02, 9.0.2) | PinToolVersion archived, its release branch pushed and protected | PairGateOwnerBypass may start (HtbsReady waits for G8 too) |
| **G7** (reached 2026-12-02, 9.0.1) | MergeIntoOpenLine archived | Start PinToolVersion. CaWaQS's MainMergeReadiness MR0 may move its `cgs` pin to this release |
| **G10** (reached 2026-12-04, 9.4.0) | TagPin archived (MINOR by a third owner exception) | MerkleRelease may start (owner, 2026-12-05; it was SharedMainFollowUps). HtbsReady §1.2 is run again with the CaWaQS libraries pinned by tag |
| **G12** (reached 2026-12-05, 9.5.0) | MerkleRelease archived (MINOR by a fourth owner exception) | SharedMainFollowUps may start. HtbsReady §1.2 will run with the `cawaqs` pin checked against its release root |
| **G11** (reached 2026-12-05, 9.5.1) | SharedMainFollowUps archived (PATCH) | Start HtbsReady (closed 2026-12-08 by FinalHTBSReady) |
| **G9** (reached 2026-12-03, 9.2.0) | HumanOverride archived (9.2.0, MINOR by the owner's exception) | Start CommitIntegrity, then TagPin (owner, 2026-12-04; it was HtbsReady until the owner moved TagPin and SharedMainFollowUps ahead). HTBS pins a release of 9.2.0 or later |
| **G8** (reached 2026-12-03, 9.1.0) | PairGateOwnerBypass archived | Start HumanOverride (it was HtbsReady until the owner placed HumanOverride first). HTBS pins a release of 9.1.0 or later, never mixed with `HT-BETA-v9.0.2` on one Operating Space (the `.gts` schema is 1.2) |
| **G6** (reached 2026-12-02, 9.0.0) | SharedMainBranch archived | MergeIntoOpenLine may start. CaWaQS's MainMergeReadiness MR0 may move its `cgs` pin once MergeIntoOpenLine is released too |

At each gate ORX re-ranks the piles, updates §3, and commits the change in `.dev` with one message.

## 5. Where the two lanes touch the same files

Most of the work is apart: DEV1 is in `git_repo/data_spec.py`, `tree/data_manager.py`, `tree/data_command.py`
and the new `dvc_backend.py`;
DEV2 in `git_repo/git_branch.py`, `tree/operations/branch.py` and `tree/discovery.py`. Four places are shared, and
whoever lands second adapts:

| File | DEV2 | DEV1 |
|---|---|---|
| `orchestre/installer.py`, end-of-install report | NestedInstall N1 (adopted clone), CheckoutBareTip's report block | DvcBackend S5, DataRoundTrip R3 (data line per repository) |
| `orchestre/reporting.py`, `status` columns | MergeDataEncrypt (`CRYPT`) | DataRoundTrip R1 (`DATA`) |
| `tree/operations/push.py` | MergeDataEncrypt (`EncryptionGuard`) | DvcBackend S3 (no address in clear), DataRoundTrip R2 (publish first, beside it) and R4 (`release freeze`, RD8) |
| `scripts/ceiling_baseline.json`, `CHANGELOG.md`, the version files | every release | every release |

The last row is the one that collides every time. That is what §6's commit rule is for.

## 6. Working rules on the shared `HT-BETA`

1. **One branch, `HT-BETA`, for both lanes** (owner, 2026-11-27). No developer branch. No later merge to redo.
2. **Pull right before you commit.** `cgitsync pull`, then lint, test and `status`, then commit. A release number
   is taken in commit order, so no number is ever used twice. If `pull` brings the other lane's release, re-run
   `bump-version` on top of it.
3. **Run the tool from `HT-BETA`.** `pixi run cgitsync` runs the root's working tree. Never run it with the root on
   another line (CheckoutBareTip §1).
4. **Each ticket follows the implement orders** of `CLAUDE.md`, in the session of whoever holds it: worker,
   orchestrator, one commit message for every repository the change touches, and no agent ever credited on a
   commit.
5. **Records must reach the shared memory.** After archiving a ticket, `cgitsync push --private` publishes the
   orchestrator's self-history record. Without it, ORX's `check-tickets` cannot see it, and the archive fails the
   gate on ORX's machine.
6. **Decisions.** The *Decisions for the owner* in a ticket are asked of the role that holds it. Any decision that
   changes a rule in `digest.md`, a stored format (`.gts`, State, ledger), the CLI grammar or the branch-naming
   contract is asked of ORX as well.
7. **A new need is a short ticket.** A developer who finds work the roadmap lacks writes it in `shortTickets/`.
   ORX turns it into a plan and updates §3. Only ORX edits this file, except that whoever archives a roadmap ticket
   recolors its node in the graph and sets its *Status* in §3, in the same change.

## 7. Open points for ORX at G0

- **DEV1's access:** write access to `ComplexGitSync` (`HT-BETA`), `DocComplexGitSync`, `.dev`, `.localSpec`
  (`ComplexGitSync_HT-BETA`), `.memory` and `.self-history`, and read access to `.claude` and the `.agent/.distant`
  repositories. All are private except the first two.
- **One memory branch, two workspaces.** Both developers' development trees file their memory on
  `ComplexGitSync_ComplexGitSync_HT-BETA`. Pushes to the memory are fast-forward only, so the second developer to
  push must pull first. ORX decides whether that is enough, or whether DEV1's workspace gets a memory of its own.
- **DEV1's test data:** a DVC remote for tests (a temporary filesystem remote suffices for every ticket) and, for
  HtbsReady only, access to the HTBS VPS by its SSH alias.

### 7.1 Decisions the data lane waits for (2026-11-30)

None is answered yet. The options and recommendations are in the tickets, not here. C1 to C7 are the points of
[DataArchitecture](../openTickets/HT-BETA_2-6_DEV1_DataArchitecture_DevPlanTicket.md) §7, which NF answers. They are
not the HTBS steps of §3's last column, which also has a C1.

| Decision | Who answers | Blocks |
|---|---|---|
| DvcBackend D1: where data processes start | DEV1, and ORX too if it changes the digest's one-`subprocess`-module rule | DvcBackend A1 |
| DvcBackend D4: where `DvcBackend` lives | DEV1 | DvcBackend A2 |
| DvcBackend D2: the DVC version pin | DEV1 | DvcBackend A3 |
| C6, with DvcBackend D7: `dvc-ssh` and the feature's name | NF, with DEV1 | DvcBackend A3, and the SSH test (DataAcceptance D4) |
| C2, with DvcBackend SD1, SD2, SD5 and D5: the server alias, and who writes the remote | NF, with DEV1 | DvcBackend S1 |
| DataArchitecture D6: the integrity schema when `data` gains a key | DEV1 and ORX (a stored format) | DvcBackend S1, DataWorkspace's `data.paths` |
| DvcBackend SD1 and SD3: the alias, and which files and patterns the address check covers | DEV1 (SD1 with NF, as part of C2) | DvcBackend S3 |
| DvcBackend D6: how a command checks a data remote | DEV1 | DvcBackend S2 and S5 |
| DvcBackend D3: what an unreachable remote does to an install | DEV1 | DvcBackend S5 |
| C1: extended commands, or `cgitsync data …` | NF | DataRoundTrip |
| DataRoundTrip RD1 to RD9, including the order of `release freeze` (RD8) | DEV1 | DataRoundTrip |
| C4: `data verify` and `data diff` | NF | No roadmap ticket. The POC's bit-for-bit check needs `data diff`, which no ticket carries |
| C3, C5, C7: the `htdata-1` contract, where the code lives, review and version | NF | No roadmap ticket |
