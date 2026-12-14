> **Dropped — 2026-12-14, owner's decision.** Superseded, never implemented. The roadmap TowardsHTBS was cut into three steps.
> Wave A, with levels declared by hand and the three data places (`/var`, `/data`,
> `/home/<usr>/twin`), is the plan HostLevels (step 1). Waves B and C, which read roles from atCGS
> and sign ORX, are the plan GateLevels (step 2, 2027). Nothing of this plan was implemented.

# MachineLevels — ORX, DEVX and USRX on a GATE, split per twin, read from atCGS and never widened

*Created: 2026-12-13*

*Branch: HT-BETA*

> **Roadmap:** [TowardsHTBS](../Roadmap/TowardsHTBS_Roadmap.md), role DEV1. Wave A waits for its gate
> G1 (atCGS RolesClarification D2 answered); waves B and C for G4 (atCGS 2.1.0).

> **From the short ticket** [machine-levels](../archive/.closedUserTicket/20261213_machine-levels.md)
> (atCGS, plan RolesClarification), closed in the change that wrote this plan.

> **Owner answers — 2026-12-13**, asked while writing this plan:
> - **Priority: 1-1**, to be checked against atCGS and HydrologicalTwinBetaSeries (assessment
>   below). AsPackageFinal moves to 1-2.
> - **Roles read: both, file first.** `asys` reads a `--roles` file when one is given. Otherwise
>   it runs `cgs <LAYER> roles show --json` itself.
> - **`/dat` is the typo.** There is one `/data`. The ORX level keeps `/var` and `/home`, and
>   `/data` becomes the root-owned parent of the per-twin areas.
> - **The public area keeps its path**, `/data/twin/<account>`. Only its group changes, from the
>   shared `as-dev` to the DEVX group of that twin. The ticket's `/data/<twin>` is read as a
>   shorthand. The private area `/var/twin/<account>` is unchanged.

## Abstract — read this first

**The one-line version.** adminSys's machine levels are still called ORX, DEV and USR. They give one
shared `as-dev` group and one `/data` to every twin of a GATE, so the developer of twin A can
write into the data of twin B. This plan renames the levels ORX, DEVX and USRX. It gives each
twin its own DEVX and USRX groups and areas, fixes the `/dat` typo, and then reads each person's
role per twin from atCGS (`roles show`, atCGS 2.1.0) and derives their machine level from it.
That level never reaches another twin, and ORX is never derived: it comes only from a GATE
declaration that the Owner signed.

**What this document is.** The priority assessment (§1), what changes (§2), the acceptance with
its evidence (§3), the lanes, waves and gates (§4), the decisions for the owner (§5) and what
stays out (§6).

**Why it exists.** atCGS's plan RolesClarification sets the vocabulary on two axes and sent this
ticket. AsPackage §3.3 had left the spelling open (its D3) and took "the highest profile wins"
across all hosted twins, which is the leak.

**Who it is for.** The owner, who answers §5, and the lead, orchestrator and workers of the
`implement MachineLevels` run.

**What you need to do with it.** Pile 1, rank 1. Wave A needs nothing from atCGS and is
released at Gate A. **AsPackageFinal starts after Gate A**, so its container proof runs the
final layout. Waves B and C wait for atCGS 2.1.0 to be released and may run after
AsPackageFinal. Answer D2, D5 and D7 before wave A, and the rest before wave B.

