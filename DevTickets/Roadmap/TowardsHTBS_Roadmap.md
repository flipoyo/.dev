# TowardsHTBS — a distributed twin in three steps: the pipeline proof, host administration, then HTBS gated by atCGS

*Created: 2026-12-13*

*Branch: HT-BETA*

## Next up — one line per role (state of 2026-12-20)

Read this first; the rest of the document is the reference. Only `ready` tickets (§3) start.
The critical path to GD (2027-01-06): DEV1 `SynthcaseMolo1Cgs`, then DEV2 `Htb1Takeover` (G3),
then DEV1 `SynthcaseSplitTwin`.

| Role | Do now | Then | Not yet |
|---|---|---|---|
| **ORX** | No transfer left: every request is a plan or a short ticket in its receiver (2026-12-20). Open questions ahead (§7 points 2, 23, 24) | Answer RolesClarification's D2 (§7 point 2); hold G3 when Htb1Takeover is archived | HostAdminCheck (1-4), PocCheck (1-5), GD, TowardsHtbsCheck (2-2) |
| **DEV1** | `HT-BETA_1-1_DEV1_SynthcaseMolo1Cgs`: port to MOLO1 what ran on HTB1. It unblocks everyone else. Still to plan, in HTBS: `htbs-gated-release` (cut in two by `htbs-gated-release-split`) and `htbs-poc-on-htb1` | `HT-BETA_1-3_DEV1_SynthcaseSplitTwin` (needs G3, CawaqsToolchain, `HT-BETA_1-4_DEV2_SynthcaseCawaqsHtBeta`, split-twin-hosts) | `1-2` (G3), `htbs-poc-on-htb1` (GD, G3), `htbs-gated-release` parts A and B |
| **DEV2** | In adminSys's rank order: CawaqsToolchain (1-1), SplitTwinHosts (1-2, answer its D1 to D4 first). Elsewhere, ready: `HT-BETA_1-4_DEV2_SynthcaseCawaqsHtBeta` (ht-synthcase-1) and `HT-BETA_1-1_DEV2_CawaqsReadmeToolchain` (cawaqs). All but the last feed GD | Htb1Takeover (1-3) as soon as DEV1 finishes `SynthcaseMolo1Cgs`; archiving Htb1Takeover reaches G3; then `synthcase-docs` | GateLevels (2-1), `identity-profiles` (step 2) |
| **DEV3** | Plans written and ready, step 2, no deadline: `RolesClarification`, `omniscience-identities-main`, `HT-BETA_2-13_DEV3_InclusionProofForVerify` (point 1) | `HT-BETA_2-1_HtbsOnAtcgs` (written, waiting) once RolesClarification, `HT-BETA_2-13_DEV3_InclusionProofForVerify`, `htbs-gated-release` part A and `HT-BETA_2-1_DEV4_GitCryptGpg` point 2 are done | everything else |
| **DEV4** | Plans written and ready: `HT-BETA_1-5_DEV4_GenkeySecretHandling` (step 1); `HT-BETA_2-1_DEV4_GitCryptGpg` (step 2, no deadline) | `HostLevelKeys` after G7 | — |

## Abstract — read this first

**The one-line version.** The goal is a first release of HydrologicalTwinBetaSeries (HTBS) that runs
on hosts administered by adminSys, in the atCGS ecosystem. The road has three steps:
- **Step 0, top priority.** The proof of concept on HTB1 (AlmaLinux), first on the synthetic case
  ht-synthcase-1 (stage 0a): a twin split across two hosts, computed on HTB1 from private data in
  `/var`, its outputs published and served on MOLO1. Gate **GD** is on 2027-01-06. Then on HTBS:
  the twin is driven by HTAS and cawaqs, recomposed on another machine, and each `.bin` is graded.
- **Step 1, in parallel.** adminSys administers MOLO1 (Debian) first, then HTB1 restructured to
  MOLO1's layout before GD (G3).
- **Step 2, in 2027.** atCGS operational: HTBS gated, roles read from atCGS, git-crypt in GPG mode,
  the DVC data encrypted on disk, the release.

**What this document is.** The coordination plan of that goal (TICKETLIFECYCLE §8): the roles, the
tickets of each Operating Space, the gates, the shared files, the working rules and the open points.
It holds no design: each ticket holds its own. The past (history, settled points, the detail of
done tickets) is in [TowardsHTBS_Log.md](TowardsHTBS_Log.md).

**Why it exists.** The work crosses nine Operating Spaces and two people. It lives only in adminSys:
it is the owner's compass, and the only channel to another project is
`DevTickets/dependencies/<project>/` (owner, 2026-12-13).

