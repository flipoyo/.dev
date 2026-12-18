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
    M2 --> C2{{"C2 · DEV1 agrees in writing<br/>to the new step 0"}}
    C2 --> MR["W3 · merge request ×3<br/>into hosted ht-synthcase-1"]
    MR --> IMP["then, outside this plan:<br/>DEV1 on MOLO1 → HTB1 demo scope →<br/>rehearsal 5 Jan → GD 6 Jan"]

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

| Place | Host | Holds | Held by |
|---|---|---|---|
| `/var/twin/ht-synthcase-1` | HTB1 | the models' parametrisation, in a git-crypt repository of the twin | the twin's account, called by ORX; never DEVX or USRX |
| `/data/twin/ht-synthcase-1` (`dvc-store/`, `.dvc-cache/`, workspace) | MOLO1 | inputs that are not private, published outputs, releases | the twin's account and DEVX |
| `/home/<usrx>/twin/ht-synthcase-1` | MOLO1 | the answer to the USRX | the USRX reads, the account writes |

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

## 3. Lanes

All of them write planning, not code. Each owns its files; a file two lanes need is frozen first.

| Lane | Where (worktree) | Owns | Wave |
|---|---|---|---|
| **LR** roadmap | adminSys, `.xos/.dev/adminSys` | `DevTickets/Roadmap/TowardsHTBS_Roadmap.md` | 1 (M1), 2 (M2) |
| **LT** adminSys tickets | adminSys, `.xos/.dev/adminSys` | `openTickets/HT-BETA_1-4_ORX_PocCheck_DevPlanTicket.md`, `openTickets/HT-BETA_1-5_ORX_HostAdminCheck_DevPlanTicket.md`, `openTickets/HT-BETA_1-6_DEV2_Htb1Takeover_DevPlanTicket.md`, `shortTickets/synthcase-readiness.md` (closed), new `shortTickets/split-twin-hosts.md` | 1 (M1), 2 (M2) |
| **LD** dependency tickets | adminSys, `.xos/.dev/adminSys` | `dependencies/ht-synthcase-1/1-1_synthcase-molo1-cgs.md` (rewritten), new `dependencies/ht-synthcase-1/0-5_synthcase-split-twin.md` | 2 (M2) |
| **LM** MetaDevSpace | MetaDevSpace's `.dev` | `scripts/xos.toml` (the folder `HTAS`, once the owner names it), `DevTickets/hosted/ht-synthcase-1/` (filled by W3) | 3 |

**Frozen before wave 2** (written here, then never changed by a lane): the names and ranks
`1-1 synthcase-molo1-cgs` (role DEV1), `0-5 synthcase-split-twin` (role DEV1), `split-twin-hosts`
(adminSys short ticket, DEV2); the gates `G3a`, `GD`; the three places of §1's table.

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
- step 1: Htb1Takeover cut in two (D5): its demo wave gives **G3a**, the rest gives G3 after GD;
- the graph, the table and §5 (*HTB1 itself*, *MOLO1 itself*, a new row *the twin across two
  hosts*) say so; a dated plan to 2027-01-06: DEV1 on MOLO1, then the HTB1 demo wave, then a
  rehearsal on 2027-01-05.

**LD.**
- `1-1 synthcase-molo1-cgs`, rewritten for DEV1: deploy on MOLO1 as the twin's account in the three
  places (its points 1 to 6 kept), and adapt the `.cgs` and file layout used on HTB1 to the same
  rule, so that the HTB1 wave applies to a layout already written.
- `0-5 synthcase-split-twin`, new, for DEV1: D1 to D4 and D7 as answered; done when, on a laptop,
  a USRX's execution request returns an answer computed on HTB1 from `/var`, published on MOLO1,
  served by DEVX's HTAS on MOLO1.

**LT.**
- PocCheck: its line 0 becomes GD.
- Htb1Takeover: a first wave *H-demo* (D5).
- New short ticket `split-twin-hosts` (DEV2): AdditionalSpecs §8.13 for a twin on two hosts (what
  runs as whom, which keys between the twin's accounts).
- `synthcase-readiness` closed (D6).

**Gate C2:** DEV1 reads the new step 0 and agrees in writing (TowardsHTBS §7 point 16: step 0 is
decided with DEV1); the agreement is quoted in the roadmap.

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
| 2 | TowardsHTBS's graph and table agree, and name `1-1` and `0-5` as DEV1's, G3a and GD with their conditions |
| 3 | `pixi run xos list` shows no ht-synthcase-1 request left in adminSys after W3; MetaDevSpace's `hosted/ht-synthcase-1/` holds three plans or three short tickets |
| 4 | Nothing is written on a host, in a member's code, or in any planning that no lane above names |
| 5 | Nothing committed or pushed without the owner's word |

## 5. Commit messages (on the owner's word; no quote character, AgentConduct §2)

```
adminSys-0.6.6 TowardsHTBS cleaned (Molo1FirstDemo M1): history and settled points set apart, PocCheck and Htb1Takeover brought to the names of 2026-12-18
Then re-sequenced (M2): DEV1 deploys ht-synthcase-1 on MOLO1 first, Htb1Takeover cut into a demo wave G3a and the rest G3, gate GD the twin split across MOLO1 and HTB1 on 2027-01-06
Dependency tickets 1-1 rewritten and 0-5 added for DEV1, short ticket split-twin-hosts for DEV2, synthcase-readiness closed; tickets and roadmap only, no host touched
```
```
MetaDevSpace-0.1.0 plan Molo1FirstDemo written from short ticket molo1-first-demo, merge request declared in the manifest and the session entry
```