```mermaid
graph TD
    F0["F0 freeze, orchestrator<br/>AdditionalSpecs 8.13, digest lines,<br/>the /dat line of 8.6"] --> A1
    subgraph WA["Wave A, no atCGS needed"]
        A1["LV levels · GT declaration · TH roles<br/>ORX DEVX USRX, groups per twin"]
        A1 --> A2["JA docs<br/>TUTOS, README asys section"]
    end
    A2 --> GA["Gate A: merge, fakes, guards,<br/>check-public, release"]
    GA -.->|"may start"| APF["AsPackageFinal<br/>(1-2)"]
    GA --> W["atCGS 2.1.0 released<br/>(RolesClarification)"]
    W --> F1["F1 freeze, orchestrator<br/>cites atCGS roles show"]
    subgraph WB["Wave B"]
        F1 --> B["RD reader · DV derive and members<br/>SG signed ORX · SV operator (D4)"]
    end
    B --> GB["Gate B: merge, fakes,<br/>two-twin leak test"]
    GB --> JC["Wave C: JC docs"]
    JC --> GC["Gate C: release, close"]

    classDef gate fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class F0,F1,GA,GB,GC gate;
```

---

## 1. Why rank 1-1: the view from atCGS and HydrologicalTwinBetaSeries

- **atCGS.** RolesClarification (atCGS 1-2) exists to separate the repository roles (OPX, DEV, USR,
  PUB) from the machine levels (ORX, DEVX, USRX). It states that the next GATE cannot be set up
  without it. Its read interface, `cgs <LAYER> roles show --json`, comes in atCGS 2.1.0, behind
  DevSpecConformity (atCGS 1-1, a MAJOR). The renaming and the per-twin split do not need that
  interface, only the vocabulary, so adminSys can do them now. The reading waits.
- **HydrologicalTwinBetaSeries.** None of its open plans waits on a GATE (its 1-1 is
  HtbsPixiRebalance). But it is one of the twins a shared GATE will host next to HTAS, and the
  leak this plan closes is between two such twins. It must be closed before the first GATE hosts
  both.
- **AsPackageFinal.** Its row 2 proves the `gate` role on a container with a GATE file of two
  twins. Run first, it would prove the shared `as-dev` layout that this plan removes, and the row
  would have to be run again. With Gate A first, the proof covers the final layout.
- **Hence**: this plan at 1-1, AsPackageFinal at 1-2 waiting for Gate A only. Waves B and C
  depend on atCGS's calendar and never hold AsPackageFinal back.

## 2. What changes

The names (ORX, DEVX, USRX, OPX, DEV, USR, PUB, the Owner) and the derivation are atCGS's, from its
AdditionalSpecs §9 (RolesClarification I1). adminSys **cites** them and never copies their
definitions. adminSys owns what each level contains on a machine: groups, directories, modes
and ACLs.

**Wave A, the layout (no person yet).**

| Item | Today (0.3.0) | After wave A |
|---|---|---|
| Level names | `ORX`, `DEV`, `USR` (`levels.py`, `gate/schema.py` `LEVEL_NAMES`) | `ORX`, `DEVX`, `USRX`. The old spellings are refused with a message that names the new one |
| ORX directories | `/var`, `/dat` (`root:as-orx 2770`), `/home` | `/var`, `/home` (`root:root 0755`). **`/dat` is gone** (the typo of AsPackage §3.3) |
| `/data` | `root:as-dev 2770`, the DEV level's | `root:root 0755`, the parent of the per-twin areas, made with the first twin |
| `/data/twin` | `root:as-dev 2775` | `root:root 0755` |
| Public area `/data/twin/<account>` | `<account>:as-dev 2770` | `<account>:<DEVX group of that twin> 2770`, read by its USRX group through an ACL (D7) |
| Groups | `as-orx` (and `wheel`/`sudo`), `as-dev`, `as-usr`, one each per GATE | `as-orx` (and `wheel`/`sudo`); **per twin** one DEVX and one USRX group, named as D2 decides |
| Private area `/var/twin/<account>`, `/home/<account>/.ukey` | as frozen in AdditionalSpecs §8.6 | unchanged |
| GATE TOML `[gate] level` | `ORX`, `DEV` or `USR`, one level for the whole GATE | as D5 decides |

**Wave B, the persons (needs atCGS 2.1.0).**

