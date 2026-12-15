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

## Abstract — read this first

**The one-line version.** The goal is unchanged: a first release of HydrologicalTwinBetaSeries
(HTBS) that runs on hosts administered by adminSys, in the atCGS ecosystem. The road to it has three
steps:
- **Step 0, the top priority.** The proof of concept on HTB1 (AlmaLinux), where DEV1 already runs
  HTAS:
  - cawaqsviz reaches the twin from a laptop;
  - HTBS drives HTAS and cawaqs, and cgitsync records each state;
  - another machine recomposes the state;
  - each `.bin` is graded **premium twin**, **accepted twin** or **twin in progress**;
  - the twin's sensitive data sit in a git-crypt repository, whose key sshKeyGen keeps.
- **Step 1, in parallel.** adminSys administers HTB1 and MOLO1 (Debian):
  - ORX, DEVX and USRX declared by hand;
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

**Why it exists.** The work crosses adminSys, HTBS, cawaqsviz, sshKeyGen, atCGS and ComplexGitSync,
and two people. Cutting it into steps takes atCGS off the critical path of the January proof of
concept. Step 0 depends on HTBS, cawaqsviz and sshKeyGen. Step 1 uses sshKeyGen as released:
the secrets repository was first unlocked by hand, and from HostTakeover's lane GK on, by
`genkey crypt-unlock` (sshKeyGen 1.1.0). **This roadmap lives only in
adminSys. It is the owner's compass**, and the only channel towards the other projects is
`DevTickets/dependencies/<project>/` (owner, 2026-12-13).

**Who it is for.** The owner, as ORX at each review and as DEV2, DEV3 and DEV4 before starting a
ticket. DEV1, through the dependency tickets once transferred.

**What you need to do with it.** Start only a `ready` ticket. This week:
- HostLevels, HostInventory and the first unlock of `adminSys-secrets` are done: `$HTB1` and
  `$MOLO1` reach their hosts. DEV2 starts HostTakeover with its lane GK (the `.ukey` place, the
  unlock by genkey, D6), then HTB1.
- git-crypt-keys is done in sshKeyGen. `transfer ticket` moves the two remaining step-0 requests to cawaqsviz and HTBS.

```mermaid
graph TD
    subgraph S0["Step 0: proof of concept on HTB1 (DEV1, DEV4, ORX)"]
        PR["HtbsPixiRebalance<br/>HTBS"]
        D01["0-1 cawaqsviz-to-htbs<br/>cawaqsviz"]
        D02["git-crypt-keys<br/>sshKeyGen 1.1.0"]
        D03["0-3 htbs-poc-on-htb1<br/>HTBS"]
        PC["PocCheck<br/>ORX"]
    end
    subgraph S1["Step 1: HostAdmin (DEV2, ORX)"]
        HL["HostLevels<br/>DEV2"]
        HI["HostInventory<br/>DEV2"]
        SU["secrets-first-unlock<br/>DEV2, owner"]
        HT["HostTakeover<br/>DEV2"]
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
    PR --> D03
    D02 --> D03
    D02 -->|"lane GK: .cgs/.ukey,<br/>genkey crypt-unlock"| HT
    HL -->|"G2"| HT
    HI --> SU
    SU -->|"$HTB1, $MOLO1"| HT
    HT -->|"G3: HTB1 administered"| D03
    HT -->|"G4: MOLO1 administered"| D03
    D01 --> PC
    D03 --> PC
    HT --> HC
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
    class PR,HL,HI,SU,D02 done;
    class HT,D01,RC,OIM,IP,GPG ready;
    class D03,PC,HC,HLK,GL,HR,AT,CK waiting;
```

*State of 2026-12-15. Green: done (archived). Blue: ready (all it waits for is archived). Grey:
waiting. HtbsPixiRebalance (archived in HTBS), HostLevels (adminSys 0.4.0), HostInventory (adminSys
0.5.0), secrets-first-unlock and git-crypt-keys (sshKeyGen 1.1.0) are done; atCGS's DevSpecConformity, which RolesClarification
waited for, was archived in atCGS on 2026-12-13. `0-N`, `2-N`: a dependency ticket of adminSys,
not yet transferred, with its step and its rank. HTBS's and atCGS's step-2 requests depend on each
other point by point, hence the edges both ways.*

