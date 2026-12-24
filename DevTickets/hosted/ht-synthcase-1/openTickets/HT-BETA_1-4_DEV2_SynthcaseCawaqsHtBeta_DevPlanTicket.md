# SynthcaseCawaqsHtBeta — ht-synthcase-1 mounts cawaqs on HT-BETA and builds it through cawaqs's own pixi environment, so that a host needs no compiler

*Created: 2026-12-20*

*Branch: HT-BETA*

> **Role:** DEV2, roadmap TowardsHTBS (adminSys), step 0, stage 0a, priority 1, formerly request `0-6`
> (that prefix is retired); fourth plan of ht-synthcase-1. It feeds
> [HT-BETA_1-3_DEV1_SynthcaseSplitTwin](../archive/20261224_SynthcaseSplitTwin_DevPlanTicket.md) (GD,
> 2027-01-06) and the end of adminSys's CawaqsToolchain safety net.
> **From:** the short ticket [synthcase-cawaqs-ht-beta](../archive/.closedUserTicket/20261220_synthcase-cawaqs-ht-beta.md),
> transferred from adminSys on 2026-12-20, unchanged, by the plan
> [RoadmapTransfers](../../../archive/20261220_RoadmapTransfers_DevPlanTicket.md).
> Implemented in the repository `gitlab.com:htas1/ht-synthcase-1`, by DEV2 (the owner), with DEV1 told
> before anything reaches ht-synthcase-1's lines. This tree never writes it.

> **Owner answer — 2026-12-24 (it wins over every line below).** SynthcaseSplitTwin is dropped. This plan now
> serves milestone M2 of TowardsHTBS: HTBS's `htbs-poc-on-htb1` waits for it, and GD is HTB1 serving
> `htbs tw-connect synthcase` with the pipeline run there. The four steps and `pixi run twin` below are
> replaced by `htbs tw-connect`. Open (roadmap, point 30): does the change land in ht-synthcase-1 or in
> `ht-synthcase`?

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
> - **Point 4:** the account that runs the twin is `ht-synthcase-1`, in its two trees: `htas-dev`
>   for DEVX in `/data/twin/ht-synthcase-1`, `htas` for USRX in `/home/ht-synthcase-1`. ORX only
>   orchestrates it. cawaqs's `.pixi` must be readable by that account in the dev tree.

## Abstract — read this first

**The one-line version.** The twin of ht-synthcase-1 mounts cawaqs on its `HT-BETA` line (4.4.x) instead
of `C365` (3.65), and one task, `pixi run make-cawaqs`, builds it with cawaqs's own pixi toolchain: a
host then needs only git and pixi, and test 10's `-fpermissive` gcc wrapper goes.

**What this document is.** The plan of the short ticket's seven points: what is mounted and built, what
the State must record, what the move from 3.65 to 4.4 does to the inputs and the grades, and the hand-off
to DEV1 about the pile.

**Why it exists.** MOLO1 has no compiler, and adminSys's CawaqsToolchain removes the host `build` role
once the twin builds through pixi on both hosts. GD (2027-01-06) is shown on a twin built the same way
on MOLO1 and HTB1, or, if the port is late, on `C365` with the host compilers (D3).

**Who it is for.** DEV2, who implements it; DEV1, who keeps the twin's content and the pile; ORX, who
closes the loop in adminSys.

**What you need to do with it.** Read the *Decisions*, answer D1 and D3 first, then run the *Lanes*:
LM now, LP after it, LV on each host.

```mermaid
graph TD
    S["short ticket<br/>synthcase-cawaqs-ht-beta"] --> P["this plan<br/>1-4 DEV2"]
    P --> LM["LM: the cawaqs mount and make-cawaqs<br/>points 1, 2"]
    LM --> LP["LP: the inputs ported to 4.4<br/>and the new original for the grades<br/>point 5"]
    LM --> LV["LV: State, .pixi rights, builds on MOLO1 and HTB1<br/>points 3, 4, 6"]
    LP --> LV
    G3{{"G3: Htb1Takeover archived"}} -.->|"HTB1 half of LV"| LV
    P -.->|"decision D5"| F["DEV1: fold 1-2 into 1-3<br/>point 7"]
    LV --> CT["CawaqsToolchain D1 (adminSys)<br/>end of the build role"]
    LV --> SP["1-3 SynthcaseSplitTwin"]
    LP --> SP
```

