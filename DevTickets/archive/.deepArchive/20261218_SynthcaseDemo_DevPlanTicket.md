> **Dropped — 2026-12-18, owner's decision.** protoTw is not the vehicle of the 2027-01-06 demonstration: the demo runs from each Operating Space as test 10 did. protoTw becomes the metaDevSpace of the whole road, and the roadmap TowardsHTBS moves into it: plan [RoadmapMove](../openTickets/main_1-1_ORX_RoadmapMove_DevPlanTicket.md) replaces this one. Kept for its first sync (§5) and its demo levels (§1), which RoadmapMove reuses.

# SynthcaseDemo — the ht-synthcase-1 demonstration of 2027-01-06, demo-ready on 2026-12-22, developed jointly from protoTw

*Created: 2026-12-18*

*Branch: main* (the light protoTw root; every other mount, the memory included, works on `protoTw`)

*From: owner, short ticket [synthcase-demo](../.closedUserTicket/20261218_synthcase-demo.md)*

*Reads: adminSys roadmap TowardsHTBS, `.dev` on `adminSys_HT-BETA` at `b923da6` (2026-12-17), step 0
stage 0a and step 1 on MOLO1. It never edits it (§5).*

> ### ⚠ Warning to DEV1 — to be sent before `cgitsync push --private` (owner, 2026-12-18)
>
> DEV1, a new meta Operating Space, **protoTw** (`github:flipoyo/protoTw`, private, `.config/protoTw.cgs`),
> mounts **writable** the repositories of the HydrologicalTwin road, from the ht-synthcase-1
> demonstration of 2027-01-06 to TowardsHTBS's step 2: ht-synthcase-1, HTAS, cawaqsviz, HTBS (yours),
> and adminSys, sshKeyGen, atCGS, ComplexGitSync (the owner's). The protoTw repository itself is
> light: it holds none of them, only the `.cgs` that mounts them.
>
> 1. **Your lines are not touched.** protoTw commits and pushes only to one branch, named `protoTw`,
>    in each repository, created from your live line on 2026-12-18: `HT-BETA` (HTAS, HTBS), `main`
>    (cawaqsviz), `10-synthcase-poc-htb1` (ht-synthcase-1). Never to `HT-BETA`, `main` or a test
>    branch. A merge back into your lines is a merge request **you** review and merge.
> 2. **Nothing is pushed to your repositories before you acknowledge** this message in writing.
>    The `protoTw` branch then appears in your four repositories at once (`cgitsync push --private`
>    publishes every mount of the tree in one run), even before any commit lands on it.
> 3. **HTB1 is not touched by protoTw.** No `asys apply` runs from protoTw, and adminSys's rule
>    stands: none on HTB1 before Htb1Takeover and your signed plan. This plan **asks** (its D3)
>    that HTB1 stays as it is until the demonstration is over: test 10's state is its fallback.
> 4. **TowardsHTBS stays the authority.** protoTw's plan is a view of it. When you update
>    TowardsHTBS (as you did on 2026-12-16), protoTw picks it up at its next sync. protoTw never
>    writes in adminSys's `.dev`; what it finds is sent to adminSys's ORX as a short ticket (§5).
>    Please say in your commit subject which step-0 rows a change touches.
> 5. **Two findings of the first sync concern you**: cawaqsviz's `139-poc-server-mask` is merged
>    in `main` (`3fd819c`, 2026-12-16) while TowardsHTBS still shows `cawaqsviz-to-htbs` point 1 in
>    review; test 10 (`10-synthcase-poc-htb1`, 2026-12-17) answers points 3, 4, 6, 7 and the laptop
>    half of 5 of `synthcase-poc-on-htb1`, which TowardsHTBS still shows `waiting`.
> 6. **Four answers are asked of you before 2026-12-20** (§3, D3 to D6): HTB1 frozen until
>    2027-01-07; the demo's run of record on MOLO1 rather than HTB1 (TowardsHTBS open point 16);
>    ht-synthcase-1 receiving its tickets in protoTw's `.dev` until it has its own Operating Space
>    (open point 18, `synthcase-readiness`); who writes ht-synthcase-1's `protoTw`.

## Abstract — read this first

**The one-line version.** Show on 2027-01-06 a distributed twin of the synthetic case
ht-synthcase-1 (computed, stored and served on HTB1, recomposed elsewhere, shown in cawaqsviz on a
laptop, each output graded), with a full dry run passed on **Tuesday 2026-12-22**. Most of it
already ran on 2026-12-17 (test 10). What is left is to make it repeatable by someone else, to
recompose it on MOLO1 under adminSys's levels, and to freeze it.

**What this document is.** The plan of that goal, in lanes, one per repository that protoTw mounts,
with the decisions it needs, the dates, and the protocol that keeps protoTw's plan in step with
adminSys's roadmap TowardsHTBS without ever editing it.

**Why it exists.** The demonstration crosses six repositories and two people. TowardsHTBS (adminSys)
is the owner's compass for them, but it lands only in adminSys, and its only channel to other
projects is a dependency ticket that waits for `transfer ticket`: three step-0 tickets still wait
there, and ht-synthcase-1 cannot receive one (`synthcase-readiness`). protoTw is a tree where the
demo's work can be done jointly now, on branches of its own.

**Who it is for.** The owner, as ORX of protoTw and as DEV2 and DEV4; DEV1, through the warning
above and the decisions D3 to D6.

**What you need to do with it.** Answer D2 to D8 (§3). Send the warning to DEV1. Install
(protoTw's `README.md`: nested, in place). Then work the waves in order: nothing in wave 1 starts before gate P0.

```mermaid
graph TD
    subgraph W0["Wave 0 · Fri 18 – Sat 19 Dec"]
        BS["protoTw installed in place<br/>status READY"]
        WD["Warning sent to DEV1<br/>D3–D6 asked"]
        S1["Sync #1 with TowardsHTBS"]
    end
    P0{{"P0 · DEV1 acknowledged<br/>cgitsync push --private"}}
    subgraph W1["Wave 1 · Sat 19 – Mon 21 Dec"]
        L0["L0 protoTw<br/>runbook, evidence, roadmap view"]
        L1["L1 ht-synthcase-1<br/>MOLO1 .cgs, restore T10"]
        L2["L2 cawaqsviz<br/>steps for a second person"]
        L3["L3 adminSys<br/>MOLO1 checked, docs/06"]
        L4["L4 sshKeyGen<br/>twin account's Git key"]
    end
    P1{{"P1 · Tue 22 Dec<br/>dry run passed: DEMO-READY"}}
    subgraph W2["Wave 2 · 23 Dec – 5 Jan"]
        FZ["Freeze: fixes only<br/>HTB1 untouched"]
        RH["Rehearsal, Mon 5 Jan"]
    end
    P3{{"P3 · Wed 6 Jan<br/>DEMONSTRATION"}}
    W3["Wave 3 · Thu 7 Jan<br/>evidence to adminSys PocCheck,<br/>merge requests, sync #N"]

    BS --> P0
    WD --> P0
    S1 --> L0
    P0 --> L1
    P0 --> L2
    P0 --> L3
    L4 --> L1
    L3 --> L1
    L0 --> P1
    L1 --> P1
    L2 --> P1
    P1 --> FZ --> RH --> P3 --> W3

    classDef done fill:#2E7D32,color:#fff,stroke:#111,stroke-width:2px;
    classDef ready fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    classDef waiting fill:#E0E0E0,color:#222,stroke:#777,stroke-width:1px;
    class BS,WD,S1 ready;
    class L0,L1,L2,L3,L4,FZ,RH,W3 waiting;
```

*State of 2026-12-18. Blue: can start now. Grey: waiting. Hexagons: gates held by ORX.*

---

## 1. The goal, in three levels

The demonstration is graded by the level it reaches. **P1 is passed at D-target**; D-min is
the fallback that is already proven and is rehearsed anyway, and D-stretch is done only if
it costs nothing to D-target.

| Level | What the audience sees | TowardsHTBS rows it shows | Needs | State on 2026-12-18 |
|---|---|---|---|---|
| **D-min**: HTB1 replay | release `ht-synthcase-1-T10`, computed and stored on HTB1, restored on a fresh laptop folder byte for byte (24/24); HTAS 1.3.0 on HTB1 answers `CHECKS/mask_request.json` through the tunnel; cawaqsviz (`main`) displays the GeoPackage; the grades of each `.bin`, T10 against H1 | `0-3 synthcase-poc-on-htb1` points 2, 3, 4, 6, 7, 5 (laptop); `0-2 cawaqsviz-to-htbs` point 1 | nothing new: HTB1 as on 2026-12-17, DEV1's account, the HTAS server started in `tmux` for the session | **proven** by test 10 (DEV1, `20261217_Report_PocHTB1.md`) |
| **D-target**: recomposed elsewhere, under the levels | the same release restored **on MOLO1, by the twin's own account `ht-synthcase-1`**, in `/data/twin/ht-synthcase-1`, byte for byte; `CHECKS/validate.py` passes there; a second person runs the laptop part from written steps | `0-3` point 5 (MOLO1, G4); `1-1 synthcase-molo1-cgs` points 1 to 4, 6; `0-2` point 4; Molo1Takeover row 6 (`genkey where` as the twin's account) | G4 (reached 2026-12-16); the account and places on MOLO1 (made by Molo1Takeover); a Git key of the twin's account (L4); a `.cgs` for MOLO1 (L1); D5 | not started |
| **D-stretch**: served from MOLO1 | HTAS on MOLO1 answers a USRX test login into `/home/<login>/twin/ht-synthcase-1`, the same GeoPackage SHA-256 | `1-1` point 5 | HTAS's `server` environment on Debian | not started |

**Out of scope before 2027-01-06**: the final layout on HTB1 (`0-3` point 1, G3, Htb1Takeover),
HTBS (`0-4`), the geometry `ext*` keys in the gis data repository (`0-3` point 3, test 10 step 7),
anything of step 2.

## 2. Where it stands (2026-12-18)

- **Test 10 passed** (steps 0–6, 8–9) on `10-synthcase-poc-htb1` (`e1459e0`): built and run on HTB1
  (AlmaLinux 10.3), published to a store on HTB1, release `ht-synthcase-1-T10` (root `5b7706a`,
  results `89fbe0f`, memory `975763b`), restored on the laptop 24/24, `check_versions.sh` 28/28,
  served by HTAS 1.3.0 (`c27a1e7`), answered on the laptop with every data table equal. Grades: year
  1970–71 median relative 6e-6 to 4.6e-4, max abs 0.026; year 1971–72 max abs 1e-12. Open: step 7.
- **cawaqsviz**: `139-poc-server-mask` merged into `main` (`3fd819c`, 2026-12-16), version 004.15.
- **HTAS**: 1.3.0 on `HT-BETA` (`c27a1e7`), `pixi run -e server serve`.
- **MOLO1**: administered by Molo1Takeover (adminSys 0.6.4–0.6.6, G4 2026-12-16), ht-synthcase-1
  declared as a twin: account, `devx-`/`usrx-` groups, three places, `/home/ht-synthcase-1/.cgs/.ukey`
  `0700` and empty. `genkey where` as the twin's account not run yet.
- **HTB1**: as DEV1 left it; Htb1Takeover is `ready`, after DEV1's written agreement.
- **The demo relies on a phone hotspot** for the laptop's access to HTB1 (test 10 step 5): a risk
  (§7, R2).

## 3. Decisions for the owner

Asked before the first edit of the lane each one blocks. D3 to D6 are also asked of DEV1 (the
warning, point 6), because they touch DEV1's lines or TowardsHTBS's step 0.

| | Question | Recommended | Blocks |
|---|---|---|---|
| **D1** | ~~protoTw's branch~~ **Answered (owner, 2026-12-18):** one branch, `protoTw`, in every repository and memory; the root on `main`; the root stays light; the install is nested (`initialise`) so the memory is on `protoTw` too | — | — |
| **D2** | Which level passes P1: D-min, D-target, D-stretch? | D-target, with D-min rehearsed as the fallback | wave 1 |
| **D3** | HTB1 frozen from P1 to 2027-01-07: no Htb1Takeover apply, no change of DEV1's store, served workspace or HTAS? | yes: D-min stands on HTB1 as it is. Htb1Takeover's lane H0 (read-only plan) may still run | sent to TowardsHTBS as a short ticket (§5) |
| **D4** | The run of record of the demo on MOLO1, while HTB1 waits for G3 (TowardsHTBS open point 16, first proposal)? | yes, for the demo only: TowardsHTBS's step 0 still ends on HTB1 at G3 | L1, L3 |
| **D5** | Where MOLO1's copy of T10 comes from (`1-1` point 4): (a) the laptop's restored T10 pushed to a new store under `/data/twin/ht-synthcase-1` on MOLO1, then `release load` there; (b) HTB1's store read from MOLO1; (c) a new run on MOLO1 | (a): HTB1 is never reached from MOLO1, no cross-host key, no new grades to explain | L1 |
| **D6** | ht-synthcase-1's tickets (`0-3`, `1-1`): received in protoTw's `.dev` (`dependencies/` here becomes their landing place) until ht-synthcase-1 has its own Operating Space, which closes `synthcase-readiness`? And who writes ht-synthcase-1's `protoTw`: DEV1, or the owner with DEV1's review? | yes, by `transfer ticket` from adminSys, decided there by ORX; the owner writes, DEV1 reviews the merge request | L1; sent to TowardsHTBS |
| **D7** | The SSH aliases the demo's tracked files name (test 10 used `WarsawServer`; genkey writes `htb1`, `molo1`) | `htb1`, `molo1` (adminSys D6); never an address or a port in a tracked file | L0, L1 |
| **D8** | protoTw's roles: ORX the owner; DEV1 the same person as TowardsHTBS's DEV1 for ht-synthcase-1, HTAS, cawaqsviz; the owner for adminSys (DEV2) and sshKeyGen (DEV4)? | yes, the same names as TowardsHTBS, so a row means the same in both | the protoTw roadmap (`plan`) |

## 4. Lanes

Each lane owns the files it names, on `protoTw` of its repository. No lane writes another's
files; what two lanes share is frozen below before wave 1.

| Lane | Repository | Role | Owns | Maps to |
|---|---|---|---|---|
| **L0** protoTw | `.dev` and the other agentic mounts (the root stays light: no `demo/` in it) | ORX | `.agent/.local/.dev/demo/RUNBOOK.md` (the demonstration, command by command, D-min then D-target, each with its expected output); `demo/EVIDENCE.md` (release ids, SHA-256 lists, grades, GeoPackage tables compared); `demo/FALLBACK.md` (offline: pre-restored workspace, recorded GeoPackage, screenshots); `.agent/.local/.dev/DevTickets/Roadmap/protoTw_Roadmap.md` | PocCheck §1 line 0's evidence |
| **L1** twin | ht-synthcase-1 | DEV1 (D6) | `.config/ht-synthcase-molo1.cgs` (installs as `ht-synthcase-1` on MOLO1, store and cache under `/data/twin/ht-synthcase-1`, through `molo1`, D5 (a)); `CHECKS/*` changes if the restore needs them; `2026122x_Report_DemoDryRun.md` | `0-3` points 4, 5; `1-1` points 1–4, 6 |
| **L2** client | cawaqsviz | DEV1 | `docs/remote-quickstart.md` (from a fresh Ubuntu laptop: install, tunnel, notebook, first request); the parity record of task 6.3 in its openspec change; a demo copy of `interface/notebooks/remote_mask_template.ipynb` if the template must change | `0-2` points 2, 4 |
| **L3** host | adminSys | DEV2 | `docs/06-data-on-a-host.md` (the worked example of ht-synthcase-1 on MOLO1: `synthcase-readiness`'s adminSys half). **No `asys apply` from protoTw**: any host change runs from adminSys's own tree, on MOLO1 only | Molo1Takeover row 9 (moved to `synthcase-readiness`) |
| **L4** keys | sshKeyGen | DEV4 | nothing expected: the twin account's Git key is an operation (`genkey create` for `ht-synthcase-1`, a read-only deploy key on `htas1/ht-synthcase-1` and the repositories its `.cgs` clones, `genkey where` as the account). A file only if genkey fails | Molo1Takeover row 6; `1-1` point 3 |
| — | HTAS | DEV1 | nothing: frozen at 1.3.0 `c27a1e7` for the demo. On call | — |
| — | HTBS | DEV1 | nothing before 2027-01-07: `0-4` starts from the recipe after the demo | — |

**Why five lanes.** They never touch one file: each lives in its own repository. L1 waits for L3
(the places checked) and L4 (the key), not for their files.

**Frozen interfaces** (written by L0 in `.dev`'s `demo/RUNBOOK.md` before wave 1, then never changed
before P3):

| | Interface | Frozen at |
|---|---|---|
| I1 | HTAS's server API (`/health`, the mask request) and `CHECKS/mask_request.json` | HTAS 1.3.0 `c27a1e7`; ht-synthcase-1 `e1459e0` |
| I2 | The releases shown and their evidence | `ht-synthcase-1-H1`, `ht-synthcase-1-T10`; `evidence/T10_htb1.sha256` (24 files) |
| I3 | The account and the three places on MOLO1 | AdditionalSpecs §8.13.2 (G1); account `ht-synthcase-1` |
| I4 | Host names | the aliases of D7; no address, no port, no key in a tracked file |
| I5 | The tool | cgitsync 9.6.0 (`28a271e`, ComplexGitSync `HT-BETA`) on every machine, from protoTw's `pixi.lock`; never the mounted `ComplexGitSync` clone, which is developed on `protoTw` (step 2) |

**Waves and gates** (held by ORX):

| Wave | Dates | Work | Closed by |
|---|---|---|---|
| 0 | Fri 18 – Sat 19 Dec | protoTw installed (README, after the owner's word for the root's first commit), `status` READY; the warning sent to DEV1; D2–D8 asked; sync #1 (§5) and its short ticket to adminSys | **P0**: DEV1 acknowledged → `cgitsync push --private` |
| 1 | Sat 19 – Mon 21 Dec | L0–L4. Order inside: L4 and L3 first (Sat), then L1 (Sun–Mon); L2 and L0 in parallel | **P1, Tue 22 Dec**: the dry run of `demo/RUNBOOK.md`, by the owner, from a laptop folder that never saw the twin, at the level of D2; the report written |
| 2 | 23 Dec – 5 Jan | freeze: fixes only, each one a commit on `protoTw` named in the runbook; HTB1 untouched (D3); a rehearsal on Mon 5 Jan, D-min offline fallback included | **P2, Mon 5 Jan**: rehearsal passed |
| — | Wed 6 Jan | the demonstration | **P3** |
| 3 | Thu 7 Jan | `demo/EVIDENCE.md` sent to adminSys as a short ticket for PocCheck; merge requests from `protoTw` into each line, reviewed by its owner; the last sync; this plan archived | **P4** |

## 5. Sync protocol with TowardsHTBS (proposal)

**The rule it keeps.** TowardsHTBS lands only in adminSys; only adminSys's ORX edits it; its only
channel to another project is `DevTickets/dependencies/<project>/` (its §6). protoTw obeys that
rule: it **reads** TowardsHTBS and **writes towards it only through adminSys's own door**.

**1. One authority per fact.**

| Fact | Authority | protoTw holds |
|---|---|---|
| status of a TowardsHTBS ticket, its gates, its dependency tickets | TowardsHTBS | a copy of the status, with the `.dev` commit it was read at |
| the demo's date, levels, runbook, evidence, protoTw's own tickets | protoTw | the original |
| a repository's own line (`HT-BETA`, `main`, a test branch) | its owner (DEV1 or the owner) | only `protoTw` |

When they disagree, TowardsHTBS wins on status and gates; protoTw wins on the demo's scope and date.

**2. protoTw's roadmap is a view, never a copy.** `protoTw_Roadmap.md` holds: a header line
`Synced with TowardsHTBS @ <adminSys .dev commit> on <date>`; one row per TowardsHTBS ticket the demo
needs, citing it by name and linking nothing it would have to keep in step (the status column says
`TowardsHTBS: <status>`); protoTw's own rows (L0–L4); a **sync record** table (date, commit read, rows
changed, action taken, short ticket written).

**3. Reading (adminSys → protoTw).** At each sync, ORX reads TowardsHTBS at the tip of
`origin/adminSys_HT-BETA` without checking it out (the `.dev` mount of protoTw is on
`protoTw`, and a tree holds one repository on one branch):

```bash
git -C .agent/.local/.dev fetch origin adminSys_HT-BETA
git -C .agent/.local/.dev log --oneline <last-read>..origin/adminSys_HT-BETA -- DevTickets/
git -C .agent/.local/.dev show origin/adminSys_HT-BETA:DevTickets/Roadmap/TowardsHTBS_Roadmap.md
```

Every changed row the demo needs updates the view and the sync record, in one commit of `.dev`.

**4. Writing (protoTw → adminSys).** protoTw never commits to `adminSys_HT-BETA` of `.dev`, nor to
adminSys's `HT-BETA`. A finding that changes a TowardsHTBS row, a gate or an open point is written
**by the owner, in a session of adminSys's own tree**, as a short ticket
`shortTickets/prototw-sync-<YYYYMMDD>.md` (what protoTw saw, where, the evidence commit, the row it
asks to change). adminSys's ORX folds it in as for any short ticket (TICKETLIFECYCLE §6.1). A
decision that changes step 0 is DEV1's: it is decided with DEV1, then written into step 0 by its
owner (as TowardsHTBS's open point 16 says).

**5. When.** At each of: P0, every evening of wave 1, P1, P2, P3, P4; and at once when one of
these happens: a TowardsHTBS commit touching a row of the view; a gate reached in adminSys (G3, G5);
a protoTw finding that changes a TowardsHTBS row; anything planned on HTB1.

**6. DEV1's side.** DEV1 keeps working on TowardsHTBS and on their lines as before. DEV1 is asked one
habit: name the step-0 rows a commit touches in its subject, so that step 3's `git log` is enough.
DEV1 never has to update protoTw.

**7. The end.** At P4, protoTw's last short ticket to adminSys carries `demo/EVIDENCE.md` for
PocCheck's §1 line 0, the merge requests opened, and the D3–D6 answers; the protoTw roadmap is
stamped and archived with this plan. Any work left goes to TowardsHTBS as a short ticket, never
stays only in protoTw.

**Sync #1, to be sent as `shortTickets/prototw-sync-20261218.md` in adminSys** (TowardsHTBS read at
`b923da6`):
1. `0-2 cawaqsviz-to-htbs` point 1: merged in cawaqsviz `main` (`3fd819c`, 2026-12-16, version
   004.15); TowardsHTBS shows it in review.
2. `0-3 synthcase-poc-on-htb1`: test 10 (`10-synthcase-poc-htb1`, `e1459e0`, 2026-12-17) reports
   points 2, 3, 4, 6, 7 done and point 5 done on the laptop; its step 7 (geometry `ext*` keys) open.
3. protoTw exists, and asks D3 (HTB1 frozen until 2027-01-07), D4 (the demo's run of record on
   MOLO1, open point 16) and D6 (ht-synthcase-1's tickets received in protoTw's `.dev`, which would
   close open point 18 and `synthcase-readiness`'s first item).
4. The owner's adminSys workspace `adminSys-20261214232431` has `.dev` 15 commits behind
   `origin/adminSys_HT-BETA`: pull it before the next adminSys session.

## 6. Done when

- P1: the dry run of `demo/RUNBOOK.md` passed at the level of D2 on 2026-12-22, its report committed
  on `protoTw` of ht-synthcase-1 and cited in `demo/EVIDENCE.md`;
- D-target: T10 restored on MOLO1 by `ht-synthcase-1`, SHA-256 of its 24 files equal to
  `evidence/T10_htb1.sha256`, `validate.py` passed, `genkey where` run as the account, a fresh
  `asys plan` on MOLO1 still `0 to add, 0 to change`;
- a second person (or the owner, following only `docs/remote-quickstart.md`) got the GeoPackage on a
  laptop;
- nothing sensitive in any tracked file of any `protoTw` (no address, port, key, token);
- sync #1 sent to adminSys, and every sync recorded in the view;
- HTB1 unchanged since test 10, unless DEV1 decided otherwise.

## 7. Risks

| | Risk | Answer |
|---|---|---|
| R1 | HTB1 changes before the demo (Htb1Takeover, DEV1's own work) and D-min breaks | D3; P2's rehearsal runs D-min on HTB1 the day before |
| R2 | No network on demo day (test 10 used a phone hotspot) | `demo/FALLBACK.md`: the restored laptop workspace, the GeoPackage and screenshots, prepared at P1 |
| R3 | DEV1 is away over the holidays; nothing is pushed to DEV1's repositories without the acknowledgement | P0 is early; L1 and L2 can be written locally and pushed at P0; D-min needs nothing from DEV1 but HTB1 as it is |
| R4 | One `cgitsync commit --private` or `push --private` sweeps every mount at once: products, agentic, memory | commit a product repository with plain `git -C <mount> commit` and its own message when the change is one repository's; before P0, publish an agentic mount alone with `git -C .agent/.local/.dev push -u origin protoTw`, never `push --private`; never `--force`; never `dvc gc` |
| R5 | A port or an address committed (test 10's report names a port and an alias) | I4; check each tracked file of `protoTw` before each push |
| R6 | cawaqsviz's CI bumps its version at each merge into `main` | expected: the merge back at P4 bumps it once |

## 8. Beyond the demo: the tree is step 2's, and the guardrails of a meta tree

**The `.cgs` already mounts step 2.** Nothing is added to it after P4 for TowardsHTBS's last step:

| Step-2 ticket of TowardsHTBS | Role | Mount |
|---|---|---|
| RolesClarification, `2-2 htbs-on-atcgs` | DEV3 | `atCGS` |
| `2-3 inclusion-proof-for-verify` | DEV3 | `ComplexGitSync` |
| HostLevelKeys, `2-4 git-crypt-gpg` | DEV4 | `sshKeyGen` |
| GateLevels, `identity-profiles` | DEV2 | `adminSys` |
| `2-1 htbs-gated-release` | DEV1 | `HydrologicalTwinBetaSeries` |
| TowardsHtbsCheck | ORX | `.dev` (the evidence), `release freeze` across the tree |

`omniscience-identities-main` writes `.omniscience`'s `main`: atCGS's own Operating Space does it,
never this tree (here `.omniscience` is on `protoTw`). cawaqs is added only if a step-2 point must
write it (TowardsHTBS open point 4).

**Guardrails** (owner, 2026-12-18, from the review of the strategy):
1. **The demo does not depend on protoTw.** D-min runs from ht-synthcase-1's own `.cgs` on the hosts,
   as test 10 did. If the install of protoTw is not READY by Sat 19 Dec evening, wave 1 goes on in
   each repository's own clone, on a branch `protoTw` made by hand, and the tree adopts them later
   (`cgitsync branch adopt`).
2. **One branch, short-lived per step.** `protoTw` is merged back into each line at P4 (merge requests,
   each reviewed by its line's owner), then restarted from those lines for step 2. A `protoTw` branch
   that lives past a step without merging is a fork, and the sync protocol reports it.
3. **No work only in protoTw.** Every finding reaches TowardsHTBS by a short ticket (§5) before the
   step closes; protoTw's roadmap is a view, and it is archived at the end of each step.
4. **A freeze is a tag.** P1 and P2 end with `pixi run cgitsync release freeze` (on the owner's
   word): one tag across every writable mount, so the demonstrated state can be reloaded exactly.
   Tags are pushed to DEV1's repositories too: their name says protoTw (`protoTw-<version>`).

## 9. Commit message (for `.dev`, on `protoTw`, after the install; made only on the owner's word)

```
protoTw-0.1.0 SynthcaseDemo planned: the ht-synthcase-1 demonstration of 2027-01-06, demo-ready on 2026-12-22, in five lanes (protoTw, ht-synthcase-1, cawaqsviz, adminSys, sshKeyGen), read from TowardsHTBS at b923da6
Sync protocol with TowardsHTBS proposed (a view, never a copy; towards adminSys by short ticket only); warning to DEV1 before any push to their repositories; D1 answered (one branch, protoTw), D2 to D8 open
Short ticket synthcase-demo closed; DevTickets/README.md written for protoTw
```
