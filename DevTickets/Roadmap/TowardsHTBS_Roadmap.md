# TowardsHTBS — two demonstrations: the infrastructure on MOLO1, then HTB1 rebuilt and the whole pipeline run there from scratch

*Created: 2026-12-13, rewritten 2026-12-22 (owner)*

*Branch: HT-BETA*

The three-step roadmap, with its ten gates, is archived word for word in
[20261222_TowardsHTBS_Roadmap_threesteps.md](../archive/20261222_TowardsHTBS_Roadmap_threesteps.md). Its history is in [TowardsHTBS_Log.md](TowardsHTBS_Log.md).

## 1. The model

- A twin is `TWX=$PREFIX-$TW-$i`, requestable by `$TWX`. `$TW` is the cgitsync project name, `$i` the instance.
- `TWX` comes as a twin on the GATES of a host, to which any X can make a request. Either X has a ukey or not.
- **No ukey:** public, no entrance. X reads the twin's official reports, nothing else.
- **A ukey:** `asys` configures `TWX` usable by X. X connects by remote ssh (VS Code, QGIS) and the work is done through its profile; a state change is recorded by HTBS.
- **On a host nobody works as X.** Only `as-orx`, `as-devx` and `as-usrx` work, on the twin's places. Knowing X only allows `asys` to allocate the right profile; X reaches nothing but its `$HOME`, and interacts with the Operating Spaces through its profile (owner, 2026-12-22).
- **The profiles' keys are temporary:** ORX makes with genkey a key per profile for the twin's repositories (as-orx the private/distant ones, as-devx the private/local ones, as-usrx the project's), given to a session for a lifetime.
- The ukeys are backed up (`genkey bck-up`, sshKeyGen 2.0.0): a host rebuilt from scratch gets its keys back at once.
- The three profiles ORX, DEVX and USRX are words of adminSys and HTBS. sshKeyGen and ComplexGitSync know none: genkey takes an opaque label (owner, 2026-12-22).

## 2. The road

```mermaid
graph LR
    subgraph M1["M1 — the infrastructure works on MOLO1"]
        S11["SynthcaseMolo1Cgs"]
        S06["SynthcaseCawaqsHtBeta"]
        HE["HostEntry"]
        AP["AccessProfiles"]
        TK["genkey-temp-keys (sshKeyGen)"]
        TC["TwinCli (HTBS)"]
    end
    subgraph M2["M2 — HTB1 rebuilt, the pipeline run there from scratch"]
        HB["Htb1Takeover"]
        PO["SynthcasePocOnHtb1"]
        H04["htbs-poc-on-htb1"]
        HC["HostAdminCheck"]
        PC["PocCheck"]
    end
    TK --> AP
    HE --> TC
    AP --> TC
    S11 --> HB
    AP --> HB
    HB --> G3{{"G3 HTB1 administered"}}
    HB --> HC
    G3 --> PO
    G3 --> H04
    PO --> GD{{"GD pipeline from scratch on HTB1"}}
    H04 --> GD
    GD --> PC
    classDef ready fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    classDef waiting fill:#E0E0E0,color:#222,stroke:#777,stroke-width:1px;
    class S11,S06,HE,AP,TK,TC ready;
    class HB,PO,H04,HC,PC,G3,GD waiting;
```

*State of 2026-12-22. Blue: ready. Grey: waiting. An edge reads "must be done before". Done: G1, G2, G4 (MOLO1 administered, 2026-12-16).*

**M1 is shown when** X with a ukey asks for a twin on MOLO1, `asys` gives it its profile, the work is done over ssh with the profile's temporary keys, and HTBS records the state change; and X without a ukey reads the
reports only. **M2 is shown when** HTB1 is updated to the latest `asys`, restored from the backed-up ukeys, and the same pipeline runs there from an empty host.
GD stays on 2027-01-06 and is now M2's gate (point 27).

## 3. The tickets on the road

Cited as `<DPT|ST>-<OSp>-<ROLE>-<name>`: a plan or short ticket, the Operating Space (`AS` adminSys, `HS` ht-synthcase-1, `HTBS`), the role. ORX is the owner's review role, DEV1 to DEV4 the lanes.

### M1 — MOLO1

| Ticket | Role | Status | Waits for | What it does |
|---|---|---|---|---|
| DPT-HS-DEV1-SynthcaseMolo1Cgs | DEV1 | ready | — | Ports to MOLO1 what ran on HTB1: the twin's recipes, deployed as its account |
| DPT-HS-DEV2-SynthcaseCawaqsHtBeta | DEV2 | ready | — | cawaqs `HT-BETA` built by pixi, so the twin has its compilers |
| [DPT-AS-DEV2-HostEntry](../openTickets/HT-BETA_1-2_DEV2_HostEntry_DevPlanTicket.md) | DEV2 | ready | — | `asys update`, `asys-profile`, `asys register`: no registration, no access |
| `genkey-temp-keys` (request, to write and transfer to sshKeyGen) | DEV4 | ready | — | Temporary keys per opaque label, served to a session by an agent for a lifetime; `list`, `revoke`, `expire`, `--dry-run`; no profile word |
| [DPT-AS-DEV2-AccessProfiles](../openTickets/HT-BETA_1-1_DEV2_AccessProfiles_DevPlanTicket.md) | DEV2 | ready (A, B merged; C on MOLO1); D waits | wave D: `genkey-temp-keys` | The access model under `asys`; wave D is the twin protocol of its §0, with the lane `tw-keys`, the profile-to-label map |
| DPT-HTBS-DEV1-TwinCli | DEV1 | ready (A, B); C waits | wave C: HostEntry; AccessProfiles Gate D | `pixi run twin`: `host-connect`, instantiate or reach, interact, request; `twin deploy manual` |
| [ST-AS-DEV2-synthcase-docs](../shortTickets/synthcase-docs.md) | DEV2 | waiting | SynthcaseMolo1Cgs | The worked example of ht-synthcase-1 in `docs/06` |

### M2 — HTB1

| Ticket | Role | Status | Waits for | What it does |
|---|---|---|---|---|
| [DPT-AS-DEV2-Htb1Takeover](../openTickets/HT-BETA_1-5_DEV2_Htb1Takeover_DevPlanTicket.md) | DEV2 | waiting | SynthcaseMolo1Cgs; AccessProfiles | HTB1 saved, `asys update`, restructured to MOLO1's layout; **G3** |
| DPT-HS-DEV1-SynthcasePocOnHtb1 | DEV1 | waiting | G3 | The twin on HTB1 from scratch: final layout and the twin's account |
| ST-HTBS-DEV1-htbs-poc-on-htb1 | DEV1 | waiting | G3 | HTBS on HTB1: `.cgs` in the layout, `pixi run htas`, each `.bin` graded |
| [DPT-AS-ORX-HostAdminCheck](../openTickets/HT-BETA_1-6_ORX_HostAdminCheck_DevPlanTicket.md) | ORX | waiting | Htb1Takeover | The check of the hosts |
| [DPT-AS-ORX-PocCheck](../openTickets/HT-BETA_1-7_ORX_PocCheck_DevPlanTicket.md) | ORX | waiting | GD | The check of the pipeline |

### Parked — not on the road, nothing deleted

| What | Tickets |
|---|---|
| The twin across two hosts | DPT-HS-DEV1-SynthcaseSplitTwin; [DPT-AS-DEV2-SplitTwinHosts](../openTickets/HT-BETA_1-4_DEV2_SplitTwinHosts_DevPlanTicket.md) |
| atCGS gating, in 2027 | [DPT-AS-DEV2-GateLevels](../openTickets/HT-BETA_2-1_DEV2_GateLevels_DevPlanTicket.md); [ST-AS-DEV2-identity-profiles](../shortTickets/identity-profiles.md); [DPT-AS-ORX-TowardsHtbsCheck](../openTickets/HT-BETA_2-2_ORX_TowardsHtbsCheck_DevPlanTicket.md); `DPT-AT-DEV3-RolesClarification`; `ST-AT-DEV3-omniscience-identities-main`; `DPT-AT-DEV3-HtbsOnAtcgs`; `DPT-CG-DEV3-InclusionProofForVerify`; `ST-HTBS-DEV1-htbs-gated-release` (A, B) |
| adminSys short tickets | backup-class-raid1, group-members-same-run, pixi-pin, private-twin-places |

Done: HostLevels, HostInventory, Molo1Takeover (G4), CawaqsToolchain (closed without the run, point 21), LocalVariables (cgitsync 9.7.0),
GenkeySecretHandling (2.1.0), HostKeys (2.3.0), GitCryptGpg (2.4.0; GitIdentities dropped), htas-remote-merge, cawaqsviz-to-htbs, CawaqsReadmeToolchain. The detail is in the [Log](TowardsHTBS_Log.md) §3.

## 4. The gates

Held by ORX, dated when reached.

| Gate | Reached when | Opens | Reached on |
|---|---|---|---|
| **G4** MOLO1 administered | Molo1Takeover Gate A | M1 | 2026-12-16 |
| **M1** the infrastructure shown on MOLO1 | the test of §2 passes | Htb1Takeover's run | — |
| **G3** HTB1 administered in MOLO1's layout | Htb1Takeover archived; the MOLO1 deployment replays on HTB1 | the runs on HTB1 | — |
| **GD** the pipeline from scratch on HTB1 | the same test as M1, on HTB1, from an empty host | DPT-AS-ORX-PocCheck | — (2027-01-06) |

## 5. Working rules

- **This roadmap lands only in adminSys.** The only channel towards another project is `DevTickets/dependencies/<project>/`, moved by `xos transfer`. Another project's plans are cited, never edited.
- **Start only a `ready` ticket**, or the part its *Waits for* cell names as free.
- **Gate R, roadmap first.** A change of this roadmap is committed and pushed (`pixi run xos commit adminSys`) before any request is written or transferred because of it.
- **Archiving an adminSys ticket of this road updates the roadmap in the same change.**
- **No `asys apply` on HTB1 before Htb1Takeover.** It saves HTB1 first; DEV1 is told before the first apply. Every recipe runs on MOLO1 first.
- **The twin protocol** is written once, in AccessProfiles §0: `TWX=ht-$TW-$i`, each step also done by hand in bash. A plan cites it.
- **Profiles stay out of sshKeyGen and ComplexGitSync:** genkey takes an opaque label (`--level NAME`), cgitsync a variable and a path.

## 6. Points still open

21. **CawaqsToolchain is closed without evidence** (2026-12-22, owner). Rows 3 and 4 never ran on MOLO1: the `build` role is declared, not applied, until MOLO1's next apply.
27. **GD is now M2** (2026-12-22). The split twin across two hosts is parked. Say if GD still means two hosts: SplitTwin and SplitTwinHosts then return to M2.
29. **AccessProfiles D13:** does Htb1Takeover wait for wave D, or only for its Gate C? Closed by AccessProfiles.

Settled points and the history of this roadmap are in [TowardsHTBS_Log.md](TowardsHTBS_Log.md); the earlier points (2 to 26) are in the archived roadmap.
