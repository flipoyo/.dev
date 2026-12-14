> **Dropped — 2026-12-14, owner's decision.** Too costly and roundabout for the real need.
> Containers come back later, in a plan of their own. `asys` is proven on the real hosts instead,
> HTB1 (AlmaLinux) and MOLO1 (Debian), by the plan HostTakeover. A parity line it needs there
> (upgrade, index refresh, extra repositories, jail file, missing package) is a defect of that
> run, written then as a short ticket. Nothing of this plan was implemented.

# AsPackageFinal — finish AsPackage: make `asys` do what `bin/sys base` does, and prove it on a container of each family

*Created: 2026-12-08*

*Branch: HT-BETA*

> **Roadmap:** [TowardsHTBS](../Roadmap/TowardsHTBS_Roadmap.md), role DEV1, between its gates G2
> (MachineLevels Gate A) and G3 (proven on containers), which opens FirstGate.

> **Re-ranked 2026-12-13 (owner):** rank 2, behind `MachineLevels`, which renames the machine
> levels ORX, DEVX and USRX and gives each twin its own groups. This plan starts after
> MachineLevels's Gate A (the layout), never waits for its later waves (atCGS 2.1.0), and its
> container proof then runs the final layout.

## Abstract — read this first

**The one-line version.** [AsPackage](../archive/20261208_AsPackage_DevPlanTicket.md) built
the `adminsys` package and the `asys` command line and shipped them as 0.2.0 and 0.3.0, but
only tested on fake machines. This plan adds what the roles still lack to match
`bin/sys base` and `bin/sys ssh-harden` (system upgrade, package index refresh, extra
repositories, the intrusion-guard jail file, a missing package that does not stop the run,
`ssh-harden` undo), makes the container harness able to run `asys` inside a container, and
then **runs the acceptance of AsPackage's section 6 on a container of each family** and
records the evidence. Nothing is closed by a claim: each line below says what evidence
closes it.

**What this document is.** Where AsPackage stands (§1), the acceptance line by line with
its evidence (§2), the work with the exact files (§3), the lanes, waves and gates (§4), the
decisions for the owner (§5), what stays out (§6).

**Why it exists.** AsPackage's acceptance wording was "every line of section 6, on a
container of each family". Lines 1 and 2 are not met and no container ever ran. The owner
asked for a new plan to finish it (2026-12-08); AsPackage is archived and this plan replaces
it in the queue. The short ticket `as_roles_parity` is carried into it.

**Who it is for.** The owner, who answers §5, and the agents who implement it.

**What you need to do with it.** Pile 1, rank 2, after MachineLevels's Gate A. Answer D1 (where containers run) first:
without a container engine nothing in wave C can run. D2 to D8 each block only the lane §5
names.

```mermaid
graph TD
    F0["F0 freeze<br/>orchestrator: AdditionalSpecs 8.12"] --> A1
    subgraph WA["Wave A"]
        A1["F1 os: new OsFamily methods"]
        LH["LH harness installs asys<br/>in the container"]
        O["O ledger layout<br/>(needs D5)"]
        A1 --> A2["R1 system · R2 file<br/>R3 optional package · R4 sshd undo"]
    end
    A2 --> GA["Gate A: merge, fakes,<br/>check-public on the committed tree"]
    LH --> GA
    O --> GA
    GA --> WB["Wave B<br/>B1 Base role · B2 ssh-harden undo"]
    WB --> GB["Gate B: merge, fakes"]
    GB --> WC["Wave C, on a machine with podman (D1)<br/>P parity and acceptance tests,<br/>run on AlmaLinux and Debian"]
    WC --> GC["Gate C: evidence quoted per line of 2,<br/>release"]
    GC --> WD["Wave D<br/>J docs, R5 retire bin/sys commands (D6)"]
    WD --> GD["Gate D: close"]

    classDef gate fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class F0,GA,GB,GC,GD gate;
```

---

## 1. Where AsPackage stands

Delivered by AsPackage, **on fakes only**: the core, the OS families (`os/rhel.py`,
`os/debian.py`), the resources (`Package`, `Service`, `FirewallRule`, `SshdSetting`,
`PixiInstall`, `User`, `Group`, `Directory`, `AuthorizedKey`), `plan` and `apply`, the levels,
the GATE TOML, and the roles `base`, `build`, `ssh-harden`, `gate`, `twin-host`; 0.2.0 (gate
A) and 0.3.0 (gate B). The interfaces are frozen in
[AdditionalSpecs.md](../../../.localSpec/AdditionalSpecs.md) §8.

What the evidence does not cover, and this plan must:

- Nothing ran on a container or a real machine; no container engine exists on the
  development workstation. `tests/containers/` and `tests/parity/` skip.
- `tests/parity/test_parity_base.py` is a skeleton: the harness does not install `adminsys`
  inside the container, so `asys` does not exist there.
- The role `base` does not reproduce `os_upgrade`, `os_pkg_refresh`, `os_extra_repos` (EPEL
  and CRB, needed for git-crypt and fail2ban on AlmaLinux), the fail2ban jail file
  (`write_fail2ban_jail` of `lib/common.sh`), or the skip of a missing package of
  `install_group`; the role fails the apply on one. `ssh-harden` lacks `--undo` and the
  confirmation question.
- The root-owned `/opt/adminSys` path of `bin/sys` has never run as root.
- The `.omniscience` layout that `read_public_keys` assumes was never checked against a real
  ledger (the `.omniscience` of this tree is a crash-test repository, empty of keys).
- Debian has only run on fakes.
- The old config names `as.cgs` and `as-dev-beta.cgs` remain in the private specs, and the
  public documents carry "not yet verified" notes.

## 2. The acceptance, line by line

The six lines of AsPackage's section 6, and a seventh that the first plan could not state.
A line is closed only by the evidence in its row, recorded in the CHANGELOG entry of the
release under *Ran on*, with the family and the engine named. "Fakes" never closes a line
whose evidence says container.

| # | Line (AsPackage §6) | Evidence that closes it | Lane |
|---|---|---|---|
| 1 | `asys plan` on a machine already set up by `bin/sys base` reports 0 change; on a fresh AlmaLinux container it lists what `common/base.sh` would do, each line with its shell command | On a fresh container of each family (D3): `asys plan --role base` exits 0 or 3 and lists additions, each with its command; the packages it lists are the set that `bin/sys base` then installs (compared by name, the packages `base.sh` reports as missing excepted and listed); then, after `bin/sys base` has run **in the container**, `asys plan --role base` ends with `0 to add, 0 to change`. Both outputs kept in the report | P |
| 2 | `sudo asys apply` twice in a row: the second run changes nothing | In a container, as root, through `bin/sys apply` from `/opt/adminSys`: the first run ends `applied <n> change(s)` with n > 0; the second prints a plan with `0 to add, 0 to change` and `applied 0 change(s)`. For the roles `base`, `ssh-harden` (with a key in place) and, with a GATE file of two twins in the spelling and layout of MachineLevels (per-twin DEVX and USRX groups), `gate` | P |
| 3 | No `Resource` names a package manager, a firewall or a service name | Already closed by `tests/guards/test_no_os_names.py`; stays closed when the new files (`resources/system.py`, `resources/file.py`) and the jail pass it, the jail path and text coming from `OsFamily` (§3 item 2) | F1, R1, R2 |
| 4 | The default pixi environment still has no Python, and `bin/sys detect` works on a server with only bash and git | A bare container (no Python, no pixi, git only) where `git clone` then `bash bin/sys detect` prints a `family` line, on each family; and a test that `pixi.toml`'s default `[dependencies]` hold no Python | P |
| 5 | No code path of `adminsys` reads a private key, a UniversalKey or a token (test on imports and file accesses) | `tests/guards/test_no_secrets.py` passes; and `bin/sys check-public` is clean **on the committed tree or a clean checkout** (it scans only tracked files) | orchestrator, each gate |
| 6 | `pixi run asys --help` and the installed `asys` show the same commands | In a container after `pixi install -e py`: `pixi run asys --help` and `.pixi/envs/py/bin/asys --help` print identical text, and `asys --version` equals the version in `pixi.toml` | P |
| 7 | **New.** The root path: `bin/sys apply` as real root runs only the root-owned `/opt/adminSys` copy | In a disposable container: after the steps of the header of `.config/asys.cgs` (copy or bootstrap, `chown -R root:root`, `chmod -R go-w`, `pixi install -e py` as root) `bin/sys apply` runs; after `chmod g+w` on a folder of the path it prints `sys: ... writable by a non-root account; refusing` and exits 1; `sudo bin/sys plan` follows the same rule | P |

Not on this list on purpose: a run on a physical server. A container proves the commands
and the order; it does not prove the bootloader, the provider's installer or a real network
firewall. The CHANGELOG says so.

## 3. The work

Each item names the files that exist or are new; nothing else is touched.

