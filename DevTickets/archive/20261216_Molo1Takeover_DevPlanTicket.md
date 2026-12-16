# Molo1Takeover — the first deployment of asys, on MOLO1 (Debian): a host partitioned by hand, surveyed, then administered, with its places and levels checked

*Created: 2026-12-16*

*Branch: HT-BETA*

> **Done — 2026-12-16 (archived, adminSys 0.6.4).** G4 was reached the same day (Gate A, 0.6.3).
> Owner decision at closing: `synthcase-readiness` leaves this plan and is a new roadmap task to
> allocate; lane C1, row 9 and the `genkey where` check of row 6 go with it. Open findings accepted
> at closing: fail2ban enforcement (finding 9, short ticket `fail2ban-nftables`) and the `/bin/sh`
> shell of the test logins (finding 12, kept). Gate B is the closing gate.

> **Roadmap:** [TowardsHTBS](../Roadmap/TowardsHTBS_Roadmap.md), step 1, role DEV2. It waits for G2
> (HostLevels released) and HostInventory, both reached. Its Gate A is G4 (MOLO1 administered). Its
> archiving lets [Htb1Takeover](../openTickets/HT-BETA_1-6_DEV2_Htb1Takeover_DevPlanTicket.md) start.

> **Replaces** [HostTakeover](../archive/20261216_HostTakeover_DevPlanTicket.md), split on
> 2026-12-16 (short ticket
> [molo1-first-deployment](../archive/.closedUserTicket/20261216_molo1-first-deployment.md)): its
> lane GK, its data plan and its MOLO1 wave are here; its HTB1 run is Htb1Takeover.

> **Owner answers — 2026-12-16:**
> - **HTB1 must not be broken.** It is partitioned, DEV1 built a twin there, and it is in use. This
>   plan never runs `asys apply` on HTB1. Its only act there is one read-only `asys plan` (lane H0),
>   which Htb1Takeover starts from.
> - **MOLO1 is free to break.** It is the first deployment test of `asys` on a real machine.
> - **MOLO1 was partitioned by hand**: `/var`, `/data` and `/home` are in place, and some steps of
>   adminSys may already be done. **Survey, then apply**: the state is recorded before any apply.
>   Each `~` line of the first plan, where `asys` would change something done by hand, is written
>   down as a finding for Htb1Takeover, then applied.
> - **The mimic is ht-synthcase-1 itself, on a branch `MOLO1`.** On it, a `.cgs` is prototyped that
>   deploys on MOLO1 what tests 8 and 9 did on HTB1, but in the three places and under the access
>   rights of the levels. It later either steps up step 0, or serves as a conformity check between
>   step 0 and step 1. The branch is written in ht-synthcase-1's Operating Space, never from here:
>   it is the dependency ticket
>   [synthcase-molo1-cgs](../dependencies/ht-synthcase-1/1-1_synthcase-molo1-cgs.md).

> **Changed — 2026-12-16 (owner, after Gate A).** Three changes, which win over the text below where
> it differs:
> - **Lane H0 (row 10) moves to the start of [Htb1Takeover](../openTickets/HT-BETA_1-6_DEV2_Htb1Takeover_DevPlanTicket.md).**
>   The one read-only `asys plan` of HTB1, DEV1 told first, is that ticket's first step. This plan
>   no longer touches HTB1 at all, and Gate B no longer waits for it.
> - **ht-synthcase-1 is not ready to receive a ticket.** The roadmap task `synthcase-readiness`
>   (to allocate, short ticket `synthcase-readiness`) takes it out of this plan altogether. The
>   dependency ticket synthcase-molo1-cgs stays in `dependencies/` and is transferred only when
>   that task is done. Lane C1 is removed from this plan.
> - **Row 7 holds:** the owner validated the lock and unlock cycle of `secrets/` with genkey (said,
>   2026-12-16; the output was not quoted). Row 8 holds: `ssh molo1` reaches MOLO1 by key with its
>   login and port, since the `Host` block was given its address.

