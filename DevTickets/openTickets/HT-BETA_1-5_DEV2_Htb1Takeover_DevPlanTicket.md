# Htb1Takeover — asys restructures HTB1 (AlmaLinux) to MOLO1's layout, so that MOLO1's deployment of ht-synthcase-1 replays there by the server's name alone

*Created: 2026-12-16*

*Branch: HT-BETA*

*Revised: 2026-12-22 — rank 1-5, moved down one when HostEntry took 1-2 (owner).*

> **Roadmap:** [TowardsHTBS](../Roadmap/TowardsHTBS_Roadmap.md), step 1, role DEV2, held by the
> owner (`asys`). It runs before the demonstration of 2027-01-06 (GD). It waits for
> `1-1 synthcase-molo1-cgs` done (DEV1's deployment of ht-synthcase-1 on MOLO1, which this ticket
> replays) and for G4 (MOLO1 administered,
> [Molo1Takeover](../archive/20261216_Molo1Takeover_DevPlanTicket.md) archived, reached 2026-12-16).
> Its archiving is **G3**: DEV2 has restructured HTB1 to MOLO1's layout, and MOLO1's deployment of
> ht-synthcase-1 (`SynthcaseMolo1Cgs`) replays there by changing only the server's name; after G4 and `SynthcaseMolo1Cgs`,
> before GD.
>
> *Added 2026-12-22 (owner, plan AccessProfiles, re-ranked 1-4):* it also waits for
> [AccessProfiles](../archive/20261224_AccessProfiles_DevPlanTicket.md) archived. Since 2026-12-21,
> MOLO1's layout holds the profiles as-orx, as-devx and as-usrx, the twins' ACLs and tw-connect, and
> HTB1 replays it through `asys`, not with `molo1-groups.sh`. Read D3 below in that light.

> **Owner answer — 2026-12-24, later (it wins over every line below).** HTB1 is where the access model of
> 0.7.0 **runs for real the first time**, after M1. AccessProfiles is dropped and its closure is rows 9
> and 10 here, on HTB1. MOLO1 keeps its hand-made setup: nothing of this plan touches it. Before H1,
> `pixi run test` passes at the commit HTB1 installs, **no `tests/sandbox` test skipped**. The sandbox is
> not AlmaLinux: it has no systemd, no `dnf`, no SELinux, and only the detection and commands of the
> RHEL family, on an Ubuntu kernel.

> **Owner answer — 2026-12-24 (it wins over every line below this one).** This plan waits for **M1**: MOLO1 serves
> `htbs tw-connect synthcase`. `SynthcaseMolo1Cgs` and AccessProfiles wave D are dropped, so row 8 no longer
> replays a recipe: G3 is HTB1 in MOLO1's layout, able to serve the same command. The keys come back with
> `genkey bck-up load --deploy` (sshKeyGen 2.3.0 or later).

