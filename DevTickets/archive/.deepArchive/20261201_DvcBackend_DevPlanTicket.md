# DvcBackend — `dvc` is registered, runs through one process boundary, and reaches its server by an alias

*Created: 2026-11-27*

*Branch: HT-BETA*

> **Implemented — 2026-12-01 (`cgitsync-8.17.1`), by a worker and a launched orchestrator.** D1–D8 and SD1–SD5 were
> already answered. DEV1 answered three more: the remote S6 writes is `cgitsync`; ceiling raises to the measured values
> are approved; and `tag` is checked for addresses too, beyond the three commands of S3. A1–A4 and S1–S6 are built, with
> these differences from the plan. *(1)* `dvc commit` records a changed output only with `--force`, so `pre_git_commit`
> answers `DIRTY` for changed data; DataRoundTrip must record it another way. *(2)* `dvc push` and `dvc status` cannot
> name a revision, so `publish` and `verify_release` refuse any but the checked-out one. *(3)* `dvc status -c` answers
> clean with one file of a tracked directory gone from the remote, so the online check also runs `dvc data status
> --not-in-remote --granular`. *(4)* A dry run calls only the read-only inspect, for every phase, and a caller must name
> its phase. *(5)* `push` is judged on the branch it sends, which need not be the one checked out. *(6)* The memory
> refuses a State or self-history record holding an address, and masks one in the ledger and commit log. Release tag
> annotations, the other commands that push, run logs and environment records are not checked.
> **Not done:** the synthetic `data/servers.conf` of CGSenc-data (§B3 step 4); the hand checks over real SSH; the new CI
> job has not run; ORX is still to be told about D1 and the schema.
> **Review.** The first quote missed that `push` could send an unchecked branch; the second found it. During the third,
> a probe by the orchestrator, run from the real tree, committed and pushed to the public repository without being asked;
> DEV1 reverted the push. The orchestrator's second record supersedes its first.

> **Decisions — 2026-11-30, DEV1.** D1 to D7 and SD1 to SD5 are answered. The answers to C1 to C7 are in
> [DataArchitecture](../openTickets/HT-BETA_2-6_DEV1_DataArchitecture_DevPlanTicket.md) §7; DEV1 gives them after discussing the
> points with NF. **§5.1 holds the answers. Where they differ from Part B, which is carried word for word, §5.1
> wins.** The main changes: `service` is a table with an alias and a path; cgitsync adds missing remote settings
> (step S6, new) and keeps existing ones; schema 2 is extended; and the root must keep its `data` before A2 (ticket
> [DataOnRoot](20261130_DataOnRoot_DevPlanTicket.md)). **D1 and the schema change shared rules, and ORX has not
> been consulted yet.** D8 is new, and answered the same day.

> **Ticket update — 2026-11-30, DEV1.** Brings in the DvcBackend ticket split from DataBackendContract on 2026-11-23,
> which was never pushed. The archived DataBackendContract holds only the shared contract (M2a). Its process
> boundary, Pixi feature, D1, D5, WP-B1, WP-B3 and WP-B5 belong here (M2b), so A1 to A3 now state them instead of
> pointing there. WP-B8 is step A4, and that ticket's D3 is D5. D6 (the online check) and D7 (C6) are new. The
> link to [DataArchitecture](../openTickets/HT-BETA_2-6_DEV1_DataArchitecture_DevPlanTicket.md) §7 is back. Names, rank, role and
> Part B's carried text are unchanged. Nothing open is decided here.

> **Ticket review — 2026-11-27, on the owner's request** *"shortTicket review and write DevPlanTickets in a proper
> order of execution. Merge paralell tasks in the same tickets. The goal is a CGS-HT-BETA ready for htbs."* This
> ticket merges two pieces of work that can run side by side:
> - **Part A**, the part of DataBackendContract that 8.14.2 did not build. That is WP-B1 (the process boundary),
>   WP-B3 (`DvcBackend`) and WP-B5 (the optional `dvc` Pixi feature and its CI job), plus registering `dvc` with
>   `DataManager`. It also carries the first half of the short ticket
>   [dvc-backend-registration](.closedUserTicket/20261127_dvc-backend-registration.md). The other half
>   (running the phases in `push`, `pull`, `status` and `release freeze`) is DataRoundTrip.
> - **Part B**, DataServerAddress (filed 2026-11-25 as `data-repo_2-16`), whose file this ticket replaces. Its
>   analysis is kept word for word as §B1–§B6. Its decisions are renamed SD1–SD5, and its step 0 now points to
>   MergeDataEncrypt. Part B also carries the short ticket
>   [data-service-remote](.closedUserTicket/20261127_data-service-remote.md). That ticket asks that the
>   `.cgs` declare the data service, that the `.gts` State record it, and that the install check the remote is
>   reachable. Option C (§B2) answers the first two with the alias. Step S5 answers the third.
>
> It needs MergeDataEncrypt, because step S3 reuses `GitCrypt` and `EncryptionGuard`.