> **Carried from HostTakeover** (owner, 2026-12-14 and 2026-12-15):
> - One kind of install only: `<project>-dev-<branch>.cgs`, with its three kinds of mount:
>   `private/distant`, `private/local` and the project.
> - Handling data properly is what matters: the data of cgitsync and the encrypted register.
> - No container proof. Containers come back later.
> - adminSys follows sshKeyGen's genkey in lane GK: the twin-host role makes
>   `/home/<account>/.cgs/.ukey` instead of `/home/<account>/.ukey`, and the documents unlock the
>   secrets repository with `genkey crypt-unlock`. This lifts, for GK only, the rule that this plan
>   changes nothing in `src/adminsys/` (§6).
> - `$HTB1` and `$MOLO1` carry the address only (roadmap, open point 12): D6.

## Abstract — read this first

**The one-line version.** `asys` has never run on a real machine. It runs first on MOLO1 (Debian), a
host free to break, partitioned by hand. Steps:
- lane GK first brings the twin-host role and the documents in line with genkey;
- MOLO1 is surveyed, then planned, applied, and applied again;
- the data plan is written for MOLO1;
- the places and levels are checked with two test logins.

HTB1 is not touched by this plan. Deploying ht-synthcase-1 on MOLO1 is the later roadmap task
`synthcase-readiness`, not this plan's.

**What this document is.** What adminSys owns on MOLO1 (§1), the data plan (§2),
the acceptance (§3), the lanes and waves (§4), the decisions for the owner (§5), what stays out
(§6).

**Why it exists.** HostTakeover's first `apply` was planned on HTB1, a machine in use. The code reads
what an apply would change there (§1): a person's home mode, the owner of an existing `/data`, the
firewall, automatic updates, password login. A first run on a disposable host finds those surprises
where they cost nothing.

**Who it is for.** The owner, who holds MOLO1 and answers §5. The agents of the `implement Molo1Takeover` run.

**What you need to do with it.** Pile 1, rank 3. Answer D6 and D7 before GK, D1, D2, D5 and D8
before M1, D3 and D4 before DP.

```mermaid
graph TD
    G2["G2: HostLevels released"] --> M1
    INV["HostInventory archived<br/>$MOLO1"] --> M1
    SKG["sshKeyGen 1.1.0<br/>genkey crypt-unlock,<br/>~/.cgs/.ukey, Host blocks"] --> GK
    subgraph WA["Wave A: MOLO1, Debian"]
        GK["GK genkey alignment:<br/>.cgs/.ukey place, unlock by genkey,<br/>D6 login and port"]
        M1["M1 run: survey, install from asys-dev-beta.cgs,<br/>declaration, plan, findings,<br/>apply, apply again"]
        DP["DP data plan<br/>docs/06, the MOLO1 column"]
    end
    GK --> M1
    M1 --> GA["Gate A = G4<br/>MOLO1 administered"]
    DP --> GA
    GA --> GB["Gate B, closing:<br/>rows 1 to 8 and 12,<br/>this plan archived"]
    GB --> HT["Htb1Takeover"]

    classDef gate fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class G2,GA,GB gate;
```

---

## Ticket status

2026-12-16, release 0.6.0: D1-D8 answered; lanes GK and DP delivered (fakes only). Open: M1 is
blocked (secrets still locked on the owner's machine, the `molo1` Host entry has an unresolvable
HostName); M1, C1 and H0 are not started.

2026-12-16, release 0.6.2: **lane M1 started on MOLO1** (Debian 13), the owner running every root
step. Decisions of the session: `smazzarelli`, an undeclared person account on MOLO1, is accepted;
MOLO1 stays free to break; the install is a plain root `git clone` over https of the public repo
(branch HT-BETA) with a pinned root pixi 0.65.0 at `/usr/local/bin/pixi`, no cgitsync on the host
(row 2 below rewritten); the D8 test persons are `apoub-devx` and `apoub-usrx` (`apoub-` marks
throwaway logins). The owner lifted section 6 for one fix: containers are opt-in in `asys`
(apptainer has no Debian 13 candidate, and a missing package stops the apply). Done so far: the
survey and one root plan, no apply.

