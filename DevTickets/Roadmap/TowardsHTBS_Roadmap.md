# TowardsHTBS — a distributed twin in three steps: the pipeline proof, host administration, then HTBS gated by atCGS

*Created: 2026-12-13*

*Branch: HT-BETA*

## Next up — one line per role (state of 2026-12-22)

Read this first; the rest of the document is the reference. Only `ready` tickets (§3) start.
The critical path to GD (2027-01-06): `DPT-HS-DEV1-SynthcaseMolo1Cgs` and `DPT-AS-DEV2-AccessProfiles`, then `DPT-AS-DEV2-Htb1Takeover` (G3),
then `DPT-HS-DEV1-SynthcaseSplitTwin`. Since 2026-12-22 DPT-AS-DEV2-AccessProfiles is archived only after its wave D, which waits for
`DPT-CG-DEV3-LocalVariables` and `DPT-SK-DEV4-ProfileKeys`; its D13 says whether Htb1Takeover waits for that or only for its Gate C.

A ticket is cited as `<DPT|ST>-<OSp>-<ROLE>-<name>`: where to do what is in the label (§2).

**Tomorrow morning (2026-12-21), owner, DEV2:** close DPT-AS-DEV2-CawaqsToolchain. The work is merged (0.6.8) but
nothing has run on MOLO1. `"build"` is already added to MOLO1's roles and committed in `secrets/`
(commit `7fc5870`, owner, 2026-12-20). What is left, on MOLO1: `cgitsync pull` of the `asys-TS` `.cgs`
to bring that commit, then `asys plan`, `asys apply` twice, and the five `--version` checks as
`ht-synthcase-1`. Only after that: "Ran on" in `README.md` and `TUTOS/Install-a-GATE.md`, archive the
ticket, and update this roadmap (row `done`). The steps are in the STOP block of the ticket.