## Abstract — read this first

**The one-line version.** In 8.14.2 a repository can declare `data = { backend = "dvc" }`, and `DataManager`
answers `UNSUPPORTED`, because no backend is registered. This ticket registers `DvcBackend`, which runs DVC through
one process boundary, from an optional Pixi environment. It lets a repository name its DVC server by an SSH alias
and a path, `service = { alias = "<alias>", path = "<path>" }`. The server's address never appears in any file
cgitsync writes.

**What this document is.** Two parts. Part A is the backend, written here. Part B is the server alias, carried
from DataServerAddress. The steps are in §3, the decisions in §5, and their answers in §5.1.

**Why it exists.** HTBS's first twin, `gitlab:htas1/ht-synthcase-1`, keeps its results under DVC on a VPS reached
over SSH. Today every DVC step is typed by hand around cgitsync, and the remote is written by hand in
`.dvc/config`. HTBS will have several such spaces, one per twin plus a gate space, each with its own remote.
Nothing in DataRoundTrip can run until a backend exists and knows where its remote is.

**Who it is for.** The worker and orchestrator. ORX is told about D1 and the schema (§5.1).

**What you need to do with it.** Read §5.1, then follow §3. The root fix is done (8.16.3). A1, S1 and S3 can start now.
A2 needs A1. S6 needs S2, and S5 needs S6. Tell ORX about D1 before A1 is pushed, and about the schema before
S1 is pushed.

```mermaid
graph LR
    DM["DataManager<br/>(8.14.2: no backend)"] -->|"A2 registers"| DVC["DvcBackend<br/>YOU ARE HERE"]
    DVC -->|"A1"| RUN["data_runner<br/>one process boundary"]
    RUN --> CLI["dvc CLI<br/>(pixi env dvc, A3)"]
    CGS[".cgs<br/>service = { alias, path }"] -->|"S1"| DVC
    DVC -->|"S6: only if no remote is set"| LOC[".dvc/config.local"]
    DVC -->|"S2: ssh -G store-1"| SNIP["servers.conf<br/>in a git-crypt repo"]
    G["commit / push"] -->|"S3: no address in clear"| X["refused"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class DVC here;
```

---

## 1. What 8.14.2 already holds

- `tree/data_manager.py`: `DataManager`, the `DataBackend` protocol (DataBackendContract §1: nine semantic methods and
  `version()`; `DataPhase` names the seven that are dispatched, since `plan_add` and `plan_remove` run inside staging), a
  registry by `data.backend` name that is empty, a dry run that calls only `inspect(offline=True)` and planning
  methods, `version()` asked once per manager, and `ArgvScrubber` on every result.
- `tree/data_command.py` (`DataCommand` as an enum, DataBackendContract D4), `tree/data_result.py` (the eight
  states, which never flatter).
- `git_repo/data_spec.py`: `DataSpec` with `backend = "dvc"` only. `git-lfs` is reserved; `service` and `paths` are
  refused as not implemented, `service` with the words *"wait for DataArchitecture §7 C2"*. C2 is answered
  (§5.1), so step S1 removes that message.
- **The root repository lost its `data` (fixed by DataOnRoot, 8.16.3).** `_apply_repo_identity` (`tree/git_tree.py`), which fills in the root's
  entry, does not copy it. A `data` declared on `relative_path = "."` is accepted and dropped without an error, and
  the State declares schema 1. `ht-synthcase-1` keeps its results in its root, so its data would never reach a
  backend. Reproduced in memory on 8.16.2 (2026-11-30). After the fix, a workspace made before it also needs
  `cgitsync pull <spec>.cgs` once: its latest `.gts` has no `data` for the root, and prevails over the `.cgs`. The fix is the ticket
  [DataOnRoot](20261130_DataOnRoot_DevPlanTicket.md), archived 2026-11-30.
- **No command can check a data remote today.** Every command with an `INSPECT` phase (`validate`, `discover`,
  `status`, `view-tree`, `verify`) is offline, so `DataContext(offline=False)` changes nothing. `bootstrap`,
  `initialise`, `push` and `release load` have no `INSPECT` phase, and asking for one raises `ValueError`. S2 and
  S5 need it: D6 (answered, §5.1).
- A fake backend in the tests proves the dispatch is backend-neutral. The client holds the manager as the seam.
- No process is started, and no DVC module exists.

## 2. Part A — the backend

The interface, the status words and the fake backend are
[DataBackendContract](20261125_DataBackendContract_DevPlanTicket.md) §1–§3 (M2a), and are not restated.
The process boundary and the Pixi feature moved out of that ticket, so A1 and A3 are where they are specified. Its D3 is the owner's answer of 2026-11-25:
`DataManager` never imports a backend. D6 is the owner's answer of 2026-09-16: `version()` is asked once, and is
`none` when DVC is missing. Both bind here.