## 1. What the plan does

The short ticket's points, same numbers:

1. **cawaqs on its current line.** In the twin's `.cgs`, mount `gitlab:cawaqs/cawaqs` on `HT-BETA`, with
   cawaqs's own `.config/cawaqs.cgs` as the nested config instead of `cawaqs-C365.cgs`. `release freeze`
   pins the commit. HTBS pins the tag `cawaqs-4.4.3` (D1).
2. **`pixi run make-cawaqs`.** One task running `pixi run -m COMPUTO/cawaqs build`: cawaqs's build in
   cawaqs's environment, no toolchain declared twice. The `tools/gcc` wrapper of test 10 is removed
   (cawaqs 4.4.1, ModernGcc, compiles with any gcc from 13 up). ht-synthcase-1 has no root `pixi.toml`
   today (D2).
3. **What the State records.** `[environment] tools` builds nothing: cgitsync records what is on `PATH`
   where it runs. Check that the State names the pixi compiler. Until CawaqsToolchain D1, MOLO1 and HTB1
   also carry the host's gcc 14, which a State read outside the pixi environment would name.
4. **The binary depends on cawaqs's `.pixi`** (RPATH to `COMPUTO/cawaqs/.pixi/envs/default/lib`, for
   `libgfortran` and `libgomp`): the folder stays and is readable by the account that runs the twin
   (on HTB1, the account called by ORX).
5. **The move from 3.65 to 4.4.** The `.COMM` and the inputs may need porting; the `.bin` no longer
   compares with tests 8 to 10 and the Ubuntu original, so the grades need a new original (roadmap open
   point 6, htbs-poc-on-htb1 point 4). Whether this lands before the rehearsal of 2027-01-05 is D3.
6. **Close the loop in adminSys** when the twin builds through pixi on MOLO1 and HTB1 (CawaqsToolchain D1
   waits for it): a report to ORX, who updates the roadmap; this plan writes nothing in adminSys.
7. **For DEV1, a simpler pile.** Whether the rest of `1-2` folds into `1-3`, so that one plan carries the
   run on HTB1 to GD, with the gis keys of `1-2` point 3 becoming a short ticket of their own. It is
   DEV1's choice in ht-synthcase-1's pile: carried as decision D5, no plan is edited here.

**Done when:** the twin's `.cgs` mounts cawaqs on `HT-BETA`; `pixi run make-cawaqs` builds the binary on
MOLO1 and on HTB1 with no host compiler; the State names the pixi compiler; the account that runs the
twin reads `.pixi`; the port and the grades are done (D3) or the fallback to `C365` is recorded in the
report; ORX is told that CawaqsToolchain D1 may close.

## 2. Decisions for the owner

Nobody answers now; each is asked before the lane it blocks. The short ticket's own answer (owner,
2026-12-18) is already fixed: not `C365`, but the latest `HT-BETA` line.

