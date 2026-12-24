# HostAdminCheck — check step 1: HTB1 and MOLO1 administered by asys, levels per twin, data in place, addresses hidden

*Created: 2026-12-14*

*Branch: HT-BETA*

*Revised: 2026-12-22 — rank 1-6, moved down one when HostEntry took 1-2 (owner).*

> **Roadmap:** [TowardsHTBS](../Roadmap/TowardsHTBS_Roadmap.md), step 1, role ORX, its last ticket.
> It waits for four DEV2 plans: [HostLevels](../archive/20261214_HostLevels_DevPlanTicket.md),
> [HostInventory](../archive/20261214_HostInventory_DevPlanTicket.md) and
> [Molo1Takeover](../archive/20261216_Molo1Takeover_DevPlanTicket.md), archived, and
> [Htb1Takeover](HT-BETA_1-5_DEV2_Htb1Takeover_DevPlanTicket.md), open. Its archiving is the gate
> G6, which opens step 2. [HostTakeover](../archive/20261216_HostTakeover_DevPlanTicket.md) was
> split into Molo1Takeover and Htb1Takeover on 2026-12-16.

> **Owner spec — 2026-12-22 (the twin deployment protocol)**, stated in
> [AccessProfiles](../archive/20261224_AccessProfiles_DevPlanTicket.md) §0 and binding here.
> `TWX=ht-$TW-$i`, with `i` always given, is the twin's user and group. ORX orchestrates the pipeline
> from `/var/twin/$TWX` with cgitsync, genkey and asys only. DEVX works in `/data/twin/$TWX` with
> `htas-dev` only, and USRX in `/home/$TWX` with `htas` only. The pipeline has four steps, and ORX
> writes each level's `.cgs` once the level before it has executed: **initiate** (ORX); **configure**
> (DEVX, `htas-dev`, reported to ORX); **ask** (USRX, `htas`, sent to DEVX); **register** (ORX,
> cgitsync). Each step can also be done by hand in bash. For this plan:
> - Row 2 checks each twin's groups and places as §0.2 names them. Its old wording, levels per twin,
>   went with AccessProfiles' host-wide profiles.
> - Row 8 (new) checks the by-hand path on HTB1. It is owed, not failed, until AccessProfiles'
>   Gate D.

## Abstract — read this first

**The one-line version.** ORX checks step 1 as a whole, on the two hosts, after the four DEV2 plans
are archived:
- each host takes a fresh `asys plan` with nothing to do;
- each twin's levels reach that twin only;
- each kind of data sits where `docs/06` says;
- `$HTB1` and `$MOLO1` work, and no address is in clear;
- DEV1's work on HTB1 still runs.

**What this document is.** The gates ORX marks for step 1 (§1), the check (§2), the lane (§3), the
decisions for the owner (§4), what stays out (§5).

**Why it exists.** Each DEV2 plan proves its own part. Only a check of the whole shows that step 2
can start on administered hosts.

**Who it is for.** The owner, who holds ORX.

**What you need to do with it.** Pile 1, rank 4, after the DEV2 work it checks. At each review, mark G2, G4 and G3 in the roadmap,
in that order. Run §2 once Htb1Takeover is archived.

```mermaid
graph LR
    G2["G2 levels released<br/>HostLevels"] --> G4["G4 MOLO1 administered<br/>Molo1Takeover, Gate A"] --> G3["G3 HTB1 in MOLO1's layout<br/>Htb1Takeover"]
    INV["HostInventory"] --> G4
    SM["1-1 synthcase-molo1-cgs<br/>DEV1, on MOLO1"] --> G3
    G3 -->|"before"| GD["GD split twin shown<br/>2027-01-06"]
    G3 --> C["§2 the check<br/>G6: step 2 opens"]

    classDef gate fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    classDef done fill:#2E7D32,color:#fff,stroke:#111,stroke-width:2px;
    class C gate;
    class G2,G4,INV done;
```

---

## 1. The gates of step 1

