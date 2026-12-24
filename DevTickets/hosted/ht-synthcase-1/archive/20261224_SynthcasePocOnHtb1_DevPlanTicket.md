> **Dropped — 2026-12-24, owner's decision.** GD is HTB1 serving `htbs tw-connect synthcase`. Point 5 was done by test 11; point 3 goes on as the short ticket gis-ext-keys.
> Nothing already done in ht-synthcase-1 is undone.

# SynthcasePocOnHtb1 — what is left of the first proof of a distributed twin: the final layout on HTB1 (G3), T10 recomposed on MOLO1, the gis keys

*Created: 2026-12-18*

*Branch: HT-BETA*

> **Role:** DEV1, roadmap TowardsHTBS (adminSys), step 0, stage 0a, ticket `0-3`, second of the three
> plans of ht-synthcase-1.
> **From:** the short ticket [synthcase-poc-on-htb1](.closedUserTicket/20261218_synthcase-poc-on-htb1.md),
> transferred from adminSys on 2026-12-18, unchanged (DEV1's text of that day, after test 10), by the
> plan [Molo1FirstDemo](../../../archive/20261218_Molo1FirstDemo_DevPlanTicket.md).
> Implemented in the repository `gitlab.com:htas1/ht-synthcase-1`, by DEV1. This tree never writes it.

> **Owner spec — 2026-12-22 (the twin deployment protocol)**, stated in adminSys's AccessProfiles §0
> (roadmap TowardsHTBS; `pixi run xos roadmap TowardsHTBS`) and binding here. `TWX=ht-$TW-$i`, with
> `i` always given, is the twin's user and group: `ht-synthcase-1` is `TW=synthcase`, `i=1`. ORX
> orchestrates the pipeline from `/var/twin/$TWX` with cgitsync, genkey and asys only. DEVX works in
> `/data/twin/$TWX` with `htas-dev` only, and USRX in `/home/$TWX` with `htas` only. The pipeline is
> static, hypercube recomposition only, and has four steps. At each step ORX writes the next level's
> `.cgs` once something has executed:
> - **initiate**: once ORX has instantiated `$TWX`, ORX sends `synthcase-dev-1.cgs` to DEVX;
> - **configure**: DEVX runs `htas-dev`, reported to ORX, and ORX sends the public `synthcase-1.cgs`
>   to USRX;
> - **ask**: USRX runs `htas`, sent to DEVX;
> - **register**: ORX records the state with cgitsync.
>
> A person uses the twin through HTBS's `pixi run twin` (HTBS's plan `DPT-HTBS-DEV1-TwinCli`):
> `host-connect`, then **instantiate** (ORX) or **reach**, **interact** (a pipeline request for ORX)
> and **request** (`htas`, `htas-dev`). Test 12's `tools/deploy.sh` becomes HTBS's
> `twin deploy manual`, generic for any twin; the twin's own copy stays until DEV1 removes it.
> Each step can also be done by hand in bash. This tree never writes ht-synthcase-1. For this plan:
> - **Point 1:** "the twin as its own account, called by the ORX account" is the four steps. The twin
>   runs as `ht-synthcase-1`: DEVX configures with `htas-dev`, USRX asks with `htas`, and ORX
>   initiates and registers, never running `htas` or `htas-dev` itself. The answer place follows
>   adminSys's SplitTwinHosts D5.

## Abstract — read this first

**The one-line version.** Test 10 did most of the proof on HTB1 (points 2, 4, 6, 7, point 3 served from
HTAS 1.3.0, point 5 on the laptop). Three things are left: run the twin as its own account in the
final layout on HTB1 (point 1, waits for G3), recompose a release on MOLO1 (point 5), and put the
`ext*` keys in the gis repository (point 3).

**What this document is.** The plan of those three things, not of the six already done.

**Why it exists.** ht-synthcase-1 is the first proof of concept, before the twin of a real basin.
HTBS starts from a recipe that already ran in the layout and under the accounts it will use.

**Who it is for.** DEV1, who implements it; ORX, whose PocCheck checks it.

**What you need to do with it.** Read the *Decisions*, then the *Lanes*; start LG now, LR when
`1-1` and G3 allow.

```mermaid
graph LR
    S["short ticket<br/>synthcase-poc-on-htb1"] --> P["this plan<br/>1-2 DEV1"]
    P --> LG["LG: the ext* keys of the gis repository only<br/>point 3 (owners agree first)"]
    P --> LR["LR: the .cgs, the run in the final layout, T10 on MOLO1<br/>points 1, 3 (drop), 5"]
    LG -->|"keys merged"| LR
    SM["1-1 SynthcaseMolo1Cgs<br/>T10 on MOLO1"] --> LR
    G3{{"G3: Htb1Takeover archived"}} --> LR
    LR --> PC["PocCheck (ORX)"]
```

## 1. What is left

The state of each point is that of the short ticket (2026-12-18):