**Findings of the first root plan on MOLO1, for Htb1Takeover** (57 to add, 3 to change, 31
unchanged, no refusal; never quote the host name the plan printed, nor an address):
1. `apptainer` has no candidate: fixed, `containers` is out of the default package groups.
2. The pixi resource is `+` although a pinned `/usr/local/bin/pixi` 0.65.0 exists, because
   `/etc/profile.d/pixi.sh` is absent; it would install pixi latest over the pinned binary (short
   ticket `pixi-pin`).
3. `~` the existing login `nflipo`: `usermod -a -G as-orx`, the one change to a hand-made state.
4. `~` members of `devx-` and `usrx-` groups show as a change although the groups are made in the
   same run (cosmetic, short ticket `group-members-same-run`).
5. sshd: a cloud-init drop-in already sets `PasswordAuthentication no` and
   `KbdInteractiveAuthentication no`; asys adds `01-adminsys-hardening.conf` with
   `PermitRootLogin no`.
6. No firewall was installed by hand: ufw is installed and enabled with ssh only.
7. `/data` empty, `root:root`, `0755`, already matches. RAID 1 md on every partition, XFS mounted
   `noquota`: relevant to `backup-class-raid1`, and quotas would fail.
8. `acl` is absent until `base` installs it, and `gate` uses `setfacl` after `base`.
9. fail2ban: Debian 13 ships `banaction` nftables (`jail.d/defaults-debian.conf`), nftables is not
   installed and `base` installs only fail2ban, so the jail runs and counts bans but a ban may not
   be enforced (short ticket `fail2ban-nftables`; the owner confirms with the journal and
   `iptables -S`).
10. pixi was replaced by 0.87.0 over the pinned 0.65.0 at the first apply (short ticket `pixi-pin`).
11. The absent pixi `profile.d` snippet was the only reason the `+` stayed in the plan.
12. The test persons' shells are `/bin/sh` (`useradd` without `-s`): decide whether test persons
    get `/bin/bash`.

**Gate A evidence, 2026-12-16** (`/opt/adminSys` at commit c3556c2, 0.6.2; owner-run root steps;
`$MOLO1`, Debian 13).
- *Row 1.* Survey before any apply: RAID 1 md on every partition, XFS `noquota`; `/var` md4,
  `/data` md5 (empty, `root:root` `0755`), `/home` md6; human accounts `debian`, `nflipo` (sudo),
  `smazzarelli` (undeclared, left untouched); password login already off by a cloud-init drop-in;
  no firewall, no `acl`, pixi 0.65.0 only.
- *Row 2.* Plain root `git clone` over https (branch HT-BETA), pinned pixi 0.65.0 at
  `/usr/local/bin/pixi`, `pixi install -e py`, `chown` root, `chmod go-w`; `/opt/adminSys` and
  `asys` are `root:root` `0755`. **The refusal of a group-writable path (AdditionalSpecs §5) was
  not shown on the host.**
- *Row 3.* First plan 57 to add, 3 to change, 31 unchanged (53 to add after the containers fix).
  The `~` lines: `nflipo` gets `as-orx` (the one change to a hand-made state) and the members of
  the two twin groups (cosmetic). The pixi line was `+` and replaced 0.65.0 by 0.87.0.
- *Row 4.* First apply: 56 changes, no failure; a new ssh session by key logged in after
  `ssh-harden` (two terminals open). Second apply `0 to add, 0 to change, 87 unchanged`, 0 applied.
  The drop-in `01-adminsys-hardening.conf` holds `PasswordAuthentication no`,
  `KbdInteractiveAuthentication no`, `PermitRootLogin no`, `PubkeyAuthentication yes`.
