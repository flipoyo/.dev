> **Dropped — 2026-12-24, owner's decision.** A twin across two hosts is not on the road TowardsHTBS any more.
> Nothing already done in ht-synthcase-1 is undone.

# SynthcaseSplitTwin — ht-synthcase-1 split across two hosts for 2027-01-06: a USRX's request computed on HTB1 from private data in /var, its .bin published to MOLO1, served by DEVX's HTAS on MOLO1

*Created: 2026-12-18*

*Branch: HT-BETA*

> **Role:** DEV1, roadmap TowardsHTBS (adminSys), step 0, stage 0a, ticket `0-5`, third of the three
> plans of ht-synthcase-1. It reaches gate **GD**.
> **From:** the short ticket [synthcase-split-twin](.closedUserTicket/20261218_synthcase-split-twin.md),
> written from the owner's answers D1 to D7 of the plan
> [Molo1FirstDemo](../../../archive/20261218_Molo1FirstDemo_DevPlanTicket.md), transferred on
> 2026-12-18. Implemented in `gitlab.com:htas1/ht-synthcase-1` and in a new git-crypt repository of the
> twin, by DEV1. This tree never writes them.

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
> - **Point 3:** on HTB1 the run is DEVX's level: `htas-dev` as `ht-synthcase-1`, in
>   `/data/twin/ht-synthcase-1`, orchestrated by ORX from `/var/twin/ht-synthcase-1`.
> - **Point 5:** the USRX's request is `htas`, sent to DEVX. The spool of D3, if it is kept, is the
>   channel of that hand-over (adminSys's AccessProfiles D17).
> - **Point 6:** the answer lands where adminSys's SplitTwinHosts D5 puts it.
> - **Point 7:** the infrastructure `.cgs` is, per host, the pair `synthcase-dev-1.cgs` and
>   `synthcase-1.cgs`, which ORX writes step by step; hosts are still named by alias only.

## Abstract — read this first

**The one-line version.** On 2027-01-06 (rehearsal 2027-01-05), a USRX on a laptop submits an
execution request; ORX has it computed on HTB1 from private data in `/var`; the output `.bin` are
published to MOLO1's DVC store; DEVX's HTAS server on MOLO1 serves them; the USRX gets the answer.

**What this document is.** The plan of the short ticket's eight points: the private files, the
git-crypt repository, the run on HTB1, the publication to MOLO1, the request circuit, the serving of
the release, the infrastructure `.cgs`, and nothing private tracked.

**Why it exists.** The owner shows what the levels are for: private data that never leave their
host, outputs that only developers read, and a user who gets an answer without seeing either.

**Who it is for.** DEV1, who implements it; DEV2 (adminSys's `split-twin-hosts` writes the rule it
runs under); ORX, who holds the gate GD and runs the request.

**What you need to do with it.** Read the four open decisions, then the *Lanes*. The lanes P, S and M
may start with `1-1`; the run on HTB1 waits for G3.

```mermaid
graph TD
    S["short ticket<br/>synthcase-split-twin"] --> P0["this plan<br/>1-3 DEV1"]
    B["1-1 SynthcaseMolo1Cgs<br/>the .cgs on MOLO1"] --> W1
    P0 --> W0["wave 0: frozen interfaces"]
    W0 --> W1["wave 1 (parallel)<br/>LP private data / LS request and run / LM MOLO1 side"]
    W1 --> W2["wave 2: LC the infrastructure .cgs"]
    G3{{"G3: Htb1Takeover"}} --> W3["wave 3: the run on HTB1, rehearsal 2027-01-05"]
    W2 --> W3
    W3 --> GD{{"GD 2027-01-06"}}
    SH["split-twin-hosts (DEV2)<br/>the rule it runs under"] -.-> W1
```

## 1. What the plan does

`<account>` is `ht-synthcase-1`. The places are those of the short ticket (answer D1; Molo1FirstDemo
frozen item 3): `/var/twin/<account>` on HTB1 (private, held by ORX); `/data/twin/<account>` on HTB1
(the run's temporary writes, DEVX only, deleted after); the hypercubes in HTB1's RAM;
`/data/twin/<account>` on MOLO1 (the DVC store, the `.bin`, DEVX only, never a USRX);
`/home/<usrx>/twin/<account>` on MOLO1 (the answer). The short ticket's points:

1. **The private files** (D2): list the files of `DATA/` that are the models' parametrisation, why
   each is private; they leave the tracked tree of the branch of the demonstration; say whether its
   history keeps them.
2. **The git-crypt repository**: a new repository of the twin, checked out on HTB1 under
   `/var/twin/<account>`, unlocked by `genkey crypt-unlock` with the keys of
   `/home/<account>/.cgs/.ukey`; say its remote, who edits it, when it is locked again; never checked
   out on MOLO1.
3. **The run on HTB1**: ORX calls the twin's account; hypercubes in RAM; temporary writes (HTAS's
   `temp_directory`) in HTB1's `/data/twin/<account>`, emptied after the run, the report showing it
   empty.
4. **Publishing to MOLO1** (D7): the twin's account pushes the `.bin` and the release to
   `/data/twin/<account>/dvc-store` with a genkey key of that account, through the alias `molo1`.
5. **The request** (D3): a USRX drops a request file by SSH into a spool on HTB1; ORX runs it with
   one script of ht-synthcase-1; say where the spool is, who may drop a file, with which key, what a
   request holds (`CHECKS/mask_request.json` first).
6. **Serving the new release** (D4): DEVX restarts its HTAS on MOLO1 on the new release (HTAS is not
   changed); say how DEVX learns a release is ready; the GeoPackage lands in the USRX's
   `/home/<usrx>/twin/<account>`.
7. **The infrastructure `.cgs`**: public data on MOLO1, private data on HTB1, the `.bin` DEVX only; it
   starts from `1-1`'s `.cgs`, hosts named by alias only (`molo1`, `htb1`).
8. **Nothing private tracked**: no address, port, key or token; no clear-text parametrisation outside
   the git-crypt repository.

**Done when:** on a laptop, a USRX's request returns an answer computed on HTB1 from `/var`, its
`.bin` published to MOLO1 and served by DEVX's HTAS on MOLO1, through the infrastructure `.cgs`;
HTB1's `/data/twin/<account>` is empty after the run; a USRX is refused a read of the `.bin` on MOLO1
and a DEVX a read of `/var/twin/<account>` on HTB1; it was rehearsed on 2027-01-05; the commits are
reported to the roadmap TowardsHTBS (ORX), for GD.

## 2. Decisions for the owner

D1 to D4 and D7 of Molo1FirstDemo are answered and not asked again. Four items are **open, not
decided here**: DEV1 proposes, the owner decides, each before the lane it blocks. All four are the
short ticket's *Open* items, which the roadmap's open point 22 keeps.

| | Question | Blocks |
|---|---|---|
| **S1** | Where the serving HTAS on MOLO1 puts its own `temp_directory` | LM |
| **S2** | Where the public inputs sit on MOLO1 (set apart from the `.bin`, which are DEVX only) | LM, LC |
| **S3** | Whether the run's outputs and its DVC cache on HTB1 count as temporary writes of `/data/twin/<account>`, deleted after the run, until the push to MOLO1 (the natural reading is yes; the owner did not say it) | LS |
| **S4** | Which account the HTAS server runs as on MOLO1, and so who writes the answer into `/home/<usrx>/twin/<account>` (`<usrx>:<account>`, `2770`, AdditionalSpecs §8.13.2); open in adminSys's `split-twin-hosts`, not here | LM |

S1 is the `temp_directory` of the serving HTAS on MOLO1; S3 alone is the item *outputs and DVC cache*; S4 is the server's account and so the writer of the answer.
Also open, and DEV1's to propose in the report, not the owner's: the remote of the git-crypt repository,
who edits it, the spool and its key, how DEVX learns a release is ready, and whether the history of
the demonstration's branch keeps the private files.

## 3. Lanes

Files are in `ht-synthcase-1` and in the new git-crypt repository `ht-synthcase-1-private` (a working
name, DEV1 names it). Nothing is written in this tree, nor on a host from here.

| Lane | Owns, and alone edits | Points | Wave |
|---|---|---|---|
| **LP** private data | the new git-crypt repository (its whole content and `.gitattributes`); in ht-synthcase-1, the removal of the listed files from the demonstration branch's tracked tree; the list of private files (`PRIVATE_FILES.md`) | 1, 2 | 1 |
| **LS** request and run | the spool script and the request format (`scripts/` and `CHECKS/mask_request.json`'s spool copy); the run script that calls the twin's account on HTB1 and empties `/data/twin/<account>` | 3, 5 | 1 (the run itself in 3) |
| **LM** MOLO1 side | the publication step (the DVC remote through `molo1`, the twin's account's key reference); the DEVX restart script and its release-ready signal; HTAS's server configuration on MOLO1 | 4, 6 | 1 |
| **LC** infrastructure `.cgs` | the infrastructure `.cgs` alone (`.config/`), which mounts what the three lanes above produced | 7, 8 | 2 |

**Interfaces the lanes share**, frozen by the orchestrator in wave 0 before any lane starts:
- the places table above and the aliases `molo1` and `htb1`;
- the name and mount point of the git-crypt repository (`/var/twin/<account>`), and the unlock command
  (LP gives it to LS and LC);
- the spool path and the request format (LS gives them to LM's script and to LC);
- the release-ready signal between the run and DEVX's restart (LS ends with it, LM starts from it);
- the public-inputs place (S2), which LM serves and LC mounts.

No two lanes edit the same file: the `.cgs` is LC's alone; LP, LS and LM leave it, and LC reads what
they produce.

**Waves and gates.**
- **Wave 0.** The orchestrator freezes the interfaces above in the spec of the branch.
- **Wave 1 (LP, LS, LM in parallel).** Needs `1-1` for LM. Gate: each lane's piece runs on its own
  host or on MOLO1; the private files are out of the tracked tree; nothing on HTB1 is run.
- **Wave 2 (LC).** Gate: the infrastructure `.cgs` installs the MOLO1 side and, on HTB1, only the
  mounts that need no run.
- **Wave 3 (the run on HTB1).** Waits for G3 (Htb1Takeover archived). Gate: the request circuit
  end to end, HTB1's `/data/twin/<account>` empty after the run, the refusals of *Done when*; then
  the rehearsal of **2027-01-05**, and GD on **2027-01-06**.

## 4. Acceptance

| # | Check |
|---|---|
| 1 | The list of private files and the reason for each; the git-crypt repository never checked out on MOLO1 |
| 2 | A request submitted by a USRX from a laptop returns the answer, computed on HTB1 from `/var` |
| 3 | HTB1's `/data/twin/<account>` empty after the run; hypercubes never written to disk |
| 4 | The `.bin` in MOLO1's store; a USRX refused its read; a DEVX refused `/var/twin/<account>` |
| 5 | Rehearsal on 2027-01-05; commits reported to ORX for GD |
| 6 | S1 to S4 answered by the owner, or still named open in the report |