**Who it is for.** The owner, as ORX at each review and as DEV2, DEV3 and DEV4. DEV1, through the
plans hosted in ht-synthcase-1.

**What you need to do with it.** Start only a `ready` ticket (§3).
- **DEV1:** HT-BETA_1-1_DEV1_SynthcaseMolo1Cgs, then HT-BETA_1-3_DEV1_SynthcaseSplitTwin.
- **DEV2:** CawaqsToolchain and SplitTwinHosts now; Htb1Takeover after DEV1's first plan.
- **DEV3, DEV4:** the `ready` rows of atCGS, ComplexGitSync and sshKeyGen.
- **ORX:** the gates (§4), the checks, and the open points (§7).

```mermaid
graph TD
    subgraph SYN["ht-synthcase-1 (DEV1, DEV2)"]
        S11["HT-BETA_1-1_DEV1_SynthcaseMolo1Cgs"]
        S12["HT-BETA_1-2_DEV1_SynthcasePocOnHtb1"]
        S13["HT-BETA_1-3_DEV1_SynthcaseSplitTwin"]
        S06["HT-BETA_1-4_DEV2_SynthcaseCawaqsHtBeta"]
    end
    subgraph ADM["adminSys (DEV2, ORX)"]
        HB["Htb1Takeover"]
        CT["CawaqsToolchain"]
        STH["SplitTwinHosts"]
        SD["synthcase-docs"]
        PC["PocCheck"]
        HC["HostAdminCheck"]
        GL["GateLevels"]
        IPR["identity-profiles"]
        CK["TowardsHtbsCheck"]
    end
    subgraph HT["HTBS (DEV1)"]
        H04["htbs-poc-on-htb1"]
        H21A["htbs-gated-release, part A: the atCGS gate"]
        H21B["htbs-gated-release, part B: ALIVE, encrypted DVC data, the release"]
    end
    subgraph CW["cawaqs (DEV2)"]
        C07["HT-BETA_1-1_DEV2_CawaqsReadmeToolchain"]
    end
    subgraph SK["sshKeyGen (DEV4)"]
        K14["HT-BETA_1-5_DEV4_GenkeySecretHandling"]
        HLK["HostLevelKeys"]
        K24["HT-BETA_2-1_DEV4_GitCryptGpg"]
    end
    subgraph AT["atCGS (DEV3)"]
        RC["RolesClarification"]
        OIM["omniscience-identities-main"]
        A22["HT-BETA_2-1_HtbsOnAtcgs"]
    end
    subgraph CG["ComplexGitSync (DEV3)"]
        IP["HT-BETA_2-13_DEV3_InclusionProofForVerify"]
    end
    G3{{"G3 HTB1 administered"}}
    G4{{"G4 MOLO1 administered"}}
    GD{{"GD split twin shown, 2027-01-06"}}
    G5{{"G5"}}
    G6{{"G6"}}
    G7{{"G7"}}
    G8{{"G8"}}
    G9{{"G9"}}
    G10{{"G10"}}

    G4 --> S11
    G4 --> HB
    G4 --> CT
    S11 --> HB
    S11 --> S13
    S11 --> SD
    HB --> G3
    G3 --> S12
    G3 --> S13
    G3 --> H04
    CT --> S13
    S06 --> S13
    STH -.-> S13
    S13 --> GD
    S12 --> H04
    S12 --> PC
    GD --> PC
    GD --> H04
    H04 --> PC
    PC --> G5
    G5 -.-> H21B
    HB --> HC
    HC --> G6
    G6 --> GL
    G6 --> IPR
    RC --> G7
    G7 --> GL
    G7 --> HLK
    HLK --> GL
    OIM --> GL
    GL --> G8
    G8 --> H21A
    H21A --> A22
    H21A --> H21B
    RC --> A22
    IP --> A22
    A22 --> G9
    A22 --> G10
    A22 --> IPR
    K24 --> IPR
    G9 --> H21B
    G10 --> H21B
    G10 --> CK
    H21B --> CK
    K24 --> H21B
    K24 --> CK
    IPR --> CK

    classDef done fill:#2E7D32,color:#fff,stroke:#111,stroke-width:2px;
    classDef ready fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    classDef waiting fill:#E0E0E0,color:#222,stroke:#777,stroke-width:1px;
    class G4 done;
    class S11,S06,CT,STH,C07,K14,K24,RC,OIM,IP ready;
    class S12,S13,HB,SD,PC,HC,GL,IPR,CK,H04,H21A,H21B,HLK,A22,G3,GD,G5,G6,G7,G8,G9,G10 waiting;
```