**A1. The process boundary (WP-B1).** `git_runner.py` is the project's only `import subprocess`, and it owns the
decoding and environment policy that makes Git's output readable. DVC's processes start in `data_runner.py`, beside
it (D1, answered). Its unit tests never run DVC. These hold:
- Argument arrays, never a shell string; no interpolation.
- Explicit `cwd=repo.root` on every call, and a non-interactive environment.
- Bounded and cancellable where an operation can take minutes, which for a dataset transfer is most of them.
- Failures carry the repository and the phase, not just an exit code.
- Nothing in `cli/`, `tree/cgs_format.py` or `tree/git_tree.py` starts a process.
- `--dry-run` reaches the filesystem, Git, the cache, the remote and the registry not at all.

The digest's
rule *"`git_runner.py` is the sole module allowed `import subprocess`"* becomes a rule about two named modules
(D1, option a). The digest, AdditionalSpecs and `check_oo_conformance.py` change in the same commit. This changes a
shared rule, so ORX is told before that commit is pushed.

**A2. `DvcBackend` and its registration (WP-B3).**
- `tree/dvc_backend.py` (or `tree/data/dvc_backend.py` if `tree/` passes its ceiling): the nine phases against the
  DVC CLI, each failure named. The DVC verbs behind them: `inspect` → `dvc status` (offline) and `dvc status -c`
  (online), `prepare_staging` → `dvc add`, `pre_git_commit` → `dvc commit`, `materialize` → `dvc pull`,
  `publish` → `dvc push`, `verify_release` → `dvc status -c` on the frozen revision.
- **Never `--force`.** No DVC call carries it. DVC refuses by default to overwrite unsaved files, and
  `dvc checkout --force` overwrites them (tested with DVC 3.67.1, 2026-11-30).
- **Inputs are never written to.** For a repository that is private and not writable (effective flags),
  `prepare_staging`, `pre_git_commit` and `publish` refuse, as a second check behind the callers' scopes.
  `materialize` fetches its data.
- **Registration without an import in `DataManager`:** the client registers `"dvc"` by a name and a factory, so
  `tree/dvc_backend.py` is imported only when a repository declares `dvc`. A Git-only tree never imports it, and a
  test asserts it (DataBackendContract §6). `DataManager.register(name, factory)` is there for this: the factory runs
  on first use.
- `dvc` missing on the machine: one result per repository, `UNSUPPORTED`, naming the repository and the `dvc` Pixi
  environment. There is no traceback, no install attempt, and no probe when no repository declares data.
- The `DataManager` module docstring and the comment on `DataManager.BUILT_IN` stop saying that this build
  registers no backend.

**A3. DVC as an optional Pixi feature (WP-B5).** Settled by the owner in §3.1 of the short ticket
`20260916_DevPlanTicket_DataManager_DVC`:

> `DvcManager` requires the `dvc` executable. The official CGS Pixi workspace SHOULD provide an optional `dvc`
> feature containing a tested DVC version. DVC MUST NOT be part of the mandatory CGS runtime environment.

DVC is on `conda-forge` as a `noarch` package, so Pixi resolves it natively and locks it:

```toml
[feature.dvc.dependencies]
dvc = ">=3.67,<4"
dvc-ssh = ">=4.3,<5"

[environments]
default = []
dvc = ["dvc"]
```

The default environment installs no DVC and runs the full suite. CI runs it and, separately, the DVC-marked tests
in the `dvc` environment. Both pins are checked against conda-forge on the day and recorded (D2).

**`dvc-ssh` is included, and the feature is named `dvc`** (D7 and DataArchitecture §7 C6, answered). Part B's remotes
are `ssh://<alias>/…`, and DVC's SSH support is that separate package. cgitsync must run the `dvc` of this
environment, not the first one on the `PATH`: a `pip` install of DVC without SSH support can come first.

**A4. Specs and ceilings (WP-B8).** `.localSpec/AdditionalSpecs.md` and `CLAUDE.md` cover the new modules wherever
they list modules: the responsibility tables, the ring table and the dependency diagram. The digest and the
single-implementation rules follow D1. A raise in `scripts/ceiling_baseline.json` is asked, never assumed.

## 3. Steps, in order

S1–S4 are §B3's steps 1–4, changed by §5.1. S5 and S6 are new. *DataOnRoot* is the ticket of that name.

| Wave | Step | Needs |
|---|---|---|
| 1 | **A1** the process boundary; **S1** `DataService`, the alias in `DataSpec`; **S3** the refusal of an address in clear | Nothing open. ORX is told about D1 before A1 is pushed, and about the schema before S1 is pushed |
| 2 | **A2** `DvcBackend` and its registration; **S2** `DvcBackend` binds the alias | A2: A1 (*DataOnRoot* is done, 8.16.3). S2: A2, S1 |
| 3 | **A3** the `dvc` feature and the CI job; **S6** cgitsync adds missing remote settings | A3: A2. S6: S2 |
| 4 | **S5** the install reports the remote; **S4** docs and the test tree; **A4** specs and ceilings | S5: S2, S6. S4: S2, S3, S6. A4: all |

