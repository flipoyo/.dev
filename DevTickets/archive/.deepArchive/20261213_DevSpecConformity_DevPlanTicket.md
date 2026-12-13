# DevSpecConformity — atCGS made class-first, with one Python API its command line mirrors

*Created: 2026-12-02*

*Branch: HT-BETA*

> **Owner direction — 2026-12-02** (short ticket `rule-compatibility`, now closed): *"I do not
> think that atCGS is conform to the DevSpec. Check the conformity with the Class, class method
> pixi CLI API. And write a DevPlanTicket"*

> **Owner answers — 2026-12-02**, asked while writing this plan:
> - **CLI grammar: fix it, as a `MAJOR` (2.0.0).** The command line is rebuilt to follow the
>   grammar; the forms that break it are renamed, and the CHANGELOG says what breaks.
> - **Python API: one facade class.** Its methods are the verbs; the command line is derived
>   from it and mirrors it one-to-one.
> - **Class-first refactor: ratchet, then fix all.** ComplexGitSync's conformance checker is
>   ported with a baseline that may only shrink, and this ticket empties every list.
> - **Also in scope: logging, and tests split into unit and integration.**

## Abstract — read this first

**The one-line version.** atCGS declares conformity to DevSpecs but breaks five of its sections:
the code is mostly free functions, it has no Python API, its command line breaks the grammar, it
logs nothing, and its tests sit in one flat folder. This plan fixes all five without changing a
single frozen byte, in five parallel lanes and one documentation lane, released as 2.0.0.

**Why now.** The owner asked for it. Also, every later ticket (RolesClarification, 1-2;
`github-deploy-keys`) would otherwise add more free functions and more hand-parsed verbs to
the shape this plan removes.

**What you will find.** §1 what the audit measured. §2 the target, which the orchestrator
freezes before any lane starts. §3 the lanes. §4 the waves and their gates. §5 decisions for the
owner. §6 refusals. §7 acceptance. §8 the release.

**Who it is for.** The lead and the orchestrator of the `implement DevSpecConformity` run, and
each lane's worker, who reads §2, its own row of §3 and §6.

```mermaid
graph TD
    O["W0 — orchestrator<br/>freezes §2 in AdditionalSpecs §8"] --> L1["L1 gate-cli<br/>Gate, cli, frontier, mounts"]
    O --> L2["L2 keys<br/>identity, journal, pin, ukey, session"]
    O --> L3["L3 verbs<br/>commands → workspace, access, login;<br/>credential, ukeygen"]
    O --> L4["L4 owner<br/>ownerinit, onboard, github, registration"]
    O --> L5["L5 gates<br/>check-oo + baseline, tests layout,<br/>scripts, contract_check"]
    L1 --> M["merge, whole-suite gate"]
    L2 --> M
    L3 --> M
    L4 --> M
    L5 --> M
    M --> L6["W2 — L6 docs<br/>REFERENCE, TUTOS, README, AdditionalSpecs"]
    L6 --> R["orchestrator: quote, MAJOR 2.0.0,<br/>CHANGELOG, records"]
```

---

## 1. What the audit measured (2026-12-02, cgs-1.14.1)

The class-first numbers come from ComplexGitSync's `check_oo_conformance.py`, run read-only
against `atcgs/`.

| DevSpecs section | Rule | atCGS today |
|---|---|---|
| Object-Oriented Design | domain concepts as classes; no free functions that mutate state; one domain class per file; `__all__` everywhere | ~140 module-level functions. **No behaviour class**: `commands.py`, `credential.py`, `ownerinit.py`, `ukeygen.py`. **Over the class cap**: `__init__.py` (8 classes), `journal.py`. **No `__all__`**: 11 of 13 modules (only `ownerinit.py` has one). **12 module-level filesystem writers**: `commands.{_move_legacy,_write_private,publish,request,request_registration}`, `onboard._finish`, `ownerinit.ukeygen_backup`, `pin.append`, `registration.intake`, `ukeygen.{_install_ukey,_request_file,adopt}` |
| Monolithic Canonical API | the CLI mirrors the Python API one-to-one; every exported symbol documented | No Python API. `__init__.run` hand-parses argv and `commands.dispatch` routes the verbs to free functions with `(layer, args: tuple[str, ...])` signatures: the API *is* argv |
| CLI Grammar | rules 1–6, rules 1, 3, 4, 5 checked by a test on the real parser | No argparse, so no parser to test. **Rule 5**: `cgs OPX`, `DEV`, `USR` and `PUB` act on their own (emit a transition, serve the answer) and also take subcommands; `request OUT REPO ROLE` takes arguments and has a sub-form. **Rule 2**: `request --register` writes a registration file instead of a request; `generate-ukey --from` adopts a copy instead of regenerating (to judge, D4). **Rule 1**: `.omniscience`, `.cgitsync` are dotted pseudo-subcommands |
| Logging | standard `logging`; start/end, transitions, writes, refusals at `INFO`+ | No module imports `logging`; 25 `print` calls carry operational output |
| Testing | `tests/unit/` and `tests/integration/`; network, ssh or live tools only in integration | One flat `tests/` of 15 files; `test_identity_layer`, `test_ownerinit`, `test_project_register`, `test_scripts` run ssh, sshd, git or `gh` doubles next to pure unit tests |

