# RolesClarification — the Owner, repository roles and machine levels, two axes and one root

*Created: 2026-12-13*

*Branch: HT-BETA*

> **Owner direction — 2026-12-02** (short ticket `roles-clarification`, now closed): *"Roles are
> slightly different between atCgS and adminSys. It must be clarified if there is a need to
> distinguish FS role for physical machines and the ones for GitRepos. It would be more complex
> but an insurance for avoiding dataleaks and clarify who does what. For a server that is a GATE
> ORX, DEVX and USRX would be the various level of writing and executing on a machine among
> /var,/data,/home, while OPX,DEVX,USRX are credentials for gitRepo access. PUB has no execution
> writes only read public reports. It may also clarify or not the Key management and the various
> ids. At the end the owner of GitRepos are the most important, and may be related to ORX profiles
> not OPX. This profile was missing at the time of atCGS first implementation"*

> **Owner answers — 2026-12-13**, asked while writing this plan:
> - **A separate plan, rank 1-2, after DevSpecConformity (1-1).** It starts from 1-1's `Gate`
>   and argparse command line, as 1-1 §6 says.
> - **In scope for atCGS:** the Owner and the two-axis vocabulary in AdditionalSpecs; the
>   machine-axis tokens as data in `spec/contracts.toml`; a read interface adminSys can call;
>   and short tickets for adminSys and sshKeyGen.

> **Added 2026-12-14** from the short ticket `road-to-htbs-vocabulary` (from adminSys, roadmap
> TowardsHTBS, now closed): the note `spec/atCGS-infrastructure-state-and-challenges.md`
> (2026-12-11) puts the X suffix on the *repository* side (OPX, DEVX, USRX, PUB) and calls the
> machine levels ORX, DEV, USR. This plan puts it on the machine side. The note is rewritten in
> this plan's words, in L3, once D2 is answered; if D2 is answered otherwise, the note is
> rewritten to the answer. adminSys, sshKeyGen and atCGS's tickets cite this plan, so a note
> with the opposite spelling would be read as the reference.

## Abstract — read this first

**The one-line version.** atCGS names who may do what to a *repository* (OPX, DEV, USR, PUB);
adminSys names who may do what on a *machine* (today ORX, DEV, USR). One word for both is how
data leaks, and the Owner who signs every grant has no name of its own. This plan gives each
token one meaning, names the Owner, publishes the machine-axis tokens and the derivation rule as
data, and gives adminSys a read-only way to ask atCGS for a person's roles. No role is renamed
in atCGS: a `MINOR`.

**Why now.** DevSpecConformity (1-1) refuses any role change and points here. adminSys's
AsPackage leaves the vocabulary open (its D3), and the next GATE cannot be set up without it.

**What you will find.** §1 the proposal, from the short ticket. §2 the target, frozen by the
orchestrator. §3 the lanes. §4 the waves and their gates. §5 decisions for the owner. §6
refusals. §7 acceptance. §8 the release. §9 the tickets for other Operating Spaces.

**Who it is for.** The lead and the orchestrator of the `implement RolesClarification` run, and
each lane's worker, who reads §2, its own row of §3 and §6.

```mermaid
graph TD
    P["DevSpecConformity 1-1<br/>merged: Gate, cli, tests/unit"] --> O
    O["W0 — orchestrator<br/>asks D1–D8, writes AdditionalSpecs §9<br/>and the digest line"] --> L1["L1 contracts<br/>[roles] in spec/contracts.toml,<br/>contract_check, test_contracts"]
    O --> L2["L2 gate<br/>roles.py: RoleMap;<br/>Gate.roles, cgs LAYER roles;<br/>OPX init wording (D3)"]
    L1 --> M["merge, whole-suite gate"]
    L2 --> M
    M --> L3["W2 — L3 docs<br/>REFERENCE, TUTOS, README"]
    L3 --> R["orchestrator: quote, MINOR,<br/>CHANGELOG, records"]
    O -.->|"dependency tickets,<br/>no lane"| D["dependencies/adminSys<br/>dependencies/sshKeyGen"]
```

---

## 1. The proposal (from the short ticket, the agent's draft)

