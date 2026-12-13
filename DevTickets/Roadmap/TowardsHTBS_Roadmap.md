# TowardsHTBS — the first HydrologicalTwinBetaSeries release, on servers administered by adminSys

*Created: 2026-12-13*

*Branch: HT-BETA*

## Abstract — read this first

**The one-line version.** The road from today to a first release of HydrologicalTwinBetaSeries
(HTBS) that runs on a GATE administered by adminSys. It is an Operating Space of ComplexGitSync
dedicated to hydrology, entered through atCGS and reached with keys from sshKeyGen. The goal is
reached when the seven steps of atCGS's note *Road to HTBS* (2026-12-11) are done and the release
tag runs on the GATE. Five projects take part; one person, the owner, holds every role.

**What this document is.** The coordination plan of that goal (TICKETLIFECYCLE §8): the roles, the
tickets of each project with their state, the gates, the shared files, the working rules and the
points still open. It holds no design: each ticket holds its own.

**Why it exists.** The work crosses adminSys, atCGS, ComplexGitSync, sshKeyGen and HTBS, and each
waits for another. **This roadmap lives only in adminSys. It is the owner's compass**, and the
only channel towards the other projects is `DevTickets/dependencies/<project>/` (owner,
2026-12-13).

**Who it is for.** The owner, as ORX at each ticket review and as each DEV before starting a ticket.

**What you need to do with it.** Start only a `ready` ticket. The fastest way to unblock the road
is open point 1: answer atCGS's RolesClarification D2. That opens G1, and with it MachineLevels and
HostLevelKeys.

```mermaid
graph TD
    subgraph ADS["adminSys: DEV1, ORX"]
        ML["MachineLevels<br/>DEV1"]
        APF["AsPackageFinal<br/>DEV1"]
        FG["FirstGate<br/>DEV1"]
        CK["TowardsHtbsCheck<br/>ORX"]
    end
    subgraph CGS["atCGS and ComplexGitSync: DEV2"]
        DSC["DevSpecConformity"]
        RC["RolesClarification<br/>2.1.0"]
        OIM["omniscience-identities-main"]
        VOC["dep 01: road-to-htbs-vocabulary"]
        GL["dep 03: cawaqs-on-gitlab"]
        USX["dep 04: usrx-on-htbs"]
        VER["dep 07: verify-before-publishing"]
        IP["dep 06: inclusion-proof-for-verify<br/>(ComplexGitSync)"]
    end
    subgraph SKG["sshKeyGen: DEV3"]
        HLK["HostLevelKeys"]
    end
    subgraph HTB["HTBS: DEV4"]
        PR["HtbsPixiRebalance"]
        AG["dep 02: atcgs-gate"]
        SC["dep 05: synthcase-on-gate"]
        REL["dep 08: first-release"]
    end

    DSC --> RC
    RC -->|"G1: D2 answered"| ML
    RC -->|"G1"| HLK
    ML -->|"G2: Gate A"| APF
    APF -->|"G3"| FG
    RC -->|"G4: 2.1.0"| ML
    ML --> FG
    HLK --> FG
    OIM --> ML
    FG -->|"G5"| AG
    PR --> AG
    AG --> GL
    RC --> GL
    GL -->|"G6"| USX
    GL -->|"G6"| SC
    ML --> USX
    SC --> VER
    IP --> VER
    USX -->|"G7"| REL
    VER -->|"G7"| REL
    REL --> CK
    VOC -.-> CK

    classDef done fill:#2E7D32,color:#fff,stroke:#111,stroke-width:2px;
    classDef ready fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    classDef waiting fill:#E0E0E0,color:#222,stroke:#777,stroke-width:1px;
    class DSC,OIM,VOC,IP,PR ready;
    class ML,APF,FG,CK,RC,GL,USX,VER,HLK,AG,SC,REL waiting;
```

*State of 2026-12-13. Green: done (archived). Blue: ready (all it waits for is archived). Grey:
waiting. Nothing is done yet. `dep NN:` is a dependency ticket of adminSys, not yet transferred, with its order on the road.*

---

## 1. The roles

A role is a lane of work, not a person. Each ticket names one.

| Role | Holds | Held by |
|---|---|---|
| **ORX** | The sync of the plans towards the goal: this roadmap, ticket reviews and ranks, the gates G1 to G7, archiving, and the last ticket, TowardsHtbsCheck | the owner |
| **DEV1** | adminSys: the machine levels, the container proof, the first real GATE | the owner |
| **DEV2** | atCGS, and the ComplexGitSync work the road needs | the owner |
| **DEV3** | sshKeyGen: the keys per (server, level) | the owner |
| **DEV4** | HydrologicalTwinBetaSeries: its gate, its resimulation, its release | the owner |

## 2. How to read a ticket's name