*State of 2026-12-20. Green: done (archived). Blue: ready (all it waits for is archived). Grey:
waiting. Hexagons are gates. Done tickets are not drawn: they are listed in §3, *Done*. HTAS and
cawaqsviz have nothing open. An edge reads "must be done before".*

---

## 1. The roles

A role is a lane of work, not a person. Each ticket names one.

| Role | Holds | Held by | Why |
|---|---|---|---|
| **ORX** | This roadmap, ticket reviews and ranks, the gates G1 to G10 and GD, archiving, the three checks | the owner | the one who decides what the road is |
| **DEV1** | The twins' content: HTAS, cawaqsviz, ht-synthcase-1 (stage 0a), HTBS, then HTBS's part of step 2 | a second person | built and ran the twins on HTB1 (tests 8 to 11); merged HTAS's and cawaqsviz's server work |
| **DEV2** | adminSys: hosts, takeovers, GateLevels; since 2026-12-18 the twins' toolchain (CawaqsToolchain, `HT-BETA_1-4_DEV2_SynthcaseCawaqsHtBeta`, `HT-BETA_1-1_DEV2_CawaqsReadmeToolchain`) | the owner | the hosts and what a host gives a twin; toolchain holds no hydrology, so GD leans less on DEV1 |
| **DEV3** | atCGS, and the ComplexGitSync work the road needs (step 2) | the owner | the owner writes both tools |
| **DEV4** | sshKeyGen: git-crypt keys (step 0), then GPG mode and keys per (host, level) (step 2) | the owner | the owner writes the keys tool |

ORX, DEV1 and DEV2 are also the names of the accounts of the proof of concept on HTB1. For GD, ORX
on HTB1 holds the twin's private data in `/var` and runs a USRX's execution request.

## 2. How to read a ticket's name

**One ticket has one name**, and a row cites only that one.
- **A plan of this roadmap** is `HT-BETA_<priority>-<rank>_<ROLE>_<Name>_DevPlanTicket.md`
  (TICKETLIFECYCLE §2.4): priority `1` for steps 0 and 1, `2` for step 2. Hosted plans use the same form.
- **A request still here** is `dependencies/<project>/<step>-<rank>_<name>.md`, until `transfer ticket`
  moves it to that project's `shortTickets/`. One per project and step. `<step>` is 0, 1 or 2;
  the prefix is a position, so prose cites the `<name>`.
- **Once transferred or planned elsewhere**, the row cites the receiver's file name only, never the old prefix.
- **A ticket another project opened** keeps its own name and is never renamed from here.

## 3. The tickets

One table per Operating Space, in the order of the critical path. Columns: **Step** 0, 1 or 2;
**Kind** `plan` (its `openTickets/`), `short` (its `shortTickets/`, not planned), `request`
(adminSys `dependencies/<project>/`, not transferred; none left since 2026-12-20), `own` (opened by that Operating Space),
`check` (ORX plan, adminSys `openTickets/`); **Status** `done`, `ready` or `waiting`.

**Stage 0a, the sequence to GD.**
1. 2026-12-16: G4, MOLO1 administered.
2. DEV1 ports to MOLO1 what DEV1 built on HTB1 (HT-BETA_1-1_DEV1_SynthcaseMolo1Cgs).
3. DEV2 runs Htb1Takeover: **G3**.
4. DEV1 runs HT-BETA_1-3_DEV1_SynthcaseSplitTwin; what needs neither HTB1 nor G3 starts with item 2.
5. Rehearsal on **2027-01-05**.
6. **GD** on **2027-01-06**. The places of the split twin are in the plan, and in AdditionalSpecs §8.13.2.

### ht-synthcase-1 — hosted in MetaDevSpace, `DevTickets/hosted/ht-synthcase-1/`