**Two axes and one root, not one ladder.** A repository role says what someone may do to the
*history* of a twin; a machine level says what someone may do to the *files and processes* of a
GATE. They are enforced by different systems (deploy keys vs Unix groups and ACLs) and revoked
differently. Above both sits the **Owner**: the pinned key (`spec/opx.toml`) that signs every
grant on both axes and is itself no grant.

| Axis | Token | Means | Enforced by |
|---|---|---|---|
| — | **Owner** | the root of trust: signs the twin registers and the GATE declarations | signatures checked by atCGS and adminSys |
| repository | **OPX** | operates one twin: bootstrap, release, admit and revoke in its register | deploy keys, `cgitsync` through `@cgs` |
| repository | **DEV** | writes the twin's repositories | write deploy keys |
| repository | **USR** | reads the twin's repositories | read-only deploy keys |
| repository | **PUB** | no grant: reads what is published | nothing to enforce |
| machine | **ORX** | runs a GATE: `/var`, services, the twin accounts; root through `sudo` | Unix group, sudoers |
| machine | **DEVX** | writes and executes in one twin's area on a GATE (`/data/<twin>`, `/home`) | Unix group per twin, ACLs |
| machine | **USRX** | logs in and reads one twin's area and its reports | Unix group per twin, ACLs |
| machine | *(none)* | PUB has no account on a GATE | no account exists |

**The X suffix marks the machine axis, and only it.** The repository roles keep the names atCGS
publishes since 1.14.0.

**Derived, never widened.** A machine level may be derived from a repository role, per twin:

| Role on twin T | Gives on a GATE hosting T |
|---|---|
| OPX | DEVX on T's area, plus restarting T's services; **not** ORX |
| DEV | DEVX on T's area |
| USR | USRX on T's area |
| PUB | nothing |

ORX is never derived: the Owner grants it explicitly in a GATE declaration. This replaces
adminSys's "the highest profile wins", which applies the highest role across *all* hosted twins
to the *whole* GATE.

**Identities and keys.** One identity per person: the UID atCGS derives from login and password.
One key per (repository, role) and one per (host, level), never shared across axes, both in the
UniversalKey. adminSys installs public keys only.

**Homes.** atCGS owns the identity and the vocabulary of both axes. adminSys owns what each
machine level contains (directories, groups, ACLs) and cites atCGS for the names. sshKeyGen owns
the key naming per (host, level).

## 2. The target — frozen by the orchestrator before any lane starts (W0)

The orchestrator writes these three interfaces into a new **AdditionalSpecs §9 *Roles and the
Owner***, after DevSpecConformity's §8, using the owner's answers to §5. A lane codes against
them, never against another lane's code.

### I1 — the vocabulary

§1's two tables, as decided in D1–D4, become AdditionalSpecs §9. The digest gains one line: *the
X suffix is the machine axis; a machine level is derived per twin and ORX never is*. The Owner is
named in AdditionalSpecs §4 (security) next to the pin; `pin.py`'s docstring already states the
principle.

### I2 — the data: `[roles]` in `spec/contracts.toml`

A new table, added, nothing existing moved:

```toml
[roles]
owner = "Owner"                                  # the pin, no grant
repository = ["OPX", "DEV", "USR", "PUB"]        # same tokens as [contract].prime_cgs
machine = ["ORX", "DEVX", "USRX"]
never_derived = ["ORX"]
derive = [["OPX", "DEVX"], ["DEV", "DEVX"], ["USR", "USRX"]]   # per twin, D4
```

The exact keys are the orchestrator's to freeze; `prime_cgs` stays where it is and a check
asserts `roles.repository == contract.prime_cgs`.

### I3 — the read interface for adminSys

`Gate.roles(uid=None, *, twin=None) -> dict`, mirrored as `cgs <LAYER> roles show [--twin T]
[--uid UID] [--json]` (spelling: D6). Read only: it opens no key and asks no password when a
UID is given; without one it uses the current login as `user-credential` does. It returns, per
twin, the repository role from the verified register and the machine level that role derives,
and names the Owner's public key fingerprint:

```json
{"owner": "<fingerprint>",
 "uid": "<uid>",
 "twins": {"<twin>": {"role": "DEV", "derives": "DEVX"}}}
```

A twin whose register fails verification is listed with `"role": null, "error": "<reason>"`,
never skipped. ORX never appears: atCGS does not know GATE declarations.