| | Question | Recommended | Blocks |
|---|---|---|---|
| **D1** | Does the twin follow HTBS's tag `cawaqs-4.4.3`, or the head of `HT-BETA`? | **The tag.** One cawaqs for HTBS and the twin, a reproducible pin; `release freeze` records the commit anyway | LM |
| **D2** | Where does `make-cawaqs` live: a new root `pixi.toml` of the results branch, or a task of the infrastructure `.cgs` branch of `1-3`? | **A root `pixi.toml` of the same branch as the `.cgs` of LM**, so `1-1` and `1-3` inherit it and the host needs only `pixi run make-cawaqs`; DEV1 may move it | LM |
| **D3** | Does the 4.4 port land before the rehearsal of 2027-01-05? If not, GD runs on `C365` with the host compilers that the `build` role leaves | **Try, with a cut-off on 2027-01-02:** if the grades of LP are not recorded by then, GD runs on `C365` and LM's mount is kept on its own branch | LP, GD |
| **D4** | Who produces the new original of the grades (cawaqs 4.4.3 run on the laptop), and who accepts it | **DEV2 runs it, DEV1 accepts the grades**, since DEV1 knows what test 10 compared; the original joins roadmap open point 6 | LP |
| **D5** | Point 7: does DEV1 fold `HT-BETA_1-2` into `HT-BETA_1-3`? | **Yes**: one plan carries the run on HTB1 to GD, and the gis keys (waiting on their owners) become a short ticket. DEV1 decides in ht-synthcase-1's pile; nobody edits `1-2` or `1-3` from this plan | none |
| **D6** | A report of State after the move: cgitsync records `PATH` where it runs. Do `make-cawaqs` and `release freeze` always run inside `pixi run`? | **Yes**, so the State names the pixi compiler without waiting for CawaqsToolchain D1; otherwise LV records the host gcc as known | LV |

## 3. Lanes

Files are in `ht-synthcase-1`, on its results branch, and nowhere else. Nothing is written in this tree,
nor on a host from here.

| Lane | Owns, and alone edits | Points | Wave |
|---|---|---|---|
| **LM** mount and build | the twin's `.cgs` mount line for cawaqs (`.config/`, replacing `cawaqs-C365.cgs` by `cawaqs.cgs` on `HT-BETA`), the root `pixi.toml` with the task `make-cawaqs` (D2), and the removal of `tools/gcc` | 1, 2 | 1 |
| **LP** port | the `.COMM` and the inputs of the twin that 4.4 changes; the new original and the grades (`evidence/`'s new grade files, never the tests 8 to 10 files) | 5 | 2 (after LM's binary runs once) |
| **LV** verification | `evidence/` report of the builds on MOLO1 and HTB1: the State read, the `.pixi` rights, the build with no host compiler; the report to ORX for CawaqsToolchain D1. It edits no file LM or LP owns | 3, 4, 6 | 2 (MOLO1), 3 (HTB1, after G3) |

**Interfaces the lanes share.** The name of the task, `make-cawaqs`, and the folder `COMPUTO/cawaqs/.pixi`
that LM produces and LV reads; the version of cawaqs (D1), which LP's grades name. LM owns the `.cgs` and
`pixi.toml` alone, LP the inputs and grades alone, LV only the report: no file is edited by two lanes.
If the plan were one lane, nothing would change: the `.cgs` is the one file two lanes could both have
edited, and it is LM's.

**Waves and gates.**

| Wave | Lanes | Gate that closes it |
|---|---|---|
| W1 | LM | **G1:** `pixi run make-cawaqs` builds on a clean MOLO1 with no host gcc on `PATH`, and the `.cgs` mounts `HT-BETA` and freezes its commit |
| W2 | LP, LV on MOLO1, in parallel | **G2:** the port runs and the grades against the new original are recorded (D3), or the fallback is recorded; MOLO1's State names the pixi compiler and `.pixi` is readable by the twin's account |
| W3 | LV on HTB1 | **G3 (the roadmap's, Htb1Takeover archived)** is reached first; then the same checks on HTB1, and the report to ORX closes the loop for CawaqsToolchain D1 |

## 4. Acceptance

| # | Check |
|---|---|
| 1 | LM: the `.cgs` mounts cawaqs on `HT-BETA` (the tag of D1); `release freeze` pins it; `tools/gcc` is gone |
| 2 | LM: `pixi run make-cawaqs` builds on MOLO1 with only git and pixi |
| 3 | LV: the State names the compiler of the pixi environment (D6); `.pixi` is readable by the account that runs the twin |
| 4 | LP: the inputs run on 4.4 and the grades are recorded with the release ids they compared, or the fallback to `C365` is reported before 2027-01-02 |
| 5 | LV: the same on HTB1 after G3; ORX has the report for CawaqsToolchain D1 |
| 6 | DEV1 has answered D5 in ht-synthcase-1's pile |