| Role | Do now | Then | Not yet |
|---|---|---|---|
| **ORX** | No transfer left: every request is a plan or a short ticket in its receiver (2026-12-20). Open questions ahead (§7 points 2, 23, 24) | Answer DPT-AT-DEV3-RolesClarification's D2 (§7 point 2); hold G3 when DPT-AS-DEV2-Htb1Takeover is archived | DPT-AS-ORX-HostAdminCheck (1-6), DPT-AS-ORX-PocCheck (1-7), GD, DPT-AS-ORX-TowardsHtbsCheck (2-2) |
| **DEV1** | `DPT-HS-DEV1-SynthcaseMolo1Cgs`: port to MOLO1 what ran on HTB1. It unblocks everyone else. Then, in HTBS, `DPT-HTBS-DEV1-TwinCli` (1-1, ready for its waves A and B: `pixi run twin`; its run on MOLO1 after DPT-AS-DEV2-HostEntry and DPT-AS-DEV2-AccessProfiles's Gate D). Still to plan, in HTBS: `ST-HTBS-DEV1-htbs-gated-release` (cut in two by `ST-HTBS-DEV1-htbs-gated-release-split`) and `ST-HTBS-DEV1-htbs-poc-on-htb1` | `DPT-HS-DEV1-SynthcaseSplitTwin` (needs G3, DPT-AS-DEV2-CawaqsToolchain, `DPT-HS-DEV2-SynthcaseCawaqsHtBeta`, split-twin-hosts) | `1-2` (G3), `ST-HTBS-DEV1-htbs-poc-on-htb1` (GD, G3), `ST-HTBS-DEV1-htbs-gated-release` parts A and B |
| **DEV2** | In adminSys's rank order: DPT-AS-DEV2-AccessProfiles (1-1: waves A and B merged in 0.7.0, wave C on MOLO1 now; wave D, the second pass of tw-connect, once `DPT-CG-DEV3-LocalVariables` and `DPT-SK-DEV4-ProfileKeys` are archived; answer its D13 before Gate C), DPT-AS-DEV2-HostEntry (1-2, ready: `asys update`, `asys-profile`, `asys register`; answer its D1 to D6), DPT-AS-DEV2-CawaqsToolchain (1-3), DPT-AS-DEV2-SplitTwinHosts (1-4, answer its D1 to D5 first). Elsewhere, ready: `DPT-HS-DEV2-SynthcaseCawaqsHtBeta` (ht-synthcase-1); all four feed GD | DPT-AS-DEV2-Htb1Takeover (1-4) as soon as DEV1 finishes `DPT-HS-DEV1-SynthcaseMolo1Cgs` and DPT-AS-DEV2-AccessProfiles is archived; archiving DPT-AS-DEV2-Htb1Takeover reaches G3; then `ST-AS-DEV2-synthcase-docs` | DPT-AS-DEV2-GateLevels (2-1), `ST-AS-DEV2-identity-profiles` (step 2) |
| **DEV3** | `DPT-CG-DEV3-LocalVariables` (step 1, ready, ComplexGitSync 1-1): DPT-AS-DEV2-AccessProfiles's wave D waits for it. Then plans written and ready, step 2, no deadline: `DPT-AT-DEV3-RolesClarification`, `ST-AT-DEV3-omniscience-identities-main`, `DPT-CG-DEV3-InclusionProofForVerify` (point 1) | `DPT-AT-DEV3-HtbsOnAtcgs` (written, waiting) once DPT-AT-DEV3-RolesClarification, `DPT-CG-DEV3-InclusionProofForVerify`, `ST-HTBS-DEV1-htbs-gated-release` part A and `DPT-SK-DEV4-GitCryptGpg` point 2 are done | everything else |
| **DEV4** | `DPT-SK-DEV4-GenkeySecretHandling` (step 1, sshKeyGen 1-1, running: wave 1 released as 2.0.0), then `DPT-SK-DEV4-HostKeys` wave 1 (1-2, running). sshKeyGen regrouped its plans on 2026-12-20: GenkeySecretHandling absorbs WalletArchive | `DPT-SK-DEV4-ProfileKeys` (step 1, ready, sshKeyGen 1-4, after GitIdentities 1-3): DPT-AS-DEV2-AccessProfiles's wave D waits for it; then `DPT-SK-DEV4-GitCryptGpg` (step 2, no deadline) | `DPT-SK-DEV4-HostKeys` wave 2 (G7) |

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
- **DEV1:** DPT-HS-DEV1-SynthcaseMolo1Cgs, then DPT-HS-DEV1-SynthcaseSplitTwin.
- **DEV2:** DPT-AS-DEV2-AccessProfiles first, then DPT-AS-DEV2-CawaqsToolchain and DPT-AS-DEV2-SplitTwinHosts; DPT-AS-DEV2-Htb1Takeover after DEV1's first plan and DPT-AS-DEV2-AccessProfiles.
- **DEV3, DEV4:** the `ready` rows of atCGS, ComplexGitSync and sshKeyGen.
- **ORX:** the gates (§4), the checks, and the open points (§7).

```mermaid
graph TD
    subgraph SYN["ht-synthcase-1 (DEV1, DEV2)"]
        S11["DPT-HS-DEV1-SynthcaseMolo1Cgs"]
        S12["DPT-HS-DEV1-SynthcasePocOnHtb1"]
        S13["DPT-HS-DEV1-SynthcaseSplitTwin"]
        S06["DPT-HS-DEV2-SynthcaseCawaqsHtBeta"]
    end
    subgraph ADM["adminSys (DEV2, ORX)"]
        AP["DPT-AS-DEV2-AccessProfiles"]
        HB["DPT-AS-DEV2-Htb1Takeover"]
        CT["DPT-AS-DEV2-CawaqsToolchain"]
        STH["DPT-AS-DEV2-SplitTwinHosts"]
        SD["ST-AS-DEV2-synthcase-docs"]
        PC["DPT-AS-ORX-PocCheck"]
        HC["DPT-AS-ORX-HostAdminCheck"]
        GL["DPT-AS-DEV2-GateLevels"]
        IPR["ST-AS-DEV2-identity-profiles"]
        CK["DPT-AS-ORX-TowardsHtbsCheck"]
    end
    subgraph HT["HTBS (DEV1)"]
        H04["ST-HTBS-DEV1-htbs-poc-on-htb1"]
        H21A["htbs-gated-release, part A: the atCGS gate"]
        H21B["htbs-gated-release, part B: ALIVE, encrypted DVC data, the release"]
    end
    subgraph SK["sshKeyGen (DEV4)"]
        PKX["DPT-SK-DEV4-ProfileKeys"]
        K14["DPT-SK-DEV4-GenkeySecretHandling"]
        HLK["DPT-SK-DEV4-HostKeys"]
        K24["DPT-SK-DEV4-GitCryptGpg"]
    end
    subgraph AT["atCGS (DEV3)"]
        RC["DPT-AT-DEV3-RolesClarification"]
        OIM["ST-AT-DEV3-omniscience-identities-main"]
        A22["DPT-AT-DEV3-HtbsOnAtcgs"]
    end
    subgraph CG["ComplexGitSync (DEV3)"]
        LVX["DPT-CG-DEV3-LocalVariables"]
        IP["DPT-CG-DEV3-InclusionProofForVerify"]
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
    G4 --> AP
    AP --> HB
    LVX -->|"wave D"| AP
    PKX -->|"wave D"| AP
    AP -.-> GL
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
    K14 --> HLK
    G7 --> HLK
    K14 --> K24
    HLK --> K24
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
    class S11,S06,AP,CT,STH,K14,RC,OIM,IP,LVX,PKX ready;
    class K24,S12,S13,HB,SD,PC,HC,GL,IPR,CK,H04,H21A,H21B,HLK,A22,G3,GD,G5,G6,G7,G8,G9,G10 waiting;
```

*State of 2026-12-22. Green: done (archived). Blue: ready (all it waits for is archived). Grey:
waiting. Hexagons are gates. Done tickets are not drawn: they are listed in §3, *Done*. HTAS and
cawaqsviz have nothing open. An edge reads "must be done before".*

---

## 1. The roles

A role is a lane of work, not a person. Each ticket names one.

| Role | Holds | Held by | Why |
|---|---|---|---|
| **ORX** | This roadmap, ticket reviews and ranks, the gates G1 to G10 and GD, archiving, the three checks | the owner | the one who decides what the road is |
| **DEV1** | The twins' content: HTAS, cawaqsviz, ht-synthcase-1 (stage 0a), HTBS, then HTBS's part of step 2 | a second person | built and ran the twins on HTB1 (tests 8 to 11); merged HTAS's and cawaqsviz's server work |
| **DEV2** | adminSys: hosts, takeovers, GateLevels; since 2026-12-18 the twins' toolchain (DPT-AS-DEV2-CawaqsToolchain, `DPT-HS-DEV2-SynthcaseCawaqsHtBeta`, `DPT-CW-DEV2-CawaqsReadmeToolchain`) | the owner | the hosts and what a host gives a twin; toolchain holds no hydrology, so GD leans less on DEV1 |
| **DEV3** | atCGS, and the ComplexGitSync work the road needs (step 1: DPT-CG-DEV3-LocalVariables; step 2) | the owner | the owner writes both tools |
| **DEV4** | sshKeyGen: git-crypt keys (step 0), a twin's temporary keys per profile (step 1, DPT-SK-DEV4-ProfileKeys), then GPG mode and keys per (host, level) (step 2) | the owner | the owner writes the keys tool |

ORX, DEV1 and DEV2 are also the names of the accounts of the proof of concept on HTB1. For GD, ORX
on HTB1 holds the twin's private data in `/var` and runs a USRX's execution request.

## 2. How to read a ticket's name

**One ticket has one label in this roadmap**, `<DPT|ST>-<OSp>-<ROLE>-<name>`, and every row and
sentence cites only that one. The label says three things at a glance: what kind of ticket it is, in
which Operating Space it is done, and by which role. It carries no priority and no rank, because a
rank moves at each review (TICKETLIFECYCLE §2.2); the file name keeps them, and a link points to it.

- **`DPT`** a planning ticket (`plan` or `check`), `HT-BETA_<priority>-<rank>_<ROLE>_<Name>_DevPlanTicket.md`
  in the `openTickets/` of its Operating Space (TICKETLIFECYCLE §2.4). **`ST`** a short ticket, in its
  `shortTickets/`, not planned.
- **`<OSp>`** the Operating Space whose `DevTickets/` holds it, by these initials:

| OSp | Operating Space | OSp | Operating Space |
|---|---|---|---|
| `AS` | adminSys (here) | `SK` | sshKeyGen |
| `HS` | ht-synthcase-1 (hosted in MetaDevSpace) | `AT` | atCGS |
| `HTBS` | HydrologicalTwinBetaSeries | `CG` | ComplexGitSync |
| `CW` | cawaqs | | |

- **`<ROLE>`** `ORX`, `DEV1` to `DEV4` (§1). **`<name>`** the ticket's own name, as its file calls it.
- **Example.** `DPT-AS-DEV2-CawaqsToolchain`: a plan, done in adminSys, by DEV2.
  `ST-HTBS-DEV1-htbs-poc-on-htb1`: a short ticket, done in HTBS, by DEV1.
- **A request still here** is `dependencies/<project>/<step>-<rank>_<name>.md` until `transfer ticket`
  moves it; none is left since 2026-12-20. Once transferred, the row cites the receiver's label.
- **A ticket another project opened** keeps its own file name, is never renamed from here, and gets
  a label like any other.
- **A new ticket** gets its label in the row that adds it, and a Log line.

## 3. The tickets

One table per Operating Space, in the order of the critical path. Columns: **Step** 0, 1 or 2;
**Kind** `plan` (its `openTickets/`), `short` (its `shortTickets/`, not planned), `request`
(adminSys `dependencies/<project>/`, not transferred; none left since 2026-12-20), `own` (opened by that Operating Space),
`check` (ORX plan, adminSys `openTickets/`); **Status** `done`, `ready` or `waiting`.

**Stage 0a, the sequence to GD.**
1. 2026-12-16: G4, MOLO1 administered.
2. DEV1 ports to MOLO1 what DEV1 built on HTB1 (DPT-HS-DEV1-SynthcaseMolo1Cgs).
3. DEV2 runs DPT-AS-DEV2-Htb1Takeover: **G3**.
4. DEV1 runs DPT-HS-DEV1-SynthcaseSplitTwin; what needs neither HTB1 nor G3 starts with item 2.
5. Rehearsal on **2027-01-05**.
6. **GD** on **2027-01-06**. The places of the split twin are in the plan, and in AdditionalSpecs §8.13.2.

### ht-synthcase-1 — hosted in MetaDevSpace, `DevTickets/hosted/ht-synthcase-1/`

| Step | Ticket | Kind | Role | Status | Waits for | Unblocks | Needs |
|---|---|---|---|---|---|---|---|
| 1 | DPT-HS-DEV1-SynthcaseMolo1Cgs | plan | DEV1 | ready | — | DPT-AS-DEV2-Htb1Takeover; DPT-HS-DEV1-SynthcaseSplitTwin; ST-AS-DEV2-synthcase-docs | Port to MOLO1 what ran on HTB1: branch `MOLO1`, deploying the twin as its account; HTB1 replays it by changing only the server name |
| 0 | DPT-HS-DEV1-SynthcasePocOnHtb1 | plan | DEV1 | waiting | G3 | `ST-HTBS-DEV1-htbs-poc-on-htb1`; DPT-AS-ORX-PocCheck | Point 1: final layout and the twin's account on HTB1; point 3: the `ext*` keys of the gis repository. Tests 10 and 11 did the rest |
| 0 | DPT-HS-DEV1-SynthcaseSplitTwin | plan | DEV1 | waiting | DPT-HS-DEV1-SynthcaseMolo1Cgs; G3; DPT-AS-DEV2-CawaqsToolchain; DPT-HS-DEV2-SynthcaseCawaqsHtBeta; DPT-AS-DEV2-SplitTwinHosts | GD; DPT-AS-ORX-PocCheck | Infrastructure `.cgs` of the split twin: private data in `HTB1:/var` held by ORX, public data and the `.bin` on MOLO1, a spooled USRX request |
| 0 | DPT-HS-DEV2-SynthcaseCawaqsHtBeta | plan | DEV2 | ready | — | DPT-HS-DEV1-SynthcaseSplitTwin; DPT-AS-DEV2-CawaqsToolchain | cawaqs `HT-BETA` built by pixi, not `C365`; the inputs ported. Point 7 asks DEV1 to fold HT-BETA_1-2 into HT-BETA_1-3 |

### adminSys (here) — `.agent/.local/.dev/DevTickets/`, `openTickets/` and `shortTickets/`

| Step | Ticket | Kind | Role | Status | Waits for | Unblocks | Needs |
|---|---|---|---|---|---|---|---|
| 1 | [DPT-AS-DEV2-AccessProfiles](../openTickets/HT-BETA_1-1_DEV2_AccessProfiles_DevPlanTicket.md) | plan | DEV2 | ready (waves A, B merged in 0.7.0; wave C on MOLO1); wave D waiting | wave D: DPT-CG-DEV3-LocalVariables; DPT-SK-DEV4-ProfileKeys | DPT-AS-DEV2-Htb1Takeover (at Gate C or Gate D, its D13); DPT-AS-DEV2-GateLevels (re-decides its per-twin derivation) | The access model MOLO1 runs since 2026-12-21, taken over by `asys`: profiles as-orx, as-devx, as-usrx (host-wide, `[[person]]` refused), the twins' ACLs, tw-connect; two TUTOS; a README that deploys in four `asys` verbs, from the ORX, DEVX and USRX side. Wave D builds the twin deployment protocol of its §0 (owner spec, 2026-12-22): `TWX=ht-$TW-$i`, `i` always given; four steps, initiate (ORX), configure (DEVX, `htas-dev`), ask (USRX, `htas`), register (ORX, cgitsync), with ORX writing each level's `.cgs`; every step also done by hand in bash; `tw-orx` for ORX, `tw-connect $TW $i [dev]` for the sessions |
| 1 | [DPT-AS-DEV2-HostEntry](../openTickets/HT-BETA_1-2_DEV2_HostEntry_DevPlanTicket.md) | plan | DEV2 | ready | — | DPT-HTBS-DEV1-TwinCli (wave C) | A login enters an administered host: `asys update` to the latest release, `asys-profile` gives the profile, an unknown login is refused with a registration request that ORX accepts with `asys register` (USRX by default); no registration, no access |
| 1 | [DPT-AS-DEV2-CawaqsToolchain](../openTickets/HT-BETA_1-3_DEV2_CawaqsToolchain_DevPlanTicket.md) | plan | DEV2 | ready | — | DPT-HS-DEV1-SynthcaseSplitTwin | The `build` role on MOLO1, GD's safety net; AdditionalSpecs §8.13.2: a twin builds from its pixi environment |
| 1 | [DPT-AS-DEV2-SplitTwinHosts](../openTickets/HT-BETA_1-4_DEV2_SplitTwinHosts_DevPlanTicket.md) | plan | DEV2 | ready | — | DPT-HS-DEV1-SynthcaseSplitTwin | AdditionalSpecs §8.13.8 for one twin on two hosts, spec only: what runs as whom, the key between the twin's accounts and its direction (D1), HTB1's temporary writes (D2, D3), the HTAS account on MOLO1 (D4) |
| 1 | [DPT-AS-DEV2-Htb1Takeover](../openTickets/HT-BETA_1-5_DEV2_Htb1Takeover_DevPlanTicket.md) | plan | DEV2 | waiting | DPT-HS-DEV1-SynthcaseMolo1Cgs; DPT-AS-DEV2-AccessProfiles | G3; DPT-AS-ORX-HostAdminCheck | HTB1 saved, then restructured to MOLO1's layout so the MOLO1 deployment replays there. Read its *Proved on MOLO1* first; AlmaLinux not run yet |
| 1 | [ST-AS-DEV2-synthcase-docs](../shortTickets/synthcase-docs.md) | short | DEV2 | waiting | DPT-HS-DEV1-SynthcaseMolo1Cgs | — | The worked example of ht-synthcase-1 in `docs/06`; `TUTOS` step 6 checked on a real twin |
| 1 | [DPT-AS-ORX-HostAdminCheck](../openTickets/HT-BETA_1-6_ORX_HostAdminCheck_DevPlanTicket.md) | check | ORX | waiting | DPT-AS-DEV2-Htb1Takeover | G6 | The check of step 1 |
| 0 | [DPT-AS-ORX-PocCheck](../openTickets/HT-BETA_1-7_ORX_PocCheck_DevPlanTicket.md) | check | ORX | waiting | GD; G3; DPT-HS-DEV1-SynthcasePocOnHtb1; `ST-HTBS-DEV1-htbs-poc-on-htb1` | G5 | The check of step 0, GD as its line 0 |
| 2 | [DPT-AS-DEV2-GateLevels](../openTickets/HT-BETA_2-1_DEV2_GateLevels_DevPlanTicket.md) | plan | DEV2 | waiting | G6; G7; DPT-SK-DEV4-HostKeys; ST-AT-DEV3-omniscience-identities-main | G8 | Persons read from atCGS, ORX signed, the operator's level (steps 1 and 4 of atCGS's note) |
| 2 | [ST-AS-DEV2-identity-profiles](../shortTickets/identity-profiles.md) | short | DEV2 | waiting | G6; `DPT-SK-DEV4-GitCryptGpg`; `DPT-AT-DEV3-HtbsOnAtcgs` | DPT-AS-ORX-TowardsHtbsCheck | A host and its twins admit `pro`, `perso`, both or a custom set; `asys` installs only admitted keys. Part of DPT-AS-DEV2-GateLevels or its own plan |
| 2 | [DPT-AS-ORX-TowardsHtbsCheck](../openTickets/HT-BETA_2-2_ORX_TowardsHtbsCheck_DevPlanTicket.md) | check | ORX | waiting | every other row | the goal | The check of the goal |