**Found and left out** (not asked): Interface Conventions' `to_json`/`from_json` on every
document class, and Error Handling's documented exception types beyond the new API. The first is
written as a short ticket if the owner wants it. The second is done for `Gate` (§2, I2).

## 2. The target — frozen by the orchestrator before any lane starts (W0)

The orchestrator writes these five interfaces into a new **AdditionalSpecs §8 *Target shape***,
using the owner's answers to §5. A lane codes against them, never against another lane's code.
A lane that needs another lane's class before it is merged uses a stub with the frozen signature.

### I1 — modules and classes

At most three behaviour classes per file, one domain class per file where it has behaviour,
`__all__` in every module, and no module-level function that writes a file. Proposed names
(the orchestrator may rename, never merge two lanes' files):

| Lane | Today | Target |
|---|---|---|
| L1 | `__init__.py` (8 classes, `run`, `USAGE`, mount policy) | `__init__.py`: `__version__`, `Gate`, `run`, `__all__` only. `frontier.py`: `Evidence`, `Transition`, `Request`, `OpFrontier`, `Unauthorized`. `mounts.py`: `CgsMount`, `MountTable`. `authorization.py`: `Authorization`. `gate.py`: `Gate`. `cli.py`: `build_parser()`, `main(argv)` |
| L2 | `identity.py`, `journal.py`, `pin.py`, `ukey.py`, `session.py` | `Identity.derive(...)` as a classmethod; `journal.py` split into `journal.py` (`Journal`, `JournalError`), `register.py` (`Register`), `grant.py` (`Grant`, `State`); `pin.py` → `Pin`; `ukey.py` → `UniversalKey` (seal, open, reseal, levels, `to_pbm`) and `SshKey`; `session.py` keeps `Session`, `AccessRefused` |
| L3 | `commands.py`, `credential.py`, `ukeygen.py` | `workspace.py`: `Workspace` (environment, roots, register, UniversalKey paths, private writes). `access.py`: `AccessDesk` (request, register request, enrol, admit, revoke, publish). `login.py`: `Login` (login, promote, tests before push). `credential.py`: `CredentialReport`. `ukeygen.py`: `UkeyRecovery`. `commands.py` is removed |
| L4 | `ownerinit.py`, `onboard.py`, `registration.py` | `ownerinit.py`: `OwnerInit`. `github.py`: `GitHub` (out of `onboard.py`). `onboard.py`: `Onboarding`, `Plan`, `Entry`. `registration.py`: `Registration`, `Intake` |

### I2 — the Python API: `Gate`

`Gate(layer, *, env=None, prompter=None)` has one public method per command-line action. Each
returns the `dict` the command prints as JSON, and each documents the exceptions it raises
(`Unauthorized`, `AccessRefused`, `ValueError` subclasses, `RuntimeError` for a failed external
tool). **Passwords never cross the API as arguments** (S1). A `Prompter`, injected and
defaulting to `getpass`, asks them, so tests pass a fake one. Proposed methods: `transition`,
`answer`, `mount`, `env_show`, `env_check`, `delegate`, `request_keys`, `request_register`,
`user_credential`, `generate_ukey`, `init`, `intake`, `onboard`, `enrol`, `admit`, `revoke`,
`publish`, `login`, `promote`. `cli.py` builds its parser from this list, and a test checks
that the parser and the class name the same actions.

### I3 — the command line

`cgs <LAYER> <command> [<subcommand>] [<argument>…] [--option …]`, built with `argparse`.
Proposed renames, each confirmed in D2:

| Today | Breaks | Target |
|---|---|---|
| `cgs OPX` / `DEV` / `USR` (emit the transition) | rule 5 | `cgs <LAYER> transition` |
| `cgs PUB` (serve the public answer) | rule 5 | `cgs PUB answer` |
| `cgs <LAYER> .omniscience`, `.cgitsync` | rule 1 | `cgs <LAYER> mount omniscience`, `mount cgitsync` |
| `cgs <LAYER> request OUT REPO ROLE …` | rule 5 | `cgs <LAYER> request keys OUT REPO ROLE …` |
| `cgs <LAYER> request --register P=R … OUT.toml` | rule 2 | `cgs <LAYER> request register P=R … OUT.toml` |
| `cgs OPX <cgitsync op …>` (delegation) | rule 5 (mixed with the identity verbs) | D3 |
| `cgs <LAYER> generate-ukey --from PATH` | rule 2, to judge | D4 |

`env show|check`, `user-credential`, `intake`, `onboard --plan`, `enrol`, `admit`, `revoke`,
`publish`, `login TWIN [op …]`, `promote` and `--version` already conform and keep their
spelling. An old spelling is refused with a one-line message naming its new form (D7).

### I4 — logging

`logging.getLogger(__name__)` in every module. `cli.py` alone configures handlers. `INFO` for
command start and end, each OpFrontier transition, each file written or loaded, each external
call (`git`, `gh`, `cgitsync`, `ssh-agent`). `WARNING` for each refusal. **Never a login, a
password, an IDSEED, a private key or UniversalKey bytes**, at any level (S1, S2). Output stays
separate: the JSON answer and the plan shown before the `y` are the command's output, written
to stdout. Everything else goes through `logging`. Destination and quiet mode: D5.

### I5 — tests

`tests/unit/` (no subprocess, no network, no ssh, no real `~/.cgs`) and `tests/integration/`
(ssh-agent, sshd, git, `gh` doubles, `pixi run` tasks), each with a `conftest.py`. A pytest
marker `integration` is set automatically by folder. Whether `pixi run test` runs both: D6.
`test_docs.py` and `test_version.py` stay unit tests.

## 3. Lanes

Each lane alone owns its files. It also moves its own tests into `tests/unit/` or
`tests/integration/`, adds logging (I4) to its modules, and empties the check-oo lists (I1) for
its modules. No lane touches the version files, the CHANGELOG, this ticket or another lane's files.

| Lane | Owns | Depends on (frozen) | Lane gate |
|---|---|---|---|
| **L1 gate-cli** | `atcgs/__init__.py`, `__main__.py`, new `frontier.py`, `mounts.py`, `authorization.py`, `gate.py`, `cli.py`; tests `test_atcgs.py`, `test_layers.py`, `test_opfrontier_poex.py`, `test_build_name.py`, new `tests/unit/test_cli_grammar.py` (ported from ComplexGitSync) and `test_api_mirror.py` | I1 class names of L2–L4 (stubs), I2, I3, I4 | grammar test and mirror test pass; no `USAGE` string left; its modules off every check-oo list |
| **L2 keys** | `atcgs/identity.py`, `journal.py`, new `register.py`, `grant.py`, `pin.py`, `ukey.py`, `session.py`; test `test_identity_layer.py` | I1, I4; AdditionalSpecs §4–§5 | `contract-inspect` and `test_contracts` unchanged: **no frozen byte moves**; its modules off every list |
| **L3 verbs** | `atcgs/commands.py` (removed), new `workspace.py`, `access.py`, `login.py`, `credential.py`, `ukeygen.py`; tests `test_credential.py`, `test_ukeygen.py` | I1 names of L2 and L4's `GitHub` (stubs), I2 signatures, I4 | its modules off every list; S1–S9 unchanged |
| **L4 owner** | `atcgs/ownerinit.py`, `onboard.py`, new `github.py`, `registration.py`; tests `test_ownerinit.py`, `test_onboard.py`, `test_project_register.py` | I1 names of L2 and L3's `Workspace`, `AccessDesk` (stubs), I4 | its modules off every list; plan before the `y` unchanged |
| **L5 gates** | `.agent/.local/.dev/scripts/check_oo_conformance.py` and its baseline, `.agent/.local/.dev/scripts/contract_check.py`, `scripts/*.py`, the tasks of `pixi.toml` (`check-oo`, test tasks), pytest settings in `pyproject.toml`, `tests/conftest.py`, `tests/unit/conftest.py`, `tests/integration/conftest.py`, `test_docs.py`, `test_version.py`, `test_bump_version.py`, `test_contracts.py`, `test_scripts.py`, `tests/fixtures/` | I1 names (for imports in scripts), I5 | `pixi run check-oo` reports today's lists and fails on growth; tests found in both folders; scripts and `contract_check` import the new names |
| **L6 docs** (W2) | `TUTOS/` (REFERENCE included), `README.md`, `ALPHA.md`, AdditionalSpecs §1–§2 rewritten to the landed shape | the merged W1 | `test_docs` passes; every command in a TUTO spelled in I3 form |

**Why these cuts.** The import graph has three levels. L2's modules import nothing else in
atCGS. L3 and L4 import L2 and each other only through `Workspace`, `AccessDesk` and `GitHub`,
which I1 freezes. L1 only calls `Gate` into L2–L4. Tests follow the module they test. The two
files every lane would touch, `pixi.toml` and the check-oo baseline, belong to L5. Each other
lane's report says which lists it emptied, and L5 rewrites the baseline once, at merge.

**Dependencies on other Operating Spaces.** None expected. If a lane finds that ComplexGitSync
(for example its `op_levels`) or sshKeyGen must change, it writes a ticket in
`DevTickets/dependencies/<name>/` and the plan waits for it (§6).

## 4. Waves and gates

1. **W0 — freeze.** The orchestrator asks D1–D7 (§5) through the lead, then writes
   AdditionalSpecs §8 with I1–I5 and a digest line for the logging secret rule.
   *Gate*: `check-spectree` passes, and the owner's answers are recorded in §8.
2. **W1 — five lanes at once**, L1–L5, each in its own worktree. *Gate per lane*: lint, its
   own tests, its lane gate in §3. The orchestrator quotes each lane on its own.
3. **Merge** L2, then L3 and L4, then L1, then L5. L5 last: it rewrites the baseline from the
   merged code. *Gate*: the whole suite, unit and integration; `pixi run check-oo` with
   **every list empty**; `contract-inspect`; `cgitsync status` `errors=0`.
4. **W2 — L6 docs** on the merged tree. *Gate*: `test_docs`, `check-spectree`, and the
   orchestrator's quote of the whole.
5. **Release.** The orchestrator runs `pixi run bump-version major` (2.0.0), writes the CHANGELOG
   entry with the migration table of I3, and one record per lane.

## 5. Decisions for the owner (asked before the first edit)

| # | Question | Proposed |
|---|---|---|
| D1 | The facade's name | `Gate` (atCGS is "the gate"; `@cgs` stays the name in prose) |
| D2 | The renames of I3, row by row | as in I3 |
| D3 | How a cgitsync operation is delegated: `cgs OPX op status …`, or each delegated op generated as its own subcommand from ComplexGitSync's op list | generated subcommands: `cgs OPX status` keeps working, and argparse lists them |
| D4 | `generate-ukey --from PATH` adopts a copy, otherwise regenerates: is that two actions (rule 2)? | yes: `ukey adopt PATH` and `ukey regenerate`, `generate-ukey` refused with a pointer |
| D5 | Where logs go, and the quiet mode | `stderr` at `INFO`; `--quiet` drops `INFO` and keeps `WARNING`+ and transitions (DevSpecs Logging); no log file |
| D6 | Does `pixi run test` run the integration tests? | yes, both; plus `pixi run test-unit` for a fast run |
| D7 | An old spelling: refused with a pointer, or a hidden alias for one release | refused with a pointer (a `MAJOR` is the time to break) |

## 6. Refusals

- **No frozen byte moves.** AdditionalSpecs §5 (`atCGS/glyph/v1`, the register lines, the
  UniversalKey layout, the pin) and `spec/contracts.toml` are untouched. A refactor that needs one
  to change stops and is asked.
- **No security behaviour changes.** S1–S9 hold as written, and the API never takes a password.
- **No role vocabulary change.** The levels stay `OPX DEV USR PUB`, and `spec/contracts.toml`
  gains no `[roles]` table here. The Owner and the machine levels are
  `HT-BETA_1-2_RolesClarification_DevPlanTicket.md`, which waits for this plan and starts from
  its `Gate` and argparse, not from argv.
- **Nothing outside this Operating Space.** `./ComplexGitSync` and sshKeyGen are read only
  (AgentConduct §4.4).
- **No pixi task is renamed.** `check-oo` and the test tasks of D6 are added.

## 7. Acceptance

- `pixi run check-oo` shows the five lists empty, and its `--check` runs in the gates.
- `tests/unit/test_cli_grammar.py` passes on the real parser; `test_api_mirror.py` shows the
  parser and `Gate` name the same actions.
- `python -c "import atcgs; atcgs.Gate"` works, and every `Gate` method has a docstring naming
  its exceptions.
- No `print` outside `cli.py`'s output path; one `INFO` line at least per command start and end
  under `pixi run cgs … -v` (or the D5 equivalent); a test checks that no secret is logged.
- `tests/unit/` runs with the network off and no `ssh-agent`.
- `contract-inspect`, `test_contracts`, lint, the whole suite, `check-spectree`,
  `agentic --check` and `cgitsync status` (`errors=0`) all pass.
- REFERENCE, TUTOS and README spell every command in its 2.0.0 form.

## 8. Release

`MAJOR` → **2.0.0** (owner, 2026-12-02): the command line changes (I3) and the Python surface
appears (I2). The CHANGELOG entry carries the old-to-new table and says that registers,
UniversalKeys and `.cgs` files written by 1.x are read unchanged.
