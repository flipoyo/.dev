> **Done — 2026-12-14, adminSys 0.4.0.** Implemented as planned, with the owner answers D1 (a), D2 (c) `devx-<account>`, D3 (a), D4 (a) with a traverse-only ACL on the home, D5 (b) locked accounts, D6 (a). Tested on fakes only; HostTakeover proves it on HTB1 and MOLO1. Gates G1 and G2 reached.

# HostLevels — ORX, DEVX and USRX declared by hand on a host, per twin, with data in /var, /data and /home/<usr>/twin

*Created: 2026-12-14*

*Branch: HT-BETA*

> **Roadmap:** [TowardsHTBS](../Roadmap/TowardsHTBS_Roadmap.md), step 1, role DEV2. Its freeze F0
> is the gate G1, which point 1 of HTBS's `htbs-poc-on-htb1` waits for. Its Gate A is G2, which opens
> HostTakeover.

> **Replaces** wave A of [MachineLevels](../archive/20261214_MachineLevels_DevPlanTicket.md),
> archived on 2026-12-14. Its waves B and C (roles read from atCGS, ORX signed by the Owner) are
> the plan GateLevels, step 2.

> **Owner answers — 2026-12-14**, given while the roadmap was cut into three steps:
> - **Only ORX, DEVX and USRX in step 1, declared by hand.** No atCGS, no `roles show`, no
>   signature. This settles, for adminSys, the spelling that atCGS's RolesClarification asks in
>   its D2: ORX, DEVX and USRX are the machine levels.
> - **Data by sensitivity.** Sensitive data on `/var`, development data on `/data`, non-sensitive
>   or user data on `/home/<usr>`. The twin's pipeline runs as the ORX account, which publishes the
>   outputs (`.bin`) on `/data`, so a USRX cannot read them. The twin answers a user (the HTAS API
>   answer) in `/home/<usr>/twin`.
> - **The proof of concept (step 0) runs in this layout.** F0 is therefore frozen first, before any
>   lane, and HTBS writes its `.cgs` against it.
> - **The `.memory` risk** of atCGS's note is accepted for the proof of concept.

## Abstract — read this first

**The one-line version.** adminSys's machine levels are still called ORX, DEV and USR. Every twin
of a host shares one `as-dev` group and one `/data`, and nothing says where a user receives a
twin's answer. This plan renames the levels ORX, DEVX and USRX. It gives each twin its own DEVX and
USRX groups, and declares by hand who holds which level on which twin. It places each kind of data
by sensitivity: `/var` for ORX, `/data` for the twin's DEVX, `/home/<usr>/twin` for the user. It
also fixes the `/dat` typo.

**What this document is.** What changes (§1), the acceptance with its evidence (§2), the lanes,
waves and gates (§3), the decisions for the owner (§4) and what stays out (§5).

**Why it exists.** The proof of concept of step 0 runs HTAS and cawaqs on HTB1, and its `.cgs` must
put each piece of data where the host's levels protect it. The layout is the interface between
DEV1, who writes HTBS's `.cgs`, and DEV2, who administers the host. It must be frozen first, and it
needs nothing from atCGS.

**Who it is for.** The owner, who answers §4, and the lead, orchestrator and workers of the
`implement HostLevels` run. DEV1 reads only AdditionalSpecs §8.13, once F0 has written it.

**What you need to do with it.** Pile 1, rank 1: start it now. Answer D1, D2 and D3 before F0, and
the rest before wave A.

```mermaid
graph TD
    F0["F0 freeze, orchestrator<br/>AdditionalSpecs 8.13: levels, data places,<br/>persons by hand · digest lines"] -->|"G1"| HTBS["HTBS htbs-poc-on-htb1, point 1<br/>(DEV1, its own Operating Space)"]
    F0 --> A1
    subgraph WA["Wave A"]
        A1["LV levels · GT declaration · TH places<br/>ORX DEVX USRX per twin,<br/>/var /data /home/usr/twin"]
        A1 --> A2["JA docs<br/>TUTOS, README asys section"]
    end
    A2 --> GA["Gate A: merge, fakes, guards,<br/>check-public, release"]
    GA -->|"G2"| HT["HostTakeover (1-3)"]

    classDef gate fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class F0,GA gate;
```

---

## 1. What changes

The names ORX, DEVX and USRX are the machine axis of atCGS's plan RolesClarification. adminSys
cites them and owns only what each level holds on a machine: groups, directories, modes and ACLs.