### HTBS (HydrologicalTwinBetaSeries) — its own `DevTickets/`

| Step | Ticket | Kind | Role | Status | Waits for | Unblocks | Needs |
|---|---|---|---|---|---|---|---|
| 1 | DPT-HTBS-DEV1-TwinCli | plan | DEV1 | ready (waves A, B); wave C waiting | wave C: DPT-AS-DEV2-HostEntry; DPT-AS-DEV2-AccessProfiles (Gate D) | — | `pixi run twin`: `host-connect`, then the twin's four steps, instantiate (ORX) or reach, interact (a pipeline request for ORX), request (`htas` for USRX, `htas-dev` for DEVX); the HTBS register; `twin deploy manual`, test 12's bash for any twin |
| 0 | ST-HTBS-DEV1-htbs-poc-on-htb1 | short | DEV1 | waiting | GD; G3 | DPT-AS-ORX-PocCheck | `.cgs` in the layout; `pixi run htas`, then cgitsync; recomposed on a laptop and MOLO1; each `.bin` graded; sensitive data in git-crypt |
| 2 | ST-HTBS-DEV1-htbs-gated-release, part A: the atCGS gate | short | DEV1 | waiting | G8 | `DPT-AT-DEV3-HtbsOnAtcgs`; part B | Point 1: the `.atcgs` mount, OPX init on the GATE. Cut from the request by `ST-HTBS-DEV1-htbs-gated-release-split` (received 2026-12-20) |
| 2 | ST-HTBS-DEV1-htbs-gated-release, part B: ALIVE, encrypted DVC data, the release | short | DEV1 | waiting | part A; G9; G10; `DPT-AT-DEV3-HtbsOnAtcgs` | DPT-AS-ORX-TowardsHtbsCheck | Points 2 to 4: ALIVE on the GATE; the DVC data encrypted on disk (point 3 needs `DPT-SK-DEV4-GitCryptGpg`); the first release |