- **Reading** (the owner's answer): `asys plan|apply GATE.toml --roles FILE` reads a file in the
  JSON shape of `roles show --json`. Without `--roles`, `asys` runs the command itself, as D9
  says. The JSON's keys are cited from atCGS's spec as released, never guessed. A twin listed with
  `"role": null` and an `"error"` gives a **refusal** for that twin, never a guess. adminSys never
  writes to atCGS.
- **Derivation, per twin, never widened**: OPX or DEV on twin T gives DEVX on T. USR gives USRX
  on T. PUB gives nothing. A role on T gives nothing on any other twin, and nothing on the
  GATE as a whole. "The highest profile wins" is removed. If atCGS ever returns ORX as a derived
  level, that is a refusal.
- **ORX**: only the logins listed in the GATE declaration, and only when the declaration's
  signature by the Owner checks against the Owner's key that atCGS names (D3). An unsigned or
  badly signed declaration that grants ORX is a refusal, so nothing runs (AdditionalSpecs §8.7).
- **Members**: each person's Unix account joins the groups that their levels give, as D1, D6 and D8
  decide. Leaving a group is a `~` change, so the frozen `Change` kinds hold.
- **What OPX on T gets on the GATE** (`sudo -iu` to T's account, restarting T's services): as D4
  decides.

**The AsPackage §3.3 line.** AsPackage is archived history and is not edited. The correction
lands where the layout is authoritative: AdditionalSpecs §8.6 (by F0), `levels.py`, and the
TUTOS.

## 3. Acceptance

The evidence is on fakes: the container proof of the merged layout is AsPackageFinal's row 2,
which now runs it. The CHANGELOG says so.

| # | Line | Evidence that closes it | Lane |
|---|---|---|---|
| 1 | The machine levels are ORX, DEVX and USRX, and nothing in `src/`, `tests/` or the user documents names a machine level DEV or USR | `tests/test_levels.py` and `tests/test_schema.py`: an old spelling is refused, with the new one named. A `git grep` quoted by the orchestrator finds no machine level spelled DEV or USR outside the CHANGELOG | LV, GT, JA |
| 2 | No `/dat` anywhere, and `/data` and `/data/twin` are root-owned `0755` | `tests/test_levels.py`, `tests/test_role_twin_host.py`. `git grep -w /dat` is empty outside the CHANGELOG and `tests/test_directory.py`, where `/dat` is only an arbitrary path | LV, TH |
| 3 | DEVX on one twin gives nothing on another | `tests/test_role_twin_host.py`: with twins A and B, A's public area belongs to A's DEVX group only, B's to B's, and no ACL, group or directory of B names a group of A. In wave B, `tests/test_derive.py` and `tests/test_role_gate.py` show that a person who is DEV on A only joins A's DEVX group and no other | TH, DV |
| 4 | Roles are read from atCGS, never written | A `--roles` file in the shape of the atCGS 2.1.0 spec gives the expected plan. Without it, the command is run through the runner (a fake answers it in tests). A `role: null` twin gives a refusal. `tests/guards/` show that no code path writes to atCGS or opens a key | RD |
| 5 | ORX is never derived and comes only from a declaration signed by the Owner | With a declaration that is unsigned, badly signed, or signed by a key other than the one atCGS names, every ORX grant is a refusal and `asys apply` runs nothing. An atCGS answer that derives ORX is a refusal | SG, DV |
| 6 | The guards pass unchanged, except for one allowance that F1 may freeze (a new line of AdditionalSpecs §8.11 row 18) if the signature check trips the secret guard | `tests/guards/` | orchestrator |
| 7 | `check-public` is clean on the committed tree, at each gate | `bin/sys check-public` on a clean checkout | orchestrator |

## 4. The lanes

Run by parallel workers under one orchestrator
([AgentConduct.md](../../../../.distant/dev-sync/AgentConduct.md) §4.3). The lead creates each
worktree from the committed HEAD (`git worktree add .claude/worktrees/<lane> -b lane-<lane>
HEAD`), checks its base with `git log -1`, and removes it and its branch once merged. A worker that
needs a change outside its files stops and reports, and the orchestrator amends the freeze.
**Nobody writes outside this tree**: work atCGS or sshKeyGen must do becomes a short ticket in
`DevTickets/dependencies/<name>/`, written then and not before, and moved only by `transfer
ticket`.

**F0, before wave A.** The orchestrator first checks that atCGS's RolesClarification has its D2
(the spelling ORX, DEVX, USRX) answered; until then F0 does not start. It then writes
AdditionalSpecs §8.13 *Machine levels*. It holds the names, cited from atCGS's AdditionalSpecs §9
when that section exists, and from the plan RolesClarification until then. It holds the shape of `Level` for ORX, DEVX and USRX, and how
a per-twin group name is built (D2). It says whether `Gate.level` stays, fixed to ORX, so that
`cli.py` and `engine/plan.py` stay untouched (proposed), or goes, which brings both files into
lane GT. It holds the TOML of wave A (D5) and the directory table of §2. F0 also corrects
§8.6 (the `/dat` line, the `as-dev` public group), the comment `"directory /dat"` in
`src/adminsys/core/change.py`, and adds the digest lines: *a machine level is derived per twin,
ORX never is*, and *asys reads roles from atCGS, never writes them*. It holds no logic.

**F1, before wave B, once atCGS 2.1.0 is released.** The orchestrator reads atCGS's AdditionalSpecs
§9 as released and writes §8.14 *Roles from atCGS*. It holds the JSON keys it cites, the
`--roles` option of `asys plan` and `asys apply`, the command of D9, the signature format and
where the Owner's key comes from (D3), the persons in the TOML (D1), the membership resource
(D6, D8) and the refusals. If the released interface lacks what D1 needs, F1 stops and a
dependency ticket for atCGS is written.

**Not a lane, written at the gates by the orchestrator:** `pixi.toml`, `pyproject.toml`,
`lib/common.sh` and the README title (version), `CHANGELOG.md`, `pixi.lock`, AdditionalSpecs
§8.13 and §8.14, the digest, and the private specs (`AGENT.md` of `.localSpec`, `audit.md`).

| Wave | Lane | Waits for | Owns | Delivers |
|---|---|---|---|---|
| A1 | **LV** levels | F0, D2 | `src/adminsys/levels.py`, `tests/test_levels.py` | ORX, DEVX, USRX, the per-twin groups, ORX without `/dat` |
| A1 | **GT** declaration | F0, D5 | `src/adminsys/gate/schema.py`, `src/adminsys/gate/load.py`, `tests/test_schema.py`, `tests/test_load.py` (and `cli.py`, `engine/plan.py`, `tests/test_plan.py` only if F0 drops `Gate.level`) | the TOML of wave A, old spellings refused with the new one named, account length bounded for D2 |
| A1 | **TH** roles | F0, D2, D7 | `src/adminsys/roles/twin_host.py`, `src/adminsys/roles/gate.py`, `tests/test_role_twin_host.py`, `tests/test_role_gate.py` | per-twin groups, `/data` and `/data/twin` root `0755`, public area with its twin's DEVX group and USRX ACL, the two-twin test of §3 row 3 |
| A2 | **JA** docs | merge of A1 | `TUTOS/Install-a-GATE.md`, `TUTOS/Config-server-Infra-DigitalTwin.md`, the `asys` section of `README.md` | the level table, the TOML keys and the layout as merged |
| B | **RD** reader | Gate A, F1, D9 | new `src/adminsys/gate/roles.py`, `src/adminsys/cli.py` (the `--roles` option only), `tests/test_roles_read.py`, `tests/test_cli.py` | the file first, else the command; refusals for `role: null`; never writes |
| B | **DV** derive and members | Gate A, F1, D1, D6, D8 | new `src/adminsys/gate/derive.py`, new `src/adminsys/resources/membership.py`, `src/adminsys/roles/twin_host.py`, `tests/test_derive.py`, `tests/test_membership.py`, `tests/test_role_twin_host.py` | the per-twin derivation, the accounts and memberships of persons, leaving a group as `~` |
| B | **SG** signed ORX | Gate A, F1, D3 | new `src/adminsys/gate/signature.py`, `src/adminsys/gate/load.py`, `src/adminsys/roles/gate.py`, `tests/test_signature.py`, `tests/test_load.py`, `tests/test_role_gate.py` | ORX only from a declaration signed by the Owner, refusals otherwise |
| B | **SV** operator | Gate A, F1, D4 (a or b; none for c) | as F1 freezes it: the family files under `src/adminsys/os/` for the sudoers rule's text, and a resource that writes it (the `File` of AsPackageFinal when it has merged) | OPX on T reaches T's account (and restarts T's services under D4 b), and nothing else |
| C | **JC** docs | Gate B | the files of JA | the persons, the roles file, the signature, the derivation table |

**Files two lanes would both edit.** In wave A, none. In wave B, `src/adminsys/gate/roles.py`
(RD) is imported by `derive.py` (DV) through F1's frozen signature, with a stub until RD merges.
`src/adminsys/roles/twin_host.py` was TH's in wave A and is DV's in wave B. `roles/gate.py` and
`gate/load.py` are SG's in wave B. Waves never overlap, so no file has two owners at once. If D4
chooses (b) or (c) and AsPackageFinal is running at the same time, SV's family files collide with
AsPackageFinal's lane F1: the lead runs SV after that lane merges. `tests/guards/` has no owner
here and must pass unchanged, except for the row-18 amendment F1 may freeze.

**Interfaces shared.** Wave A: `levels.py`'s per-twin group function, which F0 freezes, used by TH
and GT with a stub until LV merges. Wave B: `gate/roles.py`'s reader result, used by DV and SG.
The signature check's result is used by `roles/gate.py`, which SG alone owns.

**Gates.** *Gate A* (after A1 and A2 merged): the whole suite on fakes, ruff, both guards,
`check-public` on the committed tree, the `git grep` of §3 rows 1 and 2. Proposed release: minor
(the GATE TOML's spelling breaks). AsPackageFinal may start. *Gate B* (after wave B merged): the
same, plus §3 rows 3 to 5 quoted with their tests. *Gate C*: documents match the merged code, the
private specs follow, this plan is archived. Proposed release: minor.

## 5. Decisions for the owner

Asked with `AskUserQuestion` before the first edit of the wave that each one blocks. A
recommendation is never the answer.

- **D1 — Who are the persons of a GATE?** `roles show` answers for one UID at a time. Options:
  (a) the GATE declaration lists them, `[[person]] login uid` (the Unix login and the atCGS UID),
  and `asys` asks atCGS about each one; (b) atCGS lists the holders of a role on a twin, which
  needs a dependency ticket for atCGS; (c) both, (a) until (b) exists. *Recommendation: (a).*
  **Blocks:** wave B (DV, F1).
- **D2 — Names of the per-twin groups.** A Unix group name has at most 32 characters, and an
  account may have 32 today. Options: (a) `as-<account>-devx`, `as-<account>-usrx`, account
  limited to 24 characters; (b) `<account>-devx`, `<account>-usrx`, account limited to 27;
  (c) `devx-<account>`, `usrx-<account>`. *Recommendation: (a), the `as-` prefix every adminSys
  group has.* **Blocks:** LV, GT, TH.
- **D3 — The Owner's signature on a GATE declaration.** Options: (a) an OpenSSH detached signature
  `GATE.toml.sig` (`ssh-keygen -Y sign -n adminsys-gate`), checked with `ssh-keygen -Y verify`
  against the Owner's public key, read from the `.omniscience` ledger and accepted only if its
  fingerprint equals the `owner` atCGS returns; (b) as (a), but the Owner's public key comes from
  a file given to `asys`; (c) no signature in this plan, ORX stays as the TOML says, and row 5
  stays open. *Recommendation: (a). It relies on the ledger layout that AsPackageFinal's lane O
  checks.* **Blocks:** SG.
- **D4 — What a twin's operator gets on the GATE** (step 4 of atCGS's note Road to HTBS, required
  by the roadmap TowardsHTBS). A TWIN is installed as its own account with `sudo -iu <account>`,
  and only ORX has `sudo`. Options: (a) OPX on T gets `sudo -iu <account>` for T's account only,
  through a per-twin group and a sudoers drop-in, and nothing else as root; (b) as (a), plus
  restarting T's services with the command the family gives; (c) no sudo: the twin's account is
  reached by its own ssh key, held by T's OPX. *Recommendation: (a). The restart waits until how
  a twin's services run is settled.* Whatever is chosen is stated in `docs/02` by FirstGate.
  **Blocks:** SV.
- **D5 — What becomes of `[gate] level`?** Options: (a) removed in wave A: the `gate` role always
  makes the ORX structure and the DEVX and USRX groups of each twin, and a file that still has
  `level` is refused with a message saying why. Who holds ORX comes in wave B, signed. (b) Kept
  and renamed in wave A (`ORX`, `DEVX`, `USRX`), removed in wave B. (c) Kept for good, as the
  default level of a person not listed. *Recommendation: (a). A level for the whole GATE is the
  widening this plan removes.* **Blocks:** GT.
- **D6 — The Unix accounts of persons.** Options: (a) `asys` manages the memberships of accounts
  that exist, and lists as a refusal a person whose login does not exist; (b) `asys` creates the
  account (`User(login, groups=...)`) with no key; (c) as (b), with its authorized key from the
  ledger; (d) one account per person **and level** (`<login>-devx`, `<login>-usrx`, ORX on the
  login itself), so that sshKeyGen's key per (server, level) opens one level only. With one
  account per person, a DEVX key and a USRX key open the same account and separate nothing.
  *Recommendation: (d) if the level keys must mean something on the GATE, else (b). Keys per host
  and level are sshKeyGen's plan HostLevelKeys.* **Blocks:** DV.
- **D7 — How USRX reads a twin's area.** Options: (a) an ACL on `/data/twin/<account>`, the USRX
  group `r-x`, access and default; (b) a `reports/` subfolder that the USRX group owns, with
  nothing else readable; (c) USRX gets a login but no access to the area. *Recommendation: (a).*
  **Blocks:** TH.
- **D8 — Revocation.** A person who no longer holds a role on T. Options: (a) removed from T's
  groups by a `~` change, and the account is kept; (b) reported, and removed by hand;
  (c) removed, and the account is locked when it is left in no group. *Recommendation: (a).*
  **Blocks:** DV.
- **D9 — How `asys` runs `roles show` when no `--roles` file is given.** Options: (a) as the
  twin's account (`sudo -u <account> cgs <LAYER> roles show --twin <T> --uid <uid> --json`), in
  the layer atCGS's spec allows for `--uid`, so root never holds an atCGS layer; (b) as root, with
  a layer named in the GATE declaration; (c) the file path only, the command left for later.
  *Recommendation: (a).* **Blocks:** RD.

## 6. Out of scope

- Writing anything in atCGS (registers, roles, the vocabulary) or in sshKeyGen (keys per host and
  level). Work they must do becomes a ticket in `DevTickets/dependencies/<name>/`.
- Making, reading or storing a private key, a UniversalKey or a token. The Owner's key is read as
  a public key only.
- Running on a container or a real machine: that is AsPackageFinal's (containers), after Gate A,
  and FirstGate's (the real GATE).
- Quotas, and the content of a twin.
- Editing the archived AsPackage plan.