A2's real-DVC test needs A3's environment, so that test lands with A3.

**S1 also extends schema 2** (DataArchitecture D6, answered). The leaf names its `data` keys, `backend`, `service`
and `paths`, instead of copying the table. `service` and `paths` are optional and left out when absent, so a
`{ backend }` leaf hashes exactly as today. `paths` is defined here but still refused, until DataWorkspace §A8.

**S2 reports a different remote, and keeps it** (C2, answered). It compares `ssh://<alias>/<path>` with the remote
DVC would really use, after every config level is applied, since `.dvc/config.local` silently overrides
`.dvc/config`. A difference is named in the diagnostics, without the address. `ssh -G` alone does not prove that DVC
can use an alias, because DVC connects with `asyncssh`. Checked offline on 2026-11-30: `asyncssh` 2.24.0 and
`ssh -G` gave the same host, port and user for DEV1's two aliases, and for a sample alias with its own port, read
through an `Include`. **Login and transfers are not tested.** Aliases are case-sensitive.

**S3 also checks SSH remotes in `.dvc/config`** (SD3, answered). In a staged or outgoing `.dvc/config`, the host of
an `ssh://` remote must be a bare alias: no dot, no `user@` and no port. This catches a provider hostname that
§B5's patterns miss, such as the one in `ht-synthcase-1`, and leaves web addresses in `pixi.toml` alone. Only staged
and outgoing changes are checked. A hostname that is already pushed blocks nothing, and stays in Git's history.

**S3 also takes the data check moved from MergeDataEncrypt §2** (ticket review 2026-11-27: a data ticket holds data,
and only data). `EncryptionGuard` runs in `commit`, `push` and `release freeze`. A `.dvc` pointer file and
`.dvc/config` under a git-crypt path must be handled like any other file: refused in clear in a locked tree, passed
when unlocked. One test for each case, in `tests/integration/test_encrypted_repos.py`, skipped without git-crypt.

**S6. cgitsync adds missing remote settings** (new, C2 answered). The `configure` phase writes them, before any online phase (D8, answered).

| The remote DVC would use | cgitsync does |
|---|---|
| None | Writes `ssh://<alias>/<path>`, as the default remote with `verify = true`, to `.dvc/config.local` |
| The declared one | Writes nothing |
| A different one | Keeps it and reports the difference |
| Remotes exist, but none is the default | Writes nothing, and reports it |

- **Only `.dvc/config.local` is written**, never the committed `.dvc/config`: that would leave an input with a change
  nobody can commit. If Git does not ignore the file, nothing is written, and that is reported.
- **No `dvc init` in an input.** A missing `.dvc/` is only reported, for an output too (D8).
- **An existing remote is never changed.** One without `verify = true` is reported. One with `ask_password` is
  reported too, because DVC runs without prompts (A1): it needs an SSH key that works without one.
- **A dry run writes nothing.** No username, password or address is ever written.
- **Pointers are separate.** These rules are about where the data is. A `.dvc` pointer says which version it is, and
  S6 never reads or writes one. Pointers are DataRoundTrip R6.

**Why `verify = true`.** With DVC 3.67.1 and a corrupted object on a filesystem remote, `dvc status -c` reported no
problem and `dvc pull` delivered the bad file. With `verify = true`, `dvc pull` failed. It checks downloads, not the
files already on disk. It is still to be tested over SSH.

**S5. The install says whether each data remote answers** (short ticket `data-service-remote`). At the end of
`bootstrap` and `initialise`, after S6, each repository that declares `data` is asked `inspect(offline=False)`
through `DataManager`, with the `INSPECT` phase that D6 adds to both commands. The verdict joins the end-of-install report: `READY`, `REMOTE_UNAVAILABLE` naming the alias and the
`Include` line, or the locked-snippet hint. An unreachable remote does not stop the install (D3). The install still
ends `READY` for Git, and the line says what is missing for data. A restore on another machine therefore needs
only the snippet and an SSH key that works without a prompt. The State records the alias and the path, and its name
attests both (S1, DataArchitecture D6).

## 4. Acceptance

Part A:
- A Git-only tree never imports `dvc_backend`, never probes for `dvc`, and its outputs and States are unchanged
  byte for byte.
- In the `dvc` environment, a repository declaring `dvc` answers `inspect` from real DVC: a marked test makes a tiny
  DVC repository with a local filesystem remote, and drives each phase against it.
- `--dry-run` through `DvcBackend` writes nothing anywhere, proven by a filesystem snapshot before and after.
- `pixi run test` passes in the default environment, which contains no `dvc`.
- In the default environment, the same repository answers `UNSUPPORTED`, naming the repository and the `dvc`
  environment.