### HTAS — its own `DevTickets/`

Nothing open. Done: htas-remote-merge.

### cawaqsviz — its own `DevTickets/`

Nothing open. Done: cawaqsviz-to-htbs.

### cawaqs — its own `DevTickets/`

Nothing open. Done: DPT-CW-DEV2-CawaqsReadmeToolchain (DEV2, cawaqs 4.4.4, 2026-12-20).

### sshKeyGen — its own `DevTickets/`

| Step | Ticket | Kind | Role | Status | Waits for | Unblocks | Needs |
|---|---|---|---|---|---|---|---|
| 1 | DPT-SK-DEV4-ProfileKeys | plan | DEV4 | ready | — | DPT-AS-DEV2-AccessProfiles (wave D) | ORX makes with genkey temporary keys per twin and profile in `/var/lib/twin-keys/<account>`: as-orx for the private/distant repositories, as-devx for the private/local ones, as-usrx for the project's (github.com, `htas1` by default); a session gets its profile's keys by an agent with a lifetime, ORX's `tw-orx` all three (deploy mode); `<i>` always given; `create` and `agent` print their plain commands, and a key made by hand is read; `list`, `revoke`, `expire` |
| 1 | DPT-SK-DEV4-GenkeySecretHandling | plan | DEV4 | ready | — | DPT-SK-DEV4-HostKeys (wave 1); DPT-SK-DEV4-GitCryptGpg | One sealed archive of the whole store, to a file or to the wallet; a git-crypt key and the master password from the wallet with no file and no clipboard; relock by default and `crypt-run`; `genkey identity list`. It absorbs sshKeyGen's WalletArchive |
| 1, 2 | DPT-SK-DEV4-HostKeys | own | DEV4 | wave 1 waiting for GenkeySecretHandling; wave 2 waiting for G7 | wave 1 DPT-SK-DEV4-GenkeySecretHandling; wave 2 G7 and atCGS's spelling of the tokens | DPT-SK-DEV4-GitCryptGpg (wave 1); DPT-AS-DEV2-GateLevels (wave 2) | Wave 1: the index of Host records, `genkey deploy`, `adopt`, one key one name (it absorbs UkeyHostDeploy). Wave 2: one key per (host, level), never a repository key (the former HostLevelKeys) |
| 2 | DPT-SK-DEV4-GitCryptGpg | plan | DEV4 | waiting | DPT-SK-DEV4-GenkeySecretHandling; DPT-SK-DEV4-HostKeys wave 1 | ST-AS-DEV2-identity-profiles; part B of `ST-HTBS-DEV1-htbs-gated-release`; DPT-AS-ORX-TowardsHtbsCheck | git-crypt in GPG mode, no key left on a host; an `id` class flagging each key `pro` or `perso`, using the `profile` field HostKeys freezes |