1. **OS additions (the commands behind the new resources).** `OsFamily` already returns
   `upgrade_cmd`, `pkg_refresh_cmd`, `list_updates_cmd`, `extra_repos_cmds`. Add, abstract in
   `src/adminsys/os/base.py` and written only in `os/rhel.py` and `os/debian.py`:
   `pkg_available_cmd(pkg)` (exit 0 iff the configured repositories can install it),
   `extra_repos_present_cmd()` (exit 0 iff the extra repositories are in place; `None` on a
   family that has none) and `intrusion_guard_jail() -> tuple[str, str] | None` (path and
   text of the jail file; the names of the service stay in the family files).
   `tests/fakes.py` (`FakeOsFamily`) follows. Lane F1.
2. **Resources for the system level**, in the new `src/adminsys/resources/system.py`:
   `SystemUpgrade()`, `PackageIndexRefresh()`, `ExtraRepositories()`, each wrapping the
   `OsFamily` commands of item 1. Their `check` must keep a second run at `=` (D4 decides
   the policy). Lane R1.
3. **A file resource**, new `src/adminsys/resources/file.py`:
   `File(path, content, mode="0644", owner="root", group="root", present=True)`; `check`
   reads through `host.fs`, `plan` writes the exact content with a command, `present=False`
   removes. It names no distribution; the jail file is built from item 1's method. Lane R2.
4. **Tolerate a missing package.** `Package(name, optional=False)` in
   `src/adminsys/resources/package.py`: with `optional=True` the command is the family's
   install command followed by a skip that writes `package <name> not available: skipped`
   to stderr and returns 0, and `plan` is `=` for it when `pkg_available_cmd` fails. The
   engine and `Change` stay as frozen. Lane R3.
5. **`ssh-harden` undo.** A resource in `src/adminsys/resources/sshd.py` that removes the
   drop-in and reloads sshd with the commands the family gives; the role
   `src/adminsys/roles/ssh_harden.py` offers it as a second role module (D8). Lanes R4, B2.
6. **The role `base` as `bin/sys base`.** `src/adminsys/roles/base.py`: in the order of
   `common/base.sh`: upgrade (D4), extra repositories, index refresh, the packages (optional
   by D7), pixi, the jail file, the services. Lane B1.
7. **The harness installs `adminsys` in the container.** In `tests/containers/harness.py`
   and the two Containerfiles: network, `git`, `curl`, `ca-certificates`; a method that
   copies the tree to `/opt/adminSys`, makes it root-owned and not group- or world-writable,
   runs `bin/sys pixi` and `pixi install -e py` there, and a `run_sys` that calls
   `bin/sys plan` and `bin/sys apply`. Lane LH.
8. **The tests that run on a container.** New files under `tests/parity/`; the existing
   `test_parity_base.py` is rewritten, not extended. Lane P.
9. **Verify the `.omniscience` layout** (lane O, D5): read a real ledger, read-only, and
   compare it with what `read_public_keys` in `src/adminsys/resources/omniscience.py` assumes
   (identity = first folder under the ledger root, or the file stem of a `*.pub`). A match
   needs a test fixture shaped like it; a mismatch is fixed in that file, and when the
   ledger's owner must change something, it becomes a dependency ticket in
   `DevTickets/dependencies/<name>/` (sshKeyGen or atCGS), written then and not before; it is
   transferred only by the owner command `transfer ticket`.
10. **Retire the `bin/sys` commands whose role has proven parity** (D6): `bin/sys`,
    `common/*.sh`, `README.md`, `CLASSIFICATION.md`, `docs/`, in one change per command, and
    only after Gate C. Lane R5.
11. **Documents.** Remove each "not yet verified" note that the evidence closes, and keep
    the others: `README.md`, `TUTOS/Install-a-GATE.md`,
    `TUTOS/Config-server-Infra-DigitalTwin.md`. Lane J.
12. **Housekeeping, by the orchestrator at the last gate, not a lane:** the old names
    `as.cgs` and `as-dev-beta.cgs` in `.agent/.local/.claude/CLAUDE.md`,
    `.agent/.local/.localSpec/AgenticManifest.md`, `.agent/.local/.localSpec/audit.md`,
    `.agent/.local/.dev/as-dev.md` and `.agent/.local/.dev/DevTickets/README.md`.

## 4. The lanes

Run by parallel workers under one orchestrator
([AgentConduct.md](../../../../.distant/dev-sync/AgentConduct.md) §4.3). **The harness cuts
worktrees from the stale `origin/HEAD`**: the lead creates each one from the committed HEAD
(`git worktree add .claude/worktrees/<lane> -b lane-<lane> HEAD`), checks its base with
`git log -1`, and removes it and its branch once merged. Every lane owns its files alone,
and its test files `tests/test_<module>.py`. A worker that needs a change outside its files
stops and reports; the orchestrator amends the freeze. Nobody writes outside this tree.