| Gate | Reached when | Opens |
|---|---|---|
| **G1** data places frozen | HostLevels's F0 committed: AdditionalSpecs §8.13 (reached 2026-12-14) | HTBS's `htbs-poc-on-htb1` point 1, HostLevels wave A |
| **G2** levels released | HostLevels archived (reached 2026-12-14) | Molo1Takeover |
| **G4** MOLO1 administered | Molo1Takeover's Gate A (reached 2026-12-16) | ht-synthcase-1's `synthcase-molo1-cgs`; HTBS's `htbs-poc-on-htb1` point 3 on MOLO1 |
| **G3** HTB1 administered in MOLO1's layout | Htb1Takeover archived: DEV2 has restructured HTB1 to MOLO1's layout, and MOLO1's deployment of ht-synthcase-1 (`SynthcaseMolo1Cgs`) replays there by changing only the server's name; after G4 and `SynthcaseMolo1Cgs`, before GD | `0-5 synthcase-split-twin`'s run on HTB1, `synthcase-poc-on-htb1` point 1, then the run of record of `htbs-poc-on-htb1`; §2 |
| **G6** hosts administered | this ticket archived | step 2: GateLevels |

## 2. The check of step 1

| # | Point | Evidence |
|---|---|---|
| 1 | Nothing left to do | a fresh `asys plan` on `$HTB1` and on `$MOLO1` ends `0 to add, 0 to change` |
| 2 | Each twin's groups and places | on HTB1, with HTAS, ht-synthcase-1 and HTBS declared, each `$TWX` has its user and group, `devx-$TWX`, `usrx-$TWX`, and `/var/twin/$TWX`, `/data/twin/$TWX` and `/home/$TWX` as AccessProfiles §0.2 says; a USRX login is refused a read of every `/data/twin/$TWX`; a person reaches a twin's account only through `tw-connect` |
| 3 | Data in place | `docs/06-data-on-a-host.md` matches `ls -l` and `getfacl` of every place on both hosts |
| 4 | Addresses hidden | in the secrets repository, `git-crypt status -e` lists `hosts.toml` and the declarations; `cgitsync status` shows it `unlocked` on the admin's machine only; `bin/sys check-public` clean |
| 5 | DEV1's work runs | DEV1 confirms that HTAS on HTB1 answers as before the takeover: `CHECKS/mask_request.json` sent to test 10's server `htas10` gives the same GeoPackage SHA-256 (Htb1Takeover row 2) |
| 6 | One install path | both hosts were reached from `asys-dev-beta.cgs` only, as the CHANGELOG's *Ran on* says |
| 7 | genkey's places | on both hosts, each twin account has `/home/<account>/.cgs/.ukey`, `0700`, and no `/home/<account>/.ukey`; the secrets repository is unlocked by `genkey crypt-unlock` on the admin's machine; `ssh` reaches both hosts with their login and port as Molo1Takeover's D6 decided |
| 8 | A twin by hand | on HTB1, one twin's four steps done by hand from `TUTOS/Deploy-a-twin.md` alone (AccessProfiles §0.4): a fresh `asys plan` still ends `0 to add, 0 to change`, `genkey twin-key list` shows its three keys, `cgitsync status` gives `errors=0` in both trees, and its State is registered. Owed until AccessProfiles' Gate D |

## 3. The lane

**One lane, on purpose**: every line writes the roadmap and §2 of this ticket.

| Lane | Waits for | Owns | Delivers |
|---|---|---|---|
| **C1** check | Htb1Takeover archived (HostLevels, HostInventory and Molo1Takeover are) | `DevTickets/Roadmap/TowardsHTBS_Roadmap.md`, this ticket | §2 quoted, G6 marked, this ticket archived |

## 4. Decisions for the owner

- **D1 — Where the check is recorded for others.** Options: (a) only here; (b) here and in
  adminSys's CHANGELOG under *Ran on*. *Recommendation: (b), hosts named `$HTB1` and `$MOLO1`.*
  **Blocks:** C1.

## 5. Out of scope

- The proof of concept itself: PocCheck.
- atCGS, signed ORX, keys per level: step 2.