- *Rows 5 and 6.* Places, modes and the level checks are in `docs/06` section 5. `.cgs` is `0755`
  as found (D7), `.cgs/.ukey` `0700` and empty, no `/home/ht-synthcase-1/.ukey`; the homes of
  `nflipo` and `smazzarelli` stay `0700`. Services `ufw`, `chrony`, `fail2ban`, `ssh` and
  `unattended-upgrades` are active. Row 6's `pixi run test` and `lint-py` pass on the workstation
  (530 passed); `genkey where` as the twin's account was not run.
- *Row 11.* `check-public` shows only its two old warning kinds on the tracked files.

**Closed — 2026-12-16, release 0.6.4 (Gate B).** The owner took ht-synthcase-1 out of this plan:
`synthcase-readiness` is a roadmap task to allocate, and the dependency ticket synthcase-molo1-cgs
stays in `dependencies/` until it is done. Moved with it: lane C1, row 9, and row 6's `genkey where`
as the twin's account (it needs an installed twin), with `docs/06`'s worked example and `TUTOS`
*Step 6* checked on a real twin. Row 10 is Htb1Takeover's first step. Row 7 holds: the owner
validated the lock and unlock cycle of `secrets/` (said, not quoted), and `asys hosts list` answers
*locked* after a relock, as expected. Row 8 holds: `ssh molo1` reached MOLO1 (Debian 13) by key with
its login and port. Row 12 is done: CLAUDE.md, `.localSpec/AGENT.md` (*Dev*), AdditionalSpecs §1
and `audit.md` row 2 now cite this plan (archived) and not AsPackageFinal. Open, accepted by the
owner: finding 9 (`fail2ban-nftables`) and finding 12 (the test logins keep `/bin/sh`).

## 1. What adminSys owns on MOLO1, and does on HTB1

| Host | Family | Today | After this plan |
|---|---|---|---|
| MOLO1 | Debian | partitioned by hand: `/var`, `/data`, `/home` in place; some of what `base`, `ssh-harden` or `gate` would make may exist (the survey says) | administered by `asys` from its declaration: the first run of `os/debian` on a real machine (audit.md row 2); ht-synthcase-1 declared as a twin, with its account, groups and three places; test logins at each level (D8). Deploying the twin itself is `synthcase-readiness`'s |
| HTB1 | RHEL (AlmaLinux) | installed by hand and in use: HTAS and ht-synthcase-1's tests 8 and 9 by DEV1, with DVC data | **not touched by this plan**. Its read-only plan and its takeover are Htb1Takeover's |

**What an apply would change on a host prepared by hand.** Read in the code on 2026-12-16. On
MOLO1, each one is accepted. On HTB1, each one is a reason for Htb1Takeover's safety rules:

| Role | What it would do to an existing state |
|---|---|
| `gate` (twin-host) | sets an existing `/data` and `/data/twin` to `root:root`, `0755`; sets the home of each declared person to `0710` with an ACL `u:<account>:--x`, and makes `/home/<login>/twin`; sets the shell of an existing twin account to `/bin/bash`; keeps the members of `devx-<account>` and `usrx-<account>` to those declared |
| `base` | installs the default package groups and pixi; enables the firewall with only the `ssh` service open, time sync, the intrusion guard and automatic security updates |
| `ssh-harden` | writes an sshd drop-in that turns off password and keyboard-interactive login and root login; refused only when an account has no authorized key |

`asys plan` only queries: only `apply` runs a command (`src/adminsys/engine/apply.py`). That is
what makes Htb1Takeover's H0 safe.

**One install path.** adminSys reaches each host from `.config/asys-dev-beta.cgs`: the project,
`private/distant` (read-only tools and shared specs) and `private/local` (`.memory`,
`.omniscience`, the agentic mounts). `asys` runs as root only from the root-owned `/opt/adminSys`
(AdditionalSpecs §5), for `plan` as for `apply`. What becomes of `.config/asys.cgs` is D2.

## 2. The data plan of a host

Written in a new user document, `docs/06-data-on-a-host.md`. It has one column per host: MOLO1 here,
HTB1 added by Htb1Takeover. For each kind of data it says:
- where it lives;
- who may read and write it;
- where its backup goes;
- how it moves to another host.