> **Owner spec — 2026-12-22 (the twin deployment protocol)**, stated in
> [AccessProfiles](../archive/20261224_AccessProfiles_DevPlanTicket.md) §0 and binding here.
> `TWX=ht-$TW-$i`, with `i` always given, is the twin's user and group. ORX orchestrates the pipeline
> from `/var/twin/$TWX` with cgitsync, genkey and asys only. DEVX works in `/data/twin/$TWX` with
> `htas-dev` only, and USRX in `/home/$TWX` with `htas` only. The pipeline has four steps, and ORX
> writes each level's `.cgs` once the level before it has executed: **initiate** (ORX); **configure**
> (DEVX, `htas-dev`, reported to ORX); **ask** (USRX, `htas`, sent to DEVX); **register** (ORX,
> cgitsync). Each step can also be done by hand in bash. For this plan:
> - HTB1's twins take the four steps with the same pair of recipes as MOLO1 (`$TW-dev-$i.cgs`,
>   `$TW-$i.cgs`), changed only by the ssh alias (row 8). If AccessProfiles D13 is (a), this plan
>   replays 0.7.0's `tw-connect`, and the four steps reach HTB1 with AccessProfiles' Gate D. If it is
>   (b), row 8 runs the four steps.
> - Once `TUTOS/Deploy-a-twin.md` exists (AccessProfiles' Gate D), its by-hand path is the fallback
>   for any step that fails during the takeover.

> **Replaces** the HTB1 run of [HostTakeover](../archive/20261216_HostTakeover_DevPlanTicket.md),
> split on 2026-12-16 (short ticket
> [molo1-first-deployment](../archive/.closedUserTicket/20261216_molo1-first-deployment.md)).

> **Owner answers — 2026-12-18** (Molo1FirstDemo, MetaDevSpace: D5, D8, D9 and *HTB1 rules*):
> - Htb1Takeover is the owner's (DEV2, `asys`) and is done **before** the demonstration. First,
>   DEV1 ports to MOLO1 what DEV1 built on HTB1 (`SynthcaseMolo1Cgs`). Then DEV2 restructures HTB1 to MOLO1's
>   layout, so that MOLO1's deployment redeploys on HTB1 by changing only the server's name: the SSH
>   alias `molo1` becomes `htb1`, nothing else.
> - **The rules of 2026-12-16 are lifted for HTB1.** DEV1 has ported the work to MOLO1, so DEV2
>   restructures HTB1 freely **after saving it** (rule 1 is kept). DEV1 is told before the first
>   apply, but no longer signs each line, and a move of DEV1's folders is no longer a line for DEV1
>   to sign. The answer of 2026-12-16 (only additive changes, DEV1 signs every line of the plan) no
>   longer holds.
> - The split infrastructure `.cgs` (public data on MOLO1, private data on HTB1, the `.bin` DEVX
>   only) is **not** this ticket's: it is DEV1's `0-5 synthcase-split-twin`, which reaches GD.
> - D9: row 2 asks test 10's server `htas10`, which DEV1 restarts for it.

> **Carried from HostTakeover** (owner, 2026-12-14 and 2026-12-15):
> - HTB1 is installed (AlmaLinux) and in use. DEV1 deployed HTAS on it and runs hydrologicalTwin
>   there with its data under DVC. The ORX and DEV1 accounts exist and log in by SSH; DEV2 (the
>   owner) is to be made.
> - DEV1's work on HTB1 is ht-synthcase-1's tests 8 to 10. HTB1's `~/Programmes` was deleted on
>   2026-12-18 (roadmap, open point 21): test 9's server `htas9` and release H1's store are gone,
>   and the links `~/8.*`, `~/9.*`, `~/TWIN9_DATASTORE`, `~/twin9-*` and
>   `~/TEST_POC_TWIN_12.2026_APOUB` point nowhere. What is there now, in DEV1's home:
>   - test 10's folder `~/10.testcase_synthcase_poc_htb1`: the twin, its DVC store
>     `TWIN10_DATASTORE` (release `ht-synthcase-1-T10`), `htas-work`, `logs`, `tools/gcc`;
>   - test 10's HTAS server `htas10` (HTAS 1.3.0, port 8010), stopped since test 10;
>   - an SSH key limited to `127.0.0.1`.
> - ht-synthcase-1 is a twin of HTB1 like HTAS and HTBS: it gets its account, groups and three
>   places. Moving test 10's run into them is step 0's (synthcase-poc-on-htb1, point 1), after G3.
>   Row 2's *same request* is `CHECKS/mask_request.json` (tests 9 and 10), sent to `htas10`, which
>   DEV1 restarts for row 2; the GeoPackage's SHA-256 is compared before and after.

## Proved on MOLO1 (read before starting)

Written for the agent that starts this ticket. MOLO1 (Debian 13) was the first real run of `asys`,
on 2026-12-16; it never ran on AlmaLinux. **Proven recipe, in order:**
1. The README section *Getting ready for host installation*: pinned root `pixi`, a public https
   `git clone` of branch HT-BETA into `/opt/adminSys`, `pixi install -e py`, `chown -R root:root`,
   `chmod -R go-w`, `sudo bin/sys detect`. No cgitsync on the host.
2. The declaration (`secrets/hosts/<NAME>.toml`) copied by `scp` to the owner's home, removed after.
3. The root steps are run by the owner: sudo asked a password on MOLO1, so ask the owner which way
   on HTB1. Keep **two ssh sessions** open from the first apply on.
4. `asys plan` read in full, `apply`, then `apply` again: the second must end `0 to add, 0 to
   change`. MOLO1 gave 56 changes (0.6.2), then 0 (0.6.3), then 0 (0.6.5, after a package installed
   by hand became declared).
5. Reach hosts by genkey `Host` blocks (`ssh molo1`), never an address in a tracked file.

**Findings that matter on HTB1:** the only `~` on a hand-made state was the login `nflipo` into
`as-orx`; the `~` on the members of groups made in the same run is cosmetic
(`group-members-same-run`); the pixi resource replaced the pinned pixi by the latest (`pixi-pin`):
read its line before applying; containers are opt-in; `nftables` is now in the Debian `security`
group (RHEL's firewalld pulls it, unverified); the apoub-* test logins use `/bin/sh`.

**Not proven, so read on HTB1:** everything RHEL: `dnf`, firewalld, the extra repositories for
fail2ban and git-crypt, SELinux, sshd and its drop-in; the refusal of a group-writable
`/opt/adminSys` path (fakes only); the safety rules of §1 on a machine in use.

**Acceptance that remains:** the read-only plan of HTB1 (lane H0) read by DEV2, HTB1 saved (rule 1),
DEV1 told, then the rows of §2 below. Nothing is applied before the save.

## Abstract — read this first

**The one-line version.** Before the demonstration of 2027-01-06, `asys` gives HTB1 the layout of
MOLO1:
- it waits until DEV1 has deployed ht-synthcase-1 on MOLO1 (`SynthcaseMolo1Cgs`), so there is a deployment to
  replay;
- it starts with lane H0 (moved here from Molo1Takeover on 2026-12-16): `/opt/adminSys` installed on
  HTB1 and nothing else, then one read-only `asys plan`, read with the findings of MOLO1's first
  plan;
- the state of HTB1 is saved, so that every change can be undone by hand, and DEV1 is told before
  the first apply;
- it is applied twice: the twin accounts, their groups and their three places, as on MOLO1;
- `SynthcaseMolo1Cgs`'s `.cgs` then replays on HTB1 with only the SSH alias changed, `molo1` to `htb1`;
- test 10's server `htas10`, restarted by DEV1, answers the same request before and after.

**What this document is.** What changes on HTB1 and what is kept (§1), the acceptance (§2), the
lanes (§3), the decisions for the owner (§4), what stays out (§5).

**Why it exists.** The split twin of 2027-01-06 (GD) computes on HTB1. HTB1 must first have MOLO1's
layout, so that one deployment, proved on MOLO1, serves both hosts by the server's name alone.

**Who it is for.** The owner, as DEV2, who runs it and answers §4. DEV1, who is told before the
first apply and restarts `htas10` for row 2. The agents of the `implement Htb1Takeover` run.

**What you need to do with it.** Pile 1, rank 3, after CawaqsToolchain and SplitTwinHosts. Start once `SynthcaseMolo1Cgs` is done (G4 is reached). Answer
D1 to D4 before H1, and D5 before row 8. Save HTB1 and tell DEV1 before the first apply.

```mermaid
graph TD
    W["G4 reached, 1-1 done:<br/>ht-synthcase-1 deployed on MOLO1"] --> H0["H0: /opt/adminSys,<br/>one read-only asys plan"] --> S
    subgraph WA["One wave: HTB1, AlmaLinux, in MOLO1's layout"]
        S["H1 save: state of HTB1,<br/>htas10 request before"] --> P["H1 plan read by DEV2,<br/>DEV1 told"]
        P --> AP["H1 apply, apply again,<br/>htas10 request after"]
        AP --> RP["1-1's .cgs replayed:<br/>molo1 becomes htb1"]
        DPH["DPH docs/06, the HTB1 column"]
    end
    RP --> G3["Gate = G3<br/>HTB1 in MOLO1's layout, before GD"]
    DPH --> G3

    classDef gate fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class G3 gate;
```

---

## 1. What changes on HTB1, and what is kept

**What it delivers.** HTB1 declared in the layout of MOLO1: the same twin accounts, groups and
three places of AdditionalSpecs §8.13.2. Then `SynthcaseMolo1Cgs`'s `.cgs` redeploys ht-synthcase-1 on HTB1 by
changing only the server's name: the SSH alias `molo1` becomes `htb1`, nothing else. What differs
between Debian and AlmaLinux stays in `asys`, never in the twin's `.cgs`.

**What an apply of the current `asys` would do to HTB1**, read in the code on 2026-12-16
(Molo1Takeover §1). Each line is a reason for the rules below:

| Role | On HTB1 |
|---|---|
| `gate` (twin-host) | sets an existing `/data` and `/data/twin` to `root:root`, `0755`; sets the home of each declared person (DEV1 among them) to `0710` with an ACL, and makes `/home/<login>/twin`; sets the shell of an existing twin account; keeps the members of each per-twin group to those declared |
| `base` | enables the firewall with only `ssh` open: a port DEV1 uses, or a tunnel, could be cut; enables automatic updates, which may restart services under HTAS; enables the intrusion guard |
| `ssh-harden` | turns off password login and root login for every account |

**The rules.**
1. **Save before applying.** Before the first apply, the orchestrator records:
   - `/etc/passwd`, `/etc/group` and `/etc/sudoers.d/`;
   - `sshd -T`;
   - the firewall's state;
   - `stat` and `getfacl` of `/var`, `/data` (if it exists), `/home` and each declared person's
     home;
   - the list of DEV1's folders in `~` (`ls -la`), so that a moved folder can be put back;
   - the list of DEV1's running processes (`tmux` sessions, test 10's server `htas10`).

   Every change can then be undone by hand.
2. **Only what D2 allows.** The roles on HTB1 are those D2 keeps, never more.
3. **DEV1 is told, not asked** (owner, 2026-12-18: the rules of 2026-12-16 are lifted for HTB1).
   After rule 1's save, DEV2 may change, move or reown what DEV1 left on HTB1: test 10's folder
   `~/10.testcase_synthcase_poc_htb1`, its DVC store `TWIN10_DATASTORE`, its server `htas10` and
   its key, and the dead links of tests 8 and 9. DEV1 is told before the first apply, with the plan;
   no line waits for DEV1's signature. A change that would stop `htas10` waits until row 2's *after*
   is quoted.
4. **One session open while applying**, as `docs/02` says, so that a refused login can be fixed.

## 2. Acceptance

The evidence is recorded in the CHANGELOG under *Ran on*, the host named `$HTB1` and by its family,
never by its address.

| # | Line | Evidence |
|---|---|---|
| 1 | `asys` runs on HTB1 only from the root-owned `/opt/adminSys`, installed from `asys-dev-beta.cgs` | the install steps quoted (done by H0, checked again) |
| 2 | Nothing of DEV1's work is lost | the plan of HTB1 quoted in full, with the date DEV1 was told, before the first apply; HTAS answers the same request before and after: `CHECKS/mask_request.json` sent to test 10's server `htas10` (port 8010), restarted by DEV1 for this row, the GeoPackage's SHA-256 identical; `htas10` still running |
| 3 | HTB1 is administered in MOLO1's layout | two `asys apply` runs, the second `0 to add, 0 to change`; `stat` of the three places of each twin, the same as on MOLO1; DEV2 logs in; ORX and DEV1 still log in as before |
| 4 | The data plan holds on HTB1 | `docs/06` HTB1 column; `ls -l` and `getfacl` of each place match it; a USRX is refused a read of `/data/twin/<account>` |
| 5 | The state was saved | rule 1's record, quoted before the first apply |
| 6 | genkey's place | `genkey where` as each twin's account finds `/home/<account>/.cgs/.ukey` |
| 7 | Nothing private is published | `bin/sys check-public` clean on the committed tree |
| 8 | MOLO1's deployment replays on HTB1 by the server's name alone | `SynthcaseMolo1Cgs`'s two recipes (`synthcase-dev-1.cgs` and `synthcase-1.cgs`, AccessProfiles §0), with only the SSH alias `molo1` changed to `htb1` (the diff quoted), install ht-synthcase-1 on HTB1 as the twin's account: by 0.7.0's `tw-connect` if AccessProfiles D13 is (a), by `tw-orx instantiate`, `initiate` and `publish` if (b); `findmnt` or `realpath` of each mount puts it in the same place as on MOLO1; a fresh `asys plan` after it still ends `0 to add, 0 to change`. Run by whoever D5 names |
| 9 | The access model holds on HTB1 (from AccessProfiles row 11) | a fresh `asys plan` after the apply ends `0 to add, 0 to change`, groups and ACLs included; `getfacl -p` of each twin's places as AdditionalSpecs §8.16 says; `.cgs` closed to all but the account; `asys twin-ready` exits 0 |
| 10 | A profile reaches a twin only through the installed scripts (from AccessProfiles rows 5 and 12) | `sudo -l -U <devx login>` lists only the rules of the installed release; `tw-connect` reaches the twin for a USRX and a DEVX and refuses a login with no profile; what GateLevels or another Operating Space must change is a ticket in `dependencies/` |

## 3. The lanes

**One run lane, on purpose.** The run on HTB1 and the documents it corrects both edit
`TUTOS/Install-a-GATE.md`, so they are one lane, in that order. The HTB1 column of `docs/06` has its
own file and is a lane of its own. **Nobody writes outside this tree.** A code defect of `asys`
found on HTB1 is written as a short ticket here and fixed by its own plan.

| Wave | Lane | Waits for | Owns | Delivers |
|---|---|---|---|---|
| A | **H0** HTB1, read-only | `SynthcaseMolo1Cgs` done, G4 (reached) | no file of the tree: `/opt/adminSys` installed on HTB1 (README, *Getting ready for host installation*), one `asys plan` quoted in full, no `asys apply`; its output opens H1's save and plan. Acceptance: on HTB1 only `/opt/adminSys` was written, and the shell history of the session shows no `asys apply` | H1's inputs |
| A | **H1** HTB1 | H0, D1, D2, D3; rule 1's save and DEV1 told, before the first apply; D5 before row 8 | the declaration of HTB1 (where Molo1Takeover's D1 says), `TUTOS/Install-a-GATE.md` (only if the run shows a wrong step) | rows 1 to 3, 5 to 10; row 8's replay edits no file of this tree |
| A | **DPH** data plan, HTB1 | Molo1Takeover archived, D4 | `docs/06-data-on-a-host.md` (its HTB1 column) | row 4 with H1's output |

