# TowardsHTBS — a person asks a twin by its name with htbs, a GATE serves it: first MOLO1, then HTB1 rebuilt from scratch

*Created: 2026-12-13, rewritten 2026-12-24 (owner)*

*Branch: HT-BETA*

The roadmap of 2026-12-22 (two demonstrations, M1 by hand) is archived word for word in
[20261224_TowardsHTBS_Roadmap_byhand.md](../archive/20261224_TowardsHTBS_Roadmap_byhand.md). The history is in [TowardsHTBS_Log.md](TowardsHTBS_Log.md).

## 1. The model

**htbs is the twin API on the client side. A GATE operates the back end.** X runs one command, `pixi run htbs tw-connect NAME`, and never logs into the machinery behind it.
On the GATE, htbs is converted into the CLI of X's profile: `htas` for a USRX, `htas-dev` for a DEVX.

```mermaid
graph LR
    subgraph X["Client: X's machine"]
        H["htbs tw-connect NAME"]
        K["genkey: who X is"]
        L["local space ~/.cgs/htbs-TS<br/>STATE checked by its Merkle root"]
    end
    subgraph G["GATE: MOLO1, then HTB1"]
        A["asys: serves tw-connect"]
        O["as-orx: /var/.cgs/htbs-TS/TW<br/>cgitsync records STATE, i++"]
        U["USRX: htas, /home/TWX"]
        D["DEVX: htas-dev, /data/TWX"]
    end
    K --> H
    H -->|"ssh: tw-connect NAME"| A
    A --> O
    O --> U
    O --> D
    A -->|"one TOML answer, with STATE"| L
```

**Names** (owner, 2026-12-23; they replace `TWX=ht-$TW-$i` with `i` an instance number):

| Name | Is | For synthcase |
|---|---|---|
| `NAME` | what X types | `synthcase` |
| `TW` | the twin, `PREFIX-NAME` | `ht-synthcase` |
| `i` | the twin's state counter, kept by as-orx; it only grows | `1` |
| `TWX` | the twin in its state `i`, `NAME-i` | `synthcase-1` |
| `STATE` | `PREFIX-NAME-i.gts`, the GitTree State, identified by its Merkle root | `ht-synthcase-1.gts` |

**Who X is decides what X gets:**

| X has | X gets |
|---|---|
| no ukey, public twin | a clone of the public repository; no GATE is asked |
| no ukey, private twin | *Private twin only*: htbs makes the ukey through genkey, in a terminal |
| a ukey the GATE does not know | a registration request to send to ORX: no registration, no access |
| a registered key | the twin, served for X's profile |

**What does not change.** Only `as-orx`, `as-devx` and `as-usrx` work on a twin's places, and nobody logs in as a profile. Every step can also be done by hand in bash.
sshKeyGen and ComplexGitSync know no profile: genkey takes an opaque label.

**What genkey now gives the road** (sshKeyGen 2.7.0; nothing is left to do there):

| Since | It gives | Used for |
|---|---|---|
| 2.2, 2.3 | `deploy`, `adopt`, the sealed index, one key per label | HTB1 rebuilt gets its keys and ssh blocks back (`bck-up load --deploy`) |
| 2.4 | git-crypt by GPG, one sealed key per repository | the twin's sensitive data |
| 2.5 | `genkey temp`: ssh keys that end, one per name and repository, served by an agent | the keys of as-orx (write on the pipeline repository), as-devx and as-usrx (read) |
| 2.6 | the final clean-up of a machine's memory | what a session leaves on a host |
| 2.7 | the same temporary keys in GPG | a profile that opens an encrypted repository for a time |

## 2. The road

```mermaid
graph LR
    subgraph M1["M1: MOLO1 serves htbs"]
        AP["DPT_AS_AccessProfiles Gate C<br/>DEV2"]
        GS["DPT_AS_GateServe<br/>DEV2"]
        L0["DPT_HTBS_TwConnect lane L0<br/>ORX"]
        TC["DPT_HTBS_TwConnect wave C<br/>DEV1"]
    end
    subgraph M2["M2: HTB1 rebuilt, then serves htbs"]
        HE["DPT_AS_HostEntry<br/>DEV2"]
        CQ["DPT_HS_SynthcaseCawaqsHtBeta<br/>DEV2"]
        HB["DPT_AS_Htb1Takeover<br/>DEV2"]
        H04["ST_HTBS_htbs-poc-on-htb1<br/>DEV1"]
        HC["DPT_AS_HostAdminCheck<br/>ORX"]
        PC["DPT_AS_PocCheck<br/>ORX"]
    end
    TK["DPT_SK_TempKeys, TempGpgKeys<br/>DEV4"] --> GS
    CL["htbs client 0.7.0<br/>DEV1"] --> TC
    AP --> GS
    GS --> TC
    L0 --> TC
    TC --> GM1{{"M1 served by MOLO1<br/>ORX"}}
    GM1 --> HB
    HE -.-> HB
    HB --> G3{{"G3 HTB1 administered<br/>ORX"}}
    HB --> HC
    G3 --> H04
    CQ --> H04
    H04 --> GD{{"GD served by HTB1, from scratch<br/>ORX"}}
    GD --> PC
    classDef done fill:#2E7D32,color:#fff,stroke:#111,stroke-width:2px;
    classDef ready fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    classDef waiting fill:#E0E0E0,color:#222,stroke:#777,stroke-width:1px;
    class TK,CL done;
    class AP,GS,L0,HE,CQ ready;
    class TC,HB,H04,HC,PC,G3,GD,GM1 waiting;
```