The worked example of ht-synthcase-1 on MOLO1 goes with the roadmap task `synthcase-readiness`.

| Data | Place (HostLevels §8.13) | Read and written by | Backup and move (as D3, D4 decide) |
|---|---|---|---|
| A twin's sensitive data | `/var/twin/<account>` | the twin's account, under ORX | outside Git; D4 |
| A twin's development data and published outputs (`.bin`), its DVC store and workspace | `/data/twin/<account>` | the twin's DEVX group; written by the ORX run | DVC: cache and store as D3 says; the State that names them is in `.memory` |
| `.cgitsync/.memory` and `.omniscience` of the twin's Operating Space | inside the Operating Space, under the place its `.cgs` gives | the twin's account; DEVX through Git | pushed to their private remotes by `pixi run cgitsync push --private`; recomposed elsewhere from there |
| The answer to a user | `/home/<login>/twin/<account>` | the twin writes, the person reads | not backed up by adminSys |
| The inventory and the host declarations | the secrets repository, git-crypt, mounted at `secrets/` (HostInventory) | the admin's own machine | its private remote, encrypted |
| The twin's sensitive data in Git | a git-crypt repository of the twin, checked out under `/var/twin/<account>` | the twin's account, unlocked by `genkey crypt-unlock` | its private remote, encrypted |
| The git-crypt keys | the sealed files `<uid>.ukey` and `<uid>.crypt.ukey`, copied into `/home/<account>/.cgs/.ukey` for a session (sshKeyGen 1.1.0, its card 05 *On a host*); the repository key sits in `.git/git-crypt/` until `genkey crypt-lock` | the twin's account | the owner's UniversalKey and crypt store; the two sealed files stay on the host after `crypt-lock` until removed by hand, and `docs/06` says so; a symmetric key passes through the host for the proof of concept, GPG mode in 2027 (`git-crypt-gpg`) |

The `.memory` risk of atCGS's note is accepted for the proof of concept (owner, 2026-12-14) and the
document says so.

## 3. Acceptance

The evidence is recorded in the CHANGELOG under *Ran on*. Each host is named `$MOLO1` or `$HTB1`
and by its family, never by its address.

