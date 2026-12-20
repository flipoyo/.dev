# TowardsHTBS Log — the annex of the roadmap: its history, the settled points and the detail of the tickets done

*Created: 2026-12-20*

*Branch: HT-BETA*

## Abstract — read this first

**What this document is.** The annex of [TowardsHTBS_Roadmap.md](TowardsHTBS_Roadmap.md) (TICKETLIFECYCLE §8). On 2026-12-20 the plan RoadmapReadability rewrote the roadmap by Operating Space and moved here, **word for word**, what describes the past: the history of the roadmap, the settled points, the full cells of the tickets done or split, and the prose the new roadmap shortens. Nothing here is a rule or a plan: the roadmap is the compass, this is the memory.

**Why it exists.** The roadmap had grown to 519 lines and 7,756 words, most of them the past. A reader who needs the state of the road reads the roadmap; one who needs to know why a point is settled, or what a ticket delivered, comes here. Each item is headed by its ticket name or its point number, so a search finds it.

**What you will find.**
- 1: the history of the roadmap, one line per change, oldest first;
- 2: the settled points, under the number they keep for life;
- 3: the done and split tickets, with their full cells;
- 4: the prose moved out of the roadmap (abstract and legend of 2026-12-18, Stage 0a places, the old naming of dependency tickets, the long cells of the open rows, the history of open points);
- 5: the check that every line removed from the roadmap is here.

**Who it is for.** The owner and any agent that asks why. Texts are kept as they stood on 2026-12-18 (roadmap at commit c617b9b); links are relative to `DevTickets/Roadmap/`, as before.

```mermaid
graph TD
    RM["TowardsHTBS_Roadmap.md<br/>state, open points, gates"]
    LOG["TowardsHTBS_Log.md<br/>YOU ARE HERE"]
    H["1 History"]
    S["2 Settled points"]
    D["3 Done and split tickets"]
    P["4 Prose moved out"]
    C["5 Check of the move"]
    RM -->|"the past moved to"| LOG
    LOG --> H
    LOG --> S
    LOG --> D
    LOG --> P
    LOG --> C
    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class LOG here;
```

## 1. History of the roadmap

One line per change of this roadmap, oldest first. The state of the day is in the abstract and the
sections above.