An adminSys ticket of this roadmap is named `HT-BETA_<priority>-<rank>_<ROLE>_<Name>_DevPlanTicket.md`
(TICKETLIFECYCLE §2.4). Within one role, the rank is the order of work. A ticket of another
project keeps the name it has there and is never renamed from here: its role exists only in this
roadmap. A dependency ticket is `DevTickets/dependencies/<project>/<NN>_<name>.md` here until
`transfer ticket` moves it into that project's `shortTickets/`. `<NN>` is its order on this road,
counted across every project, from 01 to 08 (owner, 2026-12-13). Like a rank, it is a position,
so prose cites the ticket by its `<name>` only. From then on its row cites the
name it gets there.

## 3. The tickets

| Ticket | Project | Role | Status | Waits for | Unblocks | What the goal needs from it |
|---|---|---|---|---|---|---|
| [MachineLevels](../openTickets/HT-BETA_1-1_DEV1_MachineLevels_DevPlanTicket.md) | adminSys | DEV1 | waiting | G1 for wave A; G4 for waves B and C; omniscience-identities-main for its signed ORX (D3) | AsPackageFinal (at its Gate A), FirstGate, usrx-on-htbs | ORX, DEVX, USRX per twin; persons from atCGS; the operator's level (step 4, D4) |
| [AsPackageFinal](../openTickets/HT-BETA_1-2_DEV1_AsPackageFinal_DevPlanTicket.md) | adminSys | DEV1 | waiting | MachineLevels Gate A (G2) | FirstGate (G3) | `asys` proven on containers of each family |
| [FirstGate](../openTickets/HT-BETA_1-3_DEV1_FirstGate_DevPlanTicket.md) | adminSys | DEV1 | waiting | G3 for wave A; MachineLevels and HostLevelKeys for wave B | atcgs-gate (G5) | steps 1 and 4: a real GATE hosting the HTBS twin, `docs/02` |
| [TowardsHtbsCheck](../openTickets/HT-BETA_1-4_ORX_TowardsHtbsCheck_DevPlanTicket.md) | adminSys | ORX | waiting | every other row | the goal | the gates, and the check of the goal |
| DevSpecConformity | atCGS | DEV2 | ready | — | RolesClarification | atCGS 2.0.0, the `Gate` API that `roles show` extends |
| RolesClarification | atCGS | DEV2 | waiting | DevSpecConformity; its D2 can be answered now (G1) | G1, G4; MachineLevels, HostLevelKeys, cawaqs-on-gitlab | the vocabulary, and `roles show` in atCGS 2.1.0 |
| omniscience-identities-main (short ticket there) | atCGS | DEV2 | ready | the owner validating the development | MachineLevels (D3), AsPackageFinal (lane O) | the published identities and the Owner's public key on `main` of `.omniscience` |
| [01 road-to-htbs-vocabulary](../dependencies/atCGS/01_road-to-htbs-vocabulary.md) | atCGS | DEV2 | ready | transfer | — | atCGS's note in the words of RolesClarification |
| [03 cawaqs-on-gitlab](../dependencies/atCGS/03_cawaqs-on-gitlab.md) | atCGS | DEV2 | waiting | transfer; atcgs-gate; RolesClarification | G6: usrx-on-htbs, synthcase-on-gate | step 3: cawaqs reached from a DEVX session |
| [04 usrx-on-htbs](../dependencies/atCGS/04_usrx-on-htbs.md) | atCGS | DEV2 | waiting | transfer; G6; MachineLevels | G7 | step 5: a USRX reads HTBS and cannot push |
| [07 verify-before-publishing](../dependencies/atCGS/07_verify-before-publishing.md) | atCGS | DEV2 | waiting | transfer; synthcase-on-gate; inclusion-proof-for-verify | G7 | step 7: verified States, a pinned gate release |
| [06 inclusion-proof-for-verify](../dependencies/ComplexGitSync/06_inclusion-proof-for-verify.md) | ComplexGitSync | DEV2 | ready | transfer | verify-before-publishing | the ComplexGitSync side of step 7 |
| HostLevelKeys | sshKeyGen | DEV3 | waiting | G1 | FirstGate wave B | a key per (server, level), never a repository key |
| HtbsPixiRebalance | HTBS | DEV4 | ready | — | atcgs-gate (both edit `htbs.cgs`) | a clean `htbs.cgs` to install on the GATE |
| [02 atcgs-gate](../dependencies/HydrologicalTwinBetaSeries/02_atcgs-gate.md) | HTBS | DEV4 | waiting | transfer; HtbsPixiRebalance; FirstGate (G5) for the run on the GATE; the `.atcgs` mount may be added before | cawaqs-on-gitlab | step 2: HTBS logs in through atCGS on the GATE |
| [05 synthcase-on-gate](../dependencies/HydrologicalTwinBetaSeries/05_synthcase-on-gate.md) | HTBS | DEV4 | waiting | transfer; G6 | verify-before-publishing | step 6: ALIVE on the GATE |
| [08 first-release](../dependencies/HydrologicalTwinBetaSeries/08_first-release.md) | HTBS | DEV4 | waiting | transfer; G7 | TowardsHtbsCheck | the release tag, installed on the GATE |

