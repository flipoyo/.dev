# Molo1FirstDemo — TowardsHTBS cleaned, then re-sequenced MOLO1 first, towards a twin split across MOLO1 and HTB1 shown on 2027-01-06

*Created: 2026-12-18*

*Branch: HT-BETA*

> **Roadmap:** TowardsHTBS (adminSys, `.dev` on `adminSys_HT-BETA`, read at `78cc325`, DEV1's update
> of 2026-12-18), role ORX. Written in MetaDevSpace because its lanes cross adminSys's planning and
> ht-synthcase-1's, which MetaDevSpace hosts. It edits adminSys's planning only through the worktree
> `pixi run xos open adminSys`, as ORX (TICKETLIFECYCLE §8: only ORX edits a roadmap).

> **From:** owner, short ticket [molo1-first-demo](../archive/.closedUserTicket/20261218_molo1-first-demo.md).
> DEV1 knows of MetaDevSpace and updated the roadmap at the owner's request (`78cc325`).

## Abstract — read this first

**The one-line version.** Two planning missions, in order. **M1**: bring TowardsHTBS and the open
tickets to a clean state. **M2**: re-sequence the road so that DEV1 deploys ht-synthcase-1 on
MOLO1 first and adapts the `.cgs` and file layout used on HTB1, before HTB1 is taken over; and set
the demonstration of **2027-01-06**: a twin whose non-private data sit on MOLO1 and whose private
data (the models' parametrisation) sit on HTB1 in `/var`, held by ORX, driven by a request that a
USRX submits to ORX.

**What this document is.** The plan of those two missions: what each writes, where, in which order,
and what must be decided first. It implements none of the demonstration: M2 writes the tickets that
will (mostly DEV1's, in ht-synthcase-1).

**Why it exists.** The road went from tests on HTB1 straight to the takeover of HTB1 (Htb1Takeover,
G3) and the run of record there. HTB1 holds DEV1's work and lost `~/Programmes` on 2026-12-18 (open
point 21). MOLO1 is administered since G4 and free to break: deploying there first lowers the risk
on HTB1, and splitting the twin shows on 2027-01-06 what the levels are for.

**Who it is for.** The owner, as ORX; DEV1, whose step-0 tickets M2 rewrites and who signs them.

**What you need to do with it.** Answer D1 to D9 (§2), DEV1 with you where marked. Then say
`implement Molo1FirstDemo`: waves 1 to 3 below.

```mermaid
graph TD
    D["W0 · D1–D9 answered<br/>(D2, D5, D6 with DEV1)"] --> M1["W1 · M1 cleanup<br/>LR roadmap · LT tickets"]
    M1 --> C1{{"C1 · roadmap and xos list agree,<br/>no stale name"}}
    C1 --> M2["W2 · M2 re-sequence<br/>LR · LT · LD"]
    M2 --> C2{{"C2 · DEV1 agreed (D6),<br/>reached 2026-12-18"}}
    C2 --> MR["W3 · merge request ×3<br/>into hosted ht-synthcase-1"]
    MR --> IMP["then, outside this plan:<br/>DEV1 1-1 on MOLO1 → DEV2 Htb1Takeover, G3 →<br/>DEV1 0-5 → rehearsal 5 Jan → GD 6 Jan"]

    classDef ready fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    classDef waiting fill:#E0E0E0,color:#222,stroke:#777,stroke-width:1px;
    class D ready;
    class M1,C1,M2,C2,MR,IMP waiting;
```

*State of 2026-12-18. Blue: can start now. Grey: waiting.*

---

## 1. The demonstration M2 sets (the target, not this plan's work)

```mermaid
sequenceDiagram
    participant U as USRX (laptop, cawaqsviz)
    participant O as ORX (HTB1)
    participant P as /var/twin/ht-synthcase-1 (HTB1, private)
    participant M as /data/twin/ht-synthcase-1 (MOLO1, DVC store)
    participant A as DEVX API (HTAS on MOLO1)
    U->>O: execution request
    O->>P: read the parametrisation (git-crypt, unlocked by genkey)
    O->>O: run the twin as its account
    O->>M: publish outputs (.bin) and release
    O->>A: orchestrate DEVX: serve the new release
    O->>A: send the response
    A->>U: answer (GeoPackage), into /home/<usrx>/twin/ht-synthcase-1 or the tunnel
```

*Superseded by the owner's answer to D1: the places are those of §3, frozen item 3.*

| Place | Host | Holds | Held by |
|---|---|---|---|
| `/var/twin/ht-synthcase-1` | HTB1 | the models' parametrisation, in a git-crypt repository of the twin | the twin's account, called by ORX; never DEVX or USRX |
| `/data/twin/ht-synthcase-1` (`dvc-store/`, `.dvc-cache/`, workspace) | MOLO1 | inputs that are not private, published outputs, releases | the twin's account and DEVX |
| `/home/<usrx>/twin/ht-synthcase-1` | MOLO1 | the answer to the USRX | the USRX reads; which account writes is open (split-twin-hosts) |

This splits **one twin across two hosts**, which AdditionalSpecs §8.13.2 does not cover yet (its
*What runs as whom* assumes one host). M2 asks adminSys to specify it (LT, short ticket
`split-twin-hosts`).

## 2. Decisions for the owner

Asked with `AskUserQuestion` before the first edit of the lane each blocks.

| | Question | Recommended | Blocks |
|---|---|---|---|
| **D1** | Where the twin computes on 2027-01-06 | **HTB1**, as the twin's account called by ORX: the parametrisation never leaves `/var` on HTB1; outputs are pushed to MOLO1's store | LD 0-5 |
| **D2** (with DEV1) | What "the models' parametrisation" is in ht-synthcase-1: which files of `DATA/` (`HYDRO_COUPLED.COMM`, `inputs_C365/PARAM_NSAT.txt`, …) | DEV1 lists them; they move to a git-crypt repository of the twin, mounted under `/var/twin/ht-synthcase-1` by an HTB1 `.cgs`, unlocked by `genkey crypt-unlock` (AdditionalSpecs, Molo1Takeover data table) | LD 0-5 |
| **D3** | How a USRX submits an execution request to ORX | a request file dropped by SSH in a spool on HTB1, run by ORX with one script of ht-synthcase-1 (no new server before 2027-01-06); an HTTP endpoint later | LD 0-5 |
| **D4** | How DEVX's HTAS on MOLO1 serves a new release (it preloads one client) | DEVX restarts the server on the new release (no HTAS change); a reload endpoint, an HTAS request, after the demonstration | LD 0-5; an HTAS ticket only if refused |
| **D5** (with DEV1) | HTB1 before 2027-01-06 | Htb1Takeover narrowed to one additive wave for ht-synthcase-1 (account, groups, `/var/twin/ht-synthcase-1`, ORX), each line signed by DEV1; the full takeover (G3) after the demonstration | LT Htb1Takeover, LR gates |
| **D6** (with DEV1) | ht-synthcase-1's requests: `1-1 synthcase-molo1-cgs` passes from DEV2 to DEV1; `0-3`, `1-1` and the new `0-5` are received in MetaDevSpace's hosted `ht-synthcase-1`; DEV1's standing agreement (MetaDevSpace §1) lets `merge request` write their plans there | yes to the three; `synthcase-readiness` closes: ht-synthcase-1 can now receive tickets | LD, W3 |
| **D7** | The key the twin's account on HTB1 uses to push to MOLO1's store | a genkey key of the twin's account, through the alias `molo1`; never a person's key (1-1 point 3) | LD 0-5 |
| **D8** | The gates | add **G3a** (HTB1 administered for ht-synthcase-1, demo scope) and **GD** (the split twin shown, 2027-01-06); G3 keeps its meaning (HTB1 fully administered) and moves after GD | LR |
| **D9** | Open point 21 (HTB1's `~/Programmes` deleted) | Htb1Takeover's D1 and row 2 cite test 10's folder and server `htas10`; DEV1 restarts `htas10` for row 2 | LT Htb1Takeover |

### Answers (owner, 2026-12-18, at `implement`)

| | Answer |
|---|---|
| **D1** | The twin computes **on HTB1**. Public data are served by MOLO1; private data (the parametrisation) sit in `HTB1:/var`, held by ORX. The hypercubes stay in RAM. HTAS's temporary files go to **`HTB1:/data`**, readable by DEVX alone during the run and **deleted after it**. The output `.bin` are published to **`MOLO1:/data`** (the DVC store), readable by DEVX, **never by USRX**. |
| **D2** | As recommended: DEV1 lists the files (in `0-5`). |
| **D3** | As recommended: a request file dropped by SSH in a spool on HTB1, run by ORX. |
| **D4** | As recommended: DEVX restarts HTAS on the new release; no HTAS change. |
| **D5** | **Not as recommended.** Htb1Takeover is the owner's (DEV2, `asys`) and is done **before** the demonstration, in two steps. First, DEV1 ports what DEV1 built on HTB1 to MOLO1 (`1-1`). Then DEV2 restructures HTB1 to MOLO1's layout, so that MOLO1's deployment redeploys on HTB1 by changing only the server's name. After that, an infrastructure `.cgs` puts public data on MOLO1 (except the `.bin`, which are data, DEVX only) and private data on HTB1 (`0-5`). |
| **D6** | Yes to the three; **DEV1 agreed**. |
| **D7** | As recommended: a genkey key of the twin's account, through the alias `molo1`. |
| **D8** | **No G3a.** **G3** = HTB1 administered by DEV2 in MOLO1's layout, MOLO1's deployment replayed there by the server's name alone; G3 comes **before GD**. **GD** = the split twin (infrastructure `.cgs`) shown on 2027-01-06. |
| **D9** | As recommended: test 10's folder `~/10.testcase_synthcase_poc_htb1` and server `htas10`, restarted by DEV1 for row 2. |
| `0-5` holder | **DEV1** (the infrastructure `.cgs` and the USRX → ORX → answer circuit). |
| C2 | DEV1's agreement (D6) stands for C2: waves 1, 2 and 3 run in this session. |
| Push | The owner allows the commit and push of adminSys's planning after wave 2, once the orchestrator passes it, so that wave 3's `xos transfer` reads it from origin. |
| `HTAS` | The folder `dependencies/HTAS` is the OSp **HydrologicalTwinAlphaSeries** (lane LM, `xos.toml`). |
| HTB1 rules | Asked after the freeze. **The rules of 2026-12-16 are lifted for HTB1**: DEV1 has ported the work to MOLO1 (`1-1`), so DEV2 restructures HTB1 freely after saving it; DEV1 is told, and no longer signs each line. |
| Ex-lane C1 | Asked after the freeze. synthcase-readiness's adminSys half (`docs/06` worked example, `TUTOS` *Step 6* on a real twin, `genkey where` as the twin's account) becomes **a short ticket of its own**, not part of `split-twin-hosts`. |

## 3. Lanes

All of them write planning, not code. Each owns its files; a file two lanes need is frozen first.

| Lane | Where (worktree) | Owns | Wave |
|---|---|---|---|
| **LR** roadmap | adminSys, `.xos/.dev/adminSys` | `DevTickets/Roadmap/TowardsHTBS_Roadmap.md` | 1 (M1), 2 (M2) |
| **LT** adminSys tickets | adminSys, `.xos/.dev/adminSys` | `openTickets/HT-BETA_1-4_ORX_PocCheck_DevPlanTicket.md`, `openTickets/HT-BETA_1-5_ORX_HostAdminCheck_DevPlanTicket.md`, `openTickets/HT-BETA_1-6_DEV2_Htb1Takeover_DevPlanTicket.md`, `shortTickets/synthcase-readiness.md` (closed), new `shortTickets/split-twin-hosts.md`, new `shortTickets/synthcase-docs.md` | 1 (M1), 2 (M2) |
| **LD** dependency tickets | adminSys, `.xos/.dev/adminSys` | `dependencies/ht-synthcase-1/1-1_synthcase-molo1-cgs.md` (rewritten), new `dependencies/ht-synthcase-1/0-5_synthcase-split-twin.md` | 2 (M2) |
| **LM** MetaDevSpace | MetaDevSpace's `.dev` and `.localSpec`; adminSys for W3 | as frozen item 6 says: `scripts/xos.toml` (`HTAS` = HydrologicalTwinAlphaSeries), `MetaDevSpace.md` §1, `audit.md`; `DevTickets/hosted/ht-synthcase-1/` (filled by W3) | 1 (A), 3 (B) |

### Frozen interfaces (orchestrator, 2026-12-18)

Written before any worker starts, from the owner's answers of §2. A lane codes against this list and
never changes it; a lane that finds it wrong stops and reports to the lead. Where the plan above or
below says otherwise, this list wins.

1. **Names, ranks, roles and files.**
   - `1-1 synthcase-molo1-cgs`, **DEV1** (was DEV2), rewritten in place:
     `dependencies/ht-synthcase-1/1-1_synthcase-molo1-cgs.md`.
   - `0-5 synthcase-split-twin`, **DEV1**, new: `dependencies/ht-synthcase-1/0-5_synthcase-split-twin.md`.
   - `split-twin-hosts`, adminSys short ticket, **DEV2**, new: `shortTickets/split-twin-hosts.md`.
   - `synthcase-readiness`, **closed in wave 2** (D6): moved to
     `archive/.closedUserTicket/20261218_synthcase-readiness.md`, its last line saying it closed on
     D6. Its adminSys half moves into `synthcase-docs` (next line), not into `split-twin-hosts`.
   - `synthcase-docs`, adminSys short ticket, **DEV2**, new: `shortTickets/synthcase-docs.md` (answer
     *Ex-lane C1*). It holds synthcase-readiness's adminSys half, the former lane C1: the worked
     example of ht-synthcase-1 in `docs/06`, `TUTOS` *Step 6* checked on a real twin, Molo1Takeover's
     row 9, and `genkey where` as the twin's account.
   - `0-3 synthcase-poc-on-htb1` keeps its name, rank and role (DEV1) and is **edited by no lane**:
     it is DEV1's text of 2026-12-18 and is transferred unchanged in wave 3.
   - The rank `0-5` was held for a possible cawaqs request (roadmap open point 4): that request, if
     ever written, takes the next free step-0 rank. LR says so in open point 4.
2. **The gates** (D8). No G3a, anywhere. The one sentence each row of the roadmap's §4 carries:
   - **G3** HTB1 administered in MOLO1's layout, step 1 → 0: *"Htb1Takeover archived: DEV2 has
     restructured HTB1 to MOLO1's layout, and MOLO1's deployment of ht-synthcase-1 (`1-1`) replays
     there by changing only the server's name; after G4 and `1-1`, before GD."* Opens: `0-5`'s run
     on HTB1, `synthcase-poc-on-htb1` point 1, then the run of record of `htbs-poc-on-htb1`.
   - **GD** the split twin shown, step 0: *"On 2027-01-06, a USRX's execution request from a laptop
     returns an answer computed on HTB1 from `/var`, its `.bin` published to MOLO1's store and served
     by DEVX's HTAS on MOLO1, by the infrastructure `.cgs` of `0-5`; rehearsed on 2027-01-05."*
     Opens: PocCheck's line 0; `0-4 htbs-poc-on-htb1` follows the recipe after it.
   - **G4** unchanged: MOLO1 administered, reached 2026-12-16.
3. **The places of the demonstration** (D1). They replace §1's table wherever a lane cites a place.
   `<account>` is `ht-synthcase-1`. "DEVX only" means the twin's account and its DEVX group,
   `devx-<account>`, as AdditionalSpecs §8.13.2 sets `/data/twin/<account>` (`2770`): never a USRX.

   | Place | Host | Holds | Who |
   |---|---|---|---|
   | `/var/twin/<account>` | HTB1 | the private data: the models' parametrisation (the files DEV1 lists in `0-5`, D2), in a git-crypt repository unlocked by genkey | held by ORX: only the twin's account, called by ORX, reads it; never DEVX, never USRX; it never leaves HTB1 |
   | `/data/twin/<account>` | HTB1 | the run's temporary writes, HTAS's temporary files (`temp_directory`) among them | DEVX only, during the run; **deleted after the run**. Open (0-5, owner decides): whether the run's outputs and the DVC cache count as such writes until the push to MOLO1 |
   | RAM of HTB1 | HTB1 | the hypercubes | never written to disk |
   | `/data/twin/<account>` (`dvc-store/`, `.dvc-cache/`, workspace) | MOLO1 | the DVC store: the published output `.bin` and the releases | DEVX only, **never USRX** |
   | public inputs | MOLO1 | the inputs that are not private, served by MOLO1 | open, written in `0-5`; D5 sets them apart from the `.bin`, which are DEVX only |
   | `/home/<usrx>/twin/<account>` | MOLO1 | the answer (GeoPackage) to that USRX | the USRX reads; which account writes is open (split-twin-hosts) |

   Not answered by D1, so each is written as open in `0-5`, never decided by a lane: where the
   serving HTAS on MOLO1 puts its own `temp_directory`; where the public inputs sit on MOLO1.
4. **Htb1Takeover's new shape** (D5, D9). It stays `HT-BETA_1-6_DEV2_Htb1Takeover`, held by DEV2,
   the owner (`asys`), and runs **before** the demonstration.
   - It waits for `1-1` done (DEV1's deployment on MOLO1 exists to be replayed) and for G4.
   - What it delivers: HTB1 restructured to MOLO1's layout (accounts, groups, the three places of
     AdditionalSpecs §8.13.2), so that `1-1`'s `.cgs` redeploys on HTB1 by changing only the server's
     name (the SSH alias `molo1` becomes `htb1`, nothing else). Its archiving is **G3**.
   - The split infrastructure `.cgs` (public data on MOLO1, private on HTB1, the `.bin` DEVX only) is
     **not** Htb1Takeover's: it is `0-5`'s, DEV1's, and reaches **GD**.
   - **The rules of 2026-12-16 are lifted for HTB1** (answer *HTB1 rules*): DEV1 has ported the work
     to MOLO1 (`1-1`), so DEV2 restructures HTB1 freely **after saving it** (rule 1, the save, is
     kept). DEV1 is told before the first apply, but no longer signs each line, and a move of DEV1's
     folders is no longer a line for DEV1 to sign. LT rewrites Htb1Takeover's text that says
     otherwise: its owner answers of 2026-12-16, its abstract, *Acceptance that remains*, rule 3, D1,
     lane H1's wait for DEV1's agreement, row 2's *each line signed by DEV1*, and its graph's node
     *DEV1's written agreement*.
   - Who runs the replay of `1-1` on HTB1 (DEV2, or DEV1 with DEV2) is not in the answers: LT writes
     it as an open decision in Htb1Takeover §4, not as a choice.
   - D9: its D1 and row 2 cite test 10's folder `~/10.testcase_synthcase_poc_htb1` and server
     `htas10` (port 8010), which DEV1 restarts for row 2; row 2's request is `CHECKS/mask_request.json`.
     `~/Programmes` is cited nowhere as present.
5. **The dated sequence to 2027-01-06**, which LR writes, in this order and with no date the owner
   did not give:
   1. wave 3 (2026-12-18): `1-1`, `0-3`, `0-5` received in hosted ht-synthcase-1;
   2. DEV1 ports to MOLO1 what DEV1 built on HTB1 (`1-1`);
   3. DEV2 runs Htb1Takeover → **G3**;
   4. DEV1 runs `0-5`: what needs neither HTB1 nor G3 (the list of private files, the git-crypt
      repository, the spool script, the MOLO1 side) may start with step 2; the run on HTB1 waits for G3;
   5. rehearsal on **2027-01-05**;
   6. **GD** on **2027-01-06**.
6. **Who owns which file.** A lane edits only its own files; the ticket you are reading is the lead's.

   | Lane | Wave | Owns, and alone may edit |
   |---|---|---|
   | **LR** | 1, 2 | adminSys `DevTickets/Roadmap/TowardsHTBS_Roadmap.md` |
   | **LT** | 1, 2 | adminSys `openTickets/HT-BETA_1-4_ORX_PocCheck_DevPlanTicket.md`, `openTickets/HT-BETA_1-5_ORX_HostAdminCheck_DevPlanTicket.md` (in wave 2, its G3 row takes item 2's meaning), `openTickets/HT-BETA_1-6_DEV2_Htb1Takeover_DevPlanTicket.md`, `shortTickets/synthcase-readiness.md` (moved to the archive name of item 1), new `shortTickets/split-twin-hosts.md`, new `shortTickets/synthcase-docs.md` |
   | **LD** | 2 | adminSys `dependencies/ht-synthcase-1/1-1_synthcase-molo1-cgs.md`, new `dependencies/ht-synthcase-1/0-5_synthcase-split-twin.md` |
   | **LM** | A: 1; B: 3 | A, in MetaDevSpace: `.agent/.local/.dev/scripts/xos.toml` (`[spaces]` gains `HTAS = "HydrologicalTwinAlphaSeries"`); `.agent/.local/.localSpec/MetaDevSpace.md` (§1's table: ht-synthcase-1 on its own row, standing agreement **yes (DEV1, 2026-12-18)**, cawaqsviz still asked of DEV1; the sentence on a folder `HTAS`); `.agent/.local/.localSpec/audit.md` (its bullet on `dependencies/HTAS`); added after the wave-1 quote (lead, 2026-12-18): `.agent/.local/.dev/scripts/xos.py`, one canonical key per OSp so that the alias `HTAS` is never a second space (orchestrator's fix). B, the three `merge request` of wave 3: `.agent/.local/.dev/DevTickets/hosted/ht-synthcase-1/`, what `xos transfer --apply` writes in adminSys (the three closings), and the roadmap's rows of `0-3`, `1-1`, `0-5` (step 3), LR being done by then |

   The adminSys worktree is the one at `.xos/.dev/adminSys`, branch `adminSys_HT-BETA`. LR, LT and LD
   share it and never touch each other's files. LM-A must be done before wave 3's first transfer.

### Wave 1 — M1, the cleanup (LR, LT in parallel)

**LR.** TowardsHTBS:
- the nine dated blocks that open it (2026-12-14 to 2026-12-18) move to a section *History*, at the
  end, one line each; the abstract and graph say the state of the day;
- open points settled or answered (7, 12, 13, 15, the transfer half of 1) move to a list *Settled*,
  with their date; the others keep their number;
- open point 16 closed by DEV1's rewrite of 2026-12-18 for `0-3`; what is left (PocCheck,
  htas-remote-merge's row) goes to LT;
- open point 1 recounted from `pixi run xos list`.

**LT.**
- PocCheck: "the four open step-0 requests" becomes the two left (ht-synthcase-1, HTBS); HostTakeover
  becomes Htb1Takeover; G3's line.
- Htb1Takeover: open point 21 (D9); `~/Programmes` cited nowhere as present.
- HostAdminCheck: its rows checked against the archived tickets' names.
- `synthcase-readiness`: not yet closed (D6 closes it in wave 2).

**Gate C1:** no live line of the roadmap or of an open ticket names HostTakeover as current; the
roadmap's open point 1 lists exactly what `pixi run xos list` lists for adminSys.

### Wave 2 — M2, the new sequence (LR, LT, LD in parallel, against the frozen names)

**LR.** TowardsHTBS:
- step 0 stage 0a: MOLO1 first (`1-1`, DEV1), then the split twin (`0-5`, DEV1, GD);
- step 1: Htb1Takeover after `1-1`, HTB1 in MOLO1's layout, **G3** before GD (D5, D8; frozen
  items 2 and 4; *superseded by the owner's answers*: no G3a, no cut in two);
- the graph, the table, §4 and §5 (*HTB1 itself*, *MOLO1 itself*, a new row *the twin across two
  hosts*) say so; the dated sequence of frozen item 5.

**LD.**
- `1-1 synthcase-molo1-cgs`, rewritten for DEV1: deploy on MOLO1 as the twin's account in the three
  places (its points 1 to 6 kept), and adapt the `.cgs` and file layout used on HTB1 to the same
  rule, so that Htb1Takeover replays it on HTB1 by the server's name alone (frozen item 4).
- `0-5 synthcase-split-twin`, new, for DEV1: D1 to D4 and D7 as answered; done when, on a laptop,
  a USRX's execution request returns an answer computed on HTB1 from `/var`, published on MOLO1,
  served by DEVX's HTAS on MOLO1.

**LT.**
- PocCheck: its line 0 becomes GD.
- Htb1Takeover: reshaped as frozen item 4 says (*superseded by the owner's answers*: no wave
  *H-demo*), its lines on DEV1 signing rewritten to the lifted rules.
- HostAdminCheck: its G3 row takes frozen item 2's meaning.
- New short ticket `split-twin-hosts` (DEV2): AdditionalSpecs §8.13 for a twin on two hosts (what
  runs as whom, which keys between the twin's accounts).
- New short ticket `synthcase-docs` (DEV2): the adminSys half of `synthcase-readiness` (frozen item 1).
- `synthcase-readiness` closed (D6).

**Gate C2: reached on 2026-12-18** by the owner's answer to D6 (*DEV1 agreed*), which stands for
C2 (§2). LR quotes it in the roadmap, in place of open point 16.

### Wave 3 — the requests reach ht-synthcase-1 (LM)

```
merge request adminSys ht-synthcase-1 1-1_synthcase-molo1-cgs following roadmap TowardsHTBS
merge request adminSys ht-synthcase-1 0-3_synthcase-poc-on-htb1 following roadmap TowardsHTBS
merge request adminSys ht-synthcase-1 0-5_synthcase-split-twin following roadmap TowardsHTBS
```

Each lands in `DevTickets/hosted/ht-synthcase-1/` of MetaDevSpace, and, with D6's standing agreement,
becomes DEV1's plan there; the roadmap's rows cite their new names. `0-4 htbs-poc-on-htb1` waits:
HTBS follows the recipe after GD.

## 4. Acceptance

| # | Check |
|---|---|
| 1 | C1 and C2 reached, with their date in the roadmap |
| 2 | TowardsHTBS's graph and table agree, and name `1-1` and `0-5` as DEV1's, G3 and GD with their conditions (frozen item 2), and no G3a |
| 3 | `pixi run xos list` shows no ht-synthcase-1 request left in adminSys after W3; MetaDevSpace's `hosted/ht-synthcase-1/` holds three plans or three short tickets |
| 4 | Nothing is written on a host, in a member's code, or in any planning that no lane above names |
| 5 | Nothing committed or pushed without the owner's word |

## 5. Commit messages (on the owner's word; no quote character, AgentConduct §2)

*Final, from the orchestrator's release call (2026-12-18): MetaDevSpace moves to 0.4.0 (minor: xos maps
a new folder, `HTAS`); adminSys's planning moves no version; no member is touched. Wave 2's adminSys
commit is already pushed (`25eba8c`, the owner's word).*

**1. The transfer**, used unchanged on both sides: in the adminSys worktree (the three closings and the
roadmap's rows) and in MetaDevSpace's `.dev` (the three short tickets received in `hosted/ht-synthcase-1`).

```
adminSys-0.6.6 transfer ticket synthcase-molo1-cgs, synthcase-poc-on-htb1 and synthcase-split-twin to ht-synthcase-1, received in the hosted space of MetaDevSpace by merge request following roadmap TowardsHTBS
The three are closed in archive/.closedUserTicket of adminSys and copied unchanged to hosted/ht-synthcase-1; the roadmap rows of 1-1, 0-3 and 0-5 cite the plans written there for DEV1, and open point 1 counts six tickets left
```

**2. The hosted plans**, in MetaDevSpace's `.dev` (`hosted/ht-synthcase-1/openTickets` and its archive).

```
MetaDevSpace-0.4.0 three plans for DEV1 in hosted ht-synthcase-1, written by merge request step 2 following roadmap TowardsHTBS: SynthcaseMolo1Cgs 1-1, SynthcasePocOnHtb1 1-2, SynthcaseSplitTwin 1-3
Their short tickets are closed in hosted/ht-synthcase-1/archive/.closedUserTicket; the open items S1 to S4 of the split twin stay open for the owner
```

**3. MetaDevSpace's own repositories** (the root `pixi.toml`, `.dev` scripts and this archived plan,
`.localSpec`, the memory).

```
MetaDevSpace-0.4.0 xos maps the dependencies folder HTAS to HydrologicalTwinAlphaSeries as an alias: one canonical key per Operating Space, so spaces, list and roadmap read its planning branch once and open and close use one worktree
ht-synthcase-1 has the standing agreement of DEV1 for merge request in MetaDevSpace.md, the audit gap on HTAS removed; plan Molo1FirstDemo implemented in three waves and archived with its orchestrator record
Quoted by the orchestrator: links, tree integrity, agentic check, status errors=0, every member on HT-BETA and untouched
```