*State of 2026-12-24. Green: done. Blue: ready. Grey: waiting. The last line of a box is its role: ORX the owner's review role, DEV1 twins and HTBS, DEV2 adminSys, DEV3 atCGS and ComplexGitSync, DEV4 sshKeyGen.
A plain edge reads "must be done before"; a dotted one, "helps, does not block".*

**M1 is shown when** MOLO1 serves `pixi run htbs tw-connect synthcase` to DEV1 (rows 10 and 11 of TwConnect):
1. with no ukey, DEV1 is refused and makes one; with a ukey, DEV1 gets the registration request;
2. ORX registers DEV1, and the same command is then served;
3. DEV1 holds `ht-synthcase-1.gts`, its Merkle root is the one as-orx recorded, and `/home/synthcase-1` opens in VS Code;
4. the pipeline repository holds that state and its release tag, pushed with as-orx's temporary key.

A step that fails is done by hand in bash, and the tool is corrected after.

**M2 is shown when** HTB1, saved, rebuilt by the latest `asys` and given its keys back by genkey, serves the same command (`--gate HTB1`) and runs the pipeline there from an empty host. That is GD, on 2027-01-06.

**The critical path is DPT_AS_GateServe.** The client is released and tested against a fake GATE; no real GATE answers it yet.

## 3. The tickets on the road

Cited as `<DPT|ST>_<OSp>_<task>`: a planning ticket or a short ticket, the Operating Space (`AS` adminSys, `HS` ht-synthcase-1, `HTBS`, `SK` sshKeyGen), the task as its file calls it.

### M1 — MOLO1 serves htbs

| Ticket | Role | Status | Waits for | What it does |
|---|---|---|---|---|
| [DPT_AS_AccessProfiles](../openTickets/HT-BETA_1-1_DEV2_AccessProfiles_DevPlanTicket.md) | DEV2 | ready (Gate C) | — | The closure of the profiles and ACLs on MOLO1; it ends there, wave D is dropped |
| [DPT_AS_GateServe](../openTickets/HT-BETA_1-2_DEV2_GateServe_DevPlanTicket.md) | DEV2 | ready (plan written; D1 to D8 for the owner) | its run on MOLO1: AccessProfiles Gate C | The GATE side of `tw-connect`: registration by key, the state counter, the delivery to each profile, the answer |
| DPT_HTBS_TwConnect, lane L0 | ORX | ready (`ht-synthcase` exists) | — | Left: `ht-synthcase-pipeline`, the branch (point 33) and the two temporary keys |
| DPT_HTBS_TwConnect, wave C | DEV1 | waiting | L0; GateServe | The run on MOLO1, host level and repository level: **M1** |

### M2 — HTB1 serves htbs, from scratch

| Ticket | Role | Status | Waits for | What it does |
|---|---|---|---|---|
| [DPT_AS_HostEntry](../openTickets/HT-BETA_1-3_DEV2_HostEntry_DevPlanTicket.md) | DEV2 | ready | — | `asys update` only; registration and the profile answer moved to GateServe |
| DPT_HS_SynthcaseCawaqsHtBeta | DEV2 | ready | — | cawaqs `HT-BETA` built by pixi, so the pipeline runs with no host compiler |
| [DPT_AS_Htb1Takeover](../openTickets/HT-BETA_1-5_DEV2_Htb1Takeover_DevPlanTicket.md) | DEV2 | waiting | M1 | HTB1 saved, then brought to MOLO1's layout: **G3** |
| ST_HTBS_htbs-poc-on-htb1 | DEV1 | waiting | G3; SynthcaseCawaqsHtBeta | HTB1 as the GATE, the pipeline run there, each `.bin` graded: **GD** |
| [DPT_AS_HostAdminCheck](../openTickets/HT-BETA_1-6_ORX_HostAdminCheck_DevPlanTicket.md) | ORX | waiting | Htb1Takeover | The check of the hosts |
| [DPT_AS_PocCheck](../openTickets/HT-BETA_1-7_ORX_PocCheck_DevPlanTicket.md) | ORX | waiting | GD | The check of the pipeline |
| [ST_AS_synthcase-docs](../shortTickets/synthcase-docs.md) | DEV2 | waiting | M1 | The worked example of a served twin in `docs/06` |

### Dropped on 2026-12-24 (owner)