- Every process call is an argument array with `cwd=repo.root`; a test inspects the command built.
- `version()` is asked at most once per process, and is `none` with DVC missing.
- CI shows two jobs, default and `dvc`, both green.

Part B: §B4 below, as changed by §5.1, plus:
- `data = { backend = "dvc", service = { alias = "store-1", path = "/srv/dvc/forcing" } }` goes from `.cgs` to `.gts`
  and back unchanged, **on the root as well as on a child**. The four refused values of §B4 are tested on
  `service.alias`.
- `bootstrap` and `initialise` answer §B4's availability check. `status` stays offline and cannot (D6).
- The schema-1 and schema-2 golden vectors do not move, and a `{ backend }` State keeps its name. Changing the alias
  or the path changes the name of a new State. Changing only the SSH configuration does not.
- Each row of S6's table has a test. Every other config file is unchanged byte for byte, and an input's Git
  status stays clean.
- No DVC call carries `--force`, and no write or publish phase runs on an input: a test checks each.
- With `verify = true`, a corrupted object on the test remote makes `materialize` fail.
- An `ssh://` remote with a dot, a `user@` or a port is refused in a staged `.dvc/config`. A web address in
  `pixi.toml` is not.

An install with no snippet ends `READY` and names the alias as
`REMOTE_UNAVAILABLE`. With the snippet, it says the remote answers. Neither output holds the address.

Both: `pixi run lint`, `pixi run test`, `pixi run check-ceilings`, and `cgitsync status` with `errors=0`.

**Checked by hand before the POC demo, not by the tests:** login without a prompt, a small push and pull, and
`verify = true`, all over SSH, including from the computation server to the data server.

## 5. Decisions

### 5.1 Answers (2026-11-30)

Answered by DEV1. Those tied to C1 to C7 follow a discussion with NF, as reported by DEV1. The analysis stays below
as it was written.

| Decision | Answer |
|---|---|
| **D1** process boundary | (a) `data_runner.py`, beside `git_runner.py`. **Decided by DEV1; ORX not consulted yet.** It changes the digest's rule |
| **D2** DVC pin | `>=3.67,<4`, checked on the day. DEV1's Pixi DVC is 3.67.1 |
| **D3** unreachable remote at install | Report it. The Git install still finishes |
| **D4** where `DvcBackend` lives | `tree/dvc_backend.py` |
| **D5** who writes the remote (C2) | cgitsync, **only when none is set**, in `.dvc/config.local`. An existing remote is kept, and a difference is reported (S6) |
| **D6** online check | (a) Add `INSPECT` to `bootstrap` and `initialise`. `status` stays offline. Callers name their phase |
| **D7** `dvc-ssh` (C6) | Included, in a feature named `dvc`. SSH must work without prompts |
| **SD1** alias | Yes. SSH resolves it, and no address is in the `.cgs` |
| **SD2** path | **Changed: the path is in the `.cgs`.** Without it, cgitsync cannot write the remote. The one spelling is `service = { alias = "…", path = "…" }`, both keys required, `path` absolute. No IP, hostname, username or password |
| **SD3** address check | §B5's files and patterns, plus the bare-alias rule for SSH remotes in `.dvc/config` (S3) |
| **SD4** branch | `HT-BETA`. MergeDataEncrypt is done |
| **SD5** transport | SSH only for `service`, `obs` included. DVC supports `https`, but SSH aliases do not work with it; public `https` is for later. A remote that already exists is kept whatever its type, such as the tests' filesystem remote |
| **DataArchitecture D6** schema | (a) Extend schema 2. **Decided by DEV1; ORX not consulted yet.** It changes a stored format |

Part B must be read with three changes: every `service = "store-1"` is now the table above; §B2's and §B3's *remote
in the committed `.dvc/config`* applies only to a remote that already exists; and §B3 step 2's alias check reports
a difference instead of requiring a match.

**D8 (new). Which phase writes the missing settings (S6)?** **Answered, 2026-11-30 (DEV1): as recommended below.** A
new writing phase, `configure`, runs before any online phase of the listed commands, and a missing `.dvc/` is only
reported, for an output too. The name cgitsync gives the remote had no recommendation, so S6 still has to choose it.
The analysis: `inspect` must not write, yet S5's check needs the
remote to be set first. `materialize` is too late for S5, and does not run before DataRoundTrip. Recommended: a new
writing phase, `configure`, placed before any online phase of `bootstrap`, `initialise`, `pull`, `push`,
`release freeze` and `release load`. `DataBackend`, the command table and the fake backend then change together. Two
smaller points go with it: the name cgitsync gives the remote, and whether a missing `.dvc/` in an **output** is
created or only reported. Recommended for the second: only reported, because `dvc init` creates files to commit.

### 5.2 The analysis

**Part A.**

