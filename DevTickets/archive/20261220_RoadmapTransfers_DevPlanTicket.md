# RoadmapTransfers — the nine requests TowardsHTBS (adminSys) sends to other Operating Spaces are transferred in the roadmap's order, its rows updated, and a ranked list says which must become a DevPlanTicket where

*Created: 2026-12-20*

*Branch: HT-BETA*

*From: owner, short ticket [adminSys-roadmap-updated](../archive/.closedUserTicket/20261220_adminSys-roadmap-updated.md)*

*Reads: adminSys's TowardsHTBS, `.dev` at `origin/adminSys_HT-BETA` `9f7d5ac` (adminSys-0.6.7, 2026-12-20):
its *Next up* section, §3 (the tickets per Operating Space), §6 (working rules), §7 point 1. Rules:
[MetaDevSpace.md](../../../.localSpec/MetaDevSpace.md) §1 (standing agreements), §2.1.6 (`transfer --commit`),
§3 (`merge request`), §4 (consent). `pixi run xos list` of 2026-12-20: 15 tickets waiting.*

*Decisions (owner, 2026-12-20): priority 1; scope: the roadmap's eight requests plus
`roadmap-numbering-and-view`; HTBS's two requests transferred now, not planned; `roadmap-form` left in adminSys.*

## Abstract — read this first

**The one-line version.** On 2026-12-20 adminSys's roadmap TowardsHTBS gained a *Next up* section, which
tells ORX to transfer the requests still waiting: `0-4` and `0-6` before the 2027-01-05 rehearsal, then
the six others. This plan does those transfers from MetaDevSpace, in that order, together with
`roadmap-numbering-and-view`, the request adminSys addressed to MetaDevSpace itself. It then updates the
roadmap's rows in adminSys's worktree and ends with a list, in the roadmap's priority order, of which
transferred ticket must become a DevPlanTicket, and in which Operating Space.

**What this document is.** The plan: what is transferred where, what the roadmap's update holds, the
expected final list, its lanes and waves, and the decisions left.

**Why it exists.** The owner wrote: "The roadmap was updated in adminSys. perform the ticket updates of
every dependency and report at the end which ones must be locally transformed into DevPlanTicket
following the priority list that is in the roadmap". Until they are transferred, nine requests wait in
adminSys's `dependencies/`, where no receiving Operating Space can see them, and §7 point 1 of the
roadmap stays open.

**Who it is for.** The owner, as ORX for this run. Then the receiving Operating Spaces, which will plan
what they receive.

**What you need to do with it.** Answer D1 and D2. Then run `implement HT-BETA_1-1_RoadmapTransfers`.

```mermaid
graph TD
    D["D1, D2 answered"] --> LT["LT · nine transfers, in the roadmap order<br/>xos transfer --apply --commit"]
    D --> LX["LX · xos list knows MetaDevSpace<br/>and .ticketing"]
    LT --> G1{{"G1 · nine closed in adminSys,<br/>nine received, xos list: 6 left"}}
    LX --> G1
    G1 --> LR["LR · TowardsHTBS rows, Next up,<br/>§7 point 1 settled, Log"]
    LR --> G2{{"G2 · roadmap cites the new names only"}}
    G2 --> R["Report · ranked list:<br/>which becomes a DevPlanTicket where"]

    classDef ready fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    classDef waiting fill:#E0E0E0,color:#222,stroke:#777,stroke-width:1px;
    class D ready;
    class LT,LX,G1,LR,G2,R waiting;
```

*State of 2026-12-20. Blue: can start now. Grey: waiting.*

---

## 1. What is transferred, in the roadmap's order