### atCGS — its own `DevTickets/`

| Step | Ticket | Kind | Role | Status | Waits for | Unblocks | Needs |
|---|---|---|---|---|---|---|---|
| 2 | DPT-AT-DEV3-RolesClarification | own | DEV3 | ready | — | G7; `DPT-AT-DEV3-HtbsOnAtcgs` | The vocabulary and `roles show` in atCGS 2.1.0; atCGS's note rewritten in that vocabulary |
| 2 | ST-AT-DEV3-omniscience-identities-main | own | DEV3 | ready | — | DPT-AS-DEV2-GateLevels | The published identities and the Owner's public key on `main` of `.omniscience`; the owner validates the development first |
| 2 | DPT-AT-DEV3-HtbsOnAtcgs | plan | DEV3 | waiting | DPT-AT-DEV3-RolesClarification (atCGS 2.1.0); `ST-HTBS-DEV1-htbs-gated-release` part A; `DPT-CG-DEV3-InclusionProofForVerify`; `DPT-SK-DEV4-GitCryptGpg` point 2 | G9; G10; part B of `ST-HTBS-DEV1-htbs-gated-release`; ST-AS-DEV2-identity-profiles | cawaqs on GitLab; a USRX on HTBS; verify before publishing; identity profiles at the gate |

### ComplexGitSync — its own `DevTickets/`