## 4. The gates

Held by ORX, marked here with their date when reached. Their evidence is in TowardsHtbsCheck §1.

| Gate | Reached when | Opens | Reached on |
|---|---|---|---|
| **G1** vocabulary | RolesClarification's D2 answered | MachineLevels wave A, HostLevelKeys | — |
| **G2** layout | MachineLevels Gate A released | AsPackageFinal | — |
| **G3** containers | AsPackageFinal archived | FirstGate wave A | — |
| **G4** roles readable | atCGS 2.1.0 released | MachineLevels waves B and C | — |
| **G5** real GATE | FirstGate archived (steps 1 and 4) | the run of atcgs-gate on the GATE | — |
| **G6** HTBS gated | steps 2 and 3 done | usrx-on-htbs, synthcase-on-gate | — |
| **G7** ALIVE and verified | steps 5, 6 and 7 done | first-release, then TowardsHtbsCheck | — |

## 5. Files and interfaces two roles both touch

| What | Written by | Read by | Rule |
|---|---|---|---|
| The GATE declaration (where FirstGate D1 says) | DEV1 | ORX | private; never in a public file |
| The JSON of `cgs <LAYER> roles show` | DEV2 (atCGS 2.1.0) | DEV1 | adminSys cites its keys from atCGS's spec, never writes to atCGS |
| The `.omniscience` ledger | DEV2 (`OPX publish`) | DEV1 (public keys, the Owner's key) | read-only for adminSys |
| The UniversalKey file | DEV2 (its format), DEV3 (`genkey` opens and grows it) | — | adminSys only makes the empty `.ukey` place |
| Key names per (server, level) and the accounts they open | DEV3 (names), DEV1 (accounts, MachineLevels D6) | — | a level key opens one level only, if D6 chooses (d) |
| `.config/htbs.cgs` | DEV4 (HtbsPixiRebalance first, then atcgs-gate) | DEV1 (FirstGate installs from it) | pins the atCGS gate release of step 7 |
| atCGS's owner initialisation (deploy keys) | DEV2 (RolesClarification, then cawaqs-on-gitlab) | — | cawaqs-on-gitlab starts after RolesClarification has merged |
| `TUTOS/Install-a-GATE.md` (adminSys) | DEV1 (MachineLevels, AsPackageFinal, FirstGate) | — | in rank order, one ticket's lane at a time |

## 6. Working rules

- **This roadmap lands only in adminSys.** It is the owner's compass. Nothing of it is copied into
  another project.
- **The only channel towards another project is `DevTickets/dependencies/<project>/`**, moved by the
  owner command `transfer ticket`. Nobody writes outside this tree, and another project's tickets
  are never renamed from here.
- **ORX reads another project's state in that project**, at each ticket review, and updates its rows
  and statuses here.
- **Start only a `ready` ticket**, or only the step its *Waits for* cell names as free.
- **Archiving an adminSys ticket of this roadmap updates the roadmap in the same change**: its row
  turns `done`, the rows waiting only for it turn `ready`, and the gate it reaches gets its date.
- **A transferred dependency ticket** is closed here in `archive/.closedUserTicket/`, and its row
  cites the name it got in its project.
- **When TowardsHtbsCheck is archived**, this roadmap is stamped and moved to
  `DevTickets/archive/<YYYYMMDD>_TowardsHTBS_Roadmap.md`, with its deep copy.

## 7. Points still open

1. **G1 can open now.** RolesClarification's D2 (the spelling ORX, DEVX, USRX) is the owner's
   decision. Answered in atCGS ahead of its W0, it makes MachineLevels and HostLevelKeys `ready`.
2. **Eight dependency tickets wait for `transfer ticket`**: four for atCGS, one for ComplexGitSync,
   three for HTBS.
3. **atCGS's note uses the opposite vocabulary** (X on the repository side). Asked in
   road-to-htbs-vocabulary; this roadmap cites the note's steps by number only.
4. **Step 3 is a choice in atCGS**: GitLab deploy keys, or a manual key per grant. If manual,
   sshKeyGen may need to make GitLab deploy keys, and a dependency ticket for sshKeyGen is written
   then.
5. **One account per person, or per person and level** (MachineLevels D6) decides what
   HostLevelKeys's keys open on the GATE.
6. **The `.memory` risk** of atCGS's note: accepted for a team of one (FirstGate D3,
   TowardsHtbsCheck D1), or fixed in atCGS first.
7. **Where the GATE declaration lives** (FirstGate D1), and which server (FirstGate D2).
8. **HtbsPixiRebalance** looks delivered by HTBS 0.3.0 but is still open there. ORX checks it, and
   HTBS archives it.
9. **The HTBS release version** is HTBS's choice (first-release).
10. **Not on this road**: sshKeyGen's GitIdentities, and atCGS's papers (its *Order of work*).