| Ticket | Why |
|---|---|
| [DPT_AS_SplitTwinHosts](../archive/20261224_SplitTwinHosts_DevPlanTicket.md), DPT_HS_SynthcaseSplitTwin | The demonstration is one GATE at a time; a twin across two hosts is not on this road |
| DPT_HS_SynthcaseMolo1Cgs | The GATE delivers the twin, from `ht-synthcase`; no recipe is written per host |
| DPT_HS_SynthcasePocOnHtb1 | GD is the same served command with HTB1 as the GATE |
| AccessProfiles wave D (`tw-orx`, `tw-keys`, the four steps) | GateServe replaces it |

### Parked — atCGS gating, in 2027

[DPT_AS_GateLevels](../openTickets/HT-BETA_2-1_DEV2_GateLevels_DevPlanTicket.md); [ST_AS_identity-profiles](../shortTickets/identity-profiles.md); [DPT_AS_TowardsHtbsCheck](../openTickets/HT-BETA_2-2_ORX_TowardsHtbsCheck_DevPlanTicket.md);
DPT_AT_RolesClarification; ST_AT_omniscience-identities-main; DPT_AT_HtbsOnAtcgs; DPT_CG_InclusionProofForVerify; ST_HTBS_htbs-gated-release (A, B).
Off the road in adminSys: backup-class-raid1, group-members-same-run, pixi-pin, private-twin-places.

### Done

- **The client:** TwConnect waves 0 to B (HTBS 0.4.0 to 0.6.6), DPT_HTBS_TwConnectIntegration (0.7.0). DPT_HTBS_TwinCli superseded.
- **The keys:** GenkeySecretHandling (2.1.0), HostKeys (2.3.0), GitCryptGpg (2.4.0), DPT_SK_TempKeys (2.5.0), FinalCleanup (2.6.0), TempGpgKeys (2.7.0).
- **The hosts and tools:** HostLevels, HostInventory, Molo1Takeover (G4), CawaqsToolchain (closed without the run, point 21), LocalVariables (cgitsync 9.7.0), htas-remote-merge, cawaqsviz-to-htbs, CawaqsReadmeToolchain.

The detail is in the [Log](TowardsHTBS_Log.md) §3.

## 4. The gates

Held by ORX, dated when reached.

| Gate | Reached when | Opens | Reached on |
|---|---|---|---|
| **G4** MOLO1 administered | Molo1Takeover Gate A | M1 | 2026-12-16 |
| **M1** MOLO1 serves htbs | the four points of §2 | DPT_AS_Htb1Takeover's run | — |
| **G3** HTB1 administered in MOLO1's layout | DPT_AS_Htb1Takeover archived | the runs on HTB1 | — |
| **GD** HTB1 serves htbs, from scratch | M1's four points with `--gate HTB1`, and the pipeline run there from an empty host | DPT_AS_PocCheck | — (2027-01-06) |

## 5. Working rules

- **This roadmap lands only in adminSys.** The only channel towards another project is `DevTickets/dependencies/<project>/`, moved by `xos transfer`. Another project's plans are cited, never edited.
- **Start only a `ready` ticket**, or the part its *Waits for* cell names as free.
- **Gate R, roadmap first.** A change of this roadmap is committed and pushed (`pixi run xos commit adminSys`) before any request is written or transferred because of it.
- **Archiving an adminSys ticket of this road updates the roadmap in the same change.**
- **No `asys apply` on HTB1 before DPT_AS_Htb1Takeover.** It saves HTB1 first; DEV1 is told before the first apply. Every recipe runs on MOLO1 first.
- **One contract between client and GATE:** the request and the answer HTBS documents in `docs/tw-connect.md` (§6, §7). Whoever changes one side sends a request to the other first.
- **htbs never runs asys, and asys never runs on X's machine.**

## 6. Points still open

21. **CawaqsToolchain is closed without evidence** (2026-12-22, owner). Rows 3 and 4 never ran on MOLO1: the `build` role is declared, not applied, until MOLO1's next apply.
30. **Which repository gets cawaqs `HT-BETA`?** SynthcaseCawaqsHtBeta changes ht-synthcase-1, and L0 was to make `ht-synthcase` from it; the tips of its two branches are not commits of ht-synthcase-1 (2026-12-24). Proposed: L0 now, for M1; the cawaqs change then lands in `ht-synthcase`, for M2.
31. **Does M1 also show a DEVX?** The client accepts both profiles; TwConnect D7 serves a USRX only in the proof of concept. Proposed: a USRX is enough for M1, a DEVX (`htas-dev`) is shown by GD.
32. **PocCheck and HostAdminCheck still check the old layout** (the split twin, the four steps). ORX rewrites their rows once M1 is reached.
33. **The branch of `ht-synthcase`.** On 2026-12-24 it has `main` and `1-poc-06.01`, no `HT-BETA`; htbs accepts only `HT-BETA` or `main` from a GATE. Proposed: ORX pushes `HT-BETA` from `1-poc-06.01`, in L0.

Points 27 and 29 are settled. They, and the older ones, are in [TowardsHTBS_Log.md](TowardsHTBS_Log.md) §2.