- **D1. Where does the data subprocess live?** Moved here from DataBackendContract D1, still open. The answer also
  covers S2's `ssh -G`. (a) `data_runner.py` beside
  `git_runner.py`, a second named `subprocess` importer. (b) The same policy inside `DvcBackend`. (c) Extend
  `git_runner.py` with a generic runner that Git and DVC both use. The split ticket recommends (a): a module of its own
  inherits `git_runner.py`'s policies without making the Git wrapper responsible for a second tool. The review of
  2026-11-27 notes that (c) keeps the digest rule as it is, word for word, at the cost of `git_runner.py` growing by a policy that is
  not Git's.
- **D2. The DVC pin.** Moved here from DataBackendContract D5: confirm `>=3.67,<4` on the day, and record the version
  the tests ran. On 2026-11-30 conda-forge has 3.67.1.
- **D3. An unreachable data remote at install: report it, or refuse the install?** Recommended: report it. A
  laptop on a train must still install the Git tree, and DataRoundTrip refuses the commands that would publish or
  freeze without the data.
- **D4. Where does `DvcBackend` live, if `tree/` is near its ceiling?** Recommended: `tree/dvc_backend.py` now, and
  a `tree/data/` package only when the module-shape rule asks for it.
- **D5. Who writes the DVC remote?** D3 of the split ticket, and part of DataArchitecture §7 C2. Today a repository
  carries its remote in a committed `.dvc/config`. The testcase twin's `results` points at a path that exists on
  one machine. The POC DevPlan wants CGS to write it from `[services]` into `.dvc/config.local`. Part B proposes that
  DVC keeps it in `.dvc/config` as `ssh://<alias>/<path>`, and CGS only checks the alias (SD1, SD2). Recommended:
  Part B's answer, **once NF confirms it for C2**. NF also says what replaces the DevPlan's read-only `https`
  service (`obs`), which SD5's SSH-only answer refuses. No remote handling is built before that.
- **D6. How does a command check a data remote?** §1 says why none can today. (a) Add `INSPECT` to the commands
  that need an online check (`bootstrap` and `initialise` for S5; DataRoundTrip adds its own), and keep `status`
  offline. Phases run in order, and `dispatch` without a phase runs the first one. So a check that comes before
  another phase becomes the default, and every caller must name its phase. The tests and specs that describe the
  table change too. (b) Make `status` online: rejected, because DataRoundTrip R1 and the matrix keep it offline.
  (c) Add a method to `DataManager`, outside the command table: simpler to call, but the table would no longer say
  everything a command does. Recommended: (a). `ssh -G` only reads SSH configuration, so checking that an alias
  resolves could stay offline. Only *the remote answers* needs the network.
- **D7. Does the Pixi feature include `dvc-ssh`, and is it named `dvc` or `data`?** DataArchitecture §7 C6, for NF.
  On 2026-11-30 conda-forge has `dvc-ssh` 4.3.0, a separate package that depends on `dvc` and `sshfs`. The DevPlan
  (§3.7, R14) names the feature `data` and includes both. Recommended: include `dvc-ssh` if SD1 is accepted, since
  Part B's remotes need it, and keep the name `dvc`, which the owner's short ticket uses. The SSH test is
  DataAcceptance D4.

**Part B.** SD1–SD5 in §B5 below. SD4 (branch and merge order) has a new answer to confirm: this review puts the
work on `HT-BETA`, after MergeDataEncrypt, which is the order SD4 recommended with `HT-BETA` in place of
`data-repo`. SD1, SD2 and SD5 together are the proposed answer to DataArchitecture §7 C2, so NF confirms them for
the POC too.

---

# Part B — DataServerAddress (filed 2026-11-25), carried word for word

> **Read with §5.1 (2026-11-30), which wins over this text:** `service` is a table with an alias and a path,
> cgitsync adds missing remote settings to `.dvc/config.local`, and a different existing remote is kept and reported.

The text below is DataServerAddress's §1–§6, with its sections renumbered §B1–§B6, its decisions D1–D5 renamed
SD1–SD5, and its step 0 updated. Its original banner said: *from the owner's short ticket server-ip (2026-11-25):
`data-repo` develops the data class that couples DVC with a server and links it to the Git tree. The owner asks
whether the server's addresses (IPv4, IPv4 gateway, IPv6, IPv6 gateway, reverse DNS from the server provider) go
into the `.cgs` in clear, or into a register encrypted with the `data-encrypt` work. The owner prefers encrypted
addresses.*

## B1. Which of the five addresses a tree needs

A client connecting to the server needs **one** of them, never all five.

| Field from the provider | Does a client use it? | Store it? |
|---|---|---|
| IPv4 | Yes. It is the address DVC's SSH connects to. | Yes, encrypted (§B2) |
| IPv6 | Only when the client's network has IPv6. | Optional, encrypted, as a second `Host` |
| IPv4 gateway | **No.** It is the server's own route out, set on the server. | Never |
| IPv6 gateway | **No.** Same reason. | Never |
| Reverse DNS | It can stand in for the IP, but it does not hide it. Providers build it from the IP. An OVH-style name like `ns3012345.ip-51-68-12.eu` spells out three of the four bytes, and resolving it gives the whole IP. | Never |

