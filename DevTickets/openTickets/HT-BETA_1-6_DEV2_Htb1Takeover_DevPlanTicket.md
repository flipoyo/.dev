# Htb1Takeover — asys takes over HTB1 (AlmaLinux), a machine in use, with nothing of DEV1's work lost

*Created: 2026-12-16*

*Branch: HT-BETA*

> **Roadmap:** [TowardsHTBS](../Roadmap/TowardsHTBS_Roadmap.md), step 1, role DEV2. It waits for
> [Molo1Takeover](../archive/20261216_Molo1Takeover_DevPlanTicket.md) archived and for DEV1's written
> agreement. Its archiving is G3 (HTB1 administered), which lets the proof of concept run in the
> final layout on HTB1.

> **Replaces** the HTB1 run of [HostTakeover](../archive/20261216_HostTakeover_DevPlanTicket.md),
> split on 2026-12-16 (short ticket
> [molo1-first-deployment](../archive/.closedUserTicket/20261216_molo1-first-deployment.md)).

> **Owner answers — 2026-12-16:** HTB1 must not be broken. It is partitioned, and DEV1 built a twin
> there. The takeover comes after MOLO1 has proved the recipe. On HTB1, only additive changes are
> applied, and DEV1 signs every line of the plan.

> **Carried from HostTakeover** (owner, 2026-12-14 and 2026-12-15):
> - HTB1 is installed (AlmaLinux) and in use. DEV1 deployed HTAS on it and runs hydrologicalTwin
>   there with its data under DVC. The ORX and DEV1 accounts exist and log in by SSH; DEV2 (the
>   owner) is to be made.
> - DEV1's work on HTB1 includes ht-synthcase-1's tests 8 and 9. In DEV1's home
>   (`~/Programmes/TwinSync/TESTING/…`) DEV1 left:
>   - a DVC store and a served workspace (release `ht-synthcase-1-H1`);
>   - an HTAS server in a `tmux` session on `127.0.0.1:8000` (HTAS `120-poc-server-mask`,
>     `d68ef1a`);
>   - symlinks in `~` (`~/TWIN9_DATASTORE`, `~/twin9-serve`, `~/twin9-htas-work`) that the release
>     still names;
>   - an SSH key limited to `127.0.0.1`.
> - ht-synthcase-1 is a twin of HTB1 like HTAS and HTBS: it gets its account, groups and three
>   places. Moving its run into them is step 0's (synthcase-poc-on-htb1, point 1), after G3.
>   Row 2's *same request* is test 9's: `CHECKS/mask_request.json`, the GeoPackage's SHA-256
>   compared before and after.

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

**Acceptance that remains:** the read-only plan of HTB1 read with DEV1, each line signed, then the
rows of §3 below. Nothing is applied before DEV1 has signed.

## Abstract — read this first

**The one-line version.** After MOLO1, `asys` takes over HTB1:
- it starts with lane H0 (moved here from Molo1Takeover on 2026-12-16): DEV1 told, `/opt/adminSys`
  installed on HTB1 and nothing else, then one read-only `asys plan`, read with the findings of
  MOLO1's first plan;
- the state of HTB1 is saved, so that every change can be undone by hand;
- DEV1 reads the plan and signs each line, and a line DEV1 refuses leaves the declaration;
- only then is it applied, twice;
- test 9's request answers the same before and after.

**What this document is.** What changes on HTB1 and what never does (§1), the acceptance (§2), the
lanes (§3), the decisions for the owner (§4), what stays out (§5).

**Why it exists.** The proof of concept of step 0 runs on HTB1 in the final layout (G3). That needs
HTB1 administered, and HTB1 is a machine in use that nobody may break.

**Who it is for.** The owner, who answers §4. DEV1, who reads and signs the plan of HTB1. The
agents of the `implement Htb1Takeover` run.

**What you need to do with it.** Pile 1, rank 6. Start only after Molo1Takeover is archived. Answer
D1 to D4 before H1. Nothing is applied on HTB1 before DEV1 has signed its plan.

```mermaid
graph TD
    MT["Molo1Takeover archived<br/>recipe proved on MOLO1"] --> H0["H0: DEV1 told, /opt/adminSys,<br/>one read-only asys plan"] --> S
    AG["DEV1's written agreement"] --> AP
    subgraph WA["One wave: HTB1, AlmaLinux"]
        S["H1 save: state of HTB1,<br/>test 9 request before"] --> P["H1 plan, read with DEV1,<br/>each line signed or removed"]
        P --> AP["H1 apply, apply again,<br/>test 9 request after"]
        DPH["DPH docs/06, the HTB1 column"]
    end
    AP --> G3["Gate = G3<br/>HTB1 administered"]
    DPH --> G3

    classDef gate fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class G3 gate;
```

---

## 1. What changes on HTB1, and what never does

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
   - the list of DEV1's running processes (`tmux` sessions, the HTAS server).

   Every change can then be undone by hand.
2. **Only what D2 allows.** The roles on HTB1 are those D2 keeps, never more.
3. **Nothing DEV1 made is removed, moved or reowned** without DEV1's written agreement, line by line
   (D1). `asys` never touches DEV1's files under `~/Programmes/`, the symlinks of test 9, the DVC
   store, the HTAS server or its key: moving them is step 0's (synthcase-poc-on-htb1, points 1 and
   2).