| Step | Ticket | Kind | Role | Status | Waits for | Unblocks | Needs |
|---|---|---|---|---|---|---|---|
| 1 | HT-BETA_1-1_DEV1_SynthcaseMolo1Cgs | plan | DEV1 | ready | — | Htb1Takeover; HT-BETA_1-3_DEV1_SynthcaseSplitTwin; synthcase-docs | Port to MOLO1 what ran on HTB1: branch `MOLO1`, deploying the twin as its account; HTB1 replays it by changing only the server name |
| 0 | HT-BETA_1-2_DEV1_SynthcasePocOnHtb1 | plan | DEV1 | waiting | G3 | `htbs-poc-on-htb1`; PocCheck | Point 1: final layout and the twin's account on HTB1; point 3: the `ext*` keys of the gis repository. Tests 10 and 11 did the rest |
| 0 | HT-BETA_1-3_DEV1_SynthcaseSplitTwin | plan | DEV1 | waiting | HT-BETA_1-1_DEV1_SynthcaseMolo1Cgs; G3; CawaqsToolchain; HT-BETA_1-4_DEV2_SynthcaseCawaqsHtBeta; SplitTwinHosts | GD; PocCheck | Infrastructure `.cgs` of the split twin: private data in `HTB1:/var` held by ORX, public data and the `.bin` on MOLO1, a spooled USRX request |
| 0 | HT-BETA_1-4_DEV2_SynthcaseCawaqsHtBeta | plan | DEV2 | ready | — | HT-BETA_1-3_DEV1_SynthcaseSplitTwin; CawaqsToolchain | cawaqs `HT-BETA` built by pixi, not `C365`; the inputs ported. Point 7 asks DEV1 to fold HT-BETA_1-2 into HT-BETA_1-3 |

### adminSys (here) — `.agent/.local/.dev/DevTickets/`, `openTickets/` and `shortTickets/`

| Step | Ticket | Kind | Role | Status | Waits for | Unblocks | Needs |
|---|---|---|---|---|---|---|---|
| 1 | [CawaqsToolchain](../openTickets/HT-BETA_1-1_DEV2_CawaqsToolchain_DevPlanTicket.md) | plan | DEV2 | ready | — | HT-BETA_1-3_DEV1_SynthcaseSplitTwin | The `build` role on MOLO1, GD's safety net; AdditionalSpecs §8.13.2: a twin builds from its pixi environment |
| 1 | [SplitTwinHosts](../openTickets/HT-BETA_1-2_DEV2_SplitTwinHosts_DevPlanTicket.md) | plan | DEV2 | ready | — | HT-BETA_1-3_DEV1_SynthcaseSplitTwin | AdditionalSpecs §8.13.8 for one twin on two hosts, spec only: what runs as whom, the key between the twin's accounts and its direction (D1), HTB1's temporary writes (D2, D3), the HTAS account on MOLO1 (D4) |
| 1 | [Htb1Takeover](../openTickets/HT-BETA_1-3_DEV2_Htb1Takeover_DevPlanTicket.md) | plan | DEV2 | waiting | HT-BETA_1-1_DEV1_SynthcaseMolo1Cgs | G3; HostAdminCheck | HTB1 saved, then restructured to MOLO1's layout so the MOLO1 deployment replays there. Read its *Proved on MOLO1* first; AlmaLinux not run yet |
| 1 | [synthcase-docs](../shortTickets/synthcase-docs.md) | short | DEV2 | waiting | HT-BETA_1-1_DEV1_SynthcaseMolo1Cgs | — | The worked example of ht-synthcase-1 in `docs/06`; `TUTOS` step 6 checked on a real twin |
| 1 | [HostAdminCheck](../openTickets/HT-BETA_1-4_ORX_HostAdminCheck_DevPlanTicket.md) | check | ORX | waiting | Htb1Takeover | G6 | The check of step 1 |
| 0 | [PocCheck](../openTickets/HT-BETA_1-5_ORX_PocCheck_DevPlanTicket.md) | check | ORX | waiting | GD; G3; HT-BETA_1-2_DEV1_SynthcasePocOnHtb1; `htbs-poc-on-htb1` | G5 | The check of step 0, GD as its line 0 |
| 2 | [GateLevels](../openTickets/HT-BETA_2-1_DEV2_GateLevels_DevPlanTicket.md) | plan | DEV2 | waiting | G6; G7; HostLevelKeys; omniscience-identities-main | G8 | Persons read from atCGS, ORX signed, the operator's level (steps 1 and 4 of atCGS's note) |
| 2 | [identity-profiles](../shortTickets/identity-profiles.md) | short | DEV2 | waiting | G6; `HT-BETA_2-1_DEV4_GitCryptGpg`; `HT-BETA_2-1_HtbsOnAtcgs` | TowardsHtbsCheck | A host and its twins admit `pro`, `perso`, both or a custom set; `asys` installs only admitted keys. Part of GateLevels or its own plan |
| 2 | [TowardsHtbsCheck](../openTickets/HT-BETA_2-2_ORX_TowardsHtbsCheck_DevPlanTicket.md) | check | ORX | waiting | every other row | the goal | The check of the goal |

### HTBS (HydrologicalTwinBetaSeries) — its own `DevTickets/`