## 3. Lanes

Each lane alone owns its files. No lane touches the version files, the CHANGELOG, this ticket or
another lane's files. AdditionalSpecs §9 and the digest are written by the orchestrator in W0.

| Lane | Owns | Depends on (frozen) | Lane gate |
|---|---|---|---|
| **L1 contracts** | `spec/contracts.toml` (the `[roles]` table only), `.agent/.local/.dev/scripts/contract_check.py`, `tests/unit/test_contracts.py` | I2 | `pixi run contract-inspect` passes; every existing key and value of `contracts.toml` unchanged; the `prime_cgs` equality is checked |
| **L2 gate** | new `atcgs/roles.py` (`RoleMap`), the `roles` method of `atcgs/gate.py`, its subcommand in `atcgs/cli.py`, the D3 wording or behaviour in `atcgs/ownerinit.py`; tests `tests/unit/test_roles.py`, `tests/integration/test_roles_cli.py` | I2 (read through a stub until L1 merges), I3 | `test_api_mirror` and `test_cli_grammar` pass; `check-oo` lists stay empty; no secret logged; S1–S9 unchanged |
| **L3 docs** (W2) | `TUTOS/` (REFERENCE included: a row for `roles show`, the Owner in § 11), `README.md`, `spec/atCGS-infrastructure-state-and-challenges.md` (the vocabulary only, §9.1) | the merged W1 and the answer to D2 | `test_docs` passes; no token of the note contradicts AdditionalSpecs §9 |

**Why these cuts.** L1 is data and its checker; L2 is code that reads the data. The only shared
thing is the shape of `[roles]`, which I2 freezes, so L2 starts with a stub. `gate.py` and
`cli.py` are touched by L2 alone. The docs wait for the landed spelling.

## 4. Waves and gates

1. **Before W0.** DevSpecConformity (1-1) is merged: `Gate`, `cli.py` and `tests/unit/` exist.
2. **W0 — freeze.** The orchestrator asks D1–D8 (§5) through the lead, then writes
   AdditionalSpecs §9 (I1–I3) and the digest line. *Gate*: `check-spectree` passes, and the
   answers are recorded in §9.
3. **W1 — L1 and L2 at once**, each in its own worktree. *Gate per lane*: lint, its tests, its
   lane gate. The orchestrator quotes each lane on its own.
4. **Merge** L1, then L2 (its stub replaced by the real table). *Gate*: the whole suite,
   `check-oo`, `contract-inspect`, `cgitsync status` `errors=0`.
5. **W2 — L3 docs.** Rewrites the note of §9.1 as well. *Gate*: `test_docs`, `check-spectree`,
   the grep of §9.1, the orchestrator's quote of the whole.
6. **Release.** The orchestrator runs `pixi run bump-version` at the level of §8, writes the
   CHANGELOG entry and one record per lane.

## 5. Decisions for the owner (asked before the first edit)

| # | Question | Proposed |
|---|---|---|
| D1 | Two axes, or one ladder for both | two axes |
| D2 | Spelling: repository OPX/DEV/USR/PUB and machine ORX/DEVX/USRX; or the request's DEVX/USRX on the repository side (a `MAJOR`) | OPX/DEV/USR/PUB and ORX/DEVX/USRX |
| D3 | The Owner: a distinct concept that signs grants, or the Owner *is* ORX. And does `OPX init PROJECT` keep granting the Owner OPX implicitly | distinct; `OPX init` keeps the grant and its plan says so ("makes you the Owner, and OPX of the workspace"), so no behaviour changes |
| D4 | Derivation: per twin with ORX never derived; adminSys's "highest profile wins"; or none (every machine grant explicit) | per twin, ORX never derived |
| D5 | Home of the vocabulary: atCGS, a new shared repository, or DevSpec | atCGS |
| D6 | The read interface: `cgs <LAYER> roles show`, or a `--roles` section in `user-credential --json` | `roles show`, its own action: `user-credential` speaks of keys, not roles |
| D7 | May `roles show --uid` answer for another person's UID, and from which layer | yes, from `OPX` only; any layer for its own login |
| D8 | GX4G's own ORX, DEVX and USRX were never read here (not mounted). Do they bind this plan, and where are they | the owner points to them before W0, and the orchestrator checks §1 against them |

