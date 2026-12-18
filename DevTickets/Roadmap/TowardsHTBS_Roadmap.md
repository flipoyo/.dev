# TowardsHTBS — a distributed twin in three steps: the pipeline proof, host administration, then HTBS gated by atCGS

*Created: 2026-12-13*

*Branch: HT-BETA*

> **Rewritten 2026-12-14 (owner, request
> [three-step-roadmap](../archive/.closedUserTicket/20261214_three-step-roadmap.md)).** The road is
> cut into three steps. Steps 0 and 1 run in parallel towards a proof of concept of a distributed
> twin in early January 2027. Step 2, HTBS gated by an operational atCGS, is for 2027.
> AsPackageFinal is dropped, and MachineLevels and FirstGate are split. A git-crypt repository must
> work in the proof of concept, with its keys kept by sshKeyGen. Dependency tickets are one per
> project and step.
>
> **Updated 2026-12-15 (owner, request
> [ht-synthcase](../archive/.closedUserTicket/20261215_ht-synthcase.md)).** Step 0 is reached in
> two stages:
> - **0a, the synthetic case ht-synthcase-1**, the first proof of concept before the twin of a real
>   basin. Its prototypes are branches of `gitlab.com:htas1/ht-synthcase-1`: the Operating Space
>   built, DVC data management, DVC on HTB1 (test 8), and HTAS on HTB1 serving cawaqsviz (test 9).
>   Most of the cycle already ran on HTB1. What is left is the final layout, the twin's own account,
>   and MOLO1.
> - **then HTBS**, from 0a's recipe.
>
> HTAS's branch `120-poc-server-mask` (`remote/`, an HTTP adapter) and cawaqsviz's
> `139-poc-server-mask` (a laptop client) carry the connection. Two dependency tickets are added:
> HTAS `htas-remote-merge` and ht-synthcase-1 `synthcase-poc-on-htb1`. Step 0 is re-ranked in the
> order of work: 0-1 HTAS, 0-2 cawaqsviz, 0-3 ht-synthcase-1, 0-4 HTBS. The DEV0 of the request is
> DEV1: no new role.
>
> **Updated 2026-12-15 (owner), after reading sshKeyGen 1.1.0 and 1.2.0.** genkey keeps each
> git-crypt key in a crypt store beside the UniversalKey, both in `~/.cgs/.ukey/`, and writes a
> server's `Host` block from `secrets/hosts.toml`. adminSys follows it inside HostTakeover, in a
> lane GK that comes first in wave A: the twin-host role makes `/home/<account>/.cgs/.ukey`
> instead of `/home/<account>/.ukey`, and the documents unlock `secrets/` with `genkey crypt-unlock`.
> Open point 12 becomes HostTakeover's D6. sshKeyGen re-ranked HostLevelKeys 1-2 and GitIdentities
> 1-3 there (open point 3).
>
> **Updated 2026-12-15 (owner).** `git-crypt-keys` is implemented in sshKeyGen: its dependency
> ticket is closed here (`archive/.closedUserTicket/20261215_git-crypt-keys.md`) and its row is `done`.
> htbs-poc-on-htb1 point 5 no longer waits; HostInventory may switch its unlock to genkey.
>
> **Updated 2026-12-14 (owner).** HtbsPixiRebalance ran in HTBS and is archived there (HTBS 0.3.0,
> `20261214_HtbsPixiRebalance_DevPlanTicket.md`): its row is `done` and htbs-poc-on-htb1 no longer
> waits for it.
>
> **Updated 2026-12-16 (owner, request
> [molo1-first-deployment](../archive/.closedUserTicket/20261216_molo1-first-deployment.md)).** HTB1
> must not be broken: it is partitioned, and DEV1 built a twin there. MOLO1 is free to break, so
> step 1 starts there. HostTakeover is split and archived:
> - **Molo1Takeover** (1-3, DEV2): lane GK, then MOLO1 surveyed (it was partitioned by hand),
>   administered and given its data plan. Its Gate A was G4, reached 2026-12-16; archived the same day.
>   Deploying ht-synthcase-1 on MOLO1 left it for the task `synthcase-readiness`.
> - **Htb1Takeover** (1-6, DEV2): HTB1 taken over after MOLO1, with DEV1's written agreement. Its
>   archiving is now G3.
> - **synthcase-molo1-cgs** (`1-1`, ht-synthcase-1): the first step-1 request to another project.
>
> Step 0 is unchanged. Its tickets still say G3 is HostTakeover's Gate A, and G3 now comes after
> MOLO1: open point 16, to discuss with DEV1.
>
> **Updated 2026-12-17 (owner), after sshKeyGen 1.3.0 and 1.3.1.** The request `host-memory-clean-up`
> is delivered there as `genkey local-memory-clean-up` (open point 11). sshKeyGen re-ranked its pile:
> HostLevelKeys 1-1, GitIdentities 1-2 (open point 3). Molo1Takeover is shown done in the graph.
>
> **Updated 2026-12-16 (DEV1).** htas-remote-merge is implemented in HTAS 1.3.0, on `HT-BETA`:
> - PR #121 merged `120-poc-server-mask`; PR #122 (`c27a1e7`) did the merge-time tasks: version
>   1.3.0, a pixi `server` environment started by `pixi run serve`, `[server] temp_directory` so
>   nothing is written under `OUTPUTS`, the three places and who may call the server in HTAS's
>   `docs/remote.md` (local access accepted for step 0);
> - test 9's request, replayed with `d68ef1a` and `c27a1e7` on a copy of release H1's outputs, gives
>   the same GeoPackage tables (only `provenance` and `gpkg_contents` carry times and paths), and
>   `c27a1e7` writes nothing under `OUTPUTS`. htas-remote-merge is closed
>   (`archive/.closedUserTicket/20261216_htas-remote-merge.md`), never transferred. Task 7.5 (one
>   reader or two for `htas-server.toml` and `htas.toml`) is left to DEV1 and `cli/`'s owner.
>
> cawaqsviz-to-htbs point 1 is in review: `139-poc-server-mask` pins HTAS at `c27a1e7` and tracks
> `HT-BETA`, merge request towards `main`. synthcase-poc-on-htb1 point 3 no longer waits. Both
> requests were worked before `transfer ticket` (open point 1). DEV1 is the second person (open
> point 15).
>
> **Updated 2026-12-18 (DEV1), at the owner's request: bring the roadmap up to date and remove the
> dependency tickets already handled.**
> - **cawaqsviz-to-htbs is done and closed**
>   (`archive/.closedUserTicket/20261218_cawaqsviz-to-htbs.md`), never transferred:
>   - merge request !102 merged `139-poc-server-mask` into cawaqsviz's `main` (`3fd819c`, version
>     004.15, 2026-12-16), HTAS pinned at `c27a1e7`;
>   - the rehearsal on HTB1 is ht-synthcase-1's test 10;
>   - the laptop steps are in cawaqsviz's notebooks README, *Case C*;
>   - its point 3 (the level a person needs) joins open point 14.
> - **synthcase-poc-on-htb1 stays open, mostly done.** Test 10 (branch `10-synthcase-poc-htb1`,
>   release `ht-synthcase-1-T10`, 2026-12-17) computed, stored and served the twin on HTB1. The
>   laptop is only a client: restore byte for byte, grades against H1, the same answer from HTAS
>   1.3.0. Points 2, 4, 6 and 7 are done, and so are point 3's serving and point 5 on the laptop.
>   Left: point 1 (G3), point 5 on MOLO1, and the `ext*` keys in the gis repository. The ticket now
>   names Htb1Takeover instead of HostTakeover (open point 16).
> - **HTB1 changed under DEV1** (open point 21): the server's `~/Programmes` is deleted. Test 9's
>   server and H1's store are gone from HTB1, and test 10 lives in `~/10.testcase_synthcase_poc_htb1`.
>
> The other dependency tickets are unchanged: no project has received them, and none is done.