Encrypting the IP while the reverse DNS name stays in clear protects
nothing. The rule therefore covers every address and every hostname that
reveals one, not only the IP.

**What encryption buys, and what it does not.** An IP address is not a
secret the way a key is. Every router between client and server sees it,
and the whole IPv4 space gets scanned constantly. Keeping it out of the
shared repositories still has a real use: nobody who reads the trees can
link the owner's projects to one machine. That is the same goal as
AnonymousProject on `data-encrypt`. But **the server's security is its SSH
configuration, not its address**: key-only login, no password and no root
login, a firewall and a ban on repeated failures. This ticket covers the
first goal and only names the second. §B6 lists the second as out of scope.

## B2. Where the address goes — the answer to the short ticket

| Option | What it means | Verdict |
|---|---|---|
| **A. In clear in the `.cgs`** | `service = { host = "51.68.12.34" }` | **Refused.** `.cgs` → `.gts` → State → memory copies it into append-only history, in shared repositories. |
| **B. An encrypted register that cgitsync reads** | A git-crypt repository holds `servers.toml`. cgitsync decrypts it to read the address. | **Refused.** cgitsync would have to read secrets, but EncryptedRepos settled that cgitsync never unlocks and never handles a key. A locked tree could not resolve anything. |
| **C. An alias in the `.cgs`, resolved by SSH, with the snippet kept in git-crypt** | The `.cgs` says `service = "store-1"`. The DVC remote is `ssh://store-1/<path>`. `~/.ssh/config` has `Include` of a `servers.conf` that lives under `data/**` in a private git-crypt repository of the tree. | **Recommended.** The owner gets the encrypted register they want, through `data-encrypt`. cgitsync and DVC only ever see the alias. SSH, which the owner already trusts with the key, is the only thing that reads the address. |

Option C gives the owner encrypted addresses, as the short ticket asks. The
encryption is git-crypt's, as built on `data-encrypt`. cgitsync adds no
cipher and no key handling of its own.

**Where the DVC remote is written.** DVC reads its remote from `.dvc/config`
(committed) and `.dvc/config.local` (never committed). With option C,
`.dvc/config` can be committed safely, because it holds `ssh://store-1/…`.
An IP literal in it is refused (§B3, step 3).

## B3. Steps

0. **Dependency on `data-encrypt`.** Satisfied by MergeDataEncrypt, which brings EncryptedRepos E1 and E2
   (the plaintext refusal under a `filter=git-crypt` path and the `CRYPT` column) into `HT-BETA` before this
   ticket starts. Step 3 reuses that detection.
1. **`DataService`: the class that couples DVC, the server and the tree.**
   - **Where:** `git_repo/data_spec.py`, ring 0, pure, no I/O. `DataSpec`
     gains `service: str | None`.
   - **Value:** the `service` key leaves `RESERVED_KEYS`. Its value is an
     **alias**: one SSH `Host` token matching `[A-Za-z0-9][A-Za-z0-9_-]*`.
     Dots, colons, `@` and digits-only labels are refused offline. That one
     rule rejects an IPv4 or IPv6 literal, a `user@host` and an FQDN such as
     a reverse DNS name, each with its own message.
   - **Round trip:** `to_cgs` writes it back, and the `.gts` `repo_state`
     carries the alias, never anything more.
   - **Optional `path`:** a path on the server (`service = { alias =
     "store-1", path = "/srv/dvc/forcing" }`) only if SD2 says the path
     belongs in the `.cgs`. Otherwise it stays in `.dvc/config`.
2. **`DvcBackend` binds the alias.**
   - **Check:** `inspect` checks that the DVC remote URL's host is the
     declared alias.
   - **Probe:** `inspect(offline=False)` asks `ssh -G <alias>`, through
     `git_runner.py`'s one subprocess boundary or the backend runner that
     DataBackendContract allows. It checks that the alias resolves to a
     `hostname` other than itself, which means a snippet is present. It
     **never keeps, prints or logs** the hostname it read: the output is
     parsed and dropped in the same call, and `DataManager._scrub` already
     scrubs backend lines.
   - **No snippet:** an unresolved alias is `REMOTE_UNAVAILABLE`, naming
     the alias and the `Include` line to add. It is never an error that
     shows an address.
   - **Locked tree:** a locked git-crypt snippet repository gives the same
     verdict, with the hint "unlock `<repo>`". That is the EncryptedRepos
     wording.