| # | Line | Evidence | Wave |
|---|---|---|---|
| 1 | MOLO1 is surveyed before any apply | `lsblk -f` and `findmnt` of `/var`, `/data`, `/home`; `stat` and `getfacl` of those three and of anything under `/data`; the human accounts and groups (`getent`); `sshd -T` for the settings `ssh-harden` writes; the firewall's state; quoted before the first `apply` | A |
| 2 | `asys` runs on MOLO1 only from the root-owned `/opt/adminSys`, installed by a root `git clone` over https of the public repository (branch HT-BETA) and a pinned root pixi at `/usr/local/bin/pixi`, no cgitsync on the host (README, *Getting ready for host installation*) | the install steps quoted; a group-writable folder of the path gives the refusal of AdditionalSpecs §5 | A |
| 3 | What was done by hand is known | the first `asys plan` on MOLO1, quoted in full; each `~` line listed with the state it changes, and the lines the survey shows already satisfied; the list is handed to Htb1Takeover | A |
| 4 | MOLO1 is administered | two `asys apply` runs, the second `0 to add, 0 to change`; `stat` of the three places of the twin; the ORX login logs in by key after `ssh-harden` | A |
| 5 | The data plan holds on MOLO1 | `docs/06` MOLO1 column; `ls -l` and `getfacl` of each place match it; with the test logins of D8: a DEVX writes in `/data/twin/<account>` and is refused a read of `/var/twin/<account>`, a USRX is refused a read of `/data/twin/<account>` | A |
| 6 | The UniversalKey place is genkey's | `asys plan` of the twin-host role makes `/home/<account>/.cgs/.ukey`, empty, `<account>:<account>`, `0700`, and no `/home/<account>/.ukey`; `pixi run test` and `pixi run lint-py` pass, the secret guard allowing that one string; *`genkey where` as the twin's account, on MOLO1, moved to `synthcase-readiness`: it needs an installed twin* | A |
| 7 | The secrets repository is unlocked by genkey | `docs/04-secrets-git-crypt.md`, the header of `.config/asys-dev-beta.cgs`, `docs/secrets-repository-template/README.md`, `as-dev.md` and CLAUDE.md say `genkey crypt-add` once, then `genkey crypt-unlock secrets` and `genkey crypt-lock`; the owner's machine shows `secrets` `unlocked` in `cgitsync status` after `genkey crypt-unlock`; `git-crypt unlock` with a key file stays only as the way back | A |
| 8 | `ssh` reaches a host with its login and port | as D6 decides; quoted with `ssh` to `$MOLO1` or `molo1`, never the address | A |
| 9 | *(moved to the roadmap task `synthcase-readiness`, 2026-12-16)* ht-synthcase-1 conforms on MOLO1 | synthcase-molo1-cgs reported done. Installed from branch `MOLO1` as the twin's account, its `.cgs` puts each mount where AdditionalSpecs §8.13.2 says (`findmnt` or `realpath` of each); release H1 restored byte for byte (the SHA-256 of its 24 files equal to test 9's); nothing in a person's home but `/home/<login>/twin/<account>`; the checks of row 5 hold with the real files; a fresh `asys plan` after the twin's install still ends `0 to add, 0 to change` | B |
| 10 | *(moved to Htb1Takeover, 2026-12-16: its first step)* | HTB1 is untouched by this plan: no command is run on `$HTB1` here | — |
| 11 | Nothing private is published | `bin/sys check-public` clean on the committed tree at each gate | A, B |
| 12 | The specs no longer cite AsPackageFinal | CLAUDE.md (*adminSys*), `.localSpec/AGENT.md` (*Dev*), AdditionalSpecs §1 and audit.md row 2 cite this plan (archived) instead; done at Gate B, 2026-12-16 | B |

## 4. The lanes

**GK comes first in wave A.** M1's first `apply` runs the twin-host role on MOLO1, so the
UniversalKey place must be genkey's before it. GK and M1 both edit `TUTOS/Install-a-GATE.md` and the
header of `.config/asys-dev-beta.cgs`, so GK is merged before M1 starts.

**One run lane per host.** A run on one real machine and the documents it corrects both edit
`TUTOS/Install-a-GATE.md`: the run fixes a step that fails, and the documents add *Ran on*. So they
are one lane, in that order. The data plan has its own file and is a lane of its own.

**Nobody writes outside this tree.** ht-synthcase-1's branch `MOLO1` is the dependency ticket
synthcase-molo1-cgs, carried by `transfer ticket`. A code defect of `asys` found on MOLO1 is written
as a short ticket here and fixed by its own plan.

| Wave | Lane | Waits for | Owns | Delivers |
|---|---|---|---|---|
| A | **GK** genkey alignment | sshKeyGen 1.1.0 (released), D6, D7 | `src/adminsys/roles/twin_host.py` (`HIDDEN_DIR`), `tests/test_role_twin_host.py`, `tests/guards/guardlib.py` (the one allowed string), AdditionalSpecs §8.6, §8.11 row 18, §8.13 and the twin-host example, `digest.md` (the guard line), `docs/04-secrets-git-crypt.md`, `docs/secrets-repository-template/README.md`, `as-dev.md` (the secrets mount), CLAUDE.md (*Layout*), and, before M1, `TUTOS/Install-a-GATE.md` and the header of `.config/asys-dev-beta.cgs`; `src/adminsys/hosts.py` only if D6 is (b) | rows 6 to 8 |
| A | **M1** MOLO1 | G2, HostInventory, GK merged, D1, D2, D5, D8 | the declaration of MOLO1 (where D1 says), `TUTOS/Install-a-GATE.md` (a section *A host prepared by hand*, from the survey), the header of `.config/asys-dev-beta.cgs` (only if the run shows a wrong step), the line of AdditionalSpecs §8.15 that says where a declaration lives (D1) | rows 1 to 4, 11 |
| A | **DP** data plan | G2, D3, D4 | new `docs/06-data-on-a-host.md`, `docs/02-accounts-and-access.md` | §2, row 5 with M1's output |
| — | ~~C1~~ conformity | removed 2026-12-16: it goes with the roadmap task `synthcase-readiness` | — | — |
| — | ~~H0~~ HTB1, read-only | moved to the start of Htb1Takeover (2026-12-16) | — | — |