The order comes from *Next up* (ORX: "`0-4` and `0-6` before the 2027-01-05 rehearsal, then the six
others"), followed by §7 point 1's order. The new name is the file name without its `<step>-<rank>_`
prefix (`xos transfer` strips it).

| # | From adminSys `dependencies/` | To | Lands in | Line owner, standing agreement |
|---|---|---|---|---|
| 1 | `HydrologicalTwinBetaSeries/0-4_htbs-poc-on-htb1.md` | HTBS | `HydrologicalTwinBetaSeries_HT-BETA` `DevTickets/shortTickets/htbs-poc-on-htb1.md` | DEV1, **asked** |
| 2 | `ht-synthcase-1/0-6_synthcase-cawaqs-ht-beta.md` | ht-synthcase-1 (hosted) | MetaDevSpace `.dev` `DevTickets/hosted/ht-synthcase-1/shortTickets/synthcase-cawaqs-ht-beta.md` | DEV1, yes |
| 3 | `HydrologicalTwinBetaSeries/2-1_htbs-gated-release.md` | HTBS | `…/shortTickets/htbs-gated-release.md` | DEV1, **asked** |
| 4 | `cawaqs/0-7_cawaqs-readme-toolchain.md` | cawaqs | `cawaqs_HT-BETA` `…/shortTickets/cawaqs-readme-toolchain.md` | the owner, yes |
| 5 | `atCGS/2-2_htbs-on-atcgs.md` | atCGS (project `cgs`) | `cgs_HT-BETA` `…/shortTickets/htbs-on-atcgs.md` | the owner, yes |
| 6 | `ComplexGitSync/2-3_inclusion-proof-for-verify.md` | ComplexGitSync | `ComplexGitSync_HT-BETA` `…/shortTickets/inclusion-proof-for-verify.md` | the owner, yes |
| 7 | `sshKeyGen/1-4_genkey-secret-handling.md` | sshKeyGen | `sshKeyGen_HT-BETA` `…/shortTickets/genkey-secret-handling.md` | the owner, yes |
| 8 | `sshKeyGen/2-4_git-crypt-gpg.md` | sshKeyGen | `…/shortTickets/git-crypt-gpg.md` | the owner, yes |
| 9 | `MetaDevSpace/roadmap-numbering-and-view.md` | MetaDevSpace | MetaDevSpace `.dev` `DevTickets/shortTickets/roadmap-numbering-and-view.md` | the owner, yes |

Each transfer is one `pixi run xos transfer adminSys <TO> <NAME> --apply --commit -m "<message>"`
([MetaDevSpace.md](../../../.localSpec/MetaDevSpace.md) §2.1.6). It commits only its own two paths, with one
message whose head is the receiver's `<project>-<version>`, and it closes the original in adminSys's
`archive/.closedUserTicket/20261220_<name>.md` with the line saying where the ticket went. No transfer
plans anything: `merge request` step 2 is not run (owner, 2026-12-20), and the final list (§3) replaces it.
HTBS's two transfers need no consent from DEV1 (§4: consent is for the plan), but nothing is pushed to
HTBS's planning branch without the owner's word.

**Not carried:**
- `.ticketing/roadmap-form.md` stays in adminSys (owner, 2026-12-20). `.ticketing` is a shared pattern
  with no Operating Space, so the report reminds the owner to apply it there by hand, after which every
  project runs `update agent`.
- The five tickets outside the roadmap stay where they are: `sshKeyGen → atCGS` `sshkeygen-crypt-store`,
  `ComplexGitSync → HTAS` `htas-stray-gitlink`, and the three `cawaqs → ComplexGitSync` tickets. ComplexGitSync
  already closed two of the cawaqs three, `PairGateOwnerBypass` and `SharedMainLine`, on 2026-12-02. The report
  names those two as probably stale, to be closed in cawaqs.

## 2. The roadmap's update (adminSys worktree, owner as ORX)

These changes follow TowardsHTBS §6 (*A transferred dependency ticket*) and
[MetaDevSpace.md](../../../.localSpec/MetaDevSpace.md) §3 step 3. They are made in
`.xos/.dev/adminSys/DevTickets/Roadmap/`, which the owner's short ticket names:
- **§3:** each of rows 1 to 8 becomes Kind `short`. Its link points to the receiver's file name, and drops
  `../dependencies/` and the `<step>-<rank>_` prefix (§2 of the roadmap: one name per ticket). Its Status
  is unchanged.
- **Prose:** every citation of `0-4_…`, `0-6_…`, … in the gates (§4), in the shared files (§5), in the
  *Waits for* and *Unblocks* cells and in the graph's node labels becomes the new name.
- **Next up:** ORX's *Do now* loses the transfers. DEV2's line loses "requests, so ORX transfers them first".
- **§7 point 1** is settled: all eight are transferred. It moves to `TowardsHTBS_Log.md` §2 under the same
  number, dated 2026-12-20, and the Log §1 gets one history line.
- **No row for `roadmap-numbering-and-view`:** it is not on the roadmap.

## 3. The final list, expected (confirmed from the live roadmap at implementation)

The order is the roadmap's: the critical path to GD first, then step 0, step 1 and step 2, and within a
step, `ready` before `waiting`. Each one must become a DevPlanTicket in the Operating Space named, by
`write DevPlanTicket` said there, or from here by `merge request` step 2 where a standing agreement exists.

| Rank | Ticket (new name) | Plan written in | Role, status | Who says `write DevPlanTicket` |
|---|---|---|---|---|
| 1 | `synthcase-cawaqs-ht-beta` | MetaDevSpace, `hosted/ht-synthcase-1/` | DEV2, ready; feeds HT-BETA_1-3_DEV1_SynthcaseSplitTwin (GD) | the owner, here (DEV1's standing agreement) |
| 2 | `cawaqs-readme-toolchain` | cawaqs | DEV2, ready | the owner (cawaqs, or here) |
| 3 | `htbs-poc-on-htb1` | HTBS | DEV1, waiting (GD, G3) | DEV1, in HTBS |
| 4 | `genkey-secret-handling` | sshKeyGen | DEV4, ready (step 1) | the owner |
| 5 | `inclusion-proof-for-verify` | ComplexGitSync | DEV3, ready (step 2) | the owner |
| 6 | `git-crypt-gpg` | sshKeyGen | DEV4, ready (step 2) | the owner |
| 7 | `htbs-on-atcgs` | atCGS | DEV3, waiting (RolesClarification, `htbs-gated-release`, `inclusion-proof-for-verify`) | the owner |
| 8 | `htbs-gated-release` | HTBS | DEV1, waiting (G8, `htbs-on-atcgs`) | DEV1, in HTBS |
| — | `roadmap-numbering-and-view` | MetaDevSpace | not on the roadmap; MetaDevSpace's own, after rank 1 since it eases every later transfer | the owner, here |

## 4. Decisions for the owner

Ask these before the first edit (`implement` step 2).

| | Question | Recommended |
|---|---|---|
| **D1** | Who updates the roadmap's rows: this plan in adminSys's worktree (§2, the owner as ORX), or adminSys's own session afterwards? | **This plan.** TowardsHTBS §6 makes it part of the transfer, and `merge request` §3 step 3 does the same. |
| **D2** | Is the version at the head of each transfer message the receiver's current version, read by `xos` (no bump: no member is written), as §2.1.6 says? | **Yes.** A transfer changes only planning, and no product moves. |

## 5. Lanes

| Lane | Owns (no other lane touches these files) | Done when |
|---|---|---|
| **LT** transfers | the nine `xos transfer … --apply --commit` runs, in §1's order; in `.xos/.dev/adminSys/` the `dependencies/` and `archive/.closedUserTicket/` files they move; in each receiver's worktree and in MetaDevSpace's `.dev`, the `shortTickets/` file they write | the nine closed in adminSys; the nine received; `pixi run xos list` shows only the six tickets of §1 *Not carried*; nine commits, nothing pushed |
| **LX** list | `.agent/.local/.dev/scripts/xos.py` `cmd_list`, and one test in `.dev/tests/test_xos_commit.py`: `MetaDevSpace` (and `protoTw`) is a known target, and `.ticketing` is labelled "no Operating Space: applied by the owner, not transferred" instead of "unknown target" | `pixi run test-xos` passes; `xos list` prints neither label as unknown |
| **LR** roadmap | `.xos/.dev/adminSys/DevTickets/Roadmap/TowardsHTBS_Roadmap.md` and `TowardsHTBS_Log.md`, as §2 says | G2 |

**Why LT is one lane.** Each of the nine transfers writes adminSys's worktree, and so its git index, and
each commits there. Two lanes running transfers at once would race on that one index and on
`.closedUserTicket/`.

**Why LR waits.** It cites the names LT gives, and it commits in the same adminSys worktree. LX touches
neither and runs beside LT.

**The interface the lanes share:** the receiver's file names of §1, column *Lands in*. They are frozen by
this plan, so no orchestrator step is needed first.

**Waves and gates.**

| Wave | Lanes | Gate that closes it |
|---|---|---|
| W1 | LT, LX in parallel, without isolation | **G1:** `xos list` shows six tickets, none flagged unknown; each receiver's `shortTickets/` holds its file; `pixi run test-xos` passes; `xos status` names exactly the nine commits to push and LX's diff |
| W2 | LR | **G2:** `grep` of the old prefixes `0-4_`, `0-6_`, `0-7_`, `1-4_`, `2-1_`, `2-2_`, `2-3_`, `2-4_` in TowardsHTBS returns nothing; §7 point 1 is in the Log; `tree_integrity` is clean in each worktree touched |
| End | orchestrator | the record; MetaDevSpace's version call (LX changes `xos` output: patch); the messages; §3's list confirmed against the live roadmap, then reported |

## 6. Done when

- the nine requests are in their receivers' `shortTickets/` and closed in adminSys;
- TowardsHTBS cites only the new names, and §7 point 1 is settled in its Log;
- `xos list` shows the six tickets left, none flagged as an unknown target;
- the report gives §3's list, ranked, with who must say `write DevPlanTicket` where, plus the two stale
  cawaqs tickets and `roadmap-form`;
- nothing is pushed without the owner's word. The report gives the pushes: each receiver's planning
  branch, adminSys's, then MetaDevSpace's.

## 7. Commit messages (made only on the owner's word)

- **The nine transfers:** each one's message is given by `xos transfer --commit` as
  `<receiver>-<version> transfer ticket <name> from adminSys following roadmap TowardsHTBS`.
- **The roadmap, in adminSys:**

  ```
  adminSys-0.6.7 TowardsHTBS: the eight requests transferred from MetaDevSpace on 2026-12-20 are cited by their new names; open point 1 settled in the Log
  ```

- **MetaDevSpace, with LX and this ticket archived:**

  ```
  MetaDevSpace-0.5.1 RoadmapTransfers: nine requests of TowardsHTBS transferred in the roadmap order, a ranked list of the DevPlanTickets owed; xos list knows MetaDevSpace and .ticketing
  ```
