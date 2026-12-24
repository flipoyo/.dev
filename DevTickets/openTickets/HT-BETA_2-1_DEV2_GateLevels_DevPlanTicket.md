# GateLevels — HTB1 and MOLO1 become GATEs: persons read from atCGS, ORX signed by the Owner, the operator's level, a key per level

*Created: 2026-12-14*

*Branch: HT-BETA*

> **Roadmap:** [TowardsHTBS](../Roadmap/TowardsHTBS_Roadmap.md), step 2 (2027), role DEV2. It waits
> for G6 (step 1 checked), G7 (atCGS 2.1.0 with `roles show`), sshKeyGen's HostLevelKeys and atCGS's
> omniscience-identities-main. Its archiving is the gate G8.

> **Replaces** waves B and C of [MachineLevels](../archive/20261214_MachineLevels_DevPlanTicket.md)
> and wave B of [FirstGate](../archive/20261214_FirstGate_DevPlanTicket.md), archived on 2026-12-14.
> Their design, their acceptance lines and their decisions are carried here unchanged in substance.
> The only change is that the hosts are now HTB1 and MOLO1, administered since step 1.

> **Amended by [AccessProfiles](../archive/20261224_AccessProfiles_DevPlanTicket.md) (owner,
> 2026-12-22).** From AccessProfiles on, machine levels are host-wide profiles: as-orx, as-devx and
> as-usrx, declared per host. `[[person]]` is refused. Three things in this plan rest on per-twin
> levels and are re-decided before F1: §1 *Derivation, per twin, never widened*; acceptance row 3
> ("a role on one twin gives nothing on another"); and D1. They are kept as written until then. Lane
> DV's `membership.py` and `twin_host.py` build on AccessProfiles' §8.16, and lane SV's sudoers rule
> sits beside AccessProfiles' `/etc/sudoers.d/tw-connect`.

## Abstract — read this first

**The one-line version.** In step 1 the levels are declared by hand. This plan reads them from
atCGS instead (`cgs <LAYER> roles show --json`, atCGS 2.1.0) and derives each person's machine
level per twin, never widened. ORX comes only from a host declaration signed by the Owner. It also
settles what a twin's operator gets on the host (step 4 of atCGS's note Road to HTBS), and checks
on HTB1 and MOLO1 that a key per (host, level) from sshKeyGen opens its level only.

**What this document is.** What changes (§1), the acceptance (§2), the lanes, waves and gates (§3),
the decisions for the owner (§4), what stays out (§5).

**Why it exists.** atCGS is the step 2 of the roadmap. Hand-written levels do not scale past a
team of one, and nothing ties a machine level to a repository role until this plan.

**Who it is for.** The owner, and the lead, orchestrator and workers of the `implement GateLevels`
run.

**What you need to do with it.** Pile 2, rank 1: stand-by until 2027. Before F1, read
[MachineLevels](../archive/20261214_MachineLevels_DevPlanTicket.md) §2 *Wave B* and §5, which this
plan carries, and answer §4.

```mermaid
graph TD
    G6["G6: step 1 checked"] --> F1
    G7["G7: atCGS 2.1.0<br/>roles show"] --> F1
    F1["F1 freeze, orchestrator<br/>AdditionalSpecs 8.14 Roles from atCGS"] --> B
    subgraph WB["Wave B, code"]
        B["RD reader · DV derive and members<br/>SG signed ORX · SV operator"]
    end
    B --> GB["Gate B: merge, fakes,<br/>two-twin leak test"]
    HLK["HostLevelKeys<br/>(sshKeyGen)"] --> R
    GB --> R["Wave C: R1 run on HTB1 and MOLO1,<br/>JC docs, docs/02"]
    R --> GC["Gate C = G8<br/>this plan archived"]

    classDef gate fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class F1,GB,GC gate;
```

---

## 1. What changes

As MachineLevels §2 *Wave B*, read with the declaration of HostLevels:

- **Reading.** `asys plan|apply <declaration> --roles FILE` reads a file in the JSON shape of
  `roles show --json`; without `--roles`, `asys` runs the command itself (D5). The JSON's keys are
  cited from atCGS's spec as released. A twin with `"role": null` gives a refusal. adminSys never
  writes to atCGS.
- **Derivation, per twin, never widened.** OPX or DEV on twin T gives DEVX on T. USR gives USRX on
  T. PUB gives nothing. Nothing reaches another twin or the host as a whole. ORX is never derived.
- **ORX** only from logins listed in a declaration signed by the Owner and checked against the key
  atCGS names (D2).