**Interfaces shared.** None changes. H1 uses `asys` as Molo1Takeover leaves it. DPH reads H1's
output for row 4: the lead hands it over. Row 8 uses `SynthcaseMolo1Cgs`'s `.cgs` as DEV1 leaves it on MOLO1.

**Gate (G3).** Rows 1 to 10 quoted by the orchestrator. Release proposed patch. This plan is
archived and the roadmap updated in the same change.

## 4. Decisions for the owner

Asked with `AskUserQuestion` before the first edit of the lane each one blocks.

- **D1 (answered, owner, 2026-12-18) — The plan of HTB1 proposes to change or remove something DEV1
  set up**: test 10's folder `~/10.testcase_synthcase_poc_htb1`, its store, its server `htas10`, or
  DEV1's home. *Answer: the rules of 2026-12-16 are lifted for HTB1. DEV2 applies it after rule 1's
  save; DEV1 is told before the first apply and signs no line. A change that would stop `htas10`
  waits until row 2's after is quoted (rule 3).*
- **D2 — Which roles run on HTB1.** Options:
  - (a) `gate` only: the twin accounts, their groups and places, the persons. No firewall,
    automatic update, intrusion guard or sshd change on a machine in use;
  - (b) `gate`, then `base` and `ssh-harden` in a second apply, DEV1 told of each;
  - (c) all three at once.

  *Recommendation: (a), and (b) later if DEV1 asks for it. Only `gate` is needed for G3: MOLO1's
  layout is its accounts, groups and places.* **Blocks:** H1.

  *Added 2026-12-18 (owner, plan CawaqsToolchain): whatever D2 answers, HTB1's declaration also
  lists `build`, the safety net of GD, as on MOLO1. It installs packages only, and the AlmaLinux
  compilers test 10 used should show as `=`. CawaqsToolchain's D1 says when it is dropped.*
