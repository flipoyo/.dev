# PocCheck — check step 0: HTAS on HTB1 drives cawaqs, cgitsync records it, another machine recomposes it, every .bin is graded, and a git-crypt repository works

*Created: 2026-12-14*

*Branch: HT-BETA*

*Revised: 2026-12-22 — rank 1-7, moved down one when HostEntry took 1-2 (owner).*

> **Roadmap:** [TowardsHTBS](../Roadmap/TowardsHTBS_Roadmap.md), step 0, role ORX. It waits for
> the gate GD and for the three step-0 requests still open, done in their projects:
> - ht-synthcase-1's `0-5 synthcase-split-twin` (DEV1), which reaches GD: the split twin shown on
>   2027-01-06, rehearsed on 2027-01-05;
> - ht-synthcase-1's `0-3 synthcase-poc-on-htb1` (stage 0a);
> - HTBS's `0-4 htbs-poc-on-htb1`, which follows the recipe after GD.
>
> The three others are done:
> - HTAS's [htas-remote-merge](../archive/.closedUserTicket/20261216_htas-remote-merge.md) (HTAS
>   1.3.0, closed 2026-12-16);
> - cawaqsviz's [cawaqsviz-to-htbs](../archive/.closedUserTicket/20261218_cawaqsviz-to-htbs.md)
>   (cawaqsviz 004.15, closed 2026-12-18);
> - sshKeyGen's [git-crypt-keys](../archive/.closedUserTicket/20261215_git-crypt-keys.md)
>   (sshKeyGen 1.1.0, closed 2026-12-15).
>
> GD comes after G3 (HTB1 in MOLO1's layout: Htb1Takeover archived). Its archiving is the gate G5.

> **Owner answer — 2026-12-24.** The split twin is dropped, and so are SynthcaseSplitTwin and
> SynthcasePocOnHtb1. GD is HTB1 serving `htbs tw-connect synthcase`, with the pipeline run there from an
> empty host. ORX rewrites the rows below once M1 is reached (roadmap, point 32).

> **Owner spec — 2026-12-22 (the twin deployment protocol)**, stated in
> [AccessProfiles](../archive/20261224_AccessProfiles_DevPlanTicket.md) §0 and binding here.
> `TWX=ht-$TW-$i`, with `i` always given, is the twin's user and group. ORX orchestrates the pipeline
> from `/var/twin/$TWX` with cgitsync, genkey and asys only. DEVX works in `/data/twin/$TWX` with
> `htas-dev` only, and USRX in `/home/$TWX` with `htas` only. The pipeline has four steps, and ORX
> writes each level's `.cgs` once the level before it has executed: **initiate** (ORX); **configure**
> (DEVX, `htas-dev`, reported to ORX); **ask** (USRX, `htas`, sent to DEVX); **register** (ORX,
> cgitsync). Each step can also be done by hand in bash. For this plan:
> - Row 3 reads the pipeline as the four steps: ORX orchestrates it and registers its State, and
>   the twin's own CLIs run it. The owner's *"sequences of `pixi run htas` and `htas-dev`, then
>   `pixi run cgitsync`"* is that order: `htas-dev` by DEVX, `htas` by USRX, cgitsync by ORX.
> - Row 2's answer place follows SplitTwinHosts D5.

> **Owner answers — 2026-12-18** (Molo1FirstDemo, MetaDevSpace, D1, D5, D8): the twin computes on
> HTB1; public data are served by MOLO1, private data sit in `HTB1:/var`, held by ORX; the output
> `.bin` go to MOLO1's store, DEVX only. G3 is HTB1 in MOLO1's layout and comes before GD. **GD** is
> the twin split across MOLO1 and HTB1 by an infrastructure `.cgs`, shown on 2027-01-06. Line 0 of
> §1 is GD.

> **Owner answers — 2026-12-15** (short ticket `ht-synthcase`): step 0 starts with a stage 0a on
> the synthetic case ht-synthcase-1, the first proof of concept before the twin of a real basin.
> Its tests 8 and 9 already computed it on HTB1, restored it elsewhere and served it by HTAS to
> cawaqsviz. HTAS serves the twin over HTTP, and its branch `120-poc-server-mask` is merged by its
> own request. DEV1 holds all of step 0's twin work: HTAS, cawaqsviz, ht-synthcase-1 and HTBS.

> **Owner answers — 2026-12-14:**
> - The proof of concept runs in HTBS, which drives HTAS and records each change of state with
>   cgitsync: *"we always have sequences of `pixi run htas` and `htas-dev`, then `pixi run cgitsync`
>   for a new state."*
> - Bit for bit is the aim; otherwise, a measured distance under a threshold that accepts rounding
>   errors. The grades are **premium twin** (bit for bit), **accepted twin** (under the threshold)
>   and **twin in progress** (otherwise).
> - A git-crypt repository must work in the proof of concept. The encryption of the DVC data on
>   disk is for step 2.

## Abstract — read this first

**The one-line version.** ORX checks the proof of concept of a distributed twin for early January
2027:
- first on the synthetic case ht-synthcase-1 (stage 0a), split across MOLO1 and HTB1 and shown
  on 2027-01-06 (GD), then on HTBS;
- cawaqsviz on an Ubuntu laptop reaches the twin on HTB1, through the HTAS server;
- HTBS drives HTAS there, which runs a cawaqs pipeline as the ORX account and publishes the `.bin`
  on `/data`;
- cgitsync records each change of state;
- the State is recomposed on a laptop and on MOLO1;
- each regenerated `.bin` is graded against the original Ubuntu `.bin`;
- the twin's sensitive data sit in a git-crypt repository, unlocked on HTB1 through sshKeyGen.

The work is DEV1's (HTAS, cawaqsviz, ht-synthcase-1, HTBS) and DEV4's (sshKeyGen). ORX only reads it and records it
here.

**What this document is.** The check (§1), the lane (§2), the decisions for the owner (§3), what
stays out (§4).

**Why it exists.** A step is reached only when someone checks it as a whole (TICKETLIFECYCLE §8).
Step 0 is done in other Operating Spaces, which adminSys reaches only through
`DevTickets/dependencies/`. ORX reads their state there and records it here.

**Who it is for.** The owner, who holds ORX. DEV1, whose evidence it quotes.

**What you need to do with it.** Pile 1, rank 5, last: it checks step 0 after GD. At each review, mark G1, G3, GD and G5 in the
roadmap. Run §1 line 0 at GD, on 2027-01-06, and the rest once `synthcase-poc-on-htb1` and
`htbs-poc-on-htb1` are reported done.

```mermaid
graph LR
    DN["done: htas-remote-merge,<br/>cawaqsviz-to-htbs, git-crypt-keys"] --> S
    DN --> H
    G3["G3: HTB1 in MOLO1's layout<br/>Htb1Takeover archived"] --> F
    F["0-5 synthcase-split-twin<br/>DEV1"] --> GD["GD: split twin shown<br/>2027-01-06"]
    GD -->|"line 0"| C["§1 the check<br/>G5"]
    GD -->|"the recipe"| H
    S["0-3 synthcase-poc-on-htb1<br/>stage 0a"] --> C
    H["0-4 htbs-poc-on-htb1<br/>layout, sequences, recompose,<br/>grade, git-crypt data"] --> C

    classDef gate fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    classDef done fill:#2E7D32,color:#fff,stroke:#111,stroke-width:2px;
    class C gate;
    class DN done;
```

---

## 1. The check of step 0

On HTB1, in MOLO1's layout since Htb1Takeover (G3), with HTBS installed from `htbs-dev-beta.cgs`. Each line
is quoted with the command run and its output, the hosts named `$HTB1` and `$MOLO1`. "Point N"
means point N of HTBS's `htbs-poc-on-htb1`.

| # | Point | Evidence |
|---|---|---|
| 0 | **GD**, stage 0a: the split twin shown | On 2027-01-06, a USRX's execution request from a laptop returns an answer computed on HTB1 from `/var`, its `.bin` published to MOLO1's store and served by DEVX's HTAS on MOLO1, by the infrastructure `.cgs` of `0-5`; rehearsed on 2027-01-05. Quoted: the request and the answer's GeoPackage, for the rehearsal and the day; a USRX refused a read of MOLO1's `/data/twin/<account>`; HTB1's `/data/twin/<account>` empty after the run; `/var/twin/<account>` read only by the twin's account |
| 1 | cawaqsviz reaches the twin | from an Ubuntu laptop, cawaqsviz (merged) sends the request of tests 9 and 10 (`CHECKS/mask_request.json`) to the HTAS server on HTB1 (HTAS `HT-BETA` 1.3.0, `htas-remote-merge`) and shows the result, first for ht-synthcase-1, then for HTBS (`cawaqsviz-to-htbs`) |
| 2 | The data are where the levels protect them | HTBS's `.cgs` puts each mount on `/var`, `/data` or `/home/<login>/twin` as AdditionalSpecs §8.13 says (point 1); a USRX is refused a read of `/data/twin/<account>` and finds the HTAS answer where SplitTwinHosts D5 puts it (`/home/$TWX` if (a), `/home/<login>/twin/<account>` if (b)) |
| 3 | The pipeline is orchestrated by ORX and publishes on `/data` | on HTB1, the pipeline of AccessProfiles §0.3, asked by `twin interact`: ORX initiates (`tw-orx initiate`); DEVX configures with `htas-dev`; ORX publishes the public `.cgs`; USRX asks with `htas`; ORX registers the State with cgitsync. ORX runs no `htas` and no `htas-dev`. The `.bin` are under `/data/twin/$TWX`, owned as §8.13 says (point 2) |
| 4 | Each change of state is a State | the State ids cgitsync recorded, one per sequence (point 2) |
| 5 | A State is recomposed elsewhere | the same State recomposed on an Ubuntu laptop and on MOLO1, its `.bin` regenerated or fetched as point 3 says |
| 6 | Each `.bin` is graded | for each `.bin`, HTB1 and MOLO1 against the original Ubuntu one: **premium twin**, **accepted twin** with the distance and the threshold, or **twin in progress** (point 4) |
| 7 | A git-crypt repository works | the twin's sensitive-data repository (point 5) and the secrets repository (HostInventory) show only `\0GITCRYPT` blobs on their remotes. On HTB1, `genkey crypt-unlock` as the twin's account, then `pixi run cgitsync status`, shows the twin's repository `unlocked`; `genkey crypt-lock ~` locks it again. What is left on the host after the session is listed, as sshKeyGen's card 05 *On a host* says (the two sealed files in `~/.cgs/.ukey/`) |

The proof of concept is reached when every line holds and the grade of HTB1 is at least the one D1
sets.

## 2. The lane

**One lane, on purpose**: every line of §1 writes the same two files, the roadmap and §1 of this
ticket. ORX writes nothing in another project. A line that fails is added to that project's step-0
request while it is still here, or becomes a new request for that project once it was transferred.

| Lane | Waits for | Owns | Delivers |
|---|---|---|---|
| **C0** check | line 0: GD (after G3). The rest: the open step-0 requests reported done (ht-synthcase-1's `0-3` and `0-5`, HTBS's `0-4`; HTAS, cawaqsviz and git-crypt-keys are) | `DevTickets/Roadmap/TowardsHTBS_Roadmap.md`, this ticket | §1 quoted, G5 marked, this ticket archived |

## 3. Decisions for the owner

- **D1 — The grade the proof of concept needs on HTB1.** Options: (a) accepted twin at least;
  (b) premium twin only. *Recommendation: (a). ht-synthcase-1's test 8 measured it: AlmaLinux
  with gcc 14.4.1 against Ubuntu with gcc 13.3.0 differ by about 1e-4 in the first simulated year,
  with the same code and inputs, so bit for bit across the two platforms is not to be expected.
  HTB1 against itself is bit for bit. The grade is recorded either way.* **Blocks:** C0.
- **D2 — Where the check is recorded for others.** Options: (a) only here, private; (b) here and in
  adminSys's CHANGELOG under *Ran on*, hosts named by `$NAME` and family only. *Recommendation:
  (b).* **Blocks:** C0.

## 4. Out of scope

- The work of the points themselves, in HTAS, cawaqsviz, ht-synthcase-1, HTBS and sshKeyGen.
- The threshold's value: HTBS sets it (`htbs-poc-on-htb1`, point 4).
- The encryption of the DVC data on disk, and git-crypt's GPG mode: step 2.
- Anything of atCGS: step 2.