| Step | Ticket | Kind | Role | Status | Waits for | Unblocks | Needs |
|---|---|---|---|---|---|---|---|
| 1 | DPT-CG-DEV3-LocalVariables | plan | DEV3 | ready | — | DPT-AS-DEV2-AccessProfiles (wave D) | A `.cgs` declares `local_var = { DATA = ... }` and places repositories at `$DATA/...`; each install sets the value with `cgitsync mount DATA=<path>` (or `CGSDATA`, `"."` by default); the State keeps the template, so one recipe serves every host. Under the protocol, ORX's `tw-orx` installs a twin's dev and public trees with `DATA=/data/twin/$TWX`, and `CGSDATA` is the by-hand form |
| 2 | DPT-CG-DEV3-InclusionProofForVerify | plan | DEV3 | ready (point 1; point 2 waits for `DPT-AT-DEV3-HtbsOnAtcgs` point 4) | — | `DPT-AT-DEV3-HtbsOnAtcgs` | The ComplexGitSync side of step 7 of atCGS's note; an install restricted to the identity profiles it admits |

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
| DPT-CW-DEV2-CawaqsReadmeToolchain | cawaqs | cawaqs 4.4.4 | 2026-12-20 |

## 4. The gates

Held by ORX, dated when reached. Evidence is in DPT-AS-ORX-PocCheck (GD, G5), DPT-AS-ORX-HostAdminCheck §1 (G1 to G4, G6)
and DPT-AS-ORX-TowardsHtbsCheck §1 (G7 to G10).

| Gate | Step | Reached when | Opens | Reached on |
|---|---|---|---|---|
| **G1** data places frozen | 1 → 0 | HostLevels's F0 committed (AdditionalSpecs §8.13) | `ST-HTBS-DEV1-htbs-poc-on-htb1` point 1 | 2026-12-14 |
| **G2** levels released | 1 | HostLevels archived | Molo1Takeover | 2026-12-14 |
| **G3** HTB1 administered in MOLO1's layout | 1 → 0 | DPT-AS-DEV2-Htb1Takeover archived; the MOLO1 deployment replays on HTB1 | HT-BETA_1-3 run on HTB1; HT-BETA_1-2 point 1; `ST-HTBS-DEV1-htbs-poc-on-htb1` run of record | — |
| **G4** MOLO1 administered | 1 → 0 | Molo1Takeover's Gate A | HT-BETA_1-1 points 4 and 5; `ST-HTBS-DEV1-htbs-poc-on-htb1` point 3; DPT-AS-ORX-HostAdminCheck | 2026-12-16 |
| **GD** the split twin shown | 0 | A USRX's request from a laptop returns an answer computed on HTB1 from `/var`, served from MOLO1; rehearsed 2027-01-05 | DPT-AS-ORX-PocCheck line 0; `ST-HTBS-DEV1-htbs-poc-on-htb1` | — (2027-01-06) |
| **G5** proof of concept graded | 0 | DPT-AS-ORX-PocCheck archived | step 0 done; `ST-HTBS-DEV1-htbs-gated-release` part B point 2 | — |
| **G6** hosts administered | 1 | DPT-AS-ORX-HostAdminCheck archived | DPT-AS-DEV2-GateLevels | — |
| **G7** roles readable | 2 | atCGS 2.1.0 released | DPT-AS-DEV2-GateLevels, DPT-SK-DEV4-HostKeys | — |
| **G8** gated hosts | 2 | DPT-AS-DEV2-GateLevels archived | `ST-HTBS-DEV1-htbs-gated-release` part A | — |
| **G9** HTBS gated | 2 | steps 2 and 3 of atCGS's note done | `DPT-AT-DEV3-HtbsOnAtcgs` point 2; `ST-HTBS-DEV1-htbs-gated-release` part B | — |
| **G10** ALIVE and verified | 2 | steps 5, 6 and 7 done | `ST-HTBS-DEV1-htbs-gated-release` part B point 4; DPT-AS-ORX-TowardsHtbsCheck | — |

## 5. Files and interfaces two roles both touch