**The freeze (F0).** The orchestrator writes a new subsection of `AdditionalSpecs.md` §8
(8.12) before any lane starts: the three new `OsFamily` methods of item 1; the
signatures of `SystemUpgrade`, `PackageIndexRefresh`, `ExtraRepositories`, `File`,
`Package.optional`, the sshd removal resource; the constructors `Base(...)` and the
undo role; the harness methods `install_asys`, `run_sys`; the files below. It holds no
logic.

**Not a lane, written at the gates by the orchestrator:** `pixi.toml` (a task that runs the
container tests, D2), `pyproject.toml`, `lib/common.sh` and the README title (version),
`CHANGELOG.md`, `pixi.lock`, `AdditionalSpecs.md` §8.12, and the private specs.

| Wave | Lane | Waits for | Owns | Delivers |
|---|---|---|---|---|
| A1 | **F1** os | F0 | `src/adminsys/os/base.py`, `src/adminsys/os/rhel.py`, `src/adminsys/os/debian.py`, `tests/fakes.py`, `tests/test_rhel.py`, `tests/test_debian.py` | the three methods of item 1, on both families, and in `FakeOsFamily` |
| A1 | **LH** harness | F0, D1 | `tests/containers/` (all files) | item 7; `Container.install_asys`, `run_sys`; skips cleanly without an engine |
| A1 | **O** ledger | F0, D5 | `src/adminsys/resources/omniscience.py`, `tests/test_omniscience.py` | item 9; findings listed, the code and its fixture corrected if needed |
| A2 | **R1** system | gate of A1 (F1) | `src/adminsys/resources/system.py`, `tests/test_system.py` | item 2 |
| A2 | **R2** file | gate of A1 (F1) | `src/adminsys/resources/file.py`, `tests/test_file.py` | item 3 |
| A2 | **R3** optional package | gate of A1 (F1) | `src/adminsys/resources/package.py`, `tests/test_package.py` | item 4 |
| A2 | **R4** sshd undo | gate of A1 | `src/adminsys/resources/sshd.py`, `tests/test_sshd.py` | the removal resource of item 5 |
| B | **B1** base role | Gate A, D4, D7 | `src/adminsys/roles/base.py`, `tests/test_role_base.py` | item 6 |
| B | **B2** undo role | Gate A, D8 | `src/adminsys/roles/ssh_harden_undo.py`, `tests/test_role_ssh_harden_undo.py` (and `roles/ssh_harden.py`, `tests/test_role_ssh_harden.py` only to share the settings) | item 5 |
| C | **P** parity | Gate B, D1, D3 | `tests/parity/` (all files; `test_parity_base.py` rewritten; new `test_apply_twice.py`, `test_bare_detect.py`, `test_root_path.py`, `test_console_script.py`) | the evidence of §2 lines 1, 2, 4, 6, 7 |
| D | **R5** retire | Gate C, D6 | `bin/sys`, `common/*.sh`, `lib/common.sh` (only the retired parts), `README.md` (§3 commands), `CLASSIFICATION.md`, `docs/` | one command at a time |
| D | **J** docs | Gate C | `README.md` (the `asys` section), `TUTOS/Install-a-GATE.md`, `TUTOS/Config-server-Infra-DigitalTwin.md` | item 11 |

`TUTOS/Install-a-GATE.md`, `TUTOS/Config-server-Infra-DigitalTwin.md` and the `asys` section of
`README.md` are also MachineLevels's docs lanes' files: J starts from them as MachineLevels left
them, and if MachineLevels's wave C runs at the same time, the lead merges one before the other.
`README.md` is written by R5 (§3 commands) and J (the `asys` section) in the same wave:
they own different sections and never the same lines; the lead merges R5 before J.
`tests/guards/` has no owner in this plan: it must pass unchanged. A new file that cannot
pass it stops its lane, and the orchestrator opens a lane for the guard.

**Interfaces shared, and the stub each waiting lane uses.** A2 lanes code against F1's new
methods; they wait for A1's gate and use the merged `FakeOsFamily`, so no stub. B1 waits
for A2's gate and imports the real resources. P uses the harness of LH as merged. Inside a
wave no lane depends on another.