- **D3 — DEV1 as a declared person on HTB1.** Declaring DEV1 as DEVX of a twin sets DEV1's home to
  `0710` with an ACL and makes `~/twin`. Options:
  - (a) declared, DEV1 told of that change of home;
  - (b) not declared in this plan, so DEV1 gets DEVX later, by hand or with GateLevels.

  *Recommendation: (a). DEV1 needs DEVX on the twins of HTB1, and `0710` only adds a traverse right
  for the twin accounts.* **Blocks:** H1.

  *Added 2026-12-22 (plan AccessProfiles): `[[person]]` is refused from then on. D3 becomes "DEV1
  in the as-devx profile of HTB1, or not yet". The home is `0700` (N6 of the security map), and the
  answer place follows AccessProfiles' D3.*
- **D4 — DVC on HTB1.** Options:
  - (a) as DEV1 set it, written down unchanged; moving it is step 0's (synthcase-poc-on-htb1,
    point 2);
  - (b) as Molo1Takeover's D3 decided for MOLO1, moved now.

  *Recommendation: (a), keeping test 10's store as DEV1 set it; rule 3 allows a move, after the
  save.* **Blocks:** DPH.
- **D5 (open) — Who runs the replay of `SynthcaseMolo1Cgs` on HTB1** (row 8): DEV2 alone, or DEV1 with DEV2. The
  owner's answers of 2026-12-18 do not say. **Blocks:** row 8.

## 5. Out of scope

- Moving test 10's run and data into the places (synthcase-poc-on-htb1, point 1, after G3), and
  HTAS's or HTBS's: step 0, by DEV1.
- `SynthcaseMolo1Cgs`'s `.cgs` itself: DEV1's, in ht-synthcase-1.
- The split infrastructure `.cgs` (public data on MOLO1, private data on HTB1, the `.bin` DEVX only)
  and the run of the demonstration: DEV1's `0-5 synthcase-split-twin`, which reaches GD.
- `base` and `ssh-harden` on HTB1, unless D2 says otherwise.
- Persons read from atCGS, signed ORX, the operator's `sudo -iu`, keys per level: GateLevels.
- Any change to `src/adminsys/`: a defect becomes a short ticket.