| Step | Ticket | Kind | Role | Status | Waits for | Unblocks | Needs |
|---|---|---|---|---|---|---|---|
| 0 | htbs-poc-on-htb1 | short | DEV1 | waiting | GD; G3 | PocCheck | `.cgs` in the layout; `pixi run htas`, then cgitsync; recomposed on a laptop and MOLO1; each `.bin` graded; sensitive data in git-crypt |
| 2 | htbs-gated-release, part A: the atCGS gate | short | DEV1 | waiting | G8 | `HT-BETA_2-1_HtbsOnAtcgs`; part B | Point 1: the `.atcgs` mount, OPX init on the GATE. Cut from the request by `htbs-gated-release-split` (received 2026-12-20) |
| 2 | htbs-gated-release, part B: ALIVE, encrypted DVC data, the release | short | DEV1 | waiting | part A; G9; G10; `HT-BETA_2-1_HtbsOnAtcgs` | TowardsHtbsCheck | Points 2 to 4: ALIVE on the GATE; the DVC data encrypted on disk (point 3 needs `HT-BETA_2-1_DEV4_GitCryptGpg`); the first release |

### HTAS — its own `DevTickets/`

Nothing open. Done: htas-remote-merge.

### cawaqsviz — its own `DevTickets/`

Nothing open. Done: cawaqsviz-to-htbs.

### cawaqs — its own `DevTickets/`

| Step | Ticket | Kind | Role | Status | Waits for | Unblocks | Needs |
|---|---|---|---|---|---|---|---|
| 0 | HT-BETA_1-1_DEV2_CawaqsReadmeToolchain | plan | DEV2 | ready | — | — | The README names the conda-forge compiler `pixi.toml` pins and version 4.4.3; the pixi path from a parent tree needs no system compiler |

### sshKeyGen — its own `DevTickets/`

| Step | Ticket | Kind | Role | Status | Waits for | Unblocks | Needs |
|---|---|---|---|---|---|---|---|
| 1 | HT-BETA_1-5_DEV4_GenkeySecretHandling | plan | DEV4 | ready | — | — | Found unlocking `secrets/`: no key file on disk, no master password through the clipboard, relock by default, sealed backup, identity help |
| 2 | HostLevelKeys | own | DEV4 | waiting | G7 | GateLevels | A key per (host, level), never a repository key |
| 2 | HT-BETA_2-1_DEV4_GitCryptGpg | plan | DEV4 | ready | — | identity-profiles; part B of `htbs-gated-release`; TowardsHtbsCheck | git-crypt in GPG mode, no key left on a host; an `id` class flagging each key `pro` or `perso` |

### atCGS — its own `DevTickets/`

| Step | Ticket | Kind | Role | Status | Waits for | Unblocks | Needs |
|---|---|---|---|---|---|---|---|
| 2 | RolesClarification | own | DEV3 | ready | — | G7; `HT-BETA_2-1_HtbsOnAtcgs` | The vocabulary and `roles show` in atCGS 2.1.0; atCGS's note rewritten in that vocabulary |
| 2 | omniscience-identities-main | own | DEV3 | ready | — | GateLevels | The published identities and the Owner's public key on `main` of `.omniscience`; the owner validates the development first |
| 2 | HT-BETA_2-1_HtbsOnAtcgs | plan | DEV3 | waiting | RolesClarification (atCGS 2.1.0); `htbs-gated-release` part A; `HT-BETA_2-13_DEV3_InclusionProofForVerify`; `HT-BETA_2-1_DEV4_GitCryptGpg` point 2 | G9; G10; part B of `htbs-gated-release`; identity-profiles | cawaqs on GitLab; a USRX on HTBS; verify before publishing; identity profiles at the gate |

### ComplexGitSync — its own `DevTickets/`

| Step | Ticket | Kind | Role | Status | Waits for | Unblocks | Needs |
|---|---|---|---|---|---|---|---|
| 2 | HT-BETA_2-13_DEV3_InclusionProofForVerify | plan | DEV3 | ready (point 1; point 2 waits for `HT-BETA_2-1_HtbsOnAtcgs` point 4) | — | `HT-BETA_2-1_HtbsOnAtcgs` | The ComplexGitSync side of step 7 of atCGS's note; an install restricted to the identity profiles it admits |

### Done

Full cells of these rows are in the [Log](TowardsHTBS_Log.md) §3.