- **The hand-written persons of HostLevels** become a check: a person written by hand whose level
  atCGS does not give is a refusal (D1).
- **The operator.** What OPX on T gets on the host, `sudo -iu` to T's account at most (D3). It is
  stated in `docs/02`.
- **Keys per level** from sshKeyGen's HostLevelKeys: a level key opens its level only (D4).

## 2. Acceptance

| # | Line | Evidence | Lane |
|---|---|---|---|
| 1 | Roles are read from atCGS, never written | MachineLevels §3 row 4 | RD |
| 2 | ORX is never derived and comes only from a signed declaration | MachineLevels §3 row 5 | SG, DV |
| 3 | A role on one twin gives nothing on another | MachineLevels §3 row 3, wave B part | DV |
| 4 | Step 4 of the note | `docs/02` states D3, and on HTB1 the OPX of HTBS reaches HTBS's account and is refused anything else as root | SV, R1 |
| 5 | A key per (host, level) opens its level | FirstGate §2 row 6, on `$HTB1` and `$MOLO1` | R1 |
| 6 | Step 1 still holds | HostAdminCheck §2 rows 1 to 4 run again after the change | R1 |
| 7 | Guards and `check-public` | MachineLevels §3 rows 6 and 7 | orchestrator |

## 3. The lanes

As MachineLevels §4, waves B and C, with one run lane added. **Nobody writes outside this tree.**

| Wave | Lane | Waits for | Owns | Delivers |
|---|---|---|---|---|
| B | **RD** reader | F1, D5 | new `src/adminsys/gate/roles.py`, `src/adminsys/cli.py` (the `--roles` option only), `tests/test_roles_read.py`, `tests/test_cli.py` | row 1 |
| B | **DV** derive and members | F1, D1 | new `src/adminsys/gate/derive.py`, new `src/adminsys/resources/membership.py`, `src/adminsys/roles/twin_host.py`, `tests/test_derive.py`, `tests/test_membership.py`, `tests/test_role_twin_host.py` | rows 2, 3 |
| B | **SG** signed ORX | F1, D2 | new `src/adminsys/gate/signature.py`, `src/adminsys/gate/load.py`, `src/adminsys/roles/gate.py`, `tests/test_signature.py`, `tests/test_load.py`, `tests/test_role_gate.py` | row 2 |
| B | **SV** operator | F1, D3 | the family files under `src/adminsys/os/` for the sudoers rule, and the resource that writes it | row 4, code part |
| C | **R1** run | Gate B, HostLevelKeys, D4 | the declarations of HTB1 and MOLO1, signed; `TUTOS/Install-a-GATE.md` | rows 4 to 6 |
| C | **JC** docs | Gate B | `docs/02-accounts-and-access.md`, `TUTOS/Config-server-Infra-DigitalTwin.md`, the `asys` section of `README.md` | the persons, the roles file, the signature, the derivation table |

**Files two lanes would both edit.** In wave B, `gate/roles.py` (RD) is imported by `derive.py`
(DV) through F1's frozen signature, with a stub until RD merges. `roles/gate.py` and `gate/load.py`
are SG's. In wave C, `TUTOS/Install-a-GATE.md` is R1's only. JC does not touch it.

**Gates.** *Gate B*: the whole suite on fakes, ruff, both guards, `check-public`, rows 1 to 3.
Release minor. *Gate C (G8)*: rows 4 to 7 quoted. Release patch. This plan is archived and the
roadmap updated in the same change.

## 4. Decisions for the owner

Carried from MachineLevels §5 and FirstGate §4, and asked before F1. Their options and
recommendations are in those plans.

- **D1** — Who are the persons of a host (MachineLevels D1). With the HostLevels declaration in
  place: (a) it lists them and atCGS checks each; (b) atCGS lists the holders of a role.
- **D2** — The Owner's signature on a declaration (MachineLevels D3).
- **D3** — What a twin's operator gets on the host (MachineLevels D4).
- **D4** — One account per person, or per person and level (MachineLevels D6). It decides what
  HostLevelKeys's keys open.
- **D5** — How `asys` runs `roles show` without `--roles` (MachineLevels D9).
- **D6** — Who is admitted at first (FirstGate D3): the owner and DEV1, or more.

## 5. Out of scope

- Writing anything in atCGS or sshKeyGen.
- HTBS's own atCGS gate (HTBS's `htbs-gated-release`), and the steps after it.
- git-crypt's GPG mode: sshKeyGen's `git-crypt-gpg`. GateLevels may list a twin's GPG users with its persons.
- Containers.