| Item | Today (0.3.0) | After this plan |
|---|---|---|
| Level names | `ORX`, `DEV`, `USR` (`levels.py`, `gate/schema.py` `LEVEL_NAMES`) | `ORX`, `DEVX`, `USRX`. An old spelling is refused with a message that names the new one |
| `/dat` | `root:as-orx 2770`, a level directory | **gone**: it was the typo of AsPackage §3.3 |
| `/var/twin/<account>` (private area) | `account:account 0750`, held by ORX | unchanged: the twin's **sensitive** data, never read by DEVX or USRX |
| `/data` and `/data/twin` | `root:as-dev 2770` and `2775` | `root:root 0755`, made with the first twin |
| `/data/twin/<account>` (public area) | `<account>:as-dev 2770` | the twin's **development** data and the outputs the ORX account publishes (`.bin`): `<account>:<DEVX group of the twin> 2770`. **No USRX access** (owner, 2026-12-14) |
| `/home/<login>/twin` | not made: adminSys made nothing in a user's home | the twin's **answer** to a user (the HTAS API answer), for each person who holds DEVX or USRX on the twin, as D4 decides |
| Groups | `as-orx` (and `wheel`/`sudo`), `as-dev`, `as-usr`, one each per host | `as-orx` (and `wheel`/`sudo`); **per twin** one DEVX and one USRX group, named as D2 decides |
| Who holds a level | `[gate] level`, one level for the whole host | **by hand, per twin**: the persons listed in the host declaration, each with a login and a level on a twin (D1, D3). ORX is listed, never derived |
| `/home/<account>/.ukey` | an empty directory | unchanged |

**What runs as whom.** The twin's pipeline runs as the twin's account, called by the ORX account
(owner, 2026-12-14). It reads `/var/twin/<account>` and `/data/twin/<account>`, and writes its
outputs to `/data/twin/<account>`. It writes the answer of a request into `/home/<login>/twin` of
the person who asked. How it reaches that folder is D4.

**What the `.cgs` of a twin must follow.** The `.cgs` that installs a twin on a host (step 0:
`htbs-dev-beta.cgs`) puts each mount on one of the three places, by the rule of §8.13. adminSys
writes the rule; HTBS writes its `.cgs` (dependency `htbs-poc-on-htb1`, point 1). adminSys never
writes a `.cgs` of another project.

## 2. Acceptance

The evidence is on fakes. The runs on HTB1 and MOLO1 are HostTakeover's, and the CHANGELOG says
so.

| # | Line | Evidence that closes it | Lane |
|---|---|---|---|
| 1 | The machine levels are ORX, DEVX and USRX, and nothing in `src/`, `tests/` or the user documents names a machine level DEV or USR | `tests/test_levels.py`, `tests/test_schema.py`: an old spelling is refused with the new one named. A `git grep` quoted by the orchestrator finds none outside the CHANGELOG | LV, GT, JA |
| 2 | No `/dat`; `/data` and `/data/twin` are `root:root 0755` | `tests/test_levels.py`, `tests/test_role_twin_host.py`. `git grep -w /dat` is empty outside the CHANGELOG and `tests/test_directory.py` | LV, TH |
| 3 | DEVX on one twin gives nothing on another | `tests/test_role_twin_host.py`, twins A and B: A's public area belongs to A's DEVX group only; no group, ACL or directory of B names a group of A; a person DEVX on A only joins A's DEVX group | TH |
| 4 | USRX reads no `/data` | `tests/test_role_twin_host.py`: no mode or ACL of `/data/twin/<account>` grants the USRX group anything | TH |
| 5 | Each person listed on a twin gets their `/home/<login>/twin`, as D4 says, and nothing else in their home | `tests/test_role_twin_host.py` | TH |
| 6 | ORX comes only from the declaration's list, for the whole host, and is never given by a twin's level | `tests/test_schema.py`, `tests/test_role_gate.py` | GT, TH |
| 7 | The guards pass unchanged; `check-public` is clean at the gate | `tests/guards/`; `bin/sys check-public` on a clean checkout | orchestrator |

## 3. The lanes

Run by parallel workers under one orchestrator
([AgentConduct.md](../../../../.distant/dev-sync/AgentConduct.md) §4.3). The lead creates each
worktree from the committed HEAD (`git worktree add .claude/worktrees/<lane> -b lane-<lane> HEAD`),
checks its base with `git log -1`, and removes it and its branch once merged. **Nobody writes
outside this tree**: what HTBS must do is already its dependency ticket `htbs-poc-on-htb1`.

**F0, before any lane: the gate G1.** The orchestrator writes AdditionalSpecs §8.13 *Host levels
and data places*:
- the names, cited from atCGS's plan RolesClarification;
- the shape of `Level`, and how a per-twin group name is built (D2);
- the TOML of the declaration, with persons by hand (D1, D3);
- the table of §1, with the rule a twin's `.cgs` follows: sensitive → `/var/twin/<account>`,
  development and published outputs → `/data/twin/<account>`, answer to a user →
  `/home/<login>/twin`;
- what runs as whom, and D4.

F0 also corrects §8.6 (the `/dat` line, the `as-dev` public group) and the comment
`"directory /dat"` in `src/adminsys/core/change.py`. It adds two digest lines: *a machine level is
given per twin, ORX only by the declaration's list*, and *USRX never reads `/data`*. It holds no
logic. Once F0 is committed, ORX marks G1 in the roadmap and DEV1 may write HTBS's `.cgs`.