| Ticket | Operating Space | Version | Date |
|---|---|---|---|
| HtbsPixiRebalance | HTBS | HTBS 0.3.0 | 2026-12-14 |
| [HostLevels](../archive/20261214_HostLevels_DevPlanTicket.md) | adminSys | adminSys 0.4.0 | 2026-12-14 |
| [HostInventory](../archive/20261214_HostInventory_DevPlanTicket.md) | adminSys | adminSys 0.5.0 | 2026-12-14 |
| [secrets-first-unlock](../archive/.closedUserTicket/20261214_secrets-first-unlock.md) | adminSys | none, short ticket | 2026-12-14 |
| [git-crypt-keys](../archive/.closedUserTicket/20261215_git-crypt-keys.md) | sshKeyGen | sshKeyGen 1.1.0 | 2026-12-15 |
| [htas-remote-merge](../archive/.closedUserTicket/20261216_htas-remote-merge.md) | HTAS | HTAS 1.3.0 | 2026-12-16 |
| [HostTakeover](../archive/20261216_HostTakeover_DevPlanTicket.md) | adminSys | split, never built | 2026-12-16 |
| [Molo1Takeover](../archive/20261216_Molo1Takeover_DevPlanTicket.md) | adminSys | adminSys 0.6.4 | 2026-12-16 |
| [cawaqsviz-to-htbs](../archive/.closedUserTicket/20261218_cawaqsviz-to-htbs.md) | cawaqsviz | cawaqsviz 004.15 | 2026-12-18 |
| [synthcase-readiness](../archive/.closedUserTicket/20261218_synthcase-readiness.md) | ht-synthcase-1 | none, short ticket | 2026-12-18 |

## 4. The gates

Held by ORX, dated when reached. Evidence is in PocCheck (GD, G5), HostAdminCheck §1 (G1 to G4, G6)
and TowardsHtbsCheck §1 (G7 to G10).

| Gate | Step | Reached when | Opens | Reached on |
|---|---|---|---|---|
| **G1** data places frozen | 1 → 0 | HostLevels's F0 committed (AdditionalSpecs §8.13) | `htbs-poc-on-htb1` point 1 | 2026-12-14 |
| **G2** levels released | 1 | HostLevels archived | Molo1Takeover | 2026-12-14 |
| **G3** HTB1 administered in MOLO1's layout | 1 → 0 | Htb1Takeover archived; the MOLO1 deployment replays on HTB1 | HT-BETA_1-3 run on HTB1; HT-BETA_1-2 point 1; `htbs-poc-on-htb1` run of record | — |
| **G4** MOLO1 administered | 1 → 0 | Molo1Takeover's Gate A | HT-BETA_1-1 points 4 and 5; `htbs-poc-on-htb1` point 3; HostAdminCheck | 2026-12-16 |
| **GD** the split twin shown | 0 | A USRX's request from a laptop returns an answer computed on HTB1 from `/var`, served from MOLO1; rehearsed 2027-01-05 | PocCheck line 0; `htbs-poc-on-htb1` | — (2027-01-06) |
| **G5** proof of concept graded | 0 | PocCheck archived | step 0 done; `htbs-gated-release` part B point 2 | — |
| **G6** hosts administered | 1 | HostAdminCheck archived | GateLevels | — |
| **G7** roles readable | 2 | atCGS 2.1.0 released | GateLevels, HostLevelKeys | — |
| **G8** gated hosts | 2 | GateLevels archived | `htbs-gated-release` part A | — |
| **G9** HTBS gated | 2 | steps 2 and 3 of atCGS's note done | `HT-BETA_2-1_HtbsOnAtcgs` point 2; `htbs-gated-release` part B | — |
| **G10** ALIVE and verified | 2 | steps 5, 6 and 7 done | `htbs-gated-release` part B point 4; TowardsHtbsCheck | — |

## 5. Files and interfaces two roles both touch