| Point | State | In this plan |
|---|---|---|
| 1 final layout | open, waits for G3 | LR |
| 2 HTB1's store as remote | done in test 10 | not redone; the path moves to `/data/twin/<account>` with point 1 |
| 3 serve from HTAS 1.3.0 | served in test 10; **open**: the `ext*` keys of `testcase-coupled-data-gis` | LG (the keys), LR (the drop of `config_geometries_htas.json`) |
| 4 grade each output | done in test 10 (`evidence/T10_vs_H1.txt`) | not redone |
| 5 recompose elsewhere | laptop done; **open**: MOLO1, and again after point 1 | `1-1` point 4 gives T10 on MOLO1, LR reports it here |
| 6 pin the versions | done (tags `H1`, `T10`) | not redone |
| 7 the history keeps a port | done (branch with no history) | not redone |

- **Point 1.** Run the twin as its own account, called by the ORX account, in the places of
  AdditionalSpecs §8.13.2: `/var/twin/<account>` (the private data: the split twin of `0-5`
  answers the short ticket's "say if it has none"), `/data/twin/<account>`, and
  `/home/<login>/twin/<account>`.
- **Point 3.** Drop `config_geometries_htas.json` once the gis repository's geometry config has its
  `ext*` keys. The gis repository `testcase-coupled-data-gis` has only `main` and is used by CaWaQS's
  CI: its owners agree the change first.
- **Point 5.** `release load` of a release made on HTB1 in the final layout gives the same bytes on
  the laptop and on MOLO1.

**Done when** (the short ticket's): a release computed on HTB1 by the twin's account in the final
layout is restored byte for byte on the laptop and on MOLO1; the HTAS server on HTB1 answers test 9's
request (`CHECKS/mask_request.json`) to cawaqsviz on a laptop; the grades of point 4 are recorded
with the release ids they compared (done in test 10); nothing sensitive is in a tracked file of the
branch of record.

## 2. Decisions for the owner

Answered already: D1 (the twin computes on HTB1; HTB1's `/data` holds the run's temporary writes,
deleted after), D5 (Htb1Takeover before the demonstration), D9 (test 10's folder and server `htas10`
for Htb1Takeover's row 2). Not decided, and asked before the lane each blocks:

| | Question | Recommended | Blocks |
|---|---|---|---|
| **P1** | Does point 1's run (a whole release computed on HTB1 by the twin's account, restored on the laptop and on MOLO1) stay a separate run, or is it satisfied by the split twin's run of `0-5` (the same computation on HTB1, with the private data in `/var`)? | to be decided by the owner; if satisfied by `0-5`, point 1's *done when* is checked on `0-5`'s release | LR |
| **P2** | The open item of `0-5` (HTB1's run outputs and DVC cache as temporary writes of `/data/twin/<account>`, deleted after the run) also fixes where point 1's release sits before its push | cite `0-5`'s answer once given | LR |
| **P3** | The owners of `testcase-coupled-data-gis` agree to the `ext*` keys (not the owner's alone, they use it in CaWaQS's CI) | agreement obtained by DEV1 | LG |

## 3. Lanes

Files are in `ht-synthcase-1` and in the gis repository `testcase-coupled-data-gis`.

| Lane | Owns, and alone edits | Points | Wave |
|---|---|---|---|
| **LG** the gis keys | the geometry config of `testcase-coupled-data-gis` only (a new branch, for its owners to merge); no file of ht-synthcase-1 | 3 (the keys) | 1 (free of G3) |
| **LR** the `.cgs` and the run in the final layout | the results branch of the run: its `.cgs` (the places of point 1, and, once LG's keys are merged, the removal of the line that carries `config_geometries_htas.json`) and the deletion of `config_geometries_htas.json`; the DVC configuration; `evidence/` and the report of the run; the release id | 1, 3 (the drop), 5 | 2 (after `1-1` and G3; the drop after LG's merge) |

**Interfaces the two lanes share:** the gis repository's merged geometry config, which LG produces and
LR waits for before dropping `config_geometries_htas.json`. LG edits no file of ht-synthcase-1 and LR
edits none of the gis repository, so no file is edited by both. The release id of the run, which LR
reports, is read by PocCheck.

If the plan were one lane, nothing would change but the owner of the gis config: the only file two
lanes could both have edited, the `.cgs`, is LR's alone.

**Waves and gates.**
- **Wave 1 (LG).** Gate: the owners' agreement (P3); the HTAS server answers test 9's request (LG's gate); LR then
  drops `config_geometries_htas.json` in wave 2.
- **Wave 2 (LR).** Gates: `1-1` done (T10 on MOLO1, point 5's first half), G3 reached (Htb1Takeover
  archived), and P1 answered. Its report is the roadmap's evidence for PocCheck; the
  run on HTB1 is rehearsed with `0-5`.

## 4. Acceptance

| # | Check |
|---|---|
| 1 | LG: the gis config has its `ext*` keys, or the owners refused and the file stays |
| 2 | LR: a release computed by the twin's account on HTB1 in the final layout, 24 of 24 files byte for byte on the laptop and on MOLO1 |
| 3 | LR: test 9's request answered on HTB1 from a laptop |
| 4 | Nothing sensitive in a tracked file of the branch of record |