---

## 1. The roles

A role is a lane of work, not a person. Each ticket names one.

| Role | Holds | Held by |
|---|---|---|
| **ORX** | The sync of the plans towards the goal: this roadmap, ticket reviews and ranks, the gates G1 to G10, archiving, and the three checks: PocCheck, HostAdminCheck, TowardsHtbsCheck | the owner |
| **DEV1** | HTBS and cawaqsviz: the proof of concept of step 0 on HTB1, and HTBS's part of step 2 | a second person, not the owner, who deployed HTAS on HTB1 |
| **DEV2** | adminSys: host levels, the secrets repository and inventory, the takeover of HTB1 and MOLO1 (step 1), then GateLevels (step 2) | the owner |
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
  - `1-<rank>` is kept for work another project must do for step 1 alone, and none exists: what
    step 1 needs from sshKeyGen is in its step-0 request.
  - Like a rank, the prefix is a position, so prose cites the ticket by its `<name>`. From its
    transfer on, its row cites the name it gets there.
- **A ticket of another project** keeps its own name and is never renamed from here: its role
  exists only in this roadmap.

## 3. The tickets

### Step 0 — the proof of concept on HTB1 (top priority, early January 2027)

| Ticket | Project | Role | Status | Waits for | Unblocks | What the goal needs from it |
|---|---|---|---|---|---|---|
| HtbsPixiRebalance | HTBS | DEV1 | done (archived in HTBS, 2026-12-14) | — | htbs-poc-on-htb1, point 1 (both edit HTBS's `.cgs`): now free | a clean HTBS install: HTAS and cgitsync from pixi at pinned versions, cawaqs at `cawaqs-4.4.3`, 28 repositories (HTBS 0.3.0) |
| [0-1 cawaqsviz-to-htbs](../dependencies/cawaqsviz/0-1_cawaqsviz-to-htbs.md) | cawaqsviz | DEV1 | ready | transfer (target to be given by the owner) | PocCheck | cawaqsviz on a laptop shows the twin on HTB1; DEV1 is on it |
| [git-crypt-keys](../archive/.closedUserTicket/20261215_git-crypt-keys.md) | sshKeyGen | DEV4 | done (sshKeyGen 1.1.0 GitCryptKeys, closed here 2026-12-15, never transferred) | — | htbs-poc-on-htb1 point 5 (free); HostTakeover's lane GK | the git-crypt keys in the UniversalKey (symmetric for now), `genkey crypt-unlock`, a host's address read from `secrets/hosts.toml`; the order HostLevelKeys before GitIdentities may be revisited |
| [0-3 htbs-poc-on-htb1](../dependencies/HydrologicalTwinBetaSeries/0-3_htbs-poc-on-htb1.md) | HTBS | DEV1 | waiting | transfer. Point 1: G1 (reached). Points 2 and 4: may start now, run of record at G3. Point 3: G4 for MOLO1. Point 5: free (git-crypt-keys done) | PocCheck | 1 the `.cgs` in the layout; 2 `pixi run htas` / `htas-dev` then `pixi run cgitsync`; 3 recomposed on a laptop and MOLO1; 4 the grade of each `.bin`; 5 sensitive data in a git-crypt repository |
| [PocCheck](../openTickets/HT-BETA_1-4_ORX_PocCheck_DevPlanTicket.md) | adminSys | ORX | waiting | the two open step-0 requests (cawaqsviz, HTBS) reported done; G3 | G5 | the check of step 0 |

### Step 1 — HostAdmin (in parallel with step 0)

| Ticket | Project | Role | Status | Waits for | Unblocks | What the goal needs from it |
|---|---|---|---|---|---|---|
| [HostLevels](../archive/20261214_HostLevels_DevPlanTicket.md) | adminSys | DEV2 | done (archived, adminSys 0.4.0, 2026-12-14) | — | G1 (its F0): htbs-poc-on-htb1 point 1; G2: HostTakeover | ORX, DEVX, USRX per twin, declared by hand; `/var`, `/data`, `/home/<login>/twin` |
| [HostInventory](../archive/20261214_HostInventory_DevPlanTicket.md) | adminSys | DEV2 | done (archived, adminSys 0.5.0, 2026-12-14; adminSys-secrets created by the owner the same day) | — (unlocked by hand; the switch to genkey is HostTakeover's lane GK) | HostTakeover | the secrets repository, git-crypt, mounted at `secrets/`; HTB1 and MOLO1 in it, reached as `$HTB1`, `$MOLO1` |
| [secrets-first-unlock](../archive/.closedUserTicket/20261214_secrets-first-unlock.md) (short ticket) | adminSys | DEV2 | done (closed 2026-12-14) | — | HostTakeover | HTB1 and MOLO1 in `adminSys-secrets`, encrypted on the remote; the mount unlocked; `$HTB1` and `$MOLO1` reach their hosts by key; proved HostInventory's rows 1 and 3 |
| [HostTakeover](../openTickets/HT-BETA_1-3_DEV2_HostTakeover_DevPlanTicket.md) | adminSys | DEV2 | ready | — (G2 reached, secrets-first-unlock closed) | G3: the run of record of step 0; G4: MOLO1 | lane GK first: the `.ukey` place and the unlock follow genkey, D6 the login and port; then HTB1 taken over without breaking DEV1's work, MOLO1 installed, the data plan `docs/06` |
| [HostAdminCheck](../openTickets/HT-BETA_1-5_ORX_HostAdminCheck_DevPlanTicket.md) | adminSys | ORX | waiting | HostLevels, HostInventory, HostTakeover | G6: step 2 | the check of step 1 |

### Step 2 — HTBS gated by atCGS (2027)

| Ticket | Project | Role | Status | Waits for | Unblocks | What the goal needs from it |
|---|---|---|---|---|---|---|
| RolesClarification | atCGS | DEV3 | ready | — (DevSpecConformity archived there, 2026-12-13) | G7; HostLevelKeys, GateLevels, htbs-on-atcgs | the vocabulary and `roles show` in atCGS 2.1.0; it also rewrites atCGS's note in that vocabulary (its §9.1, which took in the former `road-to-htbs-vocabulary`) |
| omniscience-identities-main (short ticket there) | atCGS | DEV3 | ready | the owner validating the development | GateLevels (signed ORX) | the published identities and the Owner's public key on `main` of `.omniscience` |
| [2-3 inclusion-proof-for-verify](../dependencies/ComplexGitSync/2-3_inclusion-proof-for-verify.md) | ComplexGitSync | DEV3 | ready | transfer | htbs-on-atcgs point 3 | the ComplexGitSync side of step 7 of atCGS's note |
| HostLevelKeys | sshKeyGen | DEV4 | waiting (ranked 1-2 in sshKeyGen, 2026-12-15) | G7 | GateLevels | a key per (host, level), never a repository key |
| [2-4 git-crypt-gpg](../dependencies/sshKeyGen/2-4_git-crypt-gpg.md) | sshKeyGen | DEV4 | ready | transfer | TowardsHtbsCheck | git-crypt in GPG mode, no key left on a host; the heavier management of encrypted repositories |
| [GateLevels](../openTickets/HT-BETA_2-1_DEV2_GateLevels_DevPlanTicket.md) | adminSys | DEV2 | waiting | G6; G7; HostLevelKeys; omniscience-identities-main | G8: htbs-gated-release point 1 on the GATE | persons read from atCGS, ORX signed, the operator's level (steps 1 and 4 of the note) |
| [2-1 htbs-gated-release](../dependencies/HydrologicalTwinBetaSeries/2-1_htbs-gated-release.md) | HTBS | DEV1 | waiting | transfer. Point 1 on the GATE: G8. Point 2: htbs-on-atcgs point 1. Point 4: htbs-on-atcgs point 3 | htbs-on-atcgs; TowardsHtbsCheck | 1 the atCGS gate; 2 ALIVE on the GATE; 3 the DVC data encrypted on disk; 4 the first release |
| [2-2 htbs-on-atcgs](../dependencies/atCGS/2-2_htbs-on-atcgs.md) | atCGS | DEV3 | waiting | transfer; RolesClarification; htbs-gated-release points 1 and 2 | G9, G10 | 1 cawaqs on GitLab; 2 a USRX on HTBS; 3 verify before publishing |
| [TowardsHtbsCheck](../openTickets/HT-BETA_2-2_ORX_TowardsHtbsCheck_DevPlanTicket.md) | adminSys | ORX | waiting | every other row | the goal | the check of the goal |

## 4. The gates

Held by ORX, marked here with their date when reached. Their evidence is in PocCheck (G5),
HostAdminCheck §1 (G1 to G4, G6) and TowardsHtbsCheck §1 (G7 to G10).

| Gate | Step | Reached when | Opens | Reached on |
|---|---|---|---|---|
| **G1** data places frozen | 1 → 0 | HostLevels's F0 committed (AdditionalSpecs §8.13) | htbs-poc-on-htb1 point 1; HostLevels wave A | 2026-12-14 |
| **G2** levels released | 1 | HostLevels archived | HostTakeover | 2026-12-14 |
| **G3** HTB1 administered | 1 → 0 | HostTakeover's Gate A | the run of record of htbs-poc-on-htb1, in the final layout | — |
| **G4** MOLO1 administered | 1 → 0 | HostTakeover archived | htbs-poc-on-htb1 point 3 on MOLO1; HostAdminCheck | — |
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
| HTB1 itself | DEV1 (HTAS, HTBS, DVC data), DEV2 (`asys`) | ORX | DEV1 reads every `asys plan` of HTB1 before an `apply` (HostTakeover D5) |
| HTBS's `.cgs` files | DEV1: htbs-poc-on-htb1, then htbs-gated-release (HtbsPixiRebalance is done) | DEV2 (HostTakeover installs from them) | one ticket at a time, in that order |
| The secrets repository (`secrets/hosts.toml`, `secrets/hosts/<NAME>.toml`) and its format (AdditionalSpecs §8.15) | DEV2 (HostInventory) | DEV4 (genkey reads the addresses), ORX | git-crypt; an address never in clear in a tracked file, a CHANGELOG or a ticket; adminSys writes no SSH `Host` block, genkey does |
| The git-crypt keys | DEV4 (genkey, in the crypt store `~/.cgs/.ukey/<uid>.crypt.ukey`, beside the UniversalKey) | DEV1 and DEV2 (unlock through `genkey crypt-unlock`, lock with `crypt-lock`) | ComplexGitSync never unlocks and never handles a key; a symmetric key passes through a host for the proof of concept only, GPG mode in 2027 |
| `.memory` and `.omniscience` of the twin | DEV1, through `pixi run cgitsync` | DEV2 (their place in `docs/06`) | the `.memory` risk is accepted for step 0 (owner, 2026-12-14) |
| The JSON of `cgs <LAYER> roles show` | DEV3 (atCGS 2.1.0) | DEV2 (GateLevels) | adminSys cites its keys from atCGS's spec, never writes to atCGS |
| The UniversalKey file | DEV3 (format), DEV4 (`genkey`) | — | adminSys only makes the empty place genkey reads, `/home/<account>/.cgs/.ukey` (HostTakeover's lane GK) |
| Key names per (host, level) | DEV4 (names), DEV2 (accounts, GateLevels D4) | — | a level key opens one level only, if D4 so decides |
| `TUTOS/Install-a-GATE.md` (adminSys) | DEV2: HostLevels, HostTakeover, GateLevels | — | in rank order, one ticket's lane at a time |

## 6. Working rules

- **This roadmap lands only in adminSys.** Nothing of it is copied into another project.
- **The only channel towards another project is `DevTickets/dependencies/<project>/`**, one ticket
  per project and step, moved by `transfer ticket`. Nobody writes outside this tree. Another
  project's tickets are never renamed from here, and its plans are cited, never edited.
- **Steps 0 and 1 run in parallel.** Step 0 waits for step 1 only at G1 (the layout, from day one),
  G3 (the run of record on HTB1) and G4 (MOLO1). Step 2 opens at G6.
- **ORX reads another project's state in that project**, at each review, and updates its rows here.
- **Start only a `ready` ticket**, or only the part its *Waits for* cell names as free.
- **Archiving an adminSys ticket of this roadmap updates the roadmap in the same change**: its row
  turns `done`, the rows waiting only for it turn `ready`, and the gate it reaches gets its date.
- **A transferred dependency ticket** is closed here in `archive/.closedUserTicket/`, and its row
  cites the name it got in its project.
- **When TowardsHtbsCheck is archived**, this roadmap is stamped and moved to
  `DevTickets/archive/<YYYYMMDD>_TowardsHTBS_Roadmap.md`, with its deep copy.

## 7. Points still open

1. **Six dependency tickets wait for `transfer ticket`.**
   - Step 0, two: cawaqsviz (`0-1`, whose Operating Space the owner names at transfer) and
     HTBS (`0-3`). Transfer them first: DEV1 needs them this week. (`0-2` git-crypt-keys is done.)
   - Step 2, four: HTBS, atCGS, ComplexGitSync, sshKeyGen.
2. **RolesClarification's D2** (atCGS) asks the spelling ORX, DEVX, USRX. The owner used it for
   step 1 on 2026-12-14. Answer it the same way in atCGS's W0, or HostLevels's names change.
3. **sshKeyGen's order of work.** sshKeyGen re-ranked on 2026-12-15 (1.2.0, after UkeyErgonomics):
   HostLevelKeys 1-2, then GitIdentities 1-3, which still waits for it. Here HostLevelKeys stays in
   step 2 and waits for G7: ORX reads at each review whether sshKeyGen starts it before atCGS 2.1.0.
4. **cawaqs on AlmaLinux.** If the pipeline does not build or run on the RHEL family, a step-0
   request for cawaqs is written (`0-4`).
5. **HTAS.** If HTAS cannot write where the data places say, HTBS asks HTAS in its own channel
   (htbs-poc-on-htb1, point 1).
6. **The lowest grade the proof of concept needs** on HTB1 (PocCheck D1), and the threshold (HTBS,
   htbs-poc-on-htb1 point 4).
7. **Four spec lines still name AsPackageFinal**: CLAUDE.md, `.localSpec/AGENT.md`, AdditionalSpecs
   §1 and audit.md row 2. HostTakeover's Gate B rewrites them (its §3 row 7).
8. **Containers** come back later, in a plan of their own, not on this road (owner, 2026-12-14).
9. **HtbsPixiRebalance** is done: archived in HTBS on 2026-12-14 with HTBS 0.3.0. ORX reads its
   result in HTBS at PocCheck (a fresh install of `htbs-dev-beta.cgs`, `status` READY).
10. **The HTBS release version** is HTBS's choice (htbs-gated-release, point 4).
11. **Not on this road**: sshKeyGen's GitIdentities, atCGS's papers, the laptops (never
    administered by adminSys).
12. **`$HTB1` and `$MOLO1` carry the address only.** `asys hosts env` exports the address, so
    `ssh $HTB1` uses the local login and port 22, and ignores the `login` and `port` of
    `hosts.toml`. It works today because the local login is accepted on both hosts (or set by
    `~/.ssh/config`). Found while closing secrets-first-unlock (2026-12-14). genkey 1.1.0 now writes
    `Host htb1` with the address, port and login of `hosts.toml` (`genkey create --server htb1
    --hosts-file secrets/hosts.toml`). HostTakeover decides, as its D6 (owner, 2026-12-15).
13. **The UniversalKey place differed.** adminSys's twin-host role makes `/home/<account>/.ukey`
    (AdditionalSpecs §8.6), but genkey reads `~/.cgs/.ukey` since sshKeyGen 1.0.0. No host was
    applied yet. HostTakeover's lane GK moves the place before its first `apply` on HTB1 (owner,
    2026-12-15).