**Interfaces shared.** One changes, frozen by the orchestrator before GK starts: the UniversalKey
place of AdditionalSpecs §8.6 and §8.13, from `/home/<account>/.ukey` to
`/home/<account>/.cgs/.ukey` (genkey's `~/.cgs/.ukey`). No host was applied with the old place, so
nothing migrates. If D6 is (b), the output of `asys hosts env` (AdditionalSpecs §8.15) changes too.
Towards ht-synthcase-1, the interface is the rule of AdditionalSpecs §8.13.2 (frozen at G1), the
twin's account (D5) and the place of its DVC store (D3). They are written into synthcase-molo1-cgs
before its transfer, and changed afterwards only by a new request. DP reads M1's output for row 5:
the lead hands it over, and DP edits no file of M1.

**Gates.**
- *Gate GK*: rows 6 to 8 quoted, before M1 starts. Release proposed minor: the place the twin-host
  role makes changes.
- *Gate A (G4)*: rows 1 to 5 and 11 quoted by the orchestrator. Release proposed patch: documents
  and install header. MOLO1 is administered, and step 0's
  points on MOLO1 are open.
- *Gate B* (the closing gate): rows 1 to 8 and 12 quoted; rows 9 and 10 moved, row 6's one check
  moved. Release patch (0.6.4). This plan is archived and the roadmap updated, all in the same
  change. G4 was reached on 2026-12-16.

## 5. Decisions for the owner

Asked with `AskUserQuestion` before the first edit of the lane each one blocks.

**ANSWERED 2026-12-16** (owner): D1 (a), with the note that `secrets/hosts/<NAME>.toml` holds the
declarations of PUBLIC twins' hosts (private-twin repository not built, see short ticket
private-twin-places); D2 (a); D3 (a) store `dvc-store/` and cache `.dvc-cache/` under
`/data/twin/<account>`; D4 (a), risk written in docs/06, short ticket backup-class-raid1; D5 (a)
`ht-synthcase-1`; D6 (a); D7 (b) `.cgs` default mode, only `.cgs/.ukey` `0700` (private-twin
`.cgs/.private` not built); D8 (a) owner as ORX plus two locked test persons, checks by `sudo -u`.
The interface of the places is frozen in AdditionalSpecs §8.6, §8.13.2, §8.13.5, §8.15.1.

- **D1 (ANSWERED) — Where a host's declaration lives** (AsPackage's D5, left open). It names a host and its
  twins. Options:
  - (a) `secrets/hosts/<NAME>.toml` in the secrets repository (HostInventory), next to the
    inventory;
  - (b) a private repository of declarations, mounted by `asys-dev-beta.cgs`;
  - (c) only on the host, outside Git.

  *Recommendation: (a). One encrypted place for everything about the hosts, and no new repository
  before 2027.* **Blocks:** M1.
- **D2 (ANSWERED) — What becomes of `.config/asys.cgs`** (the server install, no agentic mount). Options:
  - (a) kept and frozen, unused in step 1, revisited with GateLevels;
  - (b) removed now, `-dev-` being the only install.

  *Recommendation: (a). Removing a published install is a step-2 decision.* **Blocks:** M1.