## Abstract — read this first

**The one-line version.** The goal is unchanged: a first release of HydrologicalTwinBetaSeries
(HTBS) that runs on hosts administered by adminSys, in the atCGS ecosystem. The road to it has three
steps:
- **Step 0, the top priority.** The proof of concept on HTB1 (AlmaLinux), where DEV1 already runs
  HTAS. It comes first on the synthetic case ht-synthcase-1 (stage 0a), then on HTBS:
  - cawaqsviz reaches the twin from a laptop, through HTAS served over HTTP;
  - HTBS drives HTAS and cawaqs, and cgitsync records each state;
  - another machine recomposes the state;
  - each `.bin` is graded **premium twin**, **accepted twin** or **twin in progress**;
  - the twin's sensitive data sit in a git-crypt repository, whose key sshKeyGen keeps.
- **Step 1, in parallel.** adminSys administers MOLO1 (Debian) first, a host free to break, then
  HTB1 without breaking DEV1's work:
  - ORX, DEVX and USRX declared by hand;
  - ht-synthcase-1 deployed on MOLO1 from its branch `MOLO1`, as a check of the levels;
  - installs from `-dev-` `.cgs` only;
  - each piece of data in its place;
  - the addresses in a secrets repository encrypted by git-crypt and mounted at `secrets/`.
- **Step 2, in 2027.** atCGS operational: HTBS gated, roles read from atCGS, git-crypt in GPG mode,
  the DVC data encrypted on disk, verification, the release.

**What this document is.** The coordination plan of that goal (TICKETLIFECYCLE §8):
- the roles;
- the tickets of each project, with their state;
- the gates;
- the shared files;
- the working rules;
- the points still open.

It holds no design: each ticket holds its own.

**Why it exists.** The work crosses adminSys, HTAS, ht-synthcase-1, HTBS, cawaqsviz, sshKeyGen,
atCGS and ComplexGitSync, and two people. Cutting it into steps takes atCGS off the critical path of the January proof of
concept. Step 0 depends on HTAS, cawaqsviz, ht-synthcase-1, HTBS and sshKeyGen. Step 1 uses sshKeyGen as released:
the secrets repository was first unlocked by hand, and from Molo1Takeover's lane GK on, by
`genkey crypt-unlock` (sshKeyGen 1.1.0). **This roadmap lives only in
adminSys. It is the owner's compass**, and the only channel towards the other projects is
`DevTickets/dependencies/<project>/` (owner, 2026-12-13).

**Who it is for.** The owner, as ORX at each review and as DEV2, DEV3 and DEV4 before starting a
ticket. DEV1, through the dependency tickets once transferred.

**What you need to do with it.** Start only a `ready` ticket. This week:
- HostLevels, HostInventory and the first unlock of `adminSys-secrets` are done: `$HTB1` and
  `$MOLO1` reach their hosts. DEV2 starts Molo1Takeover with its lane GK (the `.ukey` place, the
  unlock by genkey, D6), then MOLO1. HTB1 waits for Htb1Takeover.
- git-crypt-keys is done in sshKeyGen, htas-remote-merge in HTAS 1.3.0, cawaqsviz-to-htbs in
  cawaqsviz 004.15 (all three closed here). The two other step-0 requests (ht-synthcase-1, HTBS)
  still wait for `transfer ticket` (open point 1).
- Stage 0a: test 10 did on HTB1 as it is all that does not wait for a gate. ht-synthcase-1 now
  waits for G4 (restore on MOLO1, possible now) and G3 (the final layout). Its gis keys are its
  own.