| What | Written by | Read by | Rule |
|---|---|---|---|
| Data places and levels (AdditionalSpecs §8.13) | DEV2 | DEV1 | frozen at G1; a later change goes into HTBS's request. DPT-AS-DEV2-AccessProfiles makes the levels host-wide profiles and adds ACLs, without moving a place (§8.16) |
| The twin deployment protocol (DPT-AS-DEV2-AccessProfiles §0, then AdditionalSpecs §8.16) | DEV2 | DEV1, DEV3, DEV4, ORX | owner spec of 2026-12-22, rigorous: `TWX=ht-$TW-$i`; ORX on `/var/twin/$TWX` with cgitsync, genkey and asys only; DEVX on `/data/twin/$TWX` with `htas-dev` only; USRX on `/home/$TWX` with `htas` only; four steps, each level's `.cgs` written by ORX once the level before it has executed; every step also done by hand in bash. A plan that deploys a twin cites it, never restates it |
| HTB1 itself | DEV1 (HTAS, tests, HTBS, DVC), DEV2 (`asys`, from DPT-AS-DEV2-Htb1Takeover), ORX (`/var/twin/<account>`) | ORX | no `asys apply` before DPT-AS-DEV2-Htb1Takeover; DEV2 saves HTB1 first; DEV1 told before the first apply |
| MOLO1 itself | DEV2 (`asys`), DEV1 (branch `MOLO1`) | ORX, DEV1 | free to break until step 0 runs there; from G4 a change of its places is told to DEV1 |
| ht-synthcase-1's branch `MOLO1` | DEV1, in its own Operating Space | DEV2 | never written from this tree; between hosts only the server name changes |
| The twin across two hosts (AdditionalSpecs §8.13.2) | DEV1 (infrastructure `.cgs`), DEV2 (DPT-AS-DEV2-SplitTwinHosts, §8.13.8) | ORX, DEV1 | private data only in `HTB1:/var`; temporary writes in `HTB1:/data`; hypercubes in RAM; `.bin` on MOLO1, DEVX only |
| The HTAS server on a host | DEV1 | DEV1, DEV2 | files in the three places of AdditionalSpecs §8.13; bound to `127.0.0.1` behind SSH; DEVX restarts it on each release |
| HTBS's `.cgs` files | DEV1 | DEV2 | one ticket at a time: `ST-HTBS-DEV1-htbs-poc-on-htb1`, then `ST-HTBS-DEV1-htbs-gated-release` part A, then part B |
| Secrets repository and its format (AdditionalSpecs §8.15) | DEV2 | DEV4, ORX | git-crypt; an address never in clear in a tracked file; genkey writes the SSH `Host` block |
| The git-crypt keys | DEV4 (genkey) | DEV1, DEV2 | ComplexGitSync never unlocks or handles a key; symmetric for step 0, GPG in 2027 |
| `.memory` and `.omniscience` of the twin | DEV1, through cgitsync | DEV2 | the `.memory` risk is accepted for step 0 |
| The JSON of `cgs <LAYER> roles show` | DEV3 (atCGS 2.1.0) | DEV2 | adminSys cites its keys, never writes to atCGS |
| The UniversalKey file | DEV3 (format), DEV4 (`genkey`) | — | adminSys only makes the empty place `/home/<account>/.cgs/.ukey` |
| Key names per (host, level) | DEV4, DEV2 (accounts) | — | a level key opens one level only, if DPT-AS-DEV2-GateLevels D4 so decides |
| cawaqs's compilers on a twin host | DEV1 (`DPT-HS-DEV2-SynthcaseCawaqsHtBeta`), DEV2 (DPT-AS-DEV2-CawaqsToolchain) | ORX | a twin builds through its pixi environment; the `build` role is GD's safety net until DPT-AS-DEV2-CawaqsToolchain's D1 |
| `TUTOS/Install-a-GATE.md` | DEV2 | — | in rank order, one ticket's lane at a time |

## 6. Working rules

- **This roadmap lands only in adminSys.** Nothing of it is copied into another project.
- **The only channel towards another project is `DevTickets/dependencies/<project>/`**, one ticket
  per project and step, moved by `transfer ticket`. Nobody writes outside this tree. Another
  project's tickets are never renamed from here, and its plans are cited, never edited.
- **Steps 0 and 1 run in parallel.** Step 0 waits for step 1 only at G1 (the layout, from day one),
  G3 (the runs on HTB1, before GD) and G4 (MOLO1). Step 2 opens at G6.
- **HTB1 is never broken.** No `asys apply` runs on HTB1 before DPT-AS-DEV2-Htb1Takeover. DPT-AS-DEV2-Htb1Takeover saves
  HTB1 first and tells DEV1 before its first apply; DEV1 no longer signs each line (owner,
  2026-12-18). Every recipe runs on MOLO1 first.
- **ORX reads another project's state in that project**, at each review, and updates its rows here.
- **Start only a `ready` ticket**, or only the part its *Waits for* cell names as free.
- **Archiving an adminSys ticket of this roadmap updates the roadmap in the same change**: its row
  turns `done`, the rows waiting only for it turn `ready`, and the gate it reaches gets its date.
- **A transferred dependency ticket** is closed here in `archive/.closedUserTicket/`, and its row
  cites the name it got in its project.
- **When DPT-AS-ORX-TowardsHtbsCheck is archived**, this roadmap is stamped and moved to
  `DevTickets/archive/<YYYYMMDD>_TowardsHTBS_Roadmap.md`, with its deep copy.

## 7. Points still open

A point keeps its number for life. A point settled moves to the [Log](TowardsHTBS_Log.md) §2 under
the same number, with its date. The history of this roadmap is in the Log §1.

<!-- the numbers skip settled points: a new list keeps them -->

2. **DPT-AT-DEV3-RolesClarification's D2** (atCGS) asks the spelling ORX, DEVX, USRX, which the owner used for
   step 1. Closed by DPT-AT-DEV3-RolesClarification: answer it the same way or HostLevels's names change.
3. **sshKeyGen's order of work** (regrouped 2026-12-20; DPT-SK-DEV4-ProfileKeys added at 1-4 on 2026-12-22, owner, so that the plans being run keep their ranks): DPT-SK-DEV4-GenkeySecretHandling, DPT-SK-DEV4-HostKeys,
   GitIdentities (not on this road), DPT-SK-DEV4-ProfileKeys, then DPT-SK-DEV4-GitCryptGpg. HostKeys wave 2 waits for G7; ORX reads at each
   review whether sshKeyGen starts it earlier. Closed by DPT-AS-DEV2-GateLevels.
<!-- the numbers skip settled points: a new list keeps them -->