**Not a lane, written at the gate by the orchestrator:** `pixi.toml`, `pyproject.toml`,
`lib/common.sh`, the README title (version), `CHANGELOG.md`, `pixi.lock`, AdditionalSpecs §8.13,
the digest, and the private specs.

| Wave | Lane | Waits for | Owns | Delivers |
|---|---|---|---|---|
| A1 | **LV** levels | F0, D2 | `src/adminsys/levels.py`, `tests/test_levels.py` | ORX, DEVX, USRX, per-twin groups, ORX without `/dat` |
| A1 | **GT** declaration | F0, D1, D3 | `src/adminsys/gate/schema.py`, `src/adminsys/gate/load.py`, `tests/test_schema.py`, `tests/test_load.py` (and `cli.py`, `engine/plan.py`, `tests/test_plan.py` only if D3 drops `Gate.level`) | the TOML with persons by hand, old spellings refused, account length bounded for D2 |
| A1 | **TH** places | F0, D2, D4, D5 | `src/adminsys/roles/twin_host.py`, `src/adminsys/roles/gate.py`, `tests/test_role_twin_host.py`, `tests/test_role_gate.py` | per-twin groups and memberships, the three places with their modes, the two-twin test of §2 rows 3 to 5 |
| A2 | **JA** docs | merge of A1 | `TUTOS/Install-a-GATE.md`, `TUTOS/Config-server-Infra-DigitalTwin.md`, the `asys` section of `README.md` | the level table, the TOML keys, the three places, as merged |

**Files two lanes would both edit.** None in wave A: `gate/schema.py` is GT's, the roles are TH's.
TH imports `levels.py`'s per-twin group function and GT's `Person` record, both frozen by F0, with a
stub until LV and GT merge.

**Gate A, the gate G2.** After A1 and A2 merged: the whole suite on fakes, ruff, both guards,
`check-public` on the committed tree, the `git grep` of §2 rows 1 and 2. Proposed release: minor
(the declaration's spelling breaks). This plan is archived and the roadmap updated in the same
change. HostTakeover may start.

## 4. Decisions for the owner

Asked with `AskUserQuestion` before the first edit of the step each one blocks. A recommendation is
never the answer.

- **D1 — How persons are declared.** Options: (a) `[[person]] login twin level` in the host
  declaration, one line per (login, twin), level DEVX or USRX; ORX in `[host] orx = [logins]`;
  (b) one `[[person]]` per login with a table `levels = { <twin> = "DEVX" }`; (c) Unix groups
  edited by hand, the declaration listing nothing. *Recommendation: (a). It keeps one line per
  grant, which GateLevels later checks against atCGS.* **Blocks:** F0, GT.
- **D2 — Names of the per-twin groups.** A Unix group name has at most 32 characters. Options:
  (a) `as-<account>-devx`, `as-<account>-usrx`, account limited to 24 characters;
  (b) `<account>-devx`, `<account>-usrx`, account limited to 27; (c) `devx-<account>`,
  `usrx-<account>`. *Recommendation: (a), the `as-` prefix every adminSys group has.* **Blocks:**
  F0, LV, GT, TH.
- **D3 — What becomes of `[gate] level`.** Options: (a) removed: the declaration always makes the
  ORX structure and each twin's groups, and a file that still has `level` is refused with a message
  that says why; (b) kept as the default level of a person not listed. *Recommendation: (a). One
  level for the whole host is the widening this plan removes.* **Blocks:** F0, GT.
- **D4 — Who makes `/home/<login>/twin`, and how the twin writes into it.** Options: (a) `asys`
  makes `/home/<login>/twin/<account>`, `<login>:<account>` `2770`, so the twin's account writes
  the answer and the person reads it; (b) `asys` makes `/home/<login>/twin` only, `<login>:<login>
  0700`, and the twin hands its answer over through a command the person runs; (c) adminSys makes
  nothing, HTBS's `.cgs` does. *Recommendation: (a). A subfolder per twin keeps one twin's answers
  from another's.* **Blocks:** F0, TH.
- **D5 — The accounts of persons.** ORX and DEV1 already exist on HTB1; DEV2 is to be made.
  Options: (a) `asys` manages the memberships of accounts that exist and refuses a person whose
  login does not exist; (b) `asys` makes the account (`User(login, groups=...)`) with no key; the
  key is put by hand, as for ORX and DEV1. *Recommendation: (b). DEV2 is then made by the
  declaration, not by hand.* **Blocks:** TH.
- **D6 — Revocation.** A person removed from the declaration. Options: (a) removed from the twin's
  groups by a `~` change, the account kept; (b) reported, removed by hand. *Recommendation: (a).*
  **Blocks:** TH.

## 5. Out of scope

- Reading roles from atCGS, signing ORX, the twin operator's `sudo -iu`, keys per level: the plan
  GateLevels, step 2.
- Writing a `.cgs` of another project: HTBS's `htbs-poc-on-htb1`.
- Running on a real host: HostTakeover. Containers: dropped with AsPackageFinal, back later.
- Making, reading or storing a private key, a UniversalKey or a token.
- Quotas, and the content of a twin.