| What | Written by | Read by | Rule |
|---|---|---|---|
| Data places and levels (AdditionalSpecs §8.13) | DEV2 | DEV1 | frozen at G1; a later change goes into HTBS's request |
| HTB1 itself | DEV1 (HTAS, tests, HTBS, DVC), DEV2 (`asys`, from Htb1Takeover), ORX (`/var/twin/<account>`) | ORX | no `asys apply` before Htb1Takeover; DEV2 saves HTB1 first; DEV1 told before the first apply |
| MOLO1 itself | DEV2 (`asys`), DEV1 (branch `MOLO1`) | ORX, DEV1 | free to break until step 0 runs there; from G4 a change of its places is told to DEV1 |
| ht-synthcase-1's branch `MOLO1` | DEV1, in its own Operating Space | DEV2 | never written from this tree; between hosts only the server name changes |
| The twin across two hosts (AdditionalSpecs §8.13.2) | DEV1 (infrastructure `.cgs`), DEV2 (SplitTwinHosts, §8.13.8) | ORX, DEV1 | private data only in `HTB1:/var`; temporary writes in `HTB1:/data`; hypercubes in RAM; `.bin` on MOLO1, DEVX only |
| The HTAS server on a host | DEV1 | DEV1, DEV2 | files in the three places of AdditionalSpecs §8.13; bound to `127.0.0.1` behind SSH; DEVX restarts it on each release |
| HTBS's `.cgs` files | DEV1 | DEV2 | one ticket at a time: `htbs-poc-on-htb1`, then `htbs-gated-release` part A, then part B |
| Secrets repository and its format (AdditionalSpecs §8.15) | DEV2 | DEV4, ORX | git-crypt; an address never in clear in a tracked file; genkey writes the SSH `Host` block |
| The git-crypt keys | DEV4 (genkey) | DEV1, DEV2 | ComplexGitSync never unlocks or handles a key; symmetric for step 0, GPG in 2027 |
| `.memory` and `.omniscience` of the twin | DEV1, through cgitsync | DEV2 | the `.memory` risk is accepted for step 0 |
| The JSON of `cgs <LAYER> roles show` | DEV3 (atCGS 2.1.0) | DEV2 | adminSys cites its keys, never writes to atCGS |
| The UniversalKey file | DEV3 (format), DEV4 (`genkey`) | — | adminSys only makes the empty place `/home/<account>/.cgs/.ukey` |
| Key names per (host, level) | DEV4, DEV2 (accounts) | — | a level key opens one level only, if GateLevels D4 so decides |
| cawaqs's compilers on a twin host | DEV1 (`HT-BETA_1-4_DEV2_SynthcaseCawaqsHtBeta`), DEV2 (CawaqsToolchain) | ORX | a twin builds through its pixi environment; the `build` role is GD's safety net until CawaqsToolchain's D1 |
| `TUTOS/Install-a-GATE.md` | DEV2 | — | in rank order, one ticket's lane at a time |

## 6. Working rules

- **This roadmap lands only in adminSys.** Nothing of it is copied into another project.
- **The only channel towards another project is `DevTickets/dependencies/<project>/`**, one ticket
  per project and step, moved by `transfer ticket`. Nobody writes outside this tree. Another
  project's tickets are never renamed from here, and its plans are cited, never edited.
- **Steps 0 and 1 run in parallel.** Step 0 waits for step 1 only at G1 (the layout, from day one),
  G3 (the runs on HTB1, before GD) and G4 (MOLO1). Step 2 opens at G6.
- **HTB1 is never broken.** No `asys apply` runs on HTB1 before Htb1Takeover. Htb1Takeover saves
  HTB1 first and tells DEV1 before its first apply; DEV1 no longer signs each line (owner,
  2026-12-18). Every recipe runs on MOLO1 first.
- **ORX reads another project's state in that project**, at each review, and updates its rows here.
- **Start only a `ready` ticket**, or only the part its *Waits for* cell names as free.
- **Archiving an adminSys ticket of this roadmap updates the roadmap in the same change**: its row
  turns `done`, the rows waiting only for it turn `ready`, and the gate it reaches gets its date.
- **A transferred dependency ticket** is closed here in `archive/.closedUserTicket/`, and its row
  cites the name it got in its project.
- **When TowardsHtbsCheck is archived**, this roadmap is stamped and moved to
  `DevTickets/archive/<YYYYMMDD>_TowardsHTBS_Roadmap.md`, with its deep copy.

## 7. Points still open

A point keeps its number for life. A point settled moves to the [Log](TowardsHTBS_Log.md) §2 under
the same number, with its date. The history of this roadmap is in the Log §1.

<!-- the numbers skip settled points: a new list keeps them -->

2. **RolesClarification's D2** (atCGS) asks the spelling ORX, DEVX, USRX, which the owner used for
   step 1. Closed by RolesClarification: answer it the same way or HostLevels's names change.
3. **sshKeyGen's order of work:** HostLevelKeys first, then GitIdentities (sshKeyGen's own order). Here
   HostLevelKeys waits for G7; ORX reads at each review whether sshKeyGen starts it earlier. Closed by GateLevels.
<!-- the numbers skip settled points: a new list keeps them -->

5. **What HTBS needs of HTAS's pipeline** beyond the server (htas-remote-merge is done, HTAS 1.3.0)
   is asked through `htbs-poc-on-htb1` point 1. Closed by PocCheck.