```mermaid
graph TD
    subgraph S0["Step 0: proof of concept on HTB1 (DEV1, DEV4, ORX)"]
        PR["HtbsPixiRebalance<br/>HTBS"]
        HM["htas-remote-merge<br/>HTAS 1.3.0"]
        D01["cawaqsviz-to-htbs<br/>cawaqsviz 004.15"]
        D02["git-crypt-keys<br/>sshKeyGen 1.1.0"]
        SC["0-3 synthcase-poc-on-htb1<br/>ht-synthcase-1, stage 0a<br/>test 10: all but G3, G4"]
        D03["0-4 htbs-poc-on-htb1<br/>HTBS"]
        PC["PocCheck<br/>ORX"]
    end
    subgraph S1["Step 1: HostAdmin (DEV2, ORX)"]
        HL["HostLevels<br/>DEV2"]
        HI["HostInventory<br/>DEV2"]
        SU["secrets-first-unlock<br/>DEV2, owner"]
        MT["Molo1Takeover<br/>DEV2"]
        SM["1-1 synthcase-molo1-cgs<br/>ht-synthcase-1, DEV2"]
        HB["Htb1Takeover<br/>DEV2"]
        HC["HostAdminCheck<br/>ORX"]
    end
    subgraph S2["Step 2: HTBS gated by atCGS, 2027"]
        RC["RolesClarification<br/>atCGS, DEV3"]
        OIM["omniscience-identities-main<br/>atCGS, DEV3"]
        IP["2-3 inclusion-proof-for-verify<br/>ComplexGitSync, DEV3"]
        HLK["HostLevelKeys<br/>sshKeyGen, DEV4"]
        GPG["2-4 git-crypt-gpg<br/>sshKeyGen, DEV4"]
        GL["GateLevels<br/>DEV2"]
        HR["2-1 htbs-gated-release<br/>HTBS, DEV1"]
        AT["2-2 htbs-on-atcgs<br/>atCGS, DEV3"]
        CK["TowardsHtbsCheck<br/>ORX"]
    end

    HL -->|"G1: data places frozen"| D03
    HM --> D01
    HM --> SC
    HM --> D03
    MT -->|"G4"| SC
    HB -->|"G3"| SC
    SC -->|"the recipe"| D03
    SC --> PC
    PR --> D03
    D02 --> D03
    D02 -->|"lane GK: .cgs/.ukey,<br/>genkey crypt-unlock"| MT
    HL -->|"G2"| MT
    HI --> SU
    SU -->|"$HTB1, $MOLO1"| MT
    MT -->|"G4: account and places"| RDY["synthcase-readiness<br/>to allocate"]
    RDY --> SM
    MT --> HB
    HB -->|"G3: HTB1 administered"| D03
    MT -->|"G4: MOLO1 administered"| D03
    D01 --> PC
    D03 --> PC
    HB --> HC
    HC -->|"G6"| GL
    RC -->|"G7: atCGS 2.1.0"| GL
    RC -->|"G7"| HLK
    OIM --> GL
    HLK --> GL
    GL -->|"G8"| HR
    PC -.->|"G5"| HR
    HR --> AT
    RC --> AT
    AT -->|"G9, G10"| HR
    IP --> AT
    GPG --> CK
    HR --> CK

    classDef done fill:#2E7D32,color:#fff,stroke:#111,stroke-width:2px;
    classDef ready fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    classDef waiting fill:#E0E0E0,color:#222,stroke:#777,stroke-width:1px;
    class PR,HL,HI,SU,D02,HM,MT,D01 done;
    class RC,OIM,IP,GPG ready;
    class SC,D03,PC,SM,HB,HC,HLK,GL,HR,AT,CK waiting;
```

*State of 2026-12-18. Green: done (archived). Blue: ready (all it waits for is
archived). Grey: waiting. HtbsPixiRebalance (archived in HTBS), HostLevels (adminSys 0.4.0), HostInventory (adminSys
0.5.0), secrets-first-unlock, git-crypt-keys (sshKeyGen 1.1.0), htas-remote-merge (HTAS 1.3.0), Molo1Takeover
(adminSys 0.6.4) and cawaqsviz-to-htbs (cawaqsviz 004.15) are done; atCGS's DevSpecConformity, which RolesClarification
waited for, was archived in atCGS on 2026-12-13. synthcase-poc-on-htb1 is grey for G3 (its point 1);
its point 5 on MOLO1 is free since G4, and test 10 did the rest but the gis keys. `0-N`, `1-N`, `2-N`: a dependency ticket of adminSys,
not yet transferred, with its step and its rank. HTBS's and atCGS's step-2 requests depend on each
other point by point, hence the edges both ways.*

---

## 1. The roles

A role is a lane of work, not a person. Each ticket names one.

| Role | Holds | Held by |
|---|---|---|
| **ORX** | The sync of the plans towards the goal: this roadmap, ticket reviews and ranks, the gates G1 to G10, archiving, and the three checks: PocCheck, HostAdminCheck, TowardsHtbsCheck | the owner |
| **DEV1** | The twins and their tools in step 0: HTAS (its HTTP server, `htas-remote-merge`), cawaqsviz, ht-synthcase-1 (stage 0a) and HTBS. Then HTBS's part of step 2. The short ticket `ht-synthcase` calls it DEV0 | a second person, not the owner, who deployed HTAS and ht-synthcase-1 on HTB1 (open point 15) |
| **DEV2** | adminSys: host levels, the secrets repository and inventory, the takeover of MOLO1, then HTB1, and ht-synthcase-1's branch `MOLO1` (step 1), then GateLevels (step 2) | the owner |
| **DEV3** | atCGS, and the ComplexGitSync work the road needs (step 2) | the owner |
| **DEV4** | sshKeyGen: the git-crypt keys (step 0), then GPG mode and the keys per (host, level) (step 2) | the owner |

ORX, DEV1 and DEV2 are also the names of the accounts of the proof of concept on HTB1. ORX and
DEV1 exist; DEV2 is made by HostLevels's declaration (its D5).

## 2. How to read a ticket's name

- **An adminSys ticket of this roadmap** is named `HT-BETA_<priority>-<rank>_<ROLE>_<Name>_DevPlanTicket.md`
  (TICKETLIFECYCLE §2.4). The priority is `1` for steps 0 and 1, `2` for step 2 (stand-by until
  2027). Within one role, the rank is the order of work.
- **A dependency ticket** is `DevTickets/dependencies/<project>/<step>-<rank>_<name>.md` here,
  until `transfer ticket` moves it into that project's `shortTickets/`.
  - **One ticket per project and step**, holding in numbered points all that the project must do in
    that step (owner, 2026-12-14).
  - `<step>` is 0, 1 or 2; `<rank>` is its order within that step, across every project.
  - `1-<rank>` is kept for work another project must do for step 1 alone. Two exist:
    ht-synthcase-1's `synthcase-molo1-cgs` and sshKeyGen's `genkey-secret-handling` (both
    2026-12-16). What step 1 needs from sshKeyGen to run is in its step-0 request; the second only
    records what the first unlock of `secrets/` showed, and nothing waits for it.
  - Like a rank, the prefix is a position, so prose cites the ticket by its `<name>`. From its
    transfer on, its row cites the name it gets there.
- **A ticket of another project** keeps its own name and is never renamed from here: its role
  exists only in this roadmap.

## 3. The tickets

### Step 0 — the proof of concept on HTB1 (top priority, early January 2027)

