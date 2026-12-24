> **Dropped — 2026-12-24, owner's decision.** A GATE now delivers the twin, from the repository `ht-synthcase`; no recipe is written per host.
> Nothing already done in ht-synthcase-1 is undone.

# SynthcaseMolo1Cgs — a branch of ht-synthcase-1 whose .cgs deploys the twin on MOLO1 as its account, and replays on HTB1 by changing only the server's name

*Created: 2026-12-18*

*Branch: HT-BETA*

> **Role:** DEV1, roadmap TowardsHTBS (adminSys), step 1, ticket `1-1`, first of the three plans of
> ht-synthcase-1 (`1-1`, then `0-3`, then `0-5`).
> **From:** the short ticket [synthcase-molo1-cgs](.closedUserTicket/20261218_synthcase-molo1-cgs.md),
> transferred from adminSys on 2026-12-18 by the plan
> [Molo1FirstDemo](../../../archive/20261218_Molo1FirstDemo_DevPlanTicket.md) (answers D5, D6).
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
> - **Point 2:** the `.cgs` is a pair of templates in the project repository's `.config/`.
>   `synthcase-dev-1.cgs` is the dev tree, which ORX installs in `/data/twin/ht-synthcase-1` for
>   DEVX. `synthcase-1.cgs` is the public tree, which ORX writes once DEVX has configured and installs
>   in `/home/ht-synthcase-1` for USRX. ORX fills both from the templates (AccessProfiles D15). The
>   data entries are written `$DATA/...` (ComplexGitSync's LocalVariables, `DATA=/data/twin/$TWX`),
>   and only the dev recipe declares them (LocalVariables D8). The only host-specific value is still
>   the alias.
> - **Point 3:** git access goes through the agent of sshKeyGen's ProfileKeys once that plan is
>   archived; until then, `.ukey` as written.
> - **Point 5:** the answer lands where adminSys's SplitTwinHosts D5 puts it (`/home/ht-synthcase-1`
>   if (a)), not necessarily in a USRX login's home.

## Abstract — read this first

**The one-line version.** DEV1 cuts a new branch of ht-synthcase-1 whose `.cgs` installs the twin on
MOLO1 as its own account, in the three places of the levels, with the SSH alias `molo1` as its only
host-specific value, and restores release T10 there byte for byte.

**What this document is.** The plan of the short ticket's seven points: what DEV1 writes, who
owns which file, and in which order.

**Why it exists.** The road went from tests on HTB1 straight to the takeover of HTB1. MOLO1 is
administered (G4, 2026-12-16) and free to break: deploying there first lowers the risk on HTB1.
Once this branch is pushed, DEV2 restructures HTB1 to MOLO1's layout (Htb1Takeover, which waits for
it), and the same `.cgs` replays there by changing only the server's name: that is gate G3, before
the demonstration of 2027-01-06 (gate GD).

**Who it is for.** DEV1, who implements it; ORX, who reads its report for G3.

**What you need to do with it.** Read the *Decisions* (none blocks the first lane), then the *Lanes*.

```mermaid
graph LR
    S["short ticket<br/>synthcase-molo1-cgs"] --> P["this plan<br/>1-1 DEV1"]
    P --> L1["L1: the branch and its .cgs<br/>points 1, 2, 3, 6"]
    L1 --> L2["L2: T10 restored, the answer,<br/>what HTB1 keeps<br/>points 4, 5, 7"]
    L2 -->|"branch pushed, commit reported"| HB["Htb1Takeover (DEV2)<br/>archiving = G3"]
    L2 --> SD["synthcase-docs (DEV2)"]
    L1 -.->|"its .cgs is the base of"| SP["0-5 SynthcaseSplitTwin"]
```

## 1. What the plan does

The short ticket's points, unchanged in number and meaning:

1. **The branch**: cut from test 10's `10-synthcase-poc-htb1`, or say which one and why. Test 9's
   branch is no longer the base (roadmap open point 21).