| Date | Who | What changed | Request |
|---|---|---|---|
| 2026-12-13 | owner | Roadmap written | — |
| 2026-12-14 | owner | Cut into three steps: steps 0 and 1 in parallel towards a proof of concept in early January 2027, step 2 (HTBS gated by atCGS) in 2027. AsPackageFinal dropped, MachineLevels and FirstGate split, git-crypt required in the proof of concept, one dependency ticket per project and step | [three-step-roadmap](../archive/.closedUserTicket/20261214_three-step-roadmap.md) |
| 2026-12-14 | owner | HtbsPixiRebalance done in HTBS (0.3.0): its row `done`, htbs-poc-on-htb1 no longer waits for it | — |
| 2026-12-15 | owner | Step 0 in two stages, the synthetic case ht-synthcase-1 (0a) then HTBS; htas-remote-merge and synthcase-poc-on-htb1 added; step 0 re-ranked 0-1 HTAS, 0-2 cawaqsviz, 0-3 ht-synthcase-1, 0-4 HTBS; DEV0 is DEV1 | [ht-synthcase](../archive/.closedUserTicket/20261215_ht-synthcase.md) |
| 2026-12-15 | owner | After sshKeyGen 1.1.0 and 1.2.0: a lane GK first in the host takeover (the `.cgs/.ukey` place, `genkey crypt-unlock`), which Molo1Takeover later ran; point 12 became its D6; sshKeyGen re-ranked HostLevelKeys 1-2, GitIdentities 1-3 | — |
| 2026-12-15 | owner | git-crypt-keys implemented in sshKeyGen 1.1.0, closed here, never transferred; htbs-poc-on-htb1 point 5 no longer waits | [git-crypt-keys](../archive/.closedUserTicket/20261215_git-crypt-keys.md) |
| 2026-12-16 | owner | HTB1 must not be broken, MOLO1 goes first: HostTakeover split into Molo1Takeover (1-3, G4 reached and archived the same day) and Htb1Takeover (1-6, G3); `1-1` synthcase-molo1-cgs and the task synthcase-readiness added; open point 16 opened | [molo1-first-deployment](../archive/.closedUserTicket/20261216_molo1-first-deployment.md) |
| 2026-12-16 | DEV1 | htas-remote-merge implemented in HTAS 1.3.0 (PRs #121 and #122, `c27a1e7`), test 9 replayed with the same tables, closed here, never transferred; cawaqsviz-to-htbs point 1 in review; DEV1 is the second person (point 15) | [htas-remote-merge](../archive/.closedUserTicket/20261216_htas-remote-merge.md) |
| 2026-12-17 | owner | After sshKeyGen 1.3.0 and 1.3.1: `host-memory-clean-up` delivered as `genkey local-memory-clean-up` (open point 11); HostLevelKeys 1-1, GitIdentities 1-2; Molo1Takeover shown done | [host-memory-clean-up](../archive/.closedUserTicket/20261216_host-memory-clean-up.md) |
| 2026-12-18 | DEV1, at the owner's request | cawaqsviz-to-htbs done (merge request !102, cawaqsviz 004.15) and closed, never transferred; synthcase-poc-on-htb1 mostly done by test 10, its text now naming Htb1Takeover; HTB1's `~/Programmes` deleted (open point 21) | [cawaqsviz-to-htbs](../archive/.closedUserTicket/20261218_cawaqsviz-to-htbs.md) |
| 2026-12-18 | ORX (owner), plan Molo1FirstDemo M1 | Cleaned: the dated blocks moved here, settled points set apart, open point 1 recounted from `pixi run xos list`; gate C1 of Molo1FirstDemo reached (2026-12-18) | — |
| 2026-12-18 | ORX (owner), plan Molo1FirstDemo M2 | Re-sequenced, MOLO1 first: `1-1` passes to DEV1; Htb1Takeover brings HTB1 to MOLO1's layout (G3, before GD); `0-5` synthcase-split-twin added (DEV1); gate GD, the split twin on 2027-01-06; synthcase-readiness closed (D6); split-twin-hosts and synthcase-docs added (DEV2); the rules of 2026-12-16 lifted for HTB1; gate C2 reached | [synthcase-readiness](../archive/.closedUserTicket/20261218_synthcase-readiness.md) |
| 2026-12-18 | ORX (owner), `merge request` x3, plan Molo1FirstDemo wave 3 | `1-1`, `0-3` and `0-5` transferred to ht-synthcase-1 and planned for DEV1 in MetaDevSpace's hosted/ht-synthcase-1/openTickets (HT-BETA_1-1_DEV1_SynthcaseMolo1Cgs, HT-BETA_1-2_DEV1_SynthcasePocOnHtb1, HT-BETA_1-3_DEV1_SynthcaseSplitTwin); their rows cite the plans; open point 1 counts six dependency tickets still waiting | the three, closed in `archive/.closedUserTicket/20261218_*.md` |
| 2026-12-18 | DEV1 | synthcase-poc-on-htb1 point 5 done on MOLO1 by ht-synthcase-1's test 11 (branch `11-synthcase-molo1-restore`, report `20261218_Report_Molo1Restore.md`): T10 restored from DEV1's home, 24/24 files byte for byte from HTB1's store read only, 28/28 versions, served by HTAS 1.3.0, tables equal to test 10's; left: point 1 (G3) and the gis keys | — |
| 2026-12-18 | owner, `write DevPlanTicket` | cawaqs's compilers: CawaqsToolchain (1-7, DEV2) added, with the `build` role on MOLO1 as GD's safety net and a note in Htb1Takeover's D2; `0-6 synthcase-cawaqs-ht-beta` (ht-synthcase-1 on cawaqs `HT-BETA`, built by pixi) and `0-7 cawaqs-readme-toolchain` added; open point 4 settled; open point 1 counts eight | [cawaqs-dependencies](../archive/.closedUserTicket/20261218_cawaqs-dependencies.md) |
| 2026-12-18 | owner, `write DevPlanTicket` | Readability: plan RoadmapReadability (ORX) to rewrite this roadmap by Operating Space, with the history and settled points in an annex; `0-6` and `0-7` moved from DEV1 to DEV2 (toolchain work to the owner); requests to MetaDevSpace (numbering kept coherent, a generated view) and to `.ticketing` (the roadmap form) | [roadmap-readability](../archive/.closedUserTicket/20261218_roadmap-readability.md) |
| 2026-12-20 | owner, `write DevPlanTicket` | Plan RoadmapReadability (HT-BETA_1-8_ORX) implemented: the roadmap rewritten by Operating Space, its history, settled points and the full cells of the tickets done moved to this Log, plan archived | [roadmap-readability](../archive/.closedUserTicket/20261218_roadmap-readability.md) |

## 2. Settled points

A point keeps its number for life. The numbers below are those of the roadmap's open points, settled with their date.

- **1, first half** (2026-12-18). Three step-0 requests were done and closed here without a
  transfer: [git-crypt-keys](../archive/.closedUserTicket/20261215_git-crypt-keys.md) (2026-12-15),
  [htas-remote-merge](../archive/.closedUserTicket/20261216_htas-remote-merge.md) (2026-12-16) and
  [cawaqsviz-to-htbs](../archive/.closedUserTicket/20261218_cawaqsviz-to-htbs.md) (2026-12-18). The
  prefixes were re-ranked on 2026-12-15, so `0-1` and `0-2` are free.
- **4** (2026-12-18). cawaqs on AlmaLinux built with a `-fpermissive` wrapper around the host's gcc
  14 (ht-synthcase-1's test 8), because the twin mounts cawaqs `C365` (3.65) and builds it outside
  pixi. Settled by the owner's answers to the short ticket
  [cawaqs-dependencies](../archive/.closedUserTicket/20261218_cawaqs-dependencies.md): the twin
  moves to cawaqs `HT-BETA` and builds through its pixi toolchain (`0-6`), which needs no wrapper;
  cawaqs's README is corrected (`0-7`); adminSys writes the rule and the `build` safety net
  (CawaqsToolchain).
- **7** (2026-12-16). The four spec lines that named AsPackageFinal (CLAUDE.md,
  `.localSpec/AGENT.md`, AdditionalSpecs §1, audit.md row 2) were rewritten at Molo1Takeover's
  Gate B (its §3 row 12).
- **12** (2026-12-16). `$HTB1` and `$MOLO1` carry the address only: `asys hosts env` exports it, so
  `ssh $HTB1` ignores the `login` and `port` of `hosts.toml` (found while closing
  secrets-first-unlock, 2026-12-14). Settled by Molo1Takeover's D6: genkey writes the `Host` blocks
  from `hosts.toml` (`genkey create --server <name> --hosts-file secrets/hosts.toml`), the hosts are
  reached as `ssh molo1`, and `$MOLO1` stays the bare address. The owner's `molo1` block, which had
  no address, was filled from `secrets/hosts.toml` by hand, with a backup.
- **13** (2026-12-16). The UniversalKey place: the twin-host role made `/home/<account>/.ukey`, while
  genkey reads `~/.cgs/.ukey`. Settled in adminSys 0.6.0 (Molo1Takeover's lane GK): the role makes
  `/home/<account>/.cgs/.ukey`, and MOLO1 was applied with it; no migration was ever needed.
- **15** (2026-12-16). Who holds DEV1. Answered by DEV1: DEV1 is the second person, not the owner,
  for HTAS, cawaqsviz and ht-synthcase-1; that person merged HTAS's `120-poc-server-mask`. The
  request `ht-synthcase` called the role DEV0 (2026-12-15). §1's *Held by* is right.
- **16** (2026-12-18). Step 0 named HostTakeover after its split, and G3 came later. Closed by
  DEV1's rewrite of `0-3` on 2026-12-18, which names Htb1Takeover and what tests 8 to 10 left; step
  0's row git-crypt-keys now cites Molo1Takeover's lane GK. PocCheck was rewritten on 2026-12-18 by
  lane LT of the plan Molo1FirstDemo (MetaDevSpace). htas-remote-merge's closed short ticket keeps
  its wording of 2026-12-16: a closed ticket is never edited. The order is settled by the
  re-sequencing (§3, *Stage 0a*): MOLO1 first, G3 before GD. **Gate C2** of Molo1FirstDemo, DEV1's
  agreement to the new step 0, was **reached on 2026-12-18** by the owner's answer to D6: DEV1
  agreed.
- **18** (2026-12-18, D6). ht-synthcase-1 was not ready to receive a ticket (owner, 2026-12-16).
  Settled: it receives its requests in MetaDevSpace's hosted ht-synthcase-1, where DEV1 gave a
  standing agreement for their plans; `1-1` passes from DEV2 to DEV1;
  [synthcase-readiness](../archive/.closedUserTicket/20261218_synthcase-readiness.md) is closed, and
  its adminSys half, the former lane C1, is the short ticket synthcase-docs (DEV2).
- **21** (2026-12-18, D9). HTB1's `~/Programmes` was deleted under DEV1 (test 10's report): test 9's
  server `htas9` and H1's store are gone from HTB1. Test 10 lives in `~/10.testcase_synthcase_poc_htb1`
  (store `TWIN10_DATASTORE`, server `htas10`, port 8010). Htb1Takeover's D1 and row 2 now cite test
  10's folder and `htas10`, which DEV1 restarts for row 2.

## 3. Done and split tickets, in full

The cells of the ten tickets done or split, as they stood in the roadmap's section 3 on 2026-12-18.

### Step 0 (done)

| Ticket | Project | Role | Status | Waits for | Unblocks | What the goal needs from it |
|---|---|---|---|---|---|---|
| HtbsPixiRebalance | HTBS | DEV1 | done (archived in HTBS, 2026-12-14) | — | htbs-poc-on-htb1, point 1 (both edit HTBS's `.cgs`): now free | a clean HTBS install: HTAS and cgitsync from pixi at pinned versions, cawaqs at `cawaqs-4.4.3`, 28 repositories (HTBS 0.3.0) |
| [htas-remote-merge](../archive/.closedUserTicket/20261216_htas-remote-merge.md) | HTAS | DEV1 | done (HTAS 1.3.0, PRs #121 and #122, `c27a1e7` on `HT-BETA`; closed here 2026-12-16, never transferred; task 7.5 left to `cli/`'s owner) | — | cawaqsviz-to-htbs point 1 (free); synthcase-poc-on-htb1 point 3 (free); PocCheck | 1 `120-poc-server-mask` merged into `HT-BETA` at 1.3.0; 2 FastAPI and uvicorn in pixi; 3 `temp_directory`, nothing written in `OUTPUTS`; 4 the server's files in the three places; 5 who may call `127.0.0.1:8000` |
| [cawaqsviz-to-htbs](../archive/.closedUserTicket/20261218_cawaqsviz-to-htbs.md) | cawaqsviz | DEV1 | done (merge request !102 into `main`, `3fd819c`, version 004.15, 2026-12-16; rehearsal on HTB1 in ht-synthcase-1's test 10; closed here 2026-12-18, never transferred) | — | PocCheck | 1 `139-poc-server-mask` merged, HTAS pinned at `c27a1e7`; 2 the rehearsal on HTB1, same data tables as a local HTAS; 3 the level a person needs: moved to open point 14; 4 the laptop steps, notebooks README *Case C* |
| [git-crypt-keys](../archive/.closedUserTicket/20261215_git-crypt-keys.md) | sshKeyGen | DEV4 | done (sshKeyGen 1.1.0 GitCryptKeys, closed here 2026-12-15, never transferred) | — | htbs-poc-on-htb1 point 5 (free); Molo1Takeover's lane GK | the git-crypt keys in the UniversalKey (symmetric for now), `genkey crypt-unlock`, a host's address read from `secrets/hosts.toml`; the order HostLevelKeys before GitIdentities may be revisited |

### Step 1 (done or split)

| Ticket | Project | Role | Status | Waits for | Unblocks | What the goal needs from it |
|---|---|---|---|---|---|---|
| [HostLevels](../archive/20261214_HostLevels_DevPlanTicket.md) | adminSys | DEV2 | done (archived, adminSys 0.4.0, 2026-12-14) | — | G1 (its F0): htbs-poc-on-htb1 point 1; G2: Molo1Takeover | ORX, DEVX, USRX per twin, declared by hand; `/var`, `/data`, `/home/<login>/twin` |
| [HostInventory](../archive/20261214_HostInventory_DevPlanTicket.md) | adminSys | DEV2 | done (archived, adminSys 0.5.0, 2026-12-14; adminSys-secrets created by the owner the same day) | — (unlocked by hand; the switch to genkey is Molo1Takeover's lane GK) | Molo1Takeover | the secrets repository, git-crypt, mounted at `secrets/`; HTB1 and MOLO1 in it, reached as `$HTB1`, `$MOLO1` |
| [secrets-first-unlock](../archive/.closedUserTicket/20261214_secrets-first-unlock.md) (short ticket) | adminSys | DEV2 | done (closed 2026-12-14) | — | Molo1Takeover | HTB1 and MOLO1 in `adminSys-secrets`, encrypted on the remote; the mount unlocked; `$HTB1` and `$MOLO1` reach their hosts by key; proved HostInventory's rows 1 and 3 |
| [HostTakeover](../archive/20261216_HostTakeover_DevPlanTicket.md) | adminSys | DEV2 | split (archived 2026-12-16, never implemented) | — | Molo1Takeover, Htb1Takeover | replaced by them: HTB1 must not be broken, MOLO1 goes first |
| [Molo1Takeover](../archive/20261216_Molo1Takeover_DevPlanTicket.md) | adminSys | DEV2 | done (archived 2026-12-16, adminSys 0.6.4; G4 reached 2026-12-16; its last finding fixed in 0.6.5 and the proof written in 0.6.6) | — | G4: the MOLO1 points of step 0; Htb1Takeover (its section *Proved on MOLO1*); HostAdminCheck | lane GK (the `.cgs/.ukey` place, the unlock by genkey, `ssh molo1`), MOLO1 surveyed and administered, then applied three times on three versions (56 changes, then 0, then 0), the data plan `docs/06`, the levels tested with locked test logins; `fail2ban-nftables` fixed in 0.6.5; the `/bin/sh` shell of the test logins accepted |
| [synthcase-readiness](../archive/.closedUserTicket/20261218_synthcase-readiness.md) (short ticket) | ht-synthcase-1 | — | done (closed 2026-12-18 on D6: ht-synthcase-1 receives its requests in MetaDevSpace, DEV1 agreed) | — | 1-1 synthcase-molo1-cgs: its transfer; synthcase-docs (its adminSys half) | owner, 2026-12-16: make ht-synthcase-1 able to receive a ticket, then transfer synthcase-molo1-cgs; settled by D6 (settled point 18) |

## 4. Prose moved out of the roadmap

### 4.1 The abstract and the graph legend, as they stood on 2026-12-18

The abstract, from its first line to the end of *What you need to do with it*:

**The one-line version.** The goal is unchanged: a first release of HydrologicalTwinBetaSeries
(HTBS) that runs on hosts administered by adminSys, in the atCGS ecosystem. The road to it has three
steps:
- **Step 0, the top priority.** The proof of concept on HTB1 (AlmaLinux), where DEV1 already runs
  HTAS. It comes first on the synthetic case ht-synthcase-1 (stage 0a), which ends at gate **GD** on
  2027-01-06: a twin split across two hosts, computed on HTB1 from private data in `/var`, its
  outputs published and served on MOLO1. Then on HTBS:
  - cawaqsviz reaches the twin from a laptop, through HTAS served over HTTP;
  - HTBS drives HTAS and cawaqs, and cgitsync records each state;
  - another machine recomposes the state;
  - each `.bin` is graded **premium twin**, **accepted twin** or **twin in progress**;
  - the twin's sensitive data sit in a git-crypt repository, whose key sshKeyGen keeps.
- **Step 1, in parallel.** adminSys administers MOLO1 (Debian) first, a host free to break, then
  HTB1, restructured to MOLO1's layout before GD (G3):
  - ORX, DEVX and USRX declared by hand;
  - ht-synthcase-1 deployed on MOLO1 by DEV1 from its branch `MOLO1` (`1-1`), then replayed on HTB1
    by changing only the server's name;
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
- the points still open, then those settled;
- the history of its changes (§8), one line each.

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

**What you need to do with it.** Start only a `ready` ticket. On 2026-12-18, after the
re-sequencing of the day (§3, *Stage 0a*):
- **Stage 0a, MOLO1 first.** DEV1 ports to MOLO1 what DEV1 built on HTB1 (`1-1`); DEV2 then
  restructures HTB1 to MOLO1's layout (Htb1Takeover, G3); DEV1 runs the split twin (`0-5`); rehearsal
  on 2027-01-05, GD on 2027-01-06.
- **Transfers.** `1-1`, `0-3` and `0-5` were transferred to ht-synthcase-1 on 2026-12-18 and planned there for DEV1; `0-4` goes to HTBS next (open point 1).
- **Step 1.** HostLevels, HostInventory, secrets-first-unlock and Molo1Takeover are done: MOLO1 is
  administered (G4, 2026-12-16). Htb1Takeover waits for `1-1`; the short ticket split-twin-hosts is
  ready for DEV2, and so is CawaqsToolchain (1-7): the `build` role on MOLO1, the safety net of GD.
- **cawaqs's compilers** (owner, 2026-12-18). A twin builds cawaqs through cawaqs's own pixi
  environment, never with the host's compilers. ht-synthcase-1 moves from cawaqs `C365` (3.65) to
  `HT-BETA` (`0-6`), and cawaqs corrects its README (`0-7`). Both wait for `transfer ticket`.
- **Step 0's other requests.** git-crypt-keys (sshKeyGen 1.1.0), htas-remote-merge (HTAS 1.3.0) and
  cawaqsviz-to-htbs (cawaqsviz 004.15) are done and closed here.

The legend under the graph:

*State of 2026-12-18. Green: done (archived). Blue: ready (all it waits for is
archived). Grey: waiting. HtbsPixiRebalance (archived in HTBS), HostLevels (adminSys 0.4.0), HostInventory (adminSys
0.5.0), secrets-first-unlock, git-crypt-keys (sshKeyGen 1.1.0), htas-remote-merge (HTAS 1.3.0), Molo1Takeover
(adminSys 0.6.4) and cawaqsviz-to-htbs (cawaqsviz 004.15) are done; atCGS's DevSpecConformity, which RolesClarification
waited for, was archived in atCGS on 2026-12-13, and synthcase-readiness was closed on 2026-12-18
(not drawn). CawaqsToolchain, `0-6` and `0-7` were added on 2026-12-18 and wait for nothing. `1-1` is blue: transferred on 2026-12-18 and planned for DEV1, it waits for nothing. synthcase-poc-on-htb1 is grey for G3 (its
point 1); test 11 did its point 5 on MOLO1, and test 10 the rest but the gis keys. GD is a
gate, drawn as a node because PocCheck and htbs-poc-on-htb1 wait for it. `0-N`, `1-N`, `2-N`: a dependency ticket of adminSys,
not yet transferred (but `0-3`, `0-5` and `1-1`, transferred on 2026-12-18 and planned in MetaDevSpace's hosted ht-synthcase-1), with its step and its rank. HTBS's and atCGS's step-2 requests depend on each
other point by point, hence the edges both ways.*

### 4.2 Stage 0a, the places of the split twin

The places of the split twin (owner, D1). `<account>` is `ht-synthcase-1`; "DEVX only" is the twin's
account and its group `devx-<account>`, never a USRX.

| Place | Host | Holds | Who |
|---|---|---|---|
| `/var/twin/<account>` | HTB1 | the private data: the models' parametrisation, in a git-crypt repository unlocked by genkey | held by ORX: only the twin's account, called by ORX; never DEVX or USRX; never leaves HTB1 |
| `/data/twin/<account>` | HTB1 | the run's temporary writes, HTAS's temporary files among them | DEVX only, during the run; deleted after it |
| RAM | HTB1 | the hypercubes | never written to disk |
| `/data/twin/<account>` (`dvc-store/`, `.dvc-cache/`, workspace) | MOLO1 | the published output `.bin` and the releases | DEVX only, never USRX |
| public inputs | MOLO1 | the inputs that are not private | open in `0-5` (open point 22) |
| `/home/<usrx>/twin/<account>` | MOLO1 | the answer (GeoPackage) to that USRX | the USRX reads; which account writes is open (split-twin-hosts) |

Open in `0-5`: where the serving HTAS on MOLO1 puts its own `temp_directory`, and where the public
inputs sit on MOLO1 (open point 22).

### 4.3 How a ticket was named, before the one-name rule

- **A dependency ticket** is `DevTickets/dependencies/<project>/<step>-<rank>_<name>.md` here,
  until `transfer ticket` moves it into that project's `shortTickets/`.
  - **One ticket per project and step**, holding in numbered points all that the project must do in
    that step (owner, 2026-12-14).
  - `<step>` is 0, 1 or 2; `<rank>` is its order within that step, across every project.
  - `1-<rank>` is kept for work another project must do for step 1 alone. Two exist:
    ht-synthcase-1's `synthcase-molo1-cgs` and sshKeyGen's `genkey-secret-handling` (both
    2026-12-16). What step 1 needs from sshKeyGen to run is in its step-0 request; the second only
    records what the first unlock of `secrets/` showed, and nothing waits for it. Since 2026-12-18,
    `1-1` also opens stage 0a: the deployment on MOLO1 that Htb1Takeover replays on HTB1.
  - Like a rank, the prefix is a position, so prose cites the ticket by its `<name>`. From its
    transfer on, its row cites the name it gets there.

### 4.4 The other rows' long cells, word for word

The open rows of section 3, with the cells as they stood before they were cut to 160 characters. Grouped by step, as in the roadmap.

Step 0:

| Ticket | Project | Role | Status | Waits for | Unblocks | What the goal needs from it |
|---|---|---|---|---|---|---|
| 0-3 synthcase-poc-on-htb1 (stage 0a), transferred 2026-12-18: plan HT-BETA_1-2_DEV1_SynthcasePocOnHtb1_DevPlanTicket in MetaDevSpace's hosted/ht-synthcase-1/openTickets | ht-synthcase-1 | DEV1 | waiting, planned for DEV1 (transferred 2026-12-18); test 10 done (2026-12-17, release `ht-synthcase-1-T10`): points 2, 4, 6, 7, point 3 served from HTAS 1.3.0, point 5 on the laptop; test 11 done (2026-12-18, branch `11-synthcase-molo1-restore`): point 5 on MOLO1, T10 restored byte for byte (24/24) and served by HTAS 1.3.0 | Point 1: G3. Point 3's gis keys: the owners of `testcase-coupled-data-gis` | htbs-poc-on-htb1 (its recipe); PocCheck | tests 8 to 10 ran the cycle on HTB1 from DEV1's home. What is left: 1 the final layout and the twin's account (`/data/twin/<account>` for the store), and for GD the places of *Stage 0a* (`0-5`); 3 the `ext*` keys in the gis repository; 5 done for T10 (test 11); a release made in the final layout is restored on MOLO1 with point 1 |
| 0-5 synthcase-split-twin (stage 0a), transferred 2026-12-18: plan HT-BETA_1-3_DEV1_SynthcaseSplitTwin_DevPlanTicket in MetaDevSpace's hosted/ht-synthcase-1/openTickets | ht-synthcase-1 | DEV1 | waiting, planned for DEV1 (transferred 2026-12-18) | The list of private files (D2), the git-crypt repository, the spool script and the MOLO1 side: with `1-1`. The run on HTB1: G3 | GD; PocCheck line 0 | the infrastructure `.cgs` of the split twin, in the places above: public data on MOLO1, private data in `HTB1:/var` held by ORX (D1, D2); a USRX's request dropped by SSH in a spool on HTB1, run by ORX (D3); DEVX restarts HTAS on MOLO1 on the new release (D4); the twin's account pushes to MOLO1's store with its genkey key, through `molo1` (D7) |
| [0-6 synthcase-cawaqs-ht-beta](../dependencies/ht-synthcase-1/0-6_synthcase-cawaqs-ht-beta.md) | ht-synthcase-1 | DEV2 (moved from DEV1, 2026-12-18) | ready | transfer. Point 5's run on HTB1: G3 | `0-5` built the same way on both hosts; CawaqsToolchain's D1 (the end of the safety net) | owner, 2026-12-18: 1 cawaqs on `HT-BETA`, not `C365` (3.65); 2 `pixi run make-cawaqs`, running cawaqs's own `build` with the conda-forge toolchain, and test 10's `-fpermissive` wrapper dropped; 3 the State names the pixi compiler; 4 cawaqs's `.pixi` readable by the account that runs; 5 the inputs ported from 3.65 and a new original for the grades, before 2027-01-05 or GD runs on `C365`; 6 adminSys told |
| [0-7 cawaqs-readme-toolchain](../dependencies/cawaqs/0-7_cawaqs-readme-toolchain.md) | cawaqs | DEV2 | ready | transfer | — | 1 the README names conda-forge gcc 13 where `pixi.toml` says `>=15`; 2 it names 4.4.2 at 4.4.3; 3 the pixi path from a parent tree needs no system compiler |
| [0-4 htbs-poc-on-htb1](../dependencies/HydrologicalTwinBetaSeries/0-4_htbs-poc-on-htb1.md) | HTBS | DEV1 | waiting | transfer. Point 1: G1 (reached). Points 2 and 4: may start now; the run of record follows the recipe after GD, on HTB1 at G3. Point 3: G4 for MOLO1. Point 5: free (git-crypt-keys done) | PocCheck | 1 the `.cgs` in the layout; 2 `pixi run htas` / `htas-dev` then `pixi run cgitsync`; 3 recomposed on a laptop and MOLO1; 4 the grade of each `.bin`; 5 sensitive data in a git-crypt repository |
| [PocCheck](../openTickets/HT-BETA_1-4_ORX_PocCheck_DevPlanTicket.md) | adminSys | ORX | waiting | the step-0 requests reported done (HTAS and cawaqsviz are; ht-synthcase-1 and HTBS are not); G3; GD | G5 | the check of step 0, GD as its line 0 |

Step 1:

| Ticket | Project | Role | Status | Waits for | Unblocks | What the goal needs from it |
|---|---|---|---|---|---|---|
| 1-1 synthcase-molo1-cgs, transferred 2026-12-18: plan HT-BETA_1-1_DEV1_SynthcaseMolo1Cgs_DevPlanTicket in MetaDevSpace's hosted/ht-synthcase-1/openTickets | ht-synthcase-1 | DEV1 | ready, planned for DEV1 (transferred 2026-12-18) | (Molo1Takeover's D3 and D5 answered 2026-12-16). Points 4, 5: G4 (reached) | Htb1Takeover (the deployment it replays); `0-5`'s MOLO1 side; synthcase-docs | rewritten for DEV1 (2026-12-18): DEV1 ports to MOLO1 what DEV1 built on HTB1, a branch `MOLO1` whose `.cgs` deploys the twin as its account in the three places; its `.cgs` and file layout adapted so that Htb1Takeover replays it on HTB1 by changing only the server's name |
| [1-4 genkey-secret-handling](../dependencies/sshKeyGen/1-4_genkey-secret-handling.md) | sshKeyGen | DEV4 | ready | transfer | — (nothing waits for it) | found while unlocking `secrets/` with genkey (2026-12-16): 1 no key file on disk, wallet-connect; 2 no master password through the clipboard; 3 relock by default, `--remain`; 4 moved to `host-memory-clean-up`, outside this roadmap; 5 `bck-up create` and `load`, one sealed archive `<pseudo>.ukey`; 6 a help to move between identities |
| [Htb1Takeover](../openTickets/HT-BETA_1-6_DEV2_Htb1Takeover_DevPlanTicket.md) | adminSys | DEV2 | waiting | `1-1` done (DEV1's deployment on MOLO1, to replay); G4 (reached) | G3: `0-5`'s run on HTB1, synthcase-poc-on-htb1 point 1, then the run of record of htbs-poc-on-htb1; HostAdminCheck | before GD: HTB1 saved, then restructured to MOLO1's layout (accounts, groups, the three places of AdditionalSpecs §8.13.2), so that `1-1`'s `.cgs` redeploys there by changing only the server's name. The rules of 2026-12-16 are lifted for HTB1: DEV1 is told before the first apply and no longer signs each line. Row 2 asks test 10's server `htas10`, restarted by DEV1 (D9). Who runs the replay of `1-1` is open in its §4. Read its *Proved on MOLO1* first; the short tickets `pixi-pin` and `group-members-same-run` come from MOLO1; nothing ran on AlmaLinux yet |
| [CawaqsToolchain](../openTickets/HT-BETA_1-7_DEV2_CawaqsToolchain_DevPlanTicket.md) | adminSys | DEV2 | ready (ranked after Htb1Takeover, which waits for `1-1`) | G4 (reached); its D1, D2 | `0-5`: compilers on MOLO1 even if `0-6` is late | owner, 2026-12-18, short ticket [cawaqs-dependencies](../archive/.closedUserTicket/20261218_cawaqs-dependencies.md): the rule in AdditionalSpecs §8.13.2 (a twin builds from its pixi environment, a GATE needs only `base`); the `build` role on MOLO1 as GD's safety net (Htb1Takeover adds it to HTB1, its D2 note); a test that the `build` group keeps the five tools cawaqs needs |
| [split-twin-hosts](../shortTickets/split-twin-hosts.md) (short ticket, to be planned) | adminSys | DEV2 | ready | — | `0-5` (adminSys's spec of the split twin) | AdditionalSpecs §8.13 for one twin on two hosts: what runs as whom on MOLO1 and HTB1, and which keys pass between the twin's accounts |
| [synthcase-docs](../shortTickets/synthcase-docs.md) (short ticket, to be planned) | adminSys | DEV2 | waiting | `1-1` (a real twin on MOLO1) | — | synthcase-readiness's adminSys half, the former lane C1: the worked example of ht-synthcase-1 in `docs/06`, `TUTOS` *Step 6* checked on a real twin, Molo1Takeover's row 9, `genkey where` as the twin's account |
| [HostAdminCheck](../openTickets/HT-BETA_1-5_ORX_HostAdminCheck_DevPlanTicket.md) | adminSys | ORX | waiting | HostLevels, HostInventory, Molo1Takeover, Htb1Takeover | G6: step 2 | the check of step 1 |

Step 2:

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

### 4.5 Open points' history

Open point 1, with its table and bullets as they stood:

1. **Eight dependency tickets wait for `transfer ticket`**, as `pixi run xos list` listed six of
   them for adminSys on 2026-12-18, after the transfer of ht-synthcase-1's three, plus the two
   written the same day from `cawaqs-dependencies`:

   | Project | Step 0 | Step 1 | Step 2 |
   |---|---|---|---|
   | HTBS | `0-4` htbs-poc-on-htb1 | — | `2-1` htbs-gated-release |
   | ht-synthcase-1 | `0-6` synthcase-cawaqs-ht-beta | — | — |
   | cawaqs | `0-7` cawaqs-readme-toolchain | — | — |
   | atCGS | — | — | `2-2` htbs-on-atcgs |
   | ComplexGitSync | — | — | `2-3` inclusion-proof-for-verify |
   | sshKeyGen | — | `1-4` genkey-secret-handling | `2-4` git-crypt-gpg |

   - ht-synthcase-1's three (`1-1`, `0-3`, `0-5`) were transferred on 2026-12-18 to MetaDevSpace's
     hosted ht-synthcase-1 (D6, settled point 18) and planned there for DEV1 (plans
     HT-BETA_1-1_DEV1_SynthcaseMolo1Cgs, HT-BETA_1-2_DEV1_SynthcasePocOnHtb1 and
     HT-BETA_1-3_DEV1_SynthcaseSplitTwin, in its `openTickets/`); `0-3` landed with its state (test 10).
     Next is `0-4`, and `0-6` before GD's rehearsal.
   - `1-4` records the remarks of 2026-12-16 on handling secrets; rank 1-4 is free in sshKeyGen's own
     pile too.

Open point 9:

9. **HtbsPixiRebalance** is done: archived in HTBS on 2026-12-14 with HTBS 0.3.0. ORX reads its
   result in HTBS at PocCheck (a fresh install of `htbs-dev-beta.cgs`, `status` READY).

Open point 11:

11. **Not on this road**: sshKeyGen's `host-memory-clean-up` (transferred 2026-12-16), **delivered** in
    sshKeyGen 1.3.0 and 1.3.1 (2026-12-17, tickets LocalMemoryCleanUp and LocalMemoryCleanUpCheck,
    archived there) as `genkey local-memory-clean-up`. By default a real clean removes only ssh keys,
    git-crypt keys and sealed-file copies; `--explore` changes nothing. Its final check ran on the
    laptop only (`--explore`); the owner dropped MOLO1 and HTB1 from it. The clipboard calls are
    untested on a real desktop. 1.3.1 is on sshKeyGen's `HT-BETA`, not yet on `main`, which adminSys's
    `.genkey` mount follows: `pixi run genkey local-memory-clean-up` works here only after the owner
    merges it. Nothing on this road waits for it. Also off the road: sshKeyGen's GitIdentities, atCGS's papers, the laptops (never
    administered by adminSys).

Open point 17:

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

Open point 20:

20. **What MOLO1 leaves to HTB1** (2026-12-16, from the three applies). Written once, in Htb1Takeover's
    section *Proved on MOLO1*, and cited here by name: the recipe and its order; pixi is replaced by the
    latest (`pixi-pin`); the members of groups made in the same run show as `~` (`group-members-same-run`);
    `containers` is opt-in; `nftables` comes with fail2ban on Debian; the one real `~` on a hand-made state
    was the ORX login joining `as-orx`. **Not proven on a real host:** AlmaLinux and RHEL (dnf, firewalld,
    EPEL, SELinux), and the refusal of a group-writable `/opt/adminSys`. Htb1Takeover plans those; DEV1 is told.

## 5. Check: every line removed from the roadmap

(lane L leaves this section for the check of the diff, written after lane R.)