- **D3 (ANSWERED) — Where DVC keeps a twin's cache and store on a host.** Options:
  - (a) the store and the cache under `/data/twin/<account>` (for example `dvc-store/` and
    `.dvc-cache/`);
  - (b) a cache shared by the twins of a host, under `/data/dvc-cache`.

  *Recommendation: (a). A shared cache crosses twins, and DEVX on one twin gives nothing on
  another.* HTB1, as DEV1 set it, is Htb1Takeover's D4. **Blocks:** DP, and the transfer of
  synthcase-molo1-cgs.
- **D4 (ANSWERED) — Backup of `/var/twin/<account>`.** Options:
  - (a) none in step 1, said in `docs/06`;
  - (b) a nightly copy to an encrypted place D4 names.

  *Recommendation: (a) for the proof of concept, with the risk written down.* **Blocks:** DP.
- **D5 (ANSWERED) — The account of ht-synthcase-1**, the same later on HTB1. At most 27 characters, lower
  case. Options:
  - (a) `ht-synthcase-1`, the project's name: the groups are `devx-ht-synthcase-1` and
    `usrx-ht-synthcase-1`;
  - (b) a short one, such as `htsynth`.

  *Recommendation: (a). The place reads `/data/twin/ht-synthcase-1`, and nobody has to translate.*
  **Blocks:** M1, and the transfer of synthcase-molo1-cgs.
- **D6 (ANSWERED) — How `ssh` reaches a host with its login and port** (roadmap, open point 12). `$HTB1` and
  `$MOLO1` carry the address only, so `ssh $MOLO1` uses the local login and port 22 and ignores the
  `login` and `port` of `hosts.toml`. Options:
  - (a) genkey's `Host` blocks: `genkey create --server molo1 --hosts-file secrets/hosts.toml` on
    the admin's machine writes `Host molo1` with the address, port and login. `ssh molo1` is the
    documented way, and `$MOLO1` stays the bare address for scripts;
  - (b) `asys hosts env` exports `<login>@<address>`, and the port through a second variable.

  *Recommendation: (a). adminSys writes no `Host` block (AdditionalSpecs §8.15), genkey does, and
  nothing in `src/adminsys/` changes.* **Blocks:** GK.
- **D7 (ANSWERED) — The mode of `/home/<account>/.cgs`**, the parent of the UniversalKey place, when the
  twin-host role makes it. Options:
  - (a) `0700`, `<account>:<account>`, like `.ukey`;
  - (b) made with the account's default mode, only `.ukey` set to `0700`.

  *Recommendation: (b). `~/.cgs` also holds the Operating Spaces a person installs, and genkey
  itself only sets `.ukey` to `0700`.* **Blocks:** GK.
- **D8 (ANSWERED) — Who holds each level on MOLO1.** Options:
  - (a) the owner as ORX, plus two test logins declared as persons, one DEVX and one USRX of
    ht-synthcase-1, locked as every person `asys` makes is; the checks of rows 5 and 9 run through
    `sudo -u` from the ORX session;
  - (b) the real persons of step 0 (DEV1 as DEVX), which needs DEV1 on MOLO1.

  *Recommendation: (a). MOLO1 is a test bed, and DEV1 is not needed there before step 0 asks.*
  **Blocks:** M1.

## 6. Out of scope

- **Any `asys apply` on HTB1**, and any change on HTB1 but `/opt/adminSys`: Htb1Takeover.
- ht-synthcase-1's branch `MOLO1` itself: the dependency ticket synthcase-molo1-cgs. Whether it
  later steps up step 0 or stays a conformity check is decided with DEV1 (roadmap, open point 16).
- The HTAS and HTBS installs, cawaqs, cawaqsviz, the pipeline, the grading of the `.bin`: step 0,
  in their projects.
- The laptops.
- Persons read from atCGS, signed ORX, the operator's `sudo -iu`, keys per level: GateLevels.
- Containers, quotas, a third host.
- Any change to `src/adminsys/` other than lane GK's and one more (owner, 2026-12-15; lifted once on
  2026-12-16 for containers opt-in in `os/packages.py`): a defect found on MOLO1
  becomes a short ticket.
- Anything in sshKeyGen: genkey is used as released (1.2.0).