2. **A `.cgs` that installs as the twin's account**, what test 10 installed (26 repositories, the
   versions of T10), builds cawaqs, mounts each part in its place, never a link in a person's home.
   Only host-specific value: the alias `molo1` (`htb1` at the replay). List every place it appears.
   `tools/gcc` (`-fpermissive`) is kept; say whether MOLO1's Debian needs it. The `.cgs` mounts
   nothing in `/var/twin/<account>` (the private files are `0-5`'s, answer D2).
3. **Git access as the twin's account**, with keys kept by genkey in `/home/<account>/.cgs/.ukey`,
   through an SSH alias; never a person's key.
4. **The data on MOLO1**: the DVC store under `/data/twin/<account>`, release `ht-synthcase-1-T10`
   restored byte for byte (SHA-256 of its 24 files as test 10 recorded). Say where T10 comes from
   (HTB1's `TWIN10_DATASTORE` read without writing, or the laptop). HTB1 is never written from MOLO1.
5. **The answer place**: HTAS 1.3.0 served on MOLO1 from `HT-BETA`, `temp_directory` inside the
   twin's places, test 10's request (`CHECKS/mask_request.json`) answered into
   `/home/<login>/twin/<account>` of the USRX test login (`apoub-usrx`), the same data tables as test
   10's answer from T10.
6. **Nothing private tracked**: no address, port, key or token; the port of `f37affd` is not
   repeated.
7. **What HTB1 may lose**: before reporting done, say what of test 10's folder on HTB1 (store,
   `htas-work`, `logs`, `tools/gcc`, the server `htas10`) must be kept, and copy it elsewhere.

**Done when:** the branch's `.cgs` installs the twin on MOLO1 as its account, each mount in its
place, the alias as its only host-specific value; T10 is restored byte for byte; point 5 is done;
the branch is pushed and its commit reported to the roadmap TowardsHTBS (ORX), since Htb1Takeover,
and so G3, waits for it.

It does not change `0-3` (SynthcasePocOnHtb1), except that point 4 gives its point 5 T10 on MOLO1.

## 2. Decisions for the owner

The short ticket leaves no question to the owner: D5 (the order of work), D6 (this ticket passes to
DEV1, who agreed), D7 (the twin's account's key, through `molo1`) and the answers *HTB1 rules* (point 7: DEV2 restructures HTB1 freely after saving it, so DEV1 says what of test
10's folder to keep) and D9 (Htb1Takeover's own D1 and row 2 cite test 10's folder and `htas10`) of
Molo1FirstDemo answer them. Two choices are DEV1's and are only reported:

| | Choice | Whose | Reported in |
|---|---|---|---|
| **K1** | the branch's name (the plans so far say `MOLO1`; a name that names no host may fit better, since the branch is replayed on HTB1) | DEV1 | the report, to ORX |
| **K2** | where T10 comes from for point 4 (HTB1's `TWIN10_DATASTORE` read-only, or the laptop's copy) | DEV1 | the report |

Open for the owner, and not blocking here: where the serving HTAS on MOLO1 puts its `temp_directory`
(point 5 says where DEV1 set it for the first time; the demonstration's choice is `0-5`'s open item),
and which account runs the server (open in adminSys's `split-twin-hosts`). Who replays the branch
on HTB1 (DEV2, or DEV1 with DEV2) is open in adminSys's Htb1Takeover §4.

## 3. Lanes

All the files are in the repository `ht-synthcase-1` (never written from MetaDevSpace); the tracked
file names below are those of the branch, to be confirmed by DEV1 once it is cut.

| Lane | Owns, and alone edits | Points | Wave |
|---|---|---|---|
| **L1** the branch and its `.cgs` | the new branch; its `.cgs` under `.config/`; `tools/gcc`; the tracked files that hold the alias | 1, 2, 3, 6 | 1 |
| **L2** data, answer, what HTB1 keeps | the DVC configuration of the results branch (the remote, through the alias); the HTAS server configuration of MOLO1 (`temp_directory`); the report of the run and its evidence; the copy of test 10's folder | 4, 5, 7 | 2 |

**Interfaces the two lanes share** (frozen by L1's first commit, which L2 reads and never changes):
- the branch's name (K1) and the name of the `.cgs`;
- the paths: `/data/twin/<account>` (`dvc-store/`, `.dvc-cache/`, workspace), `/home/<account>/.cgs/.ukey`,
  `/home/<login>/twin/<account>`; `<account>` is `ht-synthcase-1`;
- the alias `molo1`, written by L1 in the `.cgs` and named by L2 in the DVC remote: one spelling, and
  nothing else host-specific.

If the plan were one lane, the file two lanes would both edit is the `.cgs`: the DVC remote and
`temp_directory` are named in it. The cut keeps those two values in L2's own configuration files, so
that L1 never edits them.

**Waves and gates.**
- **Wave 1 (L1).** Gate: the `.cgs` installs on MOLO1 as the account, from a clean state, and the alias
  list (point 2) is written.
- **Wave 2 (L2).** Gate: T10's 24 SHA-256 equal on MOLO1; test 10's request answered table by table;
  test 10's folder of HTB1 copied elsewhere. Then the branch is pushed, the commit reported to ORX,
  and the plan is archived.

## 4. Acceptance

| # | Check |
|---|---|
| 1 | The branch's name and base are said (K1, point 1) |
| 2 | The alias `molo1` is the only host-specific value; its places are listed |
| 3 | T10 restored on MOLO1, 24 of 24 SHA-256 equal; HTB1 not written |
| 4 | Test 10's request answered into the USRX's `/home/<login>/twin/<account>`, same tables as T10 |
| 5 | No address, port, key or token in a tracked file |
| 6 | Test 10's folder of HTB1 saved before Htb1Takeover; the commit reported to ORX |