4. **One session open while applying**, as `docs/02` says, so that a refused login can be fixed.

## 2. Acceptance

The evidence is recorded in the CHANGELOG under *Ran on*, the host named `$HTB1` and by its family,
never by its address.

| # | Line | Evidence |
|---|---|---|
| 1 | `asys` runs on HTB1 only from the root-owned `/opt/adminSys`, installed from `asys-dev-beta.cgs` | the install steps quoted (done by Molo1Takeover's H0, checked again) |
| 2 | Nothing of DEV1's work is lost | the plan of HTB1 quoted in full; each `-` or `~` line signed by DEV1 in writing, or removed from the declaration before `apply`; HTAS answers the same request before and after: test 9's `CHECKS/mask_request.json` sent to the HTAS server, the GeoPackage's SHA-256 identical; DEV1's `tmux` sessions still running |
| 3 | HTB1 is administered | two `asys apply` runs, the second `0 to add, 0 to change`; `stat` of the three places of each twin; DEV2 logs in; ORX and DEV1 still log in as before |
| 4 | The data plan holds on HTB1 | `docs/06` HTB1 column; `ls -l` and `getfacl` of each place match it; a USRX is refused a read of `/data/twin/<account>` |
| 5 | The state was saved | rule 1's record, quoted before the first apply |
| 6 | genkey's place | `genkey where` as each twin's account finds `/home/<account>/.cgs/.ukey` |
| 7 | Nothing private is published | `bin/sys check-public` clean on the committed tree |

## 3. The lanes

**One run lane, on purpose.** The run on HTB1 and the documents it corrects both edit
`TUTOS/Install-a-GATE.md`, so they are one lane, in that order. The HTB1 column of `docs/06` has its
own file and is a lane of its own. **Nobody writes outside this tree.** A code defect of `asys`
found on HTB1 is written as a short ticket here and fixed by its own plan.

| Wave | Lane | Waits for | Owns | Delivers |
|---|---|---|---|---|
| A | **H0** HTB1, read-only | Molo1Takeover archived, DEV1 told | no file of the tree: `/opt/adminSys` installed on HTB1 (README, *Getting ready for host installation*), one `asys plan` quoted in full, no `asys apply`; its output opens H1's save and plan. Acceptance: on HTB1 only `/opt/adminSys` was written, and the shell history of the session shows no `asys apply` | H1's inputs |
| A | **H1** HTB1 | H0, Molo1Takeover archived, DEV1's agreement, D1, D2, D3 | the declaration of HTB1 (where Molo1Takeover's D1 says), `TUTOS/Install-a-GATE.md` (only if the run shows a wrong step) | rows 1 to 3, 5 to 7 |
| A | **DPH** data plan, HTB1 | Molo1Takeover archived, D4 | `docs/06-data-on-a-host.md` (its HTB1 column) | row 4 with H1's output |

**Interfaces shared.** None changes. H1 uses `asys` as Molo1Takeover leaves it. DPH reads H1's
output for row 4: the lead hands it over.

**Gate (G3).** Rows 1 to 7 quoted by the orchestrator. Release proposed patch. This plan is
archived and the roadmap updated in the same change.

## 4. Decisions for the owner

Asked with `AskUserQuestion` before the first edit of the lane each one blocks.

- **D1 — The plan of HTB1 proposes to change or remove something DEV1 set up.** Options:
  - (a) stop, and either change the declaration or get DEV1's written agreement line by line;
  - (b) apply what only touches groups and modes, ask for the rest.

  *Recommendation: (a).* **Blocks:** H1.
- **D2 — Which roles run on HTB1.** Options:
  - (a) `gate` only: the twin accounts, their groups and places, the persons. No firewall,
    automatic update, intrusion guard or sshd change on a machine in use;
  - (b) `gate`, then `base` and `ssh-harden` in a second apply, each after DEV1 has read its own
    plan;
  - (c) all three at once.

  *Recommendation: (a), and (b) later if DEV1 asks for it. Only `gate` is needed for G3.*
  **Blocks:** H1.
- **D3 — DEV1 as a declared person on HTB1.** Declaring DEV1 as DEVX of a twin sets DEV1's home to
  `0710` with an ACL and makes `~/twin`. Options:
  - (a) declared, after DEV1 has agreed to that change of home;
  - (b) not declared in this plan, so DEV1 gets DEVX later, by hand or with GateLevels.

  *Recommendation: (a). DEV1 needs DEVX on the twins of HTB1, and `0710` only adds a traverse right
  for the twin accounts.* **Blocks:** H1.
- **D4 — DVC on HTB1.** Options:
  - (a) as DEV1 set it, written down unchanged; moving it is step 0's (synthcase-poc-on-htb1,
    point 2);
  - (b) as Molo1Takeover's D3 decided for MOLO1, moved now.

  *Recommendation: (a). Moving DEV1's data is DEV1's work.* **Blocks:** DPH.

## 5. Out of scope

- Moving ht-synthcase-1, HTAS or HTBS into the places: step 0, after G3, by DEV1.
- `base` and `ssh-harden` on HTB1, unless D2 says otherwise.
- Persons read from atCGS, signed ORX, the operator's `sudo -iu`, keys per level: GateLevels.
- Any change to `src/adminsys/`: a defect becomes a short ticket.