**Gates.** *Gate A* (after A1 and A2 merged): the whole suite on fakes, ruff, both guards,
`check-public` on the committed tree; release proposed minor (MachineLevels releases first). *Gate B* (after wave B):
the same, plus the plan of `base` read by the orchestrator against `common/base.sh` line
by line. *Gate C* (after wave C, on the machine of D1): every row of §2 quoted with its
evidence; release proposed patch, or minor if parity changes what the role does. *Gate D*:
documents match the evidence, retirements done or refused (D6), the private specs cleaned,
this plan archived.

## 5. Decisions for the owner

Asked with `AskUserQuestion` before the first edit. A recommendation is never the answer.

- **D1 — Where do the containers run?** There is no podman or docker on the development
  workstation. Options: (a) install podman there (rootless) and run wave C on it;
  (b) a spare machine or virtual machine with podman, reached by the owner; (c) no
  containers, accept that the acceptance stays "on fakes" (then this plan cannot close).
  *Recommendation: (a), or (b) if the workstation must stay as is.* **Blocks:** LH and P.
- **D2 — A job that runs the container tests?** The project has no CI. Options: (a) none, the
  orchestrator runs them by hand at the gates; (b) a pixi task in the `py` environment, run by
  hand (`pixi run test-containers`); (c) a CI-like job on a machine with podman.
  *Recommendation: (b).* **Blocks:** nothing; shapes the gate.
- **D3 — Which families are in scope for this release?** (a) AlmaLinux 10 only, Debian stays
  "not proven"; (b) both, and Debian may be reported "not proven" if it fails; (c) both, and
  both must pass. *Recommendation: (b): AlmaLinux must pass, Debian is run and reported.*
  **Blocks:** P and the wording of §2.
- **D4 — How are the system upgrade and the index refresh planned?** `bin/sys base` runs them
  every time; a plan that always shows them is never at 0 change. Options: (a) off by default
  (`Base(upgrade=False)`), refresh only when a package is to be installed; (b) always shown as
  a change; (c) shown only when `list_updates_cmd` reports something. *Recommendation: (a) for
  the upgrade, (c) for the refresh.* **Blocks:** R1 and B1.
- **D5 — A real ledger to verify the `.omniscience` layout.** The one in this tree is a
  crash-test repository. Options: (a) the owner points to a read-only checkout of the real
  ledger (atCGS or sshKeyGen); (b) the layout stays an assumption, documented, and lane O is
  not run. *Recommendation: (a).* **Blocks:** lane O, and any later lane that relies on
  `AuthorizedKey` from the ledger.
- **D6 — Are `bin/sys` commands retired at the end?** `bin/sys base`, `pixi` and `update` are
  the bash bootstrap: `asys` needs the Python and pixi they install. Options: (a) retire
  none, `asys` is proven on an already bootstrapped machine and `bin/sys` stays;
  (b) retire only `ssh-harden`, once its role has undo and parity; (c) retire `base` too,
  which needs a bootstrap path that does not need `base` first. *Recommendation: (a), then
  decide (b) with the evidence.* **Blocks:** lane R5 only.
- **D7 — A missing package: skip like the bash, or fail?** Options: (a) the group packages are
  optional and the apply reports each skipped one (like `install_group`); (b) fail the apply;
  (c) optional, with `Base(strict=True)` to fail. *Recommendation: (c).* **Blocks:** R3 and B1.
- **D8 — How `--undo` and the confirmation of `ssh-harden` reach the command line.** The
  command line gives a role no options. Options: (a) a second role module `ssh-harden-undo`
  and no new flag; the plan is the confirmation, as `asys apply` already asks `[y/N]`;
  (b) a new `--option key=value` on `asys plan` and `asys apply` (a change to `cli.py`,
  outside every lane here). *Recommendation: (a).* **Blocks:** R4 and B2.
- **D9 — How much of the root path is run for real?** In the container the tree is copied to
  `/opt/adminSys` and the header steps of `.config/asys.cgs` are run, but `cgitsync
  bootstrap` is not. Options: (a) as just said; (b) also a `cgitsync bootstrap` as root in
  the container (needs network and the repository addresses). *Recommendation: (a) now; (b)
  on the first real GATE.* **Blocks:** the wording of row 7 only.

## 6. Out of scope

- Making, storing or loading keys and identities (sshKeyGen, atCGS).
- Installing the content of a TWIN (ComplexGitSync, atCGS).
- A run on a physical or provider server: that is FirstGate's, after this plan's Gate C.
  Machines outside the DigitalTwin infrastructure.
- A new OS family.
- Any change to `src/adminsys/cli.py`, `core/` or `engine/` unless the orchestrator amends
  the freeze (D8 option b, for instance).
- Writing in another Operating Space: work it needs becomes a ticket in
  `DevTickets/dependencies/<name>/`.