6. **The lowest grade the proof of concept needs** on HTB1 (PocCheck D1) and the threshold
   (`htbs-poc-on-htb1` point 4). First measure, test 8: about 1e-4 median relative difference,
   AlmaLinux against Ubuntu, first simulated year. Closed by PocCheck.

<!-- the numbers skip settled points: a new list keeps them -->

8. **Containers** come back later, in a plan of their own, not on this road (owner, 2026-12-14).
   No ticket closes it: TowardsHtbsCheck drops it from the road.
9. **HtbsPixiRebalance** is done (HTBS 0.3.0). ORX reads its result in HTBS at PocCheck: a fresh
   install of `htbs-dev-beta.cgs`, `status` READY. Closed by PocCheck.
10. **The HTBS release version** is HTBS's choice (`htbs-gated-release` part B point 4). Closed by that ticket.
11. **Not on this road:** sshKeyGen's `host-memory-clean-up` (delivered in 1.3.0 and 1.3.1, on
    `HT-BETA`, not yet on `main`, which the `.genkey` mount follows), GitIdentities, atCGS's papers and
    the laptops. Nothing waits for it; TowardsHtbsCheck drops it.
<!-- the numbers skip settled points: a new list keeps them -->

14. **Who may call the HTAS server**, and which level of the host a person needs to use cawaqsviz.
    It binds `127.0.0.1` without authentication: accepted for step 0 (HTAS 1.3.0, `docs/remote.md`);
    before a host serves different levels, a Unix socket restricted to the twin's groups, or
    authentication. A USRX reads answers in `/home/<login>/twin/<account>`. Closed by GateLevels.
<!-- the numbers skip settled points: a new list keeps them -->

17. **Pro and perso separated** (owner, 2026-12-16): hosts and Operating Spaces admit one profile, the other,
    both or a customised set (`identity_profile`, step 2). Carried by identity-profiles and by
    `HT-BETA_2-1_DEV4_GitCryptGpg` point 2, `HT-BETA_2-1_HtbsOnAtcgs` point 4, `HT-BETA_2-13_DEV3_InclusionProofForVerify` point 2.
    Open: what *customised* holds, and whether TowardsHtbsCheck waits for it. Closed by identity-profiles.
<!-- the numbers skip settled points: a new list keeps them -->

19. **The read-only plan of HTB1** is the first lane (H0) of Htb1Takeover, no longer of Molo1Takeover
    (owner, 2026-12-16). DEV1 is told before it runs. Closed by Htb1Takeover.
20. **What MOLO1 leaves to HTB1**, written once in Htb1Takeover's section *Proved on MOLO1*: the recipe, the
    pinned pixi, group members in the same run, containers opt-in, `nftables` with fail2ban. **Not proven on
    a real host:** AlmaLinux and RHEL (dnf, firewalld, EPEL, SELinux), a group-writable `/opt/adminSys`. Closed by Htb1Takeover.
<!-- the numbers skip settled points: a new list keeps them -->

22. **Open for the split twin** (2026-12-18). Where the serving HTAS on MOLO1 puts its `temp_directory`, and where
    the public inputs sit on MOLO1: open in HT-BETA_1-3_DEV1_SynthcaseSplitTwin. Who runs the replay of the MOLO1
    deployment on HTB1: open in Htb1Takeover §4. Whether the run's outputs and the DVC cache count as temporary
    writes until the push, and which account runs HTAS on MOLO1 (so who writes under mode `2770`): SplitTwinHosts D3 and D4.
    Closed by HT-BETA_1-3_DEV1_SynthcaseSplitTwin.

23. **A cycle that may come back** (2026-12-20). HT-BETA_2-1_HtbsOnAtcgs, its D3, notes that its point 3 (a graded
    resimulation) sits in part B of `htbs-gated-release`, which now comes after it. Unless D3 is answered
    "wait only for HT-BETA_2-13_DEV3_InclusionProofForVerify, test on a scratch State", the cycle returns.
    Closed by HT-BETA_2-1_HtbsOnAtcgs.
24. **DEV4 in sshKeyGen's plan names:** HT-BETA_1-5_DEV4_GenkeySecretHandling and HT-BETA_2-1_DEV4_GitCryptGpg
    carry the role, while sshKeyGen's own plans carry none. The owner says if the role is dropped there.
    Closed by that answer.
25. **ComplexGitSync's pile rank 2-11 is a gap** (HT-BETA_2-10 then 2-13): no action.

Settled points and the history of this roadmap are in [TowardsHTBS_Log.md](TowardsHTBS_Log.md).
