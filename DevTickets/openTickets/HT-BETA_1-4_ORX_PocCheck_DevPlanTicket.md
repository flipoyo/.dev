# PocCheck — check step 0: HTAS on HTB1 drives cawaqs, cgitsync records it, another machine recomposes it, every .bin is graded, and a git-crypt repository works

*Created: 2026-12-14*

*Branch: HT-BETA*

> **Roadmap:** [TowardsHTBS](../Roadmap/TowardsHTBS_Roadmap.md), step 0, role ORX. It waits for
> the step-0 requests, done in their projects:
> - HTAS's `htas-remote-merge`;
> - cawaqsviz's `cawaqsviz-to-htbs`;
> - ht-synthcase-1's `synthcase-poc-on-htb1` (stage 0a);
> - HTBS's `htbs-poc-on-htb1`;
> - sshKeyGen's `git-crypt-keys` (done: sshKeyGen 1.1.0, closed 2026-12-15).
>
> It also waits for G3 (HTB1 administered). Its archiving is the gate G5.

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
- first on the synthetic case ht-synthcase-1 (stage 0a), then on HTBS;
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

**What you need to do with it.** Pile 1, rank 4. At each review, mark G1, G3 and G5 in the roadmap.
Run §1 line 0 once `synthcase-poc-on-htb1` is reported done, and the rest once the other
open step-0 requests (HTAS, cawaqsviz, HTBS) are.

```mermaid
graph LR
    M["0-1 htas-remote-merge<br/>HTAS serves over HTTP"] --> V
    M --> S
    V["0-2 cawaqsviz-to-htbs<br/>laptop to HTB1"] --> C
    S["0-3 synthcase-poc-on-htb1<br/>stage 0a"] --> H
    S --> C
    K["git-crypt-keys<br/>sshKeyGen 1.1.0, done"] --> H
    H["0-4 htbs-poc-on-htb1<br/>layout, sequences, recompose,<br/>grade, git-crypt data"] --> C["§1 the check<br/>G5"]
    G3["G3: HTB1 administered"] --> C

    classDef gate fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    classDef done fill:#2E7D32,color:#fff,stroke:#111,stroke-width:2px;
    class C gate;
    class K done;
```

---

## 1. The check of step 0

On HTB1, administered by HostTakeover (G3), with HTBS installed from `htbs-dev-beta.cgs`. Each line
is quoted with the command run and its output, the hosts named `$HTB1` and `$MOLO1`. "Point N"
means point N of HTBS's `htbs-poc-on-htb1`.

| # | Point | Evidence |
|---|---|---|
| 0 | Stage 0a: the synthetic case runs in the final layout | ht-synthcase-1's `synthcase-poc-on-htb1` reported done. A release computed on HTB1 by the twin's account is restored byte for byte on a laptop and on MOLO1, and its grades are recorded with the release ids |
| 1 | cawaqsviz reaches the twin | from an Ubuntu laptop, cawaqsviz (merged) sends test 9's request (`CHECKS/mask_request.json`) to the HTAS server on HTB1 (HTAS `HT-BETA` 1.3.0, `htas-remote-merge`) and shows the result, first for ht-synthcase-1, then for HTBS (`cawaqsviz-to-htbs`) |
| 2 | The data are where the levels protect them | HTBS's `.cgs` puts each mount on `/var`, `/data` or `/home/<login>/twin` as AdditionalSpecs §8.13 says (point 1); a USRX is refused a read of `/data/twin/<account>` and finds the HTAS answer in `/home/<login>/twin/<account>` |
| 3 | The pipeline runs as ORX and publishes on `/data` | the sequence `pixi run htas` or `htas-dev`, then `pixi run cgitsync`, run on HTB1; the `.bin` under `/data/twin/<account>`, owned as §8.13 says (point 2) |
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
| **C0** check | the open step-0 requests reported done (HTAS, cawaqsviz, ht-synthcase-1, HTBS; git-crypt-keys is), G3 | `DevTickets/Roadmap/TowardsHTBS_Roadmap.md`, this ticket | §1 quoted, G5 marked, this ticket archived |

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