5. **What HTBS needs of HTAS's pipeline** beyond the server (htas-remote-merge is done, HTAS 1.3.0)
   is asked through `ST-HTBS-DEV1-htbs-poc-on-htb1` point 1. Closed by DPT-AS-ORX-PocCheck.
6. **The lowest grade the proof of concept needs** on HTB1 (DPT-AS-ORX-PocCheck D1) and the threshold
   (`ST-HTBS-DEV1-htbs-poc-on-htb1` point 4). First measure, test 8: about 1e-4 median relative difference,
   AlmaLinux against Ubuntu, first simulated year. Closed by DPT-AS-ORX-PocCheck.

<!-- the numbers skip settled points: a new list keeps them -->

8. **Containers** come back later, in a plan of their own, not on this road (owner, 2026-12-14).
   No ticket closes it: DPT-AS-ORX-TowardsHtbsCheck drops it from the road.
9. **HtbsPixiRebalance** is done (HTBS 0.3.0). ORX reads its result in HTBS at DPT-AS-ORX-PocCheck: a fresh
   install of `htbs-dev-beta.cgs`, `status` READY. Closed by DPT-AS-ORX-PocCheck.
10. **The HTBS release version** is HTBS's choice (`ST-HTBS-DEV1-htbs-gated-release` part B point 4). Closed by that ticket.
11. **Not on this road:** sshKeyGen's `host-memory-clean-up` (delivered in 1.3.0 and 1.3.1, on
    `HT-BETA`, not yet on `main`, which the `.genkey` mount follows), GitIdentities, atCGS's papers and
    the laptops. Nothing waits for it; DPT-AS-ORX-TowardsHtbsCheck drops it.
<!-- the numbers skip settled points: a new list keeps them -->

14. **Who may call the HTAS server**, and which level of the host a person needs to use cawaqsviz.
    It binds `127.0.0.1` without authentication: accepted for step 0 (HTAS 1.3.0, `docs/remote.md`);
    before a host serves different levels, a Unix socket restricted to the twin's groups, or
    authentication. A USRX reads answers in `/home/<login>/twin/<account>`. Closed by DPT-AS-DEV2-GateLevels.
<!-- the numbers skip settled points: a new list keeps them -->

17. **Pro and perso separated** (owner, 2026-12-16): hosts and Operating Spaces admit one profile, the other,
    both or a customised set (`identity_profile`, step 2). Carried by ST-AS-DEV2-identity-profiles and by
    `DPT-SK-DEV4-GitCryptGpg` point 2, `DPT-AT-DEV3-HtbsOnAtcgs` point 4, `DPT-CG-DEV3-InclusionProofForVerify` point 2.
    Open: what *customised* holds, and whether DPT-AS-ORX-TowardsHtbsCheck waits for it. Closed by ST-AS-DEV2-identity-profiles.
<!-- the numbers skip settled points: a new list keeps them -->

19. **The read-only plan of HTB1** is the first lane (H0) of DPT-AS-DEV2-Htb1Takeover, no longer of Molo1Takeover
    (owner, 2026-12-16). DEV1 is told before it runs. Closed by DPT-AS-DEV2-Htb1Takeover.
20. **What MOLO1 leaves to HTB1**, written once in DPT-AS-DEV2-Htb1Takeover's section *Proved on MOLO1*: the recipe, the
    pinned pixi, group members in the same run, containers opt-in, `nftables` with fail2ban. **Not proven on
    a real host:** AlmaLinux and RHEL (dnf, firewalld, EPEL, SELinux), a group-writable `/opt/adminSys`. Closed by DPT-AS-DEV2-Htb1Takeover.
<!-- the numbers skip settled points: a new list keeps them -->

21. **DPT-AS-DEV2-CawaqsToolchain waits for the owner's run on MOLO1** (2026-12-20; planned for the morning of 2026-12-21).
    Merged as 0.6.8, not archived: its rows 3 and 4 have no evidence yet. Closed by DPT-AS-DEV2-CawaqsToolchain's archiving.
<!-- the numbers skip settled points: a new list keeps them -->

22. **Open for the split twin** (2026-12-18). Where the serving HTAS on MOLO1 puts its `temp_directory`, and where
    the public inputs sit on MOLO1: open in DPT-HS-DEV1-SynthcaseSplitTwin. Who runs the replay of the MOLO1
    deployment on HTB1: open in DPT-AS-DEV2-Htb1Takeover §4. Whether the run's outputs and the DVC cache count as temporary
    writes until the push, and which account runs HTAS on MOLO1 (so who writes under mode `2770`): DPT-AS-DEV2-SplitTwinHosts D3 and D4.
    Closed by DPT-HS-DEV1-SynthcaseSplitTwin.

23. **A cycle that may come back** (2026-12-20). DPT-AT-DEV3-HtbsOnAtcgs, its D3, notes that its point 3 (a graded
    resimulation) sits in part B of `ST-HTBS-DEV1-htbs-gated-release`, which now comes after it. Unless D3 is answered
    "wait only for DPT-CG-DEV3-InclusionProofForVerify, test on a scratch State", the cycle returns.
    Closed by DPT-AT-DEV3-HtbsOnAtcgs.
24. **DEV4 in sshKeyGen's plan names:** DPT-SK-DEV4-GenkeySecretHandling, DPT-SK-DEV4-HostKeys and
    DPT-SK-DEV4-GitCryptGpg carry the role, while sshKeyGen's own plans carry none. The owner says if the role is dropped there.
    Closed by that answer.
25. **ComplexGitSync's pile rank 2-11 is a gap** (HT-BETA_2-10 then 2-13): no action.

Settled points and the history of this roadmap are in [TowardsHTBS_Log.md](TowardsHTBS_Log.md).
