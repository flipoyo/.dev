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
| 2026-12-20 | owner (ORX), plan RoadmapTransfers LR | The eight requests transferred from MetaDevSpace (htbs-poc-on-htb1, synthcase-cawaqs-ht-beta, htbs-gated-release, cawaqs-readme-toolchain, htbs-on-atcgs, inclusion-proof-for-verify, genkey-secret-handling, git-crypt-gpg): their rows become `short` and cite the receiver's name; open point 1 settled | adminSys-roadmap-updated |
| 2026-12-20 | owner (ORX), plan RoadmapTransfers LR2 | htbs-gated-release split in two (part A the atCGS gate, part B ALIVE, encrypted DVC data, the release) by the HTBS short ticket htbs-gated-release-split, to cut the wait loop with HT-BETA_2-1_HtbsOnAtcgs; the rows of the plans written the same day (HT-BETA_1-1_DEV2_CawaqsReadmeToolchain, HT-BETA_1-4_DEV2_SynthcaseCawaqsHtBeta, HT-BETA_1-5_DEV4_GenkeySecretHandling, HT-BETA_2-1_DEV4_GitCryptGpg, HT-BETA_2-13_DEV3_InclusionProofForVerify, HT-BETA_2-1_HtbsOnAtcgs) cite them as `plan`; open points 23 to 25 added | htbs-gated-release-split |
| 2026-12-20 | owner, `write DevPlanTicket` | Short ticket split-twin-hosts planned as SplitTwinHosts (DEV2, spec only, AdditionalSpecs §8.13.8, D1 to D4 open). Pile 1 re-ranked by order of work: 1-1 CawaqsToolchain (was 1-7), 1-2 SplitTwinHosts, 1-3 Htb1Takeover (was 1-6), 1-4 HostAdminCheck (was 1-5), 1-5 PocCheck (was 1-4); bare `1-1` in prose replaced by `SynthcaseMolo1Cgs` | [split-twin-hosts](../archive/.closedUserTicket/20261220_split-twin-hosts.md) |
| 2026-12-20 | owner, `update roadmap` | DPT-CW-DEV2-CawaqsReadmeToolchain done and archived in cawaqs (cawaqs 4.4.4): the cawaqs section is empty and the row moves to Done. sshKeyGen regrouped its plans (its note sshkeygen-dev4-regrouped): GenkeySecretHandling now HT-BETA_1-1 and absorbing WalletArchive; HostLevelKeys replaced by HostKeys (HT-BETA_1-2, wave 1 ready after step 1, wave 2 waiting for G7), absorbing UkeyHostDeploy; GitCryptGpg waits for both; sshKeyGen's order of work is open point 3 | sshkeygen-dev4-regrouped (sshKeyGen's `dependencies/adminSys/`) |
| 2026-12-22 | owner, `write DevPlanTicket` | Short tickets shortTicket-adminSys, tuto-groups-logins-acl and mapping-partitions-securite planned as AccessProfiles (DEV2, 1-1, ready): the access model MOLO1 runs since 2026-12-21 (profiles as-orx, as-devx, as-usrx, host-wide, `[[person]]` refused; the twins' ACLs; tw-connect) taken over by `asys`, two TUTOS, a README in four `asys` verbs; D1 to D10 open. Pile 1 re-ranked: 1-2 CawaqsToolchain, 1-3 SplitTwinHosts, 1-4 Htb1Takeover (now waiting for AccessProfiles), 1-5 HostAdminCheck, 1-6 PocCheck; GateLevels noted to re-decide its per-twin derivation | [shortTicket-adminSys](../archive/.closedUserTicket/20261222_shortTicket-adminSys.md) |
| 2026-12-22 | owner (ORX), `merge request` x2 from MetaDevSpace | Two requests of the owner, said in a MetaDevSpace session, transferred and planned in their receivers: DPT-CG-DEV3-LocalVariables (ComplexGitSync, HT-BETA_1-1_DEV3, a `.cgs` variable `DATA` set per install by `cgitsync mount`) and DPT-SK-DEV4-ProfileKeys (sshKeyGen, HT-BETA_1-1_DEV4, temporary keys per twin and profile; GenkeySecretHandling, HostKeys and GitIdentities each moved down one). DPT-AS-DEV2-AccessProfiles gains a wave D, the second pass of tw-connect, which waits for both to be archived (owner), and its D11 to D13; open point 3 follows | cgs-local-variables (closed in ComplexGitSync), genkey-profile-keys (closed in sshKeyGen) |
| 2026-12-22 | owner (ORX), the twin deployment protocol | The owner's rigorous spec of the twin (`TWX=ht-$TW-$i`, who works where with which CLI) and of the pipeline, in four steps (initiate, configure, ask, register, each level's `.cgs` written by ORX), every step also done by hand in bash, written once as DPT-AS-DEV2-AccessProfiles §0, with D14 to D17. Strengthened from it: DPT-SK-DEV4-ProfileKeys (deploy mode, `<i>` required, D1 settled), DPT-CG-DEV3-LocalVariables (D8, the by-hand form), Htb1Takeover, SplitTwinHosts (D5, where the answer lands), HostAdminCheck (row 8, a twin by hand), PocCheck (row 3) and the four hosted plans of ht-synthcase-1; section 5 gains its row | said in a MetaDevSpace session, no short ticket |
| 2026-12-22 | owner (ORX), the twin's commands; `merge request` from MetaDevSpace to HTBS | The twin's four steps become HTBS's commands, `pixi run twin`: `host-connect`, then instantiate (ORX) or reach, interact (a pipeline request for ORX), request (`htas`, `htas-dev`), and `twin deploy manual` from ht-synthcase-1's test 12. The request htbs-twin-cli, transferred to HTBS and planned there as DPT-HTBS-DEV1-TwinCli (HT-BETA_1-1_DEV1, DEV1 agreeing). New DPT-AS-DEV2-HostEntry (1-2): `asys update`, `asys-profile`, `asys register`, USRX by default, no registration no access; CawaqsToolchain, SplitTwinHosts, Htb1Takeover, HostAdminCheck and PocCheck each moved down one (1-3 to 1-7). DPT-AS-DEV2-AccessProfiles §0.3 holds the commands, then the pipeline `interact` asks for; `tw-orx` has four verbs; its README opens with the twin's four steps, the install steps in its dev section | htbs-twin-cli (closed in HTBS) |
| 2026-12-22 | owner | CawaqsToolchain closed and archived without the run on MOLO1 (rows 3 and 4 never ran): `build` declared on MOLO1, not applied, GD's safety net unproved; the roadmap row moves to Done. |
| 2026-12-22 | owner (ORX), sshKeyGen's ranks | DPT-SK-DEV4-ProfileKeys takes rank 1-4 (HT-BETA_1-4_DEV4), after GitIdentities, instead of 1-1: the owner runs DPT-SK-DEV4-GenkeySecretHandling (1-1) and DPT-SK-DEV4-HostKeys (1-2), so their ranks and files stay as on sshKeyGen's branch, and the renames of the merge request of the same day were never pushed. DEV4's Next up and open point 3 follow | said in a MetaDevSpace session, no short ticket |
| 2026-12-22 | owner (ORX), `update roadmap` after the pull of adminSys, sshKeyGen and ComplexGitSync | Done removed: DPT-CG-DEV3-LocalVariables (cgitsync 9.7.0), DPT-SK-DEV4-GenkeySecretHandling (sshKeyGen 2.1.0); HostKeys wave 1 released (2.2.0), its wave 2 no longer waits for G7. The Next up block and the rows rewritten, cells cut to 160 characters; the old words are in section 4.14. Gate R added to the working rules: the roadmap is committed before any transfer | — |
| 2026-12-22 | owner (ORX), profiles out of sshKeyGen | ProfileKeys is withdrawn from sshKeyGen (never pushed) and split: the request `genkey-temp-keys` (an opaque label, the flag of HostKeys's `--level`, DEVX and USRX passed by asys as a description only) and adminSys's lane `tw-keys` in AccessProfiles wave D. Open point 26 and a row in section 5 | — |
| 2026-12-22 | owner (ORX), the roadmap rewritten after sshKeyGen 2.3.0 | Overcomplex: three steps and ten gates become two demonstrations, M1 the infrastructure on MOLO1 and M2 HTB1 rebuilt with the pipeline run there from scratch (GD becomes M2's gate). The model written once: `TWX=$PREFIX-$TW-$i`, a ukey or not, `asys`, ssh, HTBS records the state change. SplitTwin, SplitTwinHosts, the atCGS gating and the keys of step 2 are parked, nothing deleted. The old roadmap is archived word for word as `archive/20261222_TowardsHTBS_Roadmap_threesteps.md`; points 27 to 29 opened | — |
| 2026-12-22 | owner (ORX), after sshKeyGen 2.4.0 | Point 28 settled: the temporary keys per profile stay, as the request `genkey-temp-keys` and the lane `tw-keys`, M1's ticket; the model says nobody works as X on a host. GitCryptGpg done (2.4.0), GitIdentities dropped; eight requests transferred, staged | — |
| 2026-12-22 | owner (ORX), M1 by hand | Tickets cited as `<DPT|ST>_<OSp>_<task>`, the role in a column. M1 is the run on MOLO1 by hand with the `.cgs` (SynthcaseMolo1Cgs, SynthcaseCawaqsHtBeta, genkey-temp-keys written as a request); HostEntry, AccessProfiles wave D and TwinCli are the same run by command, no longer before M1. Point 29 proposes Htb1Takeover waits for M1 only | — |
| 2026-12-22 | owner (ORX), `merge request` from MetaDevSpace to sshKeyGen | The request genkey-temp-keys transferred and planned as sshKeyGen's HT-BETA_1-1_TempKeys (DEV4, wave 1 ssh keys, release 2.5.0; D5 genkey prints the public key, D6 ssh first); the row is DPT_SK_TempKeys. The graph shows the role of each task | genkey-temp-keys |
| 2026-12-24 | owner (ORX), htbs is the twin API | HTBS 0.4.0 to 0.7.0 released the client `htbs tw-connect NAME`, sshKeyGen 2.5.0 to 2.7.0 the temporary keys. The roadmap is rewritten around them: htbs on the client side, a GATE behind it that converts htbs into `htas` (USRX) and `htas-dev` (DEVX). M1 is MOLO1 serving the command, GD is HTB1 serving it from scratch. New names (`TWX=NAME-i`). New plan GateServe, first after AccessProfiles; AccessProfiles ends at Gate C, HostEntry keeps `asys update` and moves to 1-3. SplitTwinHosts, SynthcaseSplitTwin, SynthcaseMolo1Cgs and SynthcasePocOnHtb1 dropped. The roadmap of 2026-12-22 is archived word for word | — |
| 2026-12-24 | owner (ORX), `merge request` from MetaDevSpace | HTBS's request htbs-tw-connect-gate transferred and planned as GateServe (HT-BETA_1-2, DEV2; D1 to D8 open). Two messages sent: drop-three-plans to ht-synthcase-1, htbs-gate-side to HTBS | [htbs-tw-connect-gate](../archive/.closedUserTicket/20261224_htbs-tw-connect-gate.md) |
| 2026-12-24 | owner (ORX), AccessProfiles dropped | No run on MOLO1 now, so as not to break it. The closure of the access model moves to Htb1Takeover (rows 9 and 10), the first real run of it, after M1. GateServe loses its Gate C dependency and gets D9, how MOLO1 is served. `tests/sandbox` (real apply in a user namespace) replaces the planned real test and found four defects of 0.7.0, fixed | [AccessProfiles](../archive/20261224_AccessProfiles_DevPlanTicket.md) |

## 2. Settled points

A point keeps its number for life. The numbers below are those of the roadmap's open points, settled with their date.

- **1, first half** (2026-12-18). Three step-0 requests were done and closed here without a
  transfer: [git-crypt-keys](../archive/.closedUserTicket/20261215_git-crypt-keys.md) (2026-12-15),
  [htas-remote-merge](../archive/.closedUserTicket/20261216_htas-remote-merge.md) (2026-12-16) and
  [cawaqsviz-to-htbs](../archive/.closedUserTicket/20261218_cawaqsviz-to-htbs.md) (2026-12-18). The
  prefixes were re-ranked on 2026-12-15, so `0-1` and `0-2` are free.
- **1, second half** (2026-12-20). The eight requests were transferred from MetaDevSpace with `xos transfer` (plan RoadmapTransfers): htbs-poc-on-htb1 and htbs-gated-release to HTBS, synthcase-cawaqs-ht-beta to ht-synthcase-1, cawaqs-readme-toolchain to cawaqs, htbs-on-atcgs to atCGS, inclusion-proof-for-verify to ComplexGitSync, genkey-secret-handling and git-crypt-gpg to sshKeyGen. Each receiver says `write DevPlanTicket`; the rows cite the new names.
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
- **28** (2026-12-22, owner). The temporary keys per profile are crucial: on a host nobody works as X, only `as-orx`, `as-devx` and `as-usrx` work, and a ukey only lets `asys` allocate
  the profile. `genkey-temp-keys` stays on the road (a request to sshKeyGen, generic: an opaque label) with adminSys's lane `tw-keys` in AccessProfiles wave D, which waits for it.
- **27** (2026-12-24, owner). GD means one host, HTB1: the split twin is dropped, in adminSys (SplitTwinHosts) and in ht-synthcase-1 (SynthcaseSplitTwin).
- **29** (2026-12-24, owner). Htb1Takeover waits for M1 only. AccessProfiles ends at Gate C and its wave D is dropped, replaced by GateServe.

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

### Done on 2026-12-22

The rows as they stood in the roadmap's section 3 when each was archived (CawaqsToolchain is in the roadmap's Done table and in its point 21).

| Step | Ticket | Kind | Role | Status | Waits for | Unblocks | Needs |
|---|---|---|---|---|---|---|---|
| 1 | DPT-SK-DEV4-GenkeySecretHandling | plan | DEV4 | ready | — | DPT-SK-DEV4-HostKeys (wave 1); DPT-SK-DEV4-GitCryptGpg | One sealed archive of the whole store, to a file or to the wallet; a git-crypt key and the master password from the wallet with no file and no clipboard; relock by default and `crypt-run`; `genkey identity list`. It absorbs sshKeyGen's WalletArchive |
| 1 | DPT-CG-DEV3-LocalVariables | plan | DEV3 | ready | — | DPT-AS-DEV2-AccessProfiles (wave D) | A `.cgs` declares `local_var = { DATA = ... }` and places repositories at `$DATA/...`; each install sets the value with `cgitsync mount DATA=<path>` (or `CGSDATA`, `"."` by default); the State keeps the template, so one recipe serves every host. Under the protocol, ORX's `tw-orx` installs a twin's dev and public trees with `DATA=/data/twin/$TWX`, and `CGSDATA` is the by-hand form |

### Done on 2026-12-23

| Ticket | Role | Released in | What it delivered |
|---|---|---|---|
| DPT_HTBS_TwConnect, waves 0 to B | DEV1 | HTBS 0.4.0, then 0.6.0 to 0.6.6 | `pixi run htbs tw-connect NAME`; who X is, through genkey; the STATE kept only once its Merkle root checks; the Operating Space built on X with one task, `htas` or `htas-dev` |
| DPT_HTBS_TwConnectIntegration | DEV1 | HTBS 0.7.0 | the real command run in a sandbox, real genkey and git-crypt, a fake GATE; the live tier is the owner's and has not run |
| DPT_SK_TempKeys | DEV4 | sshKeyGen 2.5.0 | `genkey temp create, list, revoke, expire, agent`: ssh keys that end, one per name and repository |
| FinalCleanup (not on the road) | DEV4 | sshKeyGen 2.6.0 | `local-memory-clean-up` keeps a leftover backup archive unless named |
| TempGpgKeys (not on the road) | DEV4 | sshKeyGen 2.7.0 | the same temporary keys in GPG, for a git-crypt repository |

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
| [PocCheck](../openTickets/HT-BETA_1-7_ORX_PocCheck_DevPlanTicket.md) | adminSys | ORX | waiting | the step-0 requests reported done (HTAS and cawaqsviz are; ht-synthcase-1 and HTBS are not); G3; GD | G5 | the check of step 0, GD as its line 0 |

Step 1:

| Ticket | Project | Role | Status | Waits for | Unblocks | What the goal needs from it |
|---|---|---|---|---|---|---|
| 1-1 synthcase-molo1-cgs, transferred 2026-12-18: plan HT-BETA_1-1_DEV1_SynthcaseMolo1Cgs_DevPlanTicket in MetaDevSpace's hosted/ht-synthcase-1/openTickets | ht-synthcase-1 | DEV1 | ready, planned for DEV1 (transferred 2026-12-18) | (Molo1Takeover's D3 and D5 answered 2026-12-16). Points 4, 5: G4 (reached) | Htb1Takeover (the deployment it replays); `0-5`'s MOLO1 side; synthcase-docs | rewritten for DEV1 (2026-12-18): DEV1 ports to MOLO1 what DEV1 built on HTB1, a branch `MOLO1` whose `.cgs` deploys the twin as its account in the three places; its `.cgs` and file layout adapted so that Htb1Takeover replays it on HTB1 by changing only the server's name |
| [1-4 genkey-secret-handling](../dependencies/sshKeyGen/1-4_genkey-secret-handling.md) | sshKeyGen | DEV4 | ready | transfer | — (nothing waits for it) | found while unlocking `secrets/` with genkey (2026-12-16): 1 no key file on disk, wallet-connect; 2 no master password through the clipboard; 3 relock by default, `--remain`; 4 moved to `host-memory-clean-up`, outside this roadmap; 5 `bck-up create` and `load`, one sealed archive `<pseudo>.ukey`; 6 a help to move between identities |
| [Htb1Takeover](../openTickets/HT-BETA_1-5_DEV2_Htb1Takeover_DevPlanTicket.md) | adminSys | DEV2 | waiting | `1-1` done (DEV1's deployment on MOLO1, to replay); G4 (reached) | G3: `0-5`'s run on HTB1, synthcase-poc-on-htb1 point 1, then the run of record of htbs-poc-on-htb1; HostAdminCheck | before GD: HTB1 saved, then restructured to MOLO1's layout (accounts, groups, the three places of AdditionalSpecs §8.13.2), so that `1-1`'s `.cgs` redeploys there by changing only the server's name. The rules of 2026-12-16 are lifted for HTB1: DEV1 is told before the first apply and no longer signs each line. Row 2 asks test 10's server `htas10`, restarted by DEV1 (D9). Who runs the replay of `1-1` is open in its §4. Read its *Proved on MOLO1* first; the short tickets `pixi-pin` and `group-members-same-run` come from MOLO1; nothing ran on AlmaLinux yet |
| [CawaqsToolchain](../archive/20261222_CawaqsToolchain_DevPlanTicket.md) | adminSys | DEV2 | ready (ranked after Htb1Takeover, which waits for `1-1`) | G4 (reached); its D1, D2 | `0-5`: compilers on MOLO1 even if `0-6` is late | owner, 2026-12-18, short ticket [cawaqs-dependencies](../archive/.closedUserTicket/20261218_cawaqs-dependencies.md): the rule in AdditionalSpecs §8.13.2 (a twin builds from its pixi environment, a GATE needs only `base`); the `build` role on MOLO1 as GD's safety net (Htb1Takeover adds it to HTB1, its D2 note); a test that the `build` group keeps the five tools cawaqs needs |
| [split-twin-hosts](../archive/.closedUserTicket/20261220_split-twin-hosts.md) (short ticket, to be planned) | adminSys | DEV2 | ready | — | `0-5` (adminSys's spec of the split twin) | AdditionalSpecs §8.13 for one twin on two hosts: what runs as whom on MOLO1 and HTB1, and which keys pass between the twin's accounts |
| [synthcase-docs](../shortTickets/synthcase-docs.md) (short ticket, to be planned) | adminSys | DEV2 | waiting | `1-1` (a real twin on MOLO1) | — | synthcase-readiness's adminSys half, the former lane C1: the worked example of ht-synthcase-1 in `docs/06`, `TUTOS` *Step 6* checked on a real twin, Molo1Takeover's row 9, `genkey where` as the twin's account |
| [HostAdminCheck](../openTickets/HT-BETA_1-6_ORX_HostAdminCheck_DevPlanTicket.md) | adminSys | ORX | waiting | HostLevels, HostInventory, Molo1Takeover, Htb1Takeover | G6: step 2 | the check of step 1 |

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

### 4.6 The old graph and legend, whole

The mermaid graph of the roadmap as it stood (live lines 69-161), then its legend (163-172).

```mermaid
graph TD
    subgraph S0["Step 0: proof of concept, computed on HTB1, served from MOLO1 (DEV1, DEV4, ORX)"]
        PR["HtbsPixiRebalance<br/>HTBS"]
        HM["htas-remote-merge<br/>HTAS 1.3.0"]
        D01["cawaqsviz-to-htbs<br/>cawaqsviz 004.15"]
        D02["git-crypt-keys<br/>sshKeyGen 1.1.0"]
        SC["0-3 synthcase-poc-on-htb1<br/>ht-synthcase-1, stage 0a<br/>planned 1-2 (hosted); tests 10, 11 done; left: G3"]
        SP["0-5 synthcase-split-twin<br/>ht-synthcase-1, DEV1<br/>planned 1-3 (hosted)"]
        GD{{"GD: the split twin shown<br/>2027-01-06"}}
        D03["0-4 htbs-poc-on-htb1<br/>HTBS"]
        D06["0-6 synthcase-cawaqs-ht-beta<br/>ht-synthcase-1, DEV2"]
        D07["0-7 cawaqs-readme-toolchain<br/>cawaqs, DEV2"]
        PC["PocCheck<br/>ORX"]
    end
    subgraph S1["Step 1: HostAdmin (DEV2, ORX)"]
        HL["HostLevels<br/>DEV2"]
        HI["HostInventory<br/>DEV2"]
        SU["secrets-first-unlock<br/>DEV2, owner"]
        MT["Molo1Takeover<br/>DEV2"]
        SM["1-1 synthcase-molo1-cgs<br/>ht-synthcase-1, DEV1<br/>planned 1-1 (hosted)"]
        HB["Htb1Takeover<br/>DEV2"]
        CT["CawaqsToolchain<br/>DEV2"]
        STH["split-twin-hosts<br/>DEV2"]
        SD["synthcase-docs<br/>DEV2"]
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
    MT -->|"G4: account and places"| SM
    SM -->|"MOLO1's deployment, replayed"| HB
    MT --> HB
    SM -->|"the MOLO1 side"| SP
    HB -->|"G3: the run on HTB1"| SP
    STH -.->|"two hosts in the spec"| SP
    SP --> GD
    MT -->|"G4"| CT
    CT -->|"build on MOLO1:<br/>GD's safety net"| SP
    D06 -->|"cawaqs HT-BETA,<br/>built by pixi"| SP
    D06 -.->|"its D1: the safety<br/>net ends"| CT
    GD -->|"line 0"| PC
    GD -->|"after GD"| D03
    SM --> SD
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
    class RC,OIM,IP,GPG,SM,STH,CT,D06,D07 ready;
    class SC,SP,GD,D03,PC,HB,SD,HC,HLK,GL,HR,AT,CK waiting;
```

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

### 4.7 The old section 1, The roles, whole

Live lines 176-190, in a block because it carries its own headings.

````text
## 1. The roles

A role is a lane of work, not a person. Each ticket names one.

| Role | Holds | Held by |
|---|---|---|
| **ORX** | The sync of the plans towards the goal: this roadmap, ticket reviews and ranks, the gates G1 to G10 and GD, archiving, and the three checks: PocCheck, HostAdminCheck, TowardsHtbsCheck | the owner |
| **DEV1** | The twins and their tools in step 0: HTAS (its HTTP server, `htas-remote-merge`), cawaqsviz, ht-synthcase-1 (stage 0a: its branch `MOLO1`, `1-1`, and the split twin, `0-5`) and HTBS. Then HTBS's part of step 2. The short ticket `ht-synthcase` calls it DEV0 | a second person, not the owner, who deployed HTAS and ht-synthcase-1 on HTB1 (settled point 15) |
| **DEV2** | adminSys: host levels, the secrets repository and inventory, the takeover of MOLO1, then of HTB1 in MOLO1's layout, the spec of a twin on two hosts (step 1), then GateLevels (step 2). Since 2026-12-18 also the toolchain of the twins, on hosts and in their trees: CawaqsToolchain, `0-6` and `0-7`, moved from DEV1 so that GD depends less on one person | the owner |
| **DEV3** | atCGS, and the ComplexGitSync work the road needs (step 2) | the owner |
| **DEV4** | sshKeyGen: the git-crypt keys (step 0), then GPG mode and the keys per (host, level) (step 2) | the owner |

ORX, DEV1 and DEV2 are also the names of the accounts of the proof of concept on HTB1. ORX and
DEV1 exist; DEV2 is made by HostLevels's declaration (its D5). For GD, ORX on HTB1 holds the twin's
private data in `/var` and runs a USRX's execution request (`0-5`).
````

### 4.8 The old section 2, How to read a ticket's name, whole

Live lines 192-210.

````text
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
    records what the first unlock of `secrets/` showed, and nothing waits for it. Since 2026-12-18,
    `1-1` also opens stage 0a: the deployment on MOLO1 that Htb1Takeover replays on HTB1.
  - Like a rank, the prefix is a position, so prose cites the ticket by its `<name>`. From its
    transfer on, its row cites the name it gets there.
- **A ticket of another project** keeps its own name and is never renamed from here: its role
  exists only in this roadmap.
````

### 4.9 The old Stage 0a, whole

Live lines 214-225 (sequence), 226-240 are in 4.2.

````text
### Stage 0a — the sequence to 2027-01-06 (owner, 2026-12-18)

1. 2026-12-18: `1-1`, `0-3` and `0-5` transferred to ht-synthcase-1, which receives its requests in
   MetaDevSpace (D6 of the plan Molo1FirstDemo, DEV1 agreed), and planned there for DEV1 the same day:
   HT-BETA_1-1_DEV1_SynthcaseMolo1Cgs, HT-BETA_1-2_DEV1_SynthcasePocOnHtb1 and
   HT-BETA_1-3_DEV1_SynthcaseSplitTwin, in MetaDevSpace's hosted/ht-synthcase-1/openTickets.
2. DEV1 ports to MOLO1 what DEV1 built on HTB1 (`1-1`).
3. DEV2 runs Htb1Takeover: **G3**.
4. DEV1 runs `0-5`. What needs neither HTB1 nor G3 (the list of private files, the git-crypt
   repository, the spool script, the MOLO1 side) may start with item 2; the run on HTB1 waits for G3.
5. Rehearsal on **2027-01-05**.
6. **GD** on **2027-01-06**.
````

### 4.10 The old section 4, The gates, whole

Live lines 290-307.

````text
## 4. The gates

Held by ORX, marked here with their date when reached. Their evidence is in PocCheck (GD, G5),
HostAdminCheck §1 (G1 to G4, G6) and TowardsHtbsCheck §1 (G7 to G10).

| Gate | Step | Reached when | Opens | Reached on |
|---|---|---|---|---|
| **G1** data places frozen | 1 → 0 | HostLevels's F0 committed (AdditionalSpecs §8.13) | htbs-poc-on-htb1 point 1; HostLevels wave A | 2026-12-14 |
| **G2** levels released | 1 | HostLevels archived | Molo1Takeover | 2026-12-14 |
| **G3** HTB1 administered in MOLO1's layout | 1 → 0 | Htb1Takeover archived: DEV2 has restructured HTB1 to MOLO1's layout, and MOLO1's deployment of ht-synthcase-1 (`1-1`) replays there by changing only the server's name; after G4 and `1-1`, before GD | `0-5`'s run on HTB1, synthcase-poc-on-htb1 point 1, then the run of record of htbs-poc-on-htb1 | — |
| **G4** MOLO1 administered | 1 → 0 | Molo1Takeover's Gate A (before G3 since 2026-12-16) | synthcase-poc-on-htb1 point 5 on MOLO1 (done, test 11), htbs-poc-on-htb1 point 3 on MOLO1; `1-1` points 4 and 5; HostAdminCheck | 2026-12-16 |
| **GD** the split twin shown | 0 | On 2027-01-06, a USRX's execution request from a laptop returns an answer computed on HTB1 from `/var`, its `.bin` published to MOLO1's store and served by DEVX's HTAS on MOLO1, by the infrastructure `.cgs` of `0-5`; rehearsed on 2027-01-05 | PocCheck's line 0; `0-4 htbs-poc-on-htb1` follows the recipe after it | — (set for 2027-01-06) |
| **G5** proof of concept graded | 0 | PocCheck archived | step 0 done; htbs-gated-release point 2 builds on its grading | — |
| **G6** hosts administered | 1 | HostAdminCheck archived | GateLevels | — |
| **G7** roles readable | 2 | atCGS 2.1.0 released | GateLevels, HostLevelKeys | — |
| **G8** gated hosts | 2 | GateLevels archived (steps 1 and 4 of atCGS's note) | htbs-gated-release point 1 on the GATE | — |
| **G9** HTBS gated | 2 | steps 2 and 3 done | htbs-on-atcgs point 2, htbs-gated-release point 2 | — |
| **G10** ALIVE and verified | 2 | steps 5, 6 and 7 done | htbs-gated-release point 4, then TowardsHtbsCheck | — |
````

### 4.11 The old section 5, Files and interfaces two roles both touch, whole

Live lines 309-327.

````text
## 5. Files and interfaces two roles both touch

| What | Written by | Read by | Rule |
|---|---|---|---|
| The data places and the levels (AdditionalSpecs §8.13) | DEV2 (HostLevels F0) | DEV1, through htbs-poc-on-htb1, which restates the rule in HTBS's words | frozen at G1; a change after G1 is added to HTBS's request, or a new one once transferred |
| HTB1 itself | DEV1 (HTAS, ht-synthcase-1's tests 8 to 10, HTBS, DVC data), DEV2 (`asys`, from Htb1Takeover only), ORX (`/var/twin/<account>`, from `0-5`) | ORX | no `asys apply` on HTB1 before Htb1Takeover. The rules of 2026-12-16 are lifted for HTB1 (owner, 2026-12-18): DEV2 restructures it freely after saving it; DEV1 is told before the first apply and no longer signs each line. Test 10's server `htas10`, restarted by DEV1, answers the same before and after (Htb1Takeover row 2, D9) |
| MOLO1 itself | DEV2 (`asys`, Molo1Takeover, archived); DEV1 (ht-synthcase-1's branch `MOLO1`, `1-1`) | ORX, DEV1 (step 0's points on MOLO1, from G4) | free to break until step 0 runs there; from G4, a change of its places is told to DEV1; from `1-1`, its layout is the one HTB1 takes at G3 |
| ht-synthcase-1's branch `MOLO1` | DEV1, in ht-synthcase-1's Operating Space (`1-1`) | DEV2 (Htb1Takeover replays it on HTB1; synthcase-docs) | never written from this tree; between MOLO1 and HTB1 its `.cgs` changes only the server's name |
| The twin across two hosts (the places of §3, *Stage 0a*) | DEV1 (`0-5`, the infrastructure `.cgs`), DEV2 (split-twin-hosts, AdditionalSpecs §8.13 for two hosts) | ORX, DEV1 | private data only in `HTB1:/var`, read by the twin's account called by ORX; the run's temporary writes, HTAS's temporary files among them, in `HTB1:/data`, DEVX only, during the run, deleted after it; the hypercubes in RAM; the `.bin` in MOLO1's store, DEVX only, never a USRX; the answer in the USRX's `/home/<usrx>/twin/<account>` on MOLO1 |
| The HTAS server on a host (`htas-server.toml`, `work_root`, the port) | DEV1 (htas-remote-merge) | DEV1 (cawaqsviz, ht-synthcase-1, HTBS), DEV2 (the places) | its files go in the three places of AdditionalSpecs §8.13, as HTAS's `docs/remote.md` lists them since 1.3.0 (`work_root` in `/home/<login>/twin/<account>`, the `.npy` cache in `temp_directory`, never under `OUTPUTS`); bound to `127.0.0.1` behind SSH, local access accepted for step 0 (htas-remote-merge point 5); for GD, DEVX restarts HTAS on MOLO1 on each new release (D4) |
| HTBS's `.cgs` files | DEV1: htbs-poc-on-htb1, then htbs-gated-release (HtbsPixiRebalance is done) | DEV2 (Molo1Takeover and Htb1Takeover read where they mount) | one ticket at a time, in that order |
| The secrets repository (`secrets/hosts.toml`, `secrets/hosts/<NAME>.toml`) and its format (AdditionalSpecs §8.15) | DEV2 (HostInventory) | DEV4 (genkey reads the addresses), ORX | git-crypt; an address never in clear in a tracked file, a CHANGELOG or a ticket; adminSys writes no SSH `Host` block, genkey does |
| The git-crypt keys | DEV4 (genkey, in the crypt store `~/.cgs/.ukey/<uid>.crypt.ukey`, beside the UniversalKey) | DEV1 and DEV2 (unlock through `genkey crypt-unlock`, lock with `crypt-lock`) | ComplexGitSync never unlocks and never handles a key; a symmetric key passes through a host for the proof of concept only, GPG mode in 2027 |
| `.memory` and `.omniscience` of the twin | DEV1, through `pixi run cgitsync` | DEV2 (their place in `docs/06`) | the `.memory` risk is accepted for step 0 (owner, 2026-12-14) |
| The JSON of `cgs <LAYER> roles show` | DEV3 (atCGS 2.1.0) | DEV2 (GateLevels) | adminSys cites its keys from atCGS's spec, never writes to atCGS |
| The UniversalKey file | DEV3 (format), DEV4 (`genkey`) | — | adminSys only makes the empty place genkey reads, `/home/<account>/.cgs/.ukey` (Molo1Takeover's lane GK) |
| Key names per (host, level) | DEV4 (names), DEV2 (accounts, GateLevels D4) | — | a level key opens one level only, if D4 so decides |
| cawaqs's compilers on a twin host | DEV1 (`0-6`, the twin's `make-cawaqs`), DEV2 (CawaqsToolchain, the `build` role) | ORX | a twin builds through the pixi environment of the project that declares the code (`pixi run -m <path> <task>`), never with the host's compilers; the `build` role on MOLO1 and HTB1 is the safety net of GD until CawaqsToolchain's D1 |
| `TUTOS/Install-a-GATE.md` (adminSys) | DEV2: HostLevels, Molo1Takeover, Htb1Takeover, CawaqsToolchain, GateLevels | — | in rank order, one ticket's lane at a time |
````

### 4.12 The old section 6, Working rules, whole

Live lines 329-347.

````text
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
````

### 4.13 The old section 7, Points still open, whole

Live lines 349-448 (the Settled part is in section 2).

````text
## 7. Points still open

A point keeps its number for life. A point settled or answered moves to *Settled*, below, with its
date, under the same number.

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
2. **RolesClarification's D2** (atCGS) asks the spelling ORX, DEVX, USRX. The owner used it for
   step 1 on 2026-12-14. Answer it the same way in atCGS's W0, or HostLevels's names change.
3. **sshKeyGen's order of work.** sshKeyGen re-ranked on 2026-12-17 (1.3.1, after LocalMemoryCleanUp
   and its check): HostLevelKeys 1-1, then GitIdentities 1-2, which still waits for it (they were 1-2
   and 1-3 on 2026-12-15). Here HostLevelKeys stays in
   step 2 and waits for G7: ORX reads at each review whether sshKeyGen starts it before atCGS 2.1.0.
<!-- the numbers skip settled points: a new list keeps them -->

5. **HTAS** had its own request, htas-remote-merge, implemented in HTAS 1.3.0 and closed (2026-12-16).
   Its point 4 is answered in HTAS's `docs/remote.md`: where the server writes in the data places. What HTBS needs of HTAS's pipeline beyond the server is still asked through
   htbs-poc-on-htb1, point 1.
6. **The lowest grade the proof of concept needs** on HTB1 (PocCheck D1), and the threshold (HTBS,
   htbs-poc-on-htb1 point 4). The first measure is test 8: about 1e-4 median relative difference,
   AlmaLinux against Ubuntu, in the first simulated year, with the same code and inputs. HTB1
   against itself is bit for bit, and the HTAS extraction is bit for bit across the two (test 9).

<!-- the numbers skip settled points: a new list keeps them -->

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

<!-- the numbers skip settled points: a new list keeps them -->

14. **Who may call the HTAS server.** It binds `127.0.0.1` without authentication. On a host shared
    by several twins and levels, any local account can reach it. htas-remote-merge point 5
    decided (HTAS 1.3.0, `docs/remote.md`, 2026-12-16): **accepted for step 0**; before a host serves
    a twin to people of different levels, a Unix socket restricted to the twin's groups or
    authentication. GateLevels (step 2) reads the answer. **Added 2026-12-18**, from
    cawaqsviz-to-htbs point 3 (closed without it): which level of the host a person needs to use
    cawaqsviz. Tests 9 and 10 used one person's SSH login. A USRX reads answers in
    `/home/<login>/twin/<account>`, never `/data`. GateLevels answers both questions together.

<!-- the numbers skip settled points: a new list keeps them -->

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
<!-- the numbers skip settled points: a new list keeps them -->

19. **The read-only plan of HTB1 moves to Htb1Takeover** (owner, 2026-12-16): it is the first step
    (lane H0) of that ticket, no longer a lane of Molo1Takeover. DEV1 is told before it runs.
20. **What MOLO1 leaves to HTB1** (2026-12-16, from the three applies). Written once, in Htb1Takeover's
    section *Proved on MOLO1*, and cited here by name: the recipe and its order; pixi is replaced by the
    latest (`pixi-pin`); the members of groups made in the same run show as `~` (`group-members-same-run`);
    `containers` is opt-in; `nftables` comes with fail2ban on Debian; the one real `~` on a hand-made state
    was the ORX login joining `as-orx`. **Not proven on a real host:** AlmaLinux and RHEL (dnf, firewalld,
    EPEL, SELinux), and the refusal of a group-writable `/opt/adminSys`. Htb1Takeover plans those; DEV1 is told.
<!-- the numbers skip settled points: a new list keeps them -->

22. **Open for the split twin** (2026-12-18, not answered by D1). Where the serving HTAS on MOLO1
    puts its own `temp_directory`, and where the public inputs sit on MOLO1: both written as open in
    `0-5`, for DEV1. Who runs the replay of `1-1` on HTB1 (DEV2, or DEV1 with DEV2): open in
    Htb1Takeover §4. Also open:
    - whether the run's outputs and the DVC cache count as temporary writes until the push to MOLO1:
      in `0-5`'s *Open* section, for the owner to decide;
    - which account the HTAS server runs as on MOLO1, and so who writes the answer under mode `2770`:
      in split-twin-hosts.
````

### 4.14 The Next up block and the long cells, word for word, as they stood before the reorganisation of 2026-12-22

The block *Next up*:

```text
## Next up — one line per role (state of 2026-12-22)

Read this first; the rest of the document is the reference. Only `ready` tickets (§3) start.
The critical path to GD (2027-01-06): `DPT-HS-DEV1-SynthcaseMolo1Cgs` and `DPT-AS-DEV2-AccessProfiles`, then `DPT-AS-DEV2-Htb1Takeover` (G3),
then `DPT-HS-DEV1-SynthcaseSplitTwin`. Since 2026-12-22 DPT-AS-DEV2-AccessProfiles is archived only after its wave D, which waits for
`DPT-CG-DEV3-LocalVariables` and `DPT-SK-DEV4-ProfileKeys`; its D13 says whether Htb1Takeover waits for that or only for its Gate C.

A ticket is cited as `<DPT|ST>-<OSp>-<ROLE>-<name>`: where to do what is in the label (§2).

**Closed 2026-12-22 by the owner, without the run:** DPT-AS-DEV2-CawaqsToolchain is archived. The `build` role is declared on MOLO1
(`secrets/`, commit `7fc5870`) but **never applied**: the safety net of GD is declared, not proved. The run (plan, apply twice,
five `--version` checks) is for whoever applies MOLO1 next.

| Role | Do now | Then | Not yet |
|---|---|---|---|
| **ORX** | No transfer left: every request is a plan or a short ticket in its receiver (2026-12-20). Open questions ahead (§7 points 2, 23, 24) | Answer DPT-AT-DEV3-RolesClarification's D2 (§7 point 2); hold G3 when DPT-AS-DEV2-Htb1Takeover is archived | DPT-AS-ORX-HostAdminCheck (1-6), DPT-AS-ORX-PocCheck (1-7), GD, DPT-AS-ORX-TowardsHtbsCheck (2-2) |
| **DEV1** | `DPT-HS-DEV1-SynthcaseMolo1Cgs`: port to MOLO1 what ran on HTB1. It unblocks everyone else. Then, in HTBS, `DPT-HTBS-DEV1-TwinCli` (1-1, ready for its waves A and B: `pixi run twin`; its run on MOLO1 after DPT-AS-DEV2-HostEntry and DPT-AS-DEV2-AccessProfiles's Gate D). Still to plan, in HTBS: `ST-HTBS-DEV1-htbs-gated-release` (cut in two by `ST-HTBS-DEV1-htbs-gated-release-split`) and `ST-HTBS-DEV1-htbs-poc-on-htb1` | `DPT-HS-DEV1-SynthcaseSplitTwin` (needs G3, DPT-AS-DEV2-CawaqsToolchain, `DPT-HS-DEV2-SynthcaseCawaqsHtBeta`, split-twin-hosts) | `1-2` (G3), `ST-HTBS-DEV1-htbs-poc-on-htb1` (GD, G3), `ST-HTBS-DEV1-htbs-gated-release` parts A and B |
| **DEV2** | In adminSys's rank order: DPT-AS-DEV2-AccessProfiles (1-1: waves A and B merged in 0.7.0, wave C on MOLO1 now; wave D, the second pass of tw-connect, once `DPT-CG-DEV3-LocalVariables` and `DPT-SK-DEV4-ProfileKeys` are archived; answer its D13 before Gate C), DPT-AS-DEV2-HostEntry (1-2, ready: `asys update`, `asys-profile`, `asys register`; answer its D1 to D6), DPT-AS-DEV2-CawaqsToolchain (1-3), DPT-AS-DEV2-SplitTwinHosts (1-4, answer its D1 to D5 first). Elsewhere, ready: `DPT-HS-DEV2-SynthcaseCawaqsHtBeta` (ht-synthcase-1); all four feed GD | DPT-AS-DEV2-Htb1Takeover (1-4) as soon as DEV1 finishes `DPT-HS-DEV1-SynthcaseMolo1Cgs` and DPT-AS-DEV2-AccessProfiles is archived; archiving DPT-AS-DEV2-Htb1Takeover reaches G3; then `ST-AS-DEV2-synthcase-docs` | DPT-AS-DEV2-GateLevels (2-1), `ST-AS-DEV2-identity-profiles` (step 2) |
| **DEV3** | `DPT-CG-DEV3-LocalVariables` (step 1, ready, ComplexGitSync 1-1): DPT-AS-DEV2-AccessProfiles's wave D waits for it. Then plans written and ready, step 2, no deadline: `DPT-AT-DEV3-RolesClarification`, `ST-AT-DEV3-omniscience-identities-main`, `DPT-CG-DEV3-InclusionProofForVerify` (point 1) | `DPT-AT-DEV3-HtbsOnAtcgs` (written, waiting) once DPT-AT-DEV3-RolesClarification, `DPT-CG-DEV3-InclusionProofForVerify`, `ST-HTBS-DEV1-htbs-gated-release` part A and `DPT-SK-DEV4-GitCryptGpg` point 2 are done | everything else |
| **DEV4** | `DPT-SK-DEV4-GenkeySecretHandling` (step 1, sshKeyGen 1-1, running: wave 1 released as 2.0.0), then `DPT-SK-DEV4-HostKeys` wave 1 (1-2, running). sshKeyGen regrouped its plans on 2026-12-20: GenkeySecretHandling absorbs WalletArchive | `DPT-SK-DEV4-ProfileKeys` (step 1, ready, sshKeyGen 1-4, after GitIdentities 1-3): DPT-AS-DEV2-AccessProfiles's wave D waits for it; then `DPT-SK-DEV4-GitCryptGpg` (step 2, no deadline) | `DPT-SK-DEV4-HostKeys` wave 2 (G7) |
```

The rows of section 3 that were cut or removed, and the lines of sections 1, 5, 6 and 7 that were rewritten:

```text
| 1 | [DPT-AS-DEV2-AccessProfiles](../archive/20261224_AccessProfiles_DevPlanTicket.md) | plan | DEV2 | ready (waves A, B merged in 0.7.0; wave C on MOLO1); wave D waiting | wave D: DPT-CG-DEV3-LocalVariables; DPT-SK-DEV4-ProfileKeys | DPT-AS-DEV2-Htb1Takeover (at Gate C or Gate D, its D13); DPT-AS-DEV2-GateLevels (re-decides its per-twin derivation) | The access model MOLO1 runs since 2026-12-21, taken over by `asys`: profiles as-orx, as-devx, as-usrx (host-wide, `[[person]]` refused), the twins' ACLs, tw-connect; two TUTOS; a README that deploys in four `asys` verbs, from the ORX, DEVX and USRX side. Wave D builds the twin deployment protocol of its §0 (owner spec, 2026-12-22): `TWX=ht-$TW-$i`, `i` always given; four steps, initiate (ORX), configure (DEVX, `htas-dev`), ask (USRX, `htas`), register (ORX, cgitsync), with ORX writing each level's `.cgs`; every step also done by hand in bash; `tw-orx` for ORX, `tw-connect $TW $i [dev]` for the sessions |
| 1 | [DPT-AS-DEV2-HostEntry](../openTickets/HT-BETA_1-3_DEV2_HostEntry_DevPlanTicket.md) | plan | DEV2 | ready | — | DPT-HTBS-DEV1-TwinCli (wave C) | A login enters an administered host: `asys update` to the latest release, `asys-profile` gives the profile, an unknown login is refused with a registration request that ORX accepts with `asys register` (USRX by default); no registration, no access |
| 1 | [DPT-AS-DEV2-SplitTwinHosts](../archive/20261224_SplitTwinHosts_DevPlanTicket.md) | plan | DEV2 | ready | — | DPT-HS-DEV1-SynthcaseSplitTwin | AdditionalSpecs §8.13.8 for one twin on two hosts, spec only: what runs as whom, the key between the twin's accounts and its direction (D1), HTB1's temporary writes (D2, D3), the HTAS account on MOLO1 (D4) |
| 1 | [DPT-AS-DEV2-Htb1Takeover](../openTickets/HT-BETA_1-5_DEV2_Htb1Takeover_DevPlanTicket.md) | plan | DEV2 | waiting | DPT-HS-DEV1-SynthcaseMolo1Cgs; DPT-AS-DEV2-AccessProfiles | G3; DPT-AS-ORX-HostAdminCheck | HTB1 saved, then restructured to MOLO1's layout so the MOLO1 deployment replays there. Read its *Proved on MOLO1* first; AlmaLinux not run yet |
| 1 | DPT-HTBS-DEV1-TwinCli | plan | DEV1 | ready (waves A, B); wave C waiting | wave C: DPT-AS-DEV2-HostEntry; DPT-AS-DEV2-AccessProfiles (Gate D) | — | `pixi run twin`: `host-connect`, then the twin's four steps, instantiate (ORX) or reach, interact (a pipeline request for ORX), request (`htas` for USRX, `htas-dev` for DEVX); the HTBS register; `twin deploy manual`, test 12's bash for any twin |
| 1 | DPT-SK-DEV4-ProfileKeys | plan | DEV4 | ready | — | DPT-AS-DEV2-AccessProfiles (wave D) | ORX makes with genkey temporary keys per twin and profile in `/var/lib/twin-keys/<account>`: as-orx for the private/distant repositories, as-devx for the private/local ones, as-usrx for the project's (github.com, `htas1` by default); a session gets its profile's keys by an agent with a lifetime, ORX's `tw-orx` all three (deploy mode); `<i>` always given; `create` and `agent` print their plain commands, and a key made by hand is read; `list`, `revoke`, `expire` |
| 1 | DPT-SK-DEV4-GenkeySecretHandling | plan | DEV4 | ready | — | DPT-SK-DEV4-HostKeys (wave 1); DPT-SK-DEV4-GitCryptGpg | One sealed archive of the whole store, to a file or to the wallet; a git-crypt key and the master password from the wallet with no file and no clipboard; relock by default and `crypt-run`; `genkey identity list`. It absorbs sshKeyGen's WalletArchive |
| 1, 2 | DPT-SK-DEV4-HostKeys | own | DEV4 | wave 1 waiting for GenkeySecretHandling; wave 2 waiting for G7 | wave 1 DPT-SK-DEV4-GenkeySecretHandling; wave 2 G7 and atCGS's spelling of the tokens | DPT-SK-DEV4-GitCryptGpg (wave 1); DPT-AS-DEV2-GateLevels (wave 2) | Wave 1: the index of Host records, `genkey deploy`, `adopt`, one key one name (it absorbs UkeyHostDeploy). Wave 2: one key per (host, level), never a repository key (the former HostLevelKeys) |
| 2 | DPT-SK-DEV4-GitCryptGpg | plan | DEV4 | waiting | DPT-SK-DEV4-GenkeySecretHandling; DPT-SK-DEV4-HostKeys wave 1 | ST-AS-DEV2-identity-profiles; part B of `ST-HTBS-DEV1-htbs-gated-release`; DPT-AS-ORX-TowardsHtbsCheck | git-crypt in GPG mode, no key left on a host; an `id` class flagging each key `pro` or `perso`, using the `profile` field HostKeys freezes |
| 1 | DPT-CG-DEV3-LocalVariables | plan | DEV3 | ready | — | DPT-AS-DEV2-AccessProfiles (wave D) | A `.cgs` declares `local_var = { DATA = ... }` and places repositories at `$DATA/...`; each install sets the value with `cgitsync mount DATA=<path>` (or `CGSDATA`, `"."` by default); the State keeps the template, so one recipe serves every host. Under the protocol, ORX's `tw-orx` installs a twin's dev and public trees with `DATA=/data/twin/$TWX`, and `CGSDATA` is the by-hand form |
----
then DPT-AS-DEV2-CawaqsToolchain and DPT-AS-DEV2-SplitTwinHosts;
----
    G7 --> HLK

----
    class S11,S06,AP,STH,RC,OIM,IP,PKX ready;
    class K24,S12,S13,HB,SD,PC,HC,GL,IPR,CK,H04,H21A,H21B,HLK,A22,
----
since 2026-12-18 the twins' toolchain (DPT-AS-DEV2-CawaqsToolchain, `DPT-HS-DEV2-SynthcaseCawaqsHtBeta`, `DPT-CW-DEV2-CawaqsReadmeToolchain`)
----
(step 1: DPT-CG-DEV3-LocalVariables; step 2)
----
a twin's temporary keys per profile (step 1, DPT-SK-DEV4-ProfileKeys), then GPG mode and keys per (host, level) (step 2)
----
- **Example.** `DPT-AS-DEV2-CawaqsToolchain`: a plan, done in adminSys, by DEV2.
----
| DPT-AS-DEV2-GateLevels, DPT-SK-DEV4-HostKeys | — |
| **G8**
----
the `build` role is GD's safety net until DPT-AS-DEV2-CawaqsToolchain's D1 |
----
DEV2 (DPT-AS-DEV2-CawaqsToolchain) | ORX |
----
3. **sshKeyGen's order of work** (regrouped 2026-12-20; DPT-SK-DEV4-ProfileKeys added at 1-4 on 2026-12-22, owner, so that the plans being run keep their ranks): DPT-SK-DEV4-GenkeySecretHandling, DPT-SK-DEV4-HostKeys,
   GitIdentities (not on this road), DPT-SK-DEV4-ProfileKeys, then DPT-SK-DEV4-GitCryptGpg. HostKeys wave 2 waits for G7; ORX reads at each
   review whether sshKeyGen starts it earlier. Closed by DPT-AS-DEV2-GateLevels.

----
24. **DEV4 in sshKeyGen's plan names:** DPT-SK-DEV4-GenkeySecretHandling, DPT-SK-DEV4-HostKeys and
    DPT-SK-DEV4-GitCryptGpg carry the role,
----
| The twin deployment protocol (DPT-AS-DEV2-AccessProfiles §0, then AdditionalSpecs §8.16) | DEV2 | DEV1, DEV3, DEV4, ORX | owner spec of 2026-12-22, rigorous: `TWX=ht-$TW-$i`; ORX on `/var/twin/$TWX` with cgitsync, genkey and asys only; DEVX on `/data/twin/$TWX` with `htas-dev` only; USRX on `/home/$TWX` with `htas` only; four steps, each level's `.cgs` written by ORX once the level before it has executed; every step also done by hand in bash. A plan that deploys a twin cites it, never restates it |
----
Sections 2 and 3 of the roadmap before the relabel of 2026-12-22 (M1 by hand, then the run by command):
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
| [DPT-AS-DEV2-HostEntry](../openTickets/HT-BETA_1-3_DEV2_HostEntry_DevPlanTicket.md) | DEV2 | ready | — | `asys update`, `asys-profile`, `asys register`: no registration, no access |
| `genkey-temp-keys` (request, to write and transfer to sshKeyGen) | DEV4 | ready | — | Temporary keys per opaque label, served to a session by an agent for a lifetime; `list`, `revoke`, `expire`, `--dry-run`; no profile word |
| [DPT-AS-DEV2-AccessProfiles](../archive/20261224_AccessProfiles_DevPlanTicket.md) | DEV2 | ready (A, B merged; C on MOLO1); D waits | wave D: `genkey-temp-keys` | The access model under `asys`; wave D is the twin protocol of its §0, with the lane `tw-keys`, the profile-to-label map |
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
| The twin across two hosts | DPT-HS-DEV1-SynthcaseSplitTwin; [DPT-AS-DEV2-SplitTwinHosts](../archive/20261224_SplitTwinHosts_DevPlanTicket.md) |
| atCGS gating, in 2027 | [DPT-AS-DEV2-GateLevels](../openTickets/HT-BETA_2-1_DEV2_GateLevels_DevPlanTicket.md); [ST-AS-DEV2-identity-profiles](../shortTickets/identity-profiles.md); [DPT-AS-ORX-TowardsHtbsCheck](../openTickets/HT-BETA_2-2_ORX_TowardsHtbsCheck_DevPlanTicket.md); `DPT-AT-DEV3-RolesClarification`; `ST-AT-DEV3-omniscience-identities-main`; `DPT-AT-DEV3-HtbsOnAtcgs`; `DPT-CG-DEV3-InclusionProofForVerify`; `ST-HTBS-DEV1-htbs-gated-release` (A, B) |
| adminSys short tickets | backup-class-raid1, group-members-same-run, pixi-pin, private-twin-places |

Done: HostLevels, HostInventory, Molo1Takeover (G4), CawaqsToolchain (closed without the run, point 21), LocalVariables (cgitsync 9.7.0),
GenkeySecretHandling (2.1.0), HostKeys (2.3.0), GitCryptGpg (2.4.0; GitIdentities dropped), htas-remote-merge, cawaqsviz-to-htbs, CawaqsReadmeToolchain. The detail is in the [Log](TowardsHTBS_Log.md) §3.
```

## 5. Check: every line removed from the roadmap

Checked on 2026-12-20 on the merged tree (`.dev` at `d79bf25`) against the roadmap as it stood
at `c617b9b` (519 lines, 7,756 words), by a script: each of its 454 lines of 8 characters or more,
whitespace normalised, must appear verbatim in the new roadmap or in this Log.

- **Lines found:** 449 of 454.
- **Lines not found:** 5, the headings that the new layout replaces: line 242 `### Step 0`, 257
  `### Step 1`, 275 `### Step 2` (section 3 is now by Operating Space), 450 `### Settled` (now
  section 2 of this Log) and 497 `## 8. History` (now section 1 of this Log). Their text carries
  no information beyond the section they open.
- **Roadmap size:** 3,791 words (at most 3,832) and no table cell over 160 characters.
- **Where a line went:** the abstract, the graph and its legend, section 2, Stage 0a, the gates,
  section 5 and section 7 in their old words are in sections 4.1 to 4.13; the done rows in section
  3; the history in section 1; the settled points in section 2. The long cells of the open rows are
  in section 4.4.