3. **Refuse an address in clear, with no override.** This is the same
   family as EncryptedRepos E1.
   - **`commit` and `push`** refuse a staged or outgoing `.cgs`, `.gts`,
     `.dvc/config` or `pixi.toml` that holds an IPv4 literal, an IPv6
     literal, or a hostname under a provider reverse-DNS pattern. D3 fixes
     the list of files.
   - **The message** names the repository, the file and the line number. It
     does not repeat the address.
   - **A file under a `filter=git-crypt` path is exempt**, because it is
     ciphertext once pushed. Its plaintext check is E1's job.
   - **Where:** the check is a preflight diagnostic in `tree/operations/`,
     and the pattern lives in one ring-0 helper, which the memory writer
     also uses (below).
   - **Memory:** the writer refuses to record an address in any field, as a
     last line of defence.
4. **Docs and the test tree.**
   - **User guide:** a section, *Naming a data server*, with the alias, the
     `Include` line and the git-crypt repository holding `servers.conf`.
   - **Test tree:** `examples/` gets a data entry with a `service` alias.
   - **CGSenc:** CGSenc-data gets a synthetic `data/servers.conf`
     (`HostName 192.0.2.10`, from the TEST-NET-1 documentation range, never
     a real address).
   - **Specs:** AdditionalSpecs (data section) and the digest get the rule
     "no server address in any file cgitsync writes".

## B4. Acceptance

- `data = { backend = "dvc", service = "store-1" }` parses, writes back
  unchanged, and reaches the `.gts` as `service = "store-1"`.
- `service` set to `"51.68.12.34"`, `"2001:db8::1"`, `"me@store-1"` or
  `"ns3012345.ip-51-68-12.eu"` is refused offline, each with its own reason.
- A `.cgs`, `.gts` or `.dvc/config` holding an IP literal is refused by
  `commit` and by `push` (for a commit made outside cgitsync). The same
  file under a git-crypt path in an unlocked tree passes.
- With no `Include`, `status` shows the data repository as
  `REMOTE_UNAVAILABLE` naming the alias. With the snippet present, it is
  available. Neither output holds `192.0.2.10`: a test greps stdout, stderr,
  the `.gts`, the State and the ledger for it.
- A Git-only tree is unchanged, byte for byte. `pixi run lint`,
  `pixi run test` and `pixi run check-ceilings` pass.

## B5. Decisions for the owner (SD1–SD5)

### SD1. Option C: an alias resolved by SSH, with the snippet in git-crypt?

Recommendation: **yes**. It is the only option that gives encrypted
addresses (as asked) and keeps cgitsync away from secrets (as EncryptedRepos
settled). The alternative that keeps encryption is option B. It makes
cgitsync read decrypted files and fail in every locked tree.

### SD2. Does the path on the server belong in the `.cgs`?

Recommendation: **no**. Keep `service` a bare alias, and leave the path in
`.dvc/config` (`ssh://store-1/srv/dvc/forcing`). A path like `/srv/dvc/…` is
less sensitive than an address. Still, it describes the server, and DVC
already owns the remote, as DataArchitecture §2 says.

*Ticket review 2026-11-27:* the short ticket `data-service-remote` asks that a State say where the bytes
are. With the path in `.dvc/config`, the State already pins it, through the repository's commit. A restore then
needs only the SSH snippet, which is the point of option C. The recommendation stands.

### SD3. Which files does step 3 scan, and which patterns count as an address?

Recommendation:
- **Files:** `.cgs`, `.gts`, `.dvc/config` and `pixi.toml`.
- **Patterns:** an IPv4 or IPv6 literal, and any hostname matching
  `ip-\d+-\d+-\d+`. The TEST-NET and `2001:db8::/32` documentation ranges
  are allowed, so docs and tests can show an example.

Scanning every tracked file would refuse legitimate data.

### SD4. Branch and merge order with `data-encrypt`?

Recommendation:
- **Branch:** `data-repo`, because the work is DataManager/DVC. *Ticket review 2026-11-27: no `data-repo` branch
  was ever pushed, and DataSchema and DataBackendContract landed on `HT-BETA`. So this review proposes `HT-BETA`.*
- **Order:** merge `data-encrypt` into `data-repo` first (*now MergeDataEncrypt, into `HT-BETA`*), so step 3 reuses
  E1's git-crypt detection instead of writing a second one.

The other way is to land steps 1 and 2 now, and step 3 after the merge.

### SD5. SSH only?

Recommendation: **yes, for now**. DVC also speaks S3, WebDAV and HTTP, but
the owner's server is reached over SSH, and only SSH has an alias mechanism
that keeps the address outside every file. Any other transport is refused
by name, as `git-lfs` is.

## B6. Out of scope

- Hardening the server itself (SSH keys only, firewall, bans). It matters
  more than hiding the address, and it is the owner's machine, not
  cgitsync's.
- Generating, holding or unlocking any key. Unlocking stays the consuming
  project's job (PATRIMOINE's `pixi run decrypt`).
- Credentials of any kind in any file cgitsync writes (DataArchitecture §5,
  unchanged).
- Provisioning the DVC remote on the server.