| Ticket | Project | Role | Status | Waits for | Unblocks | What the goal needs from it |
|---|---|---|---|---|---|---|
| HtbsPixiRebalance | HTBS | DEV1 | done (archived in HTBS, 2026-12-14) | — | htbs-poc-on-htb1, point 1 (both edit HTBS's `.cgs`): now free | a clean HTBS install: HTAS and cgitsync from pixi at pinned versions, cawaqs at `cawaqs-4.4.3`, 28 repositories (HTBS 0.3.0) |
| [htas-remote-merge](../archive/.closedUserTicket/20261216_htas-remote-merge.md) | HTAS | DEV1 | done (HTAS 1.3.0, PRs #121 and #122, `c27a1e7` on `HT-BETA`; closed here 2026-12-16, never transferred; task 7.5 left to `cli/`'s owner) | — | cawaqsviz-to-htbs point 1 (free); synthcase-poc-on-htb1 point 3 (free); PocCheck | 1 `120-poc-server-mask` merged into `HT-BETA` at 1.3.0; 2 FastAPI and uvicorn in pixi; 3 `temp_directory`, nothing written in `OUTPUTS`; 4 the server's files in the three places; 5 who may call `127.0.0.1:8000` |
| [cawaqsviz-to-htbs](../archive/.closedUserTicket/20261218_cawaqsviz-to-htbs.md) | cawaqsviz | DEV1 | done (merge request !102 into `main`, `3fd819c`, version 004.15, 2026-12-16; rehearsal on HTB1 in ht-synthcase-1's test 10; closed here 2026-12-18, never transferred) | — | PocCheck | 1 `139-poc-server-mask` merged, HTAS pinned at `c27a1e7`; 2 the rehearsal on HTB1, same data tables as a local HTAS; 3 the level a person needs: moved to open point 14; 4 the laptop steps, notebooks README *Case C* |
| [git-crypt-keys](../archive/.closedUserTicket/20261215_git-crypt-keys.md) | sshKeyGen | DEV4 | done (sshKeyGen 1.1.0 GitCryptKeys, closed here 2026-12-15, never transferred) | — | htbs-poc-on-htb1 point 5 (free); HostTakeover's lane GK | the git-crypt keys in the UniversalKey (symmetric for now), `genkey crypt-unlock`, a host's address read from `secrets/hosts.toml`; the order HostLevelKeys before GitIdentities may be revisited |
| [0-3 synthcase-poc-on-htb1](../dependencies/ht-synthcase-1/0-3_synthcase-poc-on-htb1.md) (stage 0a) | ht-synthcase-1 | DEV1 | waiting; test 10 done (2026-12-17, release `ht-synthcase-1-T10`): points 2, 4, 6, 7, point 3 served from HTAS 1.3.0, point 5 on the laptop | transfer. Point 1: G3. Point 5 on MOLO1: free (G4 reached). Point 3's gis keys: the owners of `testcase-coupled-data-gis` | htbs-poc-on-htb1 (its recipe); PocCheck §1 line 0 | tests 8 to 10 ran the cycle on HTB1 from DEV1's home. What is left: 1 the final layout and the twin's account (`/data/twin/<account>` for the store); 3 the `ext*` keys in the gis repository; 5 T10, then a release made in the final layout, restored on MOLO1 |
| [0-4 htbs-poc-on-htb1](../dependencies/HydrologicalTwinBetaSeries/0-4_htbs-poc-on-htb1.md) | HTBS | DEV1 | waiting | transfer. Point 1: G1 (reached). Points 2 and 4: may start now, run of record at G3. Point 3: G4 for MOLO1. Point 5: free (git-crypt-keys done) | PocCheck | 1 the `.cgs` in the layout; 2 `pixi run htas` / `htas-dev` then `pixi run cgitsync`; 3 recomposed on a laptop and MOLO1; 4 the grade of each `.bin`; 5 sensitive data in a git-crypt repository |
| [PocCheck](../openTickets/HT-BETA_1-4_ORX_PocCheck_DevPlanTicket.md) | adminSys | ORX | waiting | the step-0 requests reported done (HTAS and cawaqsviz are; ht-synthcase-1 and HTBS are not); G3 | G5 | the check of step 0, stage 0a as its line 0 |

### Step 1 — HostAdmin (in parallel with step 0)

| Ticket | Project | Role | Status | Waits for | Unblocks | What the goal needs from it |
|---|---|---|---|---|---|---|
| [HostLevels](../archive/20261214_HostLevels_DevPlanTicket.md) | adminSys | DEV2 | done (archived, adminSys 0.4.0, 2026-12-14) | — | G1 (its F0): htbs-poc-on-htb1 point 1; G2: Molo1Takeover | ORX, DEVX, USRX per twin, declared by hand; `/var`, `/data`, `/home/<login>/twin` |
| [HostInventory](../archive/20261214_HostInventory_DevPlanTicket.md) | adminSys | DEV2 | done (archived, adminSys 0.5.0, 2026-12-14; adminSys-secrets created by the owner the same day) | — (unlocked by hand; the switch to genkey is Molo1Takeover's lane GK) | Molo1Takeover | the secrets repository, git-crypt, mounted at `secrets/`; HTB1 and MOLO1 in it, reached as `$HTB1`, `$MOLO1` |
| [secrets-first-unlock](../archive/.closedUserTicket/20261214_secrets-first-unlock.md) (short ticket) | adminSys | DEV2 | done (closed 2026-12-14) | — | Molo1Takeover | HTB1 and MOLO1 in `adminSys-secrets`, encrypted on the remote; the mount unlocked; `$HTB1` and `$MOLO1` reach their hosts by key; proved HostInventory's rows 1 and 3 |
| [HostTakeover](../archive/20261216_HostTakeover_DevPlanTicket.md) | adminSys | DEV2 | split (archived 2026-12-16, never implemented) | — | Molo1Takeover, Htb1Takeover | replaced by them: HTB1 must not be broken, MOLO1 goes first |
| [Molo1Takeover](../archive/20261216_Molo1Takeover_DevPlanTicket.md) | adminSys | DEV2 | done (archived 2026-12-16, adminSys 0.6.4; G4 reached 2026-12-16; its last finding fixed in 0.6.5 and the proof written in 0.6.6) | — | G4: the MOLO1 points of step 0; Htb1Takeover (its section *Proved on MOLO1*); HostAdminCheck | lane GK (the `.cgs/.ukey` place, the unlock by genkey, `ssh molo1`), MOLO1 surveyed and administered, then applied three times on three versions (56 changes, then 0, then 0), the data plan `docs/06`, the levels tested with locked test logins; `fail2ban-nftables` fixed in 0.6.5; the `/bin/sh` shell of the test logins accepted |
| [synthcase-readiness](../shortTickets/synthcase-readiness.md) (a task of this roadmap, short ticket, **to allocate**: no role yet, the owner suggested DEV1) | ht-synthcase-1 | to allocate | waiting | the allocation by the owner; G4 (reached) | 1-1 synthcase-molo1-cgs: its transfer | owner, 2026-12-16: ht-synthcase-1 is not ready to receive a ticket; make it able to, then transfer synthcase-molo1-cgs; with it the adminSys half of the former lane C1 (`docs/06` worked example, `TUTOS` *Step 6* on a real twin, `genkey where` as the twin's account) |
| [1-1 synthcase-molo1-cgs](../dependencies/ht-synthcase-1/1-1_synthcase-molo1-cgs.md) | ht-synthcase-1 | DEV2 | waiting | synthcase-readiness, then transfer (Molo1Takeover's D3 and D5 answered 2026-12-16). Points 1 to 3: may start after transfer. Points 4, 5: G4 (reached) | nothing of step 1 (Molo1Takeover is archived without it) | a branch `MOLO1` whose `.cgs` deploys the twin on MOLO1 as its account, in the three places; release H1 restored byte for byte; test 9's answer in the USRX's place if HTAS can run there |
| [1-4 genkey-secret-handling](../dependencies/sshKeyGen/1-4_genkey-secret-handling.md) | sshKeyGen | DEV4 | ready | transfer | — (nothing waits for it) | found while unlocking `secrets/` with genkey (2026-12-16): 1 no key file on disk, wallet-connect; 2 no master password through the clipboard; 3 relock by default, `--remain`; 4 moved to `host-memory-clean-up`, outside this roadmap; 5 `bck-up create` and `load`, one sealed archive `<pseudo>.ukey`; 6 a help to move between identities |
| [Htb1Takeover](../openTickets/HT-BETA_1-6_DEV2_Htb1Takeover_DevPlanTicket.md) | adminSys | DEV2 | ready, after DEV1's written agreement | Molo1Takeover archived (2026-12-16); DEV1's written agreement | G3: the run of record of step 0 (ht-synthcase-1, then HTBS); HostAdminCheck | first the read-only plan of HTB1 (lane H0), then HTB1 saved, planned with DEV1, each line signed, only the roles D2 keeps, applied twice; test 9's request answers the same before and after. Read its *Proved on MOLO1* first; the short tickets `pixi-pin` and `group-members-same-run` come from MOLO1; nothing ran on AlmaLinux yet |
| [HostAdminCheck](../openTickets/HT-BETA_1-5_ORX_HostAdminCheck_DevPlanTicket.md) | adminSys | ORX | waiting | HostLevels, HostInventory, Molo1Takeover, Htb1Takeover | G6: step 2 | the check of step 1 |

### Step 2 — HTBS gated by atCGS (2027)

| Ticket | Project | Role | Status | Waits for | Unblocks | What the goal needs from it |
|---|---|---|---|---|---|---|
| RolesClarification | atCGS | DEV3 | ready | — (DevSpecConformity archived there, 2026-12-13) | G7; HostLevelKeys, GateLevels, htbs-on-atcgs | the vocabulary and `roles show` in atCGS 2.1.0; it also rewrites atCGS's note in that vocabulary (its §9.1, which took in the former `road-to-htbs-vocabulary`) |
| omniscience-identities-main (short ticket there) | atCGS | DEV3 | ready | the owner validating the development | GateLevels (signed ORX) | the published identities and the Owner's public key on `main` of `.omniscience` |
| [2-3 inclusion-proof-for-verify](../dependencies/ComplexGitSync/2-3_inclusion-proof-for-verify.md) | ComplexGitSync | DEV3 | ready | transfer. Point 2: htbs-on-atcgs point 4 | htbs-on-atcgs point 3; identity-profiles | 1 the ComplexGitSync side of step 7 of atCGS's note; 2 an install restricted to the identity profiles it admits |
| HostLevelKeys | sshKeyGen | DEV4 | waiting (ranked 1-1 in sshKeyGen since 2026-12-17; 1-2 before) | G7 | GateLevels | a key per (host, level), never a repository key |
| [2-4 git-crypt-gpg](../dependencies/sshKeyGen/2-4_git-crypt-gpg.md) | sshKeyGen | DEV4 | ready | transfer | TowardsHtbsCheck; point 2: htbs-on-atcgs point 4, identity-profiles | 1 git-crypt in GPG mode, no key left on a host; the heavier management of encrypted repositories; 2 an `id` class: each key flagged `pro` or `perso` |
| [GateLevels](../openTickets/HT-BETA_2-1_DEV2_GateLevels_DevPlanTicket.md) | adminSys | DEV2 | waiting | G6; G7; HostLevelKeys; omniscience-identities-main | G8: htbs-gated-release point 1 on the GATE | persons read from atCGS, ORX signed, the operator's level (steps 1 and 4 of the note) |
| [2-1 htbs-gated-release](../dependencies/HydrologicalTwinBetaSeries/2-1_htbs-gated-release.md) | HTBS | DEV1 | waiting | transfer. Point 1 on the GATE: G8. Point 2: htbs-on-atcgs point 1. Point 4: htbs-on-atcgs point 3 | htbs-on-atcgs; TowardsHtbsCheck | 1 the atCGS gate; 2 ALIVE on the GATE; 3 the DVC data encrypted on disk; 4 the first release |
| [2-2 htbs-on-atcgs](../dependencies/atCGS/2-2_htbs-on-atcgs.md) | atCGS | DEV3 | waiting | transfer; RolesClarification; htbs-gated-release points 1 and 2 | G9, G10; point 4: identity-profiles | 1 cawaqs on GitLab; 2 a USRX on HTBS; 3 verify before publishing; 4 identity profiles at the gate: an Operating Space admits `pro`, `perso`, both or a customised set |
| [identity-profiles](../shortTickets/identity-profiles.md) (short ticket, to be planned) | adminSys | DEV2 | waiting | G6; sshKeyGen's `git-crypt-gpg` point 2; atCGS's `htbs-on-atcgs` point 4 | TowardsHtbsCheck | separate pro and perso (owner, 2026-12-16): a host and each of its twins admit `pro`, `perso`, both or a customised set; `asys` installs only the keys of an admitted profile, and the host checks the profile, not only the key. Part of GateLevels or a plan of its own, decided when it is planned |
| [TowardsHtbsCheck](../openTickets/HT-BETA_2-2_ORX_TowardsHtbsCheck_DevPlanTicket.md) | adminSys | ORX | waiting | every other row | the goal | the check of the goal |

## 4. The gates

Held by ORX, marked here with their date when reached. Their evidence is in PocCheck (G5),
HostAdminCheck §1 (G1 to G4, G6) and TowardsHtbsCheck §1 (G7 to G10).

| Gate | Step | Reached when | Opens | Reached on |
|---|---|---|---|---|
| **G1** data places frozen | 1 → 0 | HostLevels's F0 committed (AdditionalSpecs §8.13) | htbs-poc-on-htb1 point 1; HostLevels wave A | 2026-12-14 |
| **G2** levels released | 1 | HostLevels archived | Molo1Takeover | 2026-12-14 |
| **G3** HTB1 administered | 1 → 0 | Htb1Takeover archived (after G4 since 2026-12-16) | synthcase-poc-on-htb1 point 1, then the run of record of htbs-poc-on-htb1, in the final layout | — |
| **G4** MOLO1 administered | 1 → 0 | Molo1Takeover's Gate A (before G3 since 2026-12-16) | synthcase-poc-on-htb1 point 5 and htbs-poc-on-htb1 point 3 on MOLO1; HostAdminCheck | 2026-12-16 |
| **G5** proof of concept graded | 0 | PocCheck archived | step 0 done; htbs-gated-release point 2 builds on its grading | — |
| **G6** hosts administered | 1 | HostAdminCheck archived | GateLevels | — |
| **G7** roles readable | 2 | atCGS 2.1.0 released | GateLevels, HostLevelKeys | — |
| **G8** gated hosts | 2 | GateLevels archived (steps 1 and 4 of atCGS's note) | htbs-gated-release point 1 on the GATE | — |
| **G9** HTBS gated | 2 | steps 2 and 3 done | htbs-on-atcgs point 2, htbs-gated-release point 2 | — |
| **G10** ALIVE and verified | 2 | steps 5, 6 and 7 done | htbs-gated-release point 4, then TowardsHtbsCheck | — |

## 5. Files and interfaces two roles both touch

| What | Written by | Read by | Rule |
|---|---|---|---|
| The data places and the levels (AdditionalSpecs §8.13) | DEV2 (HostLevels F0) | DEV1, through htbs-poc-on-htb1, which restates the rule in HTBS's words | frozen at G1; a change after G1 is added to HTBS's request, or a new one once transferred |
| HTB1 itself | DEV1 (HTAS, ht-synthcase-1's tests 8 and 9, HTBS, DVC data), DEV2 (`asys`, from Htb1Takeover only) | ORX | no `asys apply` on HTB1 before Htb1Takeover; Htb1Takeover starts with one read-only plan there, DEV1 told first; DEV1 signs every line of a plan before an `apply` (Htb1Takeover D1); test 9's request answers the same before and after (Htb1Takeover row 2) |
| MOLO1 itself | DEV2 (`asys`, Molo1Takeover, archived); ht-synthcase-1's branch `MOLO1` after `synthcase-readiness` | ORX, DEV1 (step 0's points on MOLO1, from G4) | free to break until step 0 runs there; from G4, a change of its places is told to DEV1 |
| ht-synthcase-1's branch `MOLO1` | DEV2, in ht-synthcase-1's Operating Space (synthcase-molo1-cgs) | DEV1, adminSys (the task `synthcase-readiness`) | never written from this tree; merged into a branch of step 0 only with DEV1 |
| The HTAS server on a host (`htas-server.toml`, `work_root`, the port) | DEV1 (htas-remote-merge) | DEV1 (cawaqsviz, ht-synthcase-1, HTBS), DEV2 (the places) | its files go in the three places of AdditionalSpecs §8.13, as HTAS's `docs/remote.md` lists them since 1.3.0 (`work_root` in `/home/<login>/twin/<account>`, the `.npy` cache in `temp_directory`, never under `OUTPUTS`); bound to `127.0.0.1` behind SSH, local access accepted for step 0 (htas-remote-merge point 5) |
| HTBS's `.cgs` files | DEV1: htbs-poc-on-htb1, then htbs-gated-release (HtbsPixiRebalance is done) | DEV2 (Molo1Takeover and Htb1Takeover read where they mount) | one ticket at a time, in that order |
| The secrets repository (`secrets/hosts.toml`, `secrets/hosts/<NAME>.toml`) and its format (AdditionalSpecs §8.15) | DEV2 (HostInventory) | DEV4 (genkey reads the addresses), ORX | git-crypt; an address never in clear in a tracked file, a CHANGELOG or a ticket; adminSys writes no SSH `Host` block, genkey does |
| The git-crypt keys | DEV4 (genkey, in the crypt store `~/.cgs/.ukey/<uid>.crypt.ukey`, beside the UniversalKey) | DEV1 and DEV2 (unlock through `genkey crypt-unlock`, lock with `crypt-lock`) | ComplexGitSync never unlocks and never handles a key; a symmetric key passes through a host for the proof of concept only, GPG mode in 2027 |
| `.memory` and `.omniscience` of the twin | DEV1, through `pixi run cgitsync` | DEV2 (their place in `docs/06`) | the `.memory` risk is accepted for step 0 (owner, 2026-12-14) |
| The JSON of `cgs <LAYER> roles show` | DEV3 (atCGS 2.1.0) | DEV2 (GateLevels) | adminSys cites its keys from atCGS's spec, never writes to atCGS |
| The UniversalKey file | DEV3 (format), DEV4 (`genkey`) | — | adminSys only makes the empty place genkey reads, `/home/<account>/.cgs/.ukey` (Molo1Takeover's lane GK) |
| Key names per (host, level) | DEV4 (names), DEV2 (accounts, GateLevels D4) | — | a level key opens one level only, if D4 so decides |
| `TUTOS/Install-a-GATE.md` (adminSys) | DEV2: HostLevels, Molo1Takeover, Htb1Takeover, GateLevels | — | in rank order, one ticket's lane at a time |

## 6. Working rules

- **This roadmap lands only in adminSys.** Nothing of it is copied into another project.
- **The only channel towards another project is `DevTickets/dependencies/<project>/`**, one ticket
  per project and step, moved by `transfer ticket`. Nobody writes outside this tree. Another
  project's tickets are never renamed from here, and its plans are cited, never edited.
- **Steps 0 and 1 run in parallel.** Step 0 waits for step 1 only at G1 (the layout, from day one),
  G3 (the run of record on HTB1) and G4 (MOLO1). Step 2 opens at G6.
- **HTB1 is never broken.** No `asys apply` runs on HTB1 before Htb1Takeover, and none without
  DEV1's written agreement. Every recipe runs on MOLO1 first.
- **ORX reads another project's state in that project**, at each review, and updates its rows here.
- **Start only a `ready` ticket**, or only the part its *Waits for* cell names as free.
- **Archiving an adminSys ticket of this roadmap updates the roadmap in the same change**: its row
  turns `done`, the rows waiting only for it turn `ready`, and the gate it reaches gets its date.
- **A transferred dependency ticket** is closed here in `archive/.closedUserTicket/`, and its row
  cites the name it got in its project.
- **When TowardsHtbsCheck is archived**, this roadmap is stamped and moved to
  `DevTickets/archive/<YYYYMMDD>_TowardsHTBS_Roadmap.md`, with its deep copy.

## 7. Points still open

1. **Eight dependency tickets wait for `transfer ticket`.**
   - Step 0, two, in this order: ht-synthcase-1 (`0-3`) and HTBS (`0-4`). Transfer them first: DEV1
     needs them this week. git-crypt-keys (once `0-2`), htas-remote-merge (once `0-1`) and
     cawaqsviz-to-htbs (`0-2`) are done and closed here, never transferred. The prefixes were
     re-ranked on 2026-12-15, and `0-1` and `0-2` are now free. DEV1 worked `0-3` before its
     transfer (test 10, 2026-12-17): it lands with its state.
   - Step 1, two: ht-synthcase-1 (`1-1`), its D3 and D5 now answered; sshKeyGen (`1-4`), the
     remarks of 2026-12-16 on handling secrets (rank 1-4 is free in sshKeyGen's own pile too).
   - Step 2, four: HTBS, atCGS, ComplexGitSync, sshKeyGen.
2. **RolesClarification's D2** (atCGS) asks the spelling ORX, DEVX, USRX. The owner used it for
   step 1 on 2026-12-14. Answer it the same way in atCGS's W0, or HostLevels's names change.
3. **sshKeyGen's order of work.** sshKeyGen re-ranked on 2026-12-17 (1.3.1, after LocalMemoryCleanUp
   and its check): HostLevelKeys 1-1, then GitIdentities 1-2, which still waits for it (they were 1-2
   and 1-3 on 2026-12-15). Here HostLevelKeys stays in
   step 2 and waits for G7: ORX reads at each review whether sshKeyGen starts it before atCGS 2.1.0.
4. **cawaqs on AlmaLinux** builds and runs (ht-synthcase-1's test 8, AlmaLinux 10.3, gcc 14.4.1).
   One workaround was needed: a `gcc` wrapper adds `-fpermissive` for `libgc`'s `spTest.c`, a test
   program that is not linked. A step-0 request for cawaqs (`0-5`) is written only if ORX refuses
   the wrapper for the run of record.
5. **HTAS** had its own request, htas-remote-merge, implemented in HTAS 1.3.0 and closed (2026-12-16).
   Its point 4 is answered in HTAS's `docs/remote.md`: where the server writes in the data places. What HTBS needs of HTAS's pipeline beyond the server is still asked through
   htbs-poc-on-htb1, point 1.
6. **The lowest grade the proof of concept needs** on HTB1 (PocCheck D1), and the threshold (HTBS,
   htbs-poc-on-htb1 point 4). The first measure is test 8: about 1e-4 median relative difference,
   AlmaLinux against Ubuntu, in the first simulated year, with the same code and inputs. HTB1
   against itself is bit for bit, and the HTAS extraction is bit for bit across the two (test 9).
7. **The four spec lines that named AsPackageFinal** (CLAUDE.md, `.localSpec/AGENT.md`, AdditionalSpecs
   §1, audit.md row 2) were rewritten at Molo1Takeover's Gate B, 2026-12-16 (its §3 row 12).
8. **Containers** come back later, in a plan of their own, not on this road (owner, 2026-12-14).
9. **HtbsPixiRebalance** is done: archived in HTBS on 2026-12-14 with HTBS 0.3.0. ORX reads its
   result in HTBS at PocCheck (a fresh install of `htbs-dev-beta.cgs`, `status` READY).
10. **The HTBS release version** is HTBS's choice (htbs-gated-release, point 4).
11. **Not on this road**: sshKeyGen's `host-memory-clean-up` (transferred 2026-12-16), **delivered** in
    sshKeyGen 1.3.0 and 1.3.1 (2026-12-17, tickets LocalMemoryCleanUp and LocalMemoryCleanUpCheck,
    archived there) as `genkey local-memory-clean-up`. By default a real clean removes only ssh keys,
    git-crypt keys and sealed-file copies; `--explore` changes nothing. Its final check ran on the
    laptop only (`--explore`); the owner dropped MOLO1 and HTB1 from it. The clipboard calls are
    untested on a real desktop. 1.3.1 is on sshKeyGen's `HT-BETA`, not yet on `main`, which adminSys's
    `.genkey` mount follows: `pixi run genkey local-memory-clean-up` works here only after the owner
    merges it. Nothing on this road waits for it. Also off the road: sshKeyGen's GitIdentities, atCGS's papers, the laptops (never
    administered by adminSys).
12. **`$HTB1` and `$MOLO1` carry the address only.** `asys hosts env` exports the address, so
    `ssh $HTB1` uses the local login and port 22, and ignores the `login` and `port` of
    `hosts.toml`. It works today because the local login is accepted on both hosts (or set by
    `~/.ssh/config`). Found while closing secrets-first-unlock (2026-12-14). genkey 1.1.0 now writes
    `Host htb1` with the address, port and login of `hosts.toml` (`genkey create --server htb1
    --hosts-file secrets/hosts.toml`). **Settled** by Molo1Takeover's D6 (owner, 2026-12-16): genkey's `Host` blocks, `ssh molo1`, and `$MOLO1` stays the
    bare address. On the owner's machine the `molo1` block had no address (`HostName molo1`): it was filled from
    `secrets/hosts.toml` by hand, with a backup, on 2026-12-16. A new `genkey create --server` does it.
13. **The UniversalKey place differed.** adminSys's twin-host role makes `/home/<account>/.ukey`
    (AdditionalSpecs §8.6), but genkey reads `~/.cgs/.ukey` since sshKeyGen 1.0.0. No host was
    applied yet. **Settled** in 0.6.0 (Molo1Takeover's lane GK): the role makes `/home/<account>/.cgs/.ukey`,
    and MOLO1 was applied with it (2026-12-16); no migration was ever needed.
14. **Who may call the HTAS server.** It binds `127.0.0.1` without authentication. On a host shared
    by several twins and levels, any local account can reach it. htas-remote-merge point 5
    decided (HTAS 1.3.0, `docs/remote.md`, 2026-12-16): **accepted for step 0**; before a host serves
    a twin to people of different levels, a Unix socket restricted to the twin's groups or
    authentication. GateLevels (step 2) reads the answer. **Added 2026-12-18**, from
    cawaqsviz-to-htbs point 3 (closed without it): which level of the host a person needs to use
    cawaqsviz. Tests 9 and 10 used one person's SSH login. A USRX reads answers in
    `/home/<login>/twin/<account>`, never `/data`. GateLevels answers both questions together.
15. **Who holds DEV1.** The request `ht-synthcase` names DEV0 as the person who deployed
    ht-synthcase-1 on HTB1, and the owner answered that DEV0 is DEV1 (2026-12-15). The owner also
    gave the HTAS merge to "DEV0 / the owner", while §1 says DEV1 is a second person, not the
    owner. The role is DEV1 either way. **Answered (DEV1, 2026-12-16):** DEV1 is the second person,
    not the owner, for HTAS, cawaqsviz and ht-synthcase-1; that person merged HTAS's
    `120-poc-server-mask`. §1's *Held by* is right.
16. **Step 0 still names HostTakeover, and G3 comes later** (2026-12-16). Step 0 is DEV1's and is
    not changed from here. To discuss with DEV1 before the four step-0 requests are transferred:
    - synthcase-poc-on-htb1 said point 1 waits for "G3 (HostTakeover's Gate A)", and that
      "HostTakeover's first `asys plan` on HTB1" lists what tests 8 and 9 left. **Rewritten by DEV1
      on 2026-12-18**: it now names Htb1Takeover and what tests 8 to 10 left. G3 still comes
      after MOLO1 and the conformity check, later than planned;
    - htas-remote-merge cites "HostTakeover's acceptance row 2": now Htb1Takeover's row 2;
    - PocCheck says "HTB1, administered by HostTakeover (G3)": now Htb1Takeover;
    - step 0's row git-crypt-keys says it unblocks "HostTakeover's lane GK": now Molo1Takeover's.

    The meaning of G3 (HTB1 administered) and G4 (MOLO1 administered) is unchanged, so no step-0
    condition changes, only the order and the name. Two proposals for DEV1, from the owner's
    answer: ht-synthcase-1's branch `MOLO1` steps up step 0, for example the run of record on
    MOLO1 while HTB1 waits; or it stays a conformity check between steps 0 and 1. Decided with DEV1,
    then written into step 0 by its owner.
17. **Pro and perso, separated across the infrastructure** (owner, 2026-12-16). One person's
    UniversalKey may hold pro and perso keys. Hosts and Operating Spaces must be able to admit one
    profile, the other, both or a customised set. Added to step 2 as the short ticket
    `identity-profiles` (DEV2) and as a point of three step-2 requests: sshKeyGen (`git-crypt-gpg`
    point 2, the `id` class), atCGS (`htbs-on-atcgs` point 4, the profile at the gate, which also
    decides how a profile is checked without trusting the user's word), ComplexGitSync
    (`inclusion-proof-for-verify` point 2, the profile of an install). The name is
    `identity_profile`, and the work is done in step 2, not before (owner, 2026-12-16). Open: what *customised*
    holds (named keys, other profile names), and whether TowardsHtbsCheck waits for it or it is
    only on the road.
18. **ht-synthcase-1 is not ready to receive a ticket** (owner, 2026-12-16, at Gate A of
    Molo1Takeover). The owner took it out of Molo1Takeover altogether, which closed without it.
    `synthcase-readiness` is a task of this roadmap **to allocate** (no role yet; the owner
    suggested DEV1): make ht-synthcase-1 able to receive a request, then transfer the dependency
    ticket synthcase-molo1-cgs, which stays in `dependencies/` until then. The adminSys half of the
    former lane C1 goes with it. Open: who holds it, whether it needs DEV1's agreement to a branch
    `MOLO1` (open point 15), and whether it is a plan or stays a short ticket.
19. **The read-only plan of HTB1 moves to Htb1Takeover** (owner, 2026-12-16): it is the first step
    (lane H0) of that ticket, no longer a lane of Molo1Takeover. DEV1 is told before it runs.
20. **What MOLO1 leaves to HTB1** (2026-12-16, from the three applies). Written once, in Htb1Takeover's
    section *Proved on MOLO1*, and cited here by name: the recipe and its order; pixi is replaced by the
    latest (`pixi-pin`); the members of groups made in the same run show as `~` (`group-members-same-run`);
    `containers` is opt-in; `nftables` comes with fail2ban on Debian; the one real `~` on a hand-made state
    was the ORX login joining `as-orx`. **Not proven on a real host:** AlmaLinux and RHEL (dnf, firewalld,
    EPEL, SELinux), and the refusal of a group-writable `/opt/adminSys`. Htb1Takeover plans those, with DEV1.
21. **HTB1 changed under DEV1** (DEV1, 2026-12-18, test 10's report). The server's `~/Programmes` was
    deleted, so:
    - test 9's HTAS server `htas9` cannot be restarted, and H1's DVC store is gone from HTB1 (H1 is
      on the laptop only);
    - the links `~/8.*`, `~/9.*`, `~/TWIN9_DATASTORE`, `~/twin9-*` and `~/TEST_POC_TWIN_12.2026_APOUB`
      point nowhere.

    Test 10 lives in `~/10.testcase_synthcase_poc_htb1` (store `TWIN10_DATASTORE`, its server
    `htas10` on port 8010, now stopped). Htb1Takeover still cites DEV1's files under
    `~/Programmes/` and test 9's request against a running server (its D1 and row 2). Before its
    lane H0, ORX reads test 10's folder in their place, and DEV1 restarts `htas10` or reinstalls H1
    so that row 2 has a server to ask.