## 6. Refusals

- **No role is renamed in atCGS.** OPX, DEV, USR, PUB, `prime_cgs` and every command keep their
  spelling. D2 answered otherwise makes this a `MAJOR` and the plan is rewritten first.
- **No frozen byte moves.** AdditionalSpecs §5, the register lines, the UniversalKey layout and
  the pin are untouched. `[roles]` is added to `contracts.toml`; nothing in it moves.
- **atCGS never writes machine grants.** GATE declarations, Unix groups and ACLs are adminSys's;
  atCGS only publishes the vocabulary and answers who holds which repository role.
- **No security behaviour changes.** S1–S9 hold; `roles show` opens no key.
- **Nothing outside this Operating Space** (AgentConduct §4.4). adminSys and sshKeyGen get the
  tickets of §9, and nothing else.

## 7. Acceptance

- AdditionalSpecs §9 holds both tables, the derivation and the Owner; the digest has its line.
- `spec/contracts.toml` has `[roles]`; `contract-inspect` and `test_contracts` pass, and the
  equality with `prime_cgs` is tested.
- `python -c "import atcgs; atcgs.Gate.roles"` works; `cgs <LAYER> roles show --json` returns
  the shape of I3 on the twins of `examples/`; a broken register is listed with its error.
- `test_api_mirror`, `test_cli_grammar`, `check-oo`, lint, the whole suite, `check-spectree`,
  `agentic --check` and `cgitsync status` (`errors=0`) pass.
- REFERENCE has a `roles show` row and names the Owner; `test_docs` passes.
- `spec/atCGS-infrastructure-state-and-challenges.md` uses repository OPX, DEV, USR, PUB and
  machine ORX, DEVX, USRX only (§9.1).
- The two tickets of §9 are in `DevTickets/dependencies/` and named in the report.

## 8. Release

`MINOR` over the version DevSpecConformity lands (2.0.0 → **2.1.0**): an action, a JSON shape and
a table are added, nothing removed. If D2 or D3 changes an existing behaviour, the orchestrator
quotes it `MAJOR` and says why.

## 9. Tickets for other Operating Spaces

Written with this plan, in `DevTickets/dependencies/`, moved only by the owner command `transfer
ticket`. This plan does not wait for them; they wait for its §9 and `roles show`.

- `dependencies/adminSys/machine-levels.md`: ORX/DEVX/USRX, per-twin areas and groups, ORX never
  derived, roles read from atCGS, and the `/dat` vs `/data` line of AsPackage §3.3.
- `dependencies/sshKeyGen/host-level-keys.md`: one key per (host, level) named with the machine
  tokens, never shared with a repository key.

### 9.1 The note *atCGS infrastructure state and challenges* (from `road-to-htbs-vocabulary`)

L3 rewrites the vocabulary of `spec/atCGS-infrastructure-state-and-challenges.md`, in this
plan's words, and changes nothing else in it. Where it sits today:

- *Next urgent steps*, items 4 and 5 and the graph: the twin operator's **host level**
  (machine axis, DEVX/USRX) and "USRX proven on HTBS", where the proof is a **repository** role,
  so USR.
- *Profiles, and the three things called node*, and the whole *Profiles: hosts and Operating
  Spaces* chapter: "Host profiles ORX, DEV, USR" become ORX, DEVX, USRX; "Operating Space
  profiles OPX, DEVX, USRX, PUB" become OPX, DEV, USR, PUB, with the PoE code table, the mirror
  table, the `GATE TOML` `level =` example and the `as-dev`/`as-usr` rows following. The "atCGS
  1.14.1 still writes DEV and USR" and "DEVX and USRX are the target names" sentences are
  removed: the repository roles never changed.
- "One atCGS OPX, many project OPX" and "Above both families sits one key": the pinned key is
  the **Owner** (D3), not an OPX.

The group names `as-orx`, `as-dev`, `as-usr` and `/dat` vs `/data` are adminSys's: the note
keeps them as they are and says that adminSys's own documents rule (ticket
`dependencies/adminSys/machine-levels.md`). **Done when** a grep of the note for `DEVX`, `USRX`
and `DEV`/`USR` finds each token only on the axis §1 gives it. If D2 is answered with the
request's spelling, the note is rewritten to that answer instead, and says so in one line.
