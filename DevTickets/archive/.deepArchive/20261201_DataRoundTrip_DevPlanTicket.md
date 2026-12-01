# DataRoundTrip — `push`, `pull`, `status` and `release freeze` run the DVC phase of each data repository, in the order that keeps a State true

*Created: 2026-11-27*

*Branch: HT-BETA*

> **Implemented — 2026-12-01 (`cgitsync-8.18.1`), by a worker and a launched orchestrator.** R1 to R6 are built,
> with these differences from the plan. *(1)* What differs from a pointer is read from `dvc data status`, not
> `dvc status`: with DVC 3.67.1 the latter says only "not in cache" for a changed file whose old copy is gone.
> *(2)* `dvc push` exits 0 for an object found nowhere, so `push` also verifies the remote after each publication
> and before that repository's Git push. *(3)* `release freeze` already ran add, commit, pull and push before its
> tag pass, so its data steps come before that push (RD8). *(4)* A file fetched and then deleted is a change, and
> `add` records no deletion: `dvc checkout <file>` brings it back. *(5)* `release load` applies the data the
> restored State declares before it fetches, and runs no `inspect`. *(6)* `pull --force` fetches data too.
> *(7)* R5's scenario and negative tests are run on demand (RD6); the other real-DVC tests run in the `dvc` CI job.
> **Not covered:** only the checked-out, final commit's data is published; `tag` and the API's `freeze`,
> `freeze_state` and `git(..., "freeze")` run no data step; `rm`, `commit`'s check, `checkout`, `merge` and
> `pull --private` run no DVC. One missing file of a directory output reads `remote_unavailable` at `dvc pull`.
> **Not done:** the HTBS check on `ht-synthcase-1` of §3; a run over real SSH; the CI job has not run.
> **Review.** The first quote found three blocking defects, each reproduced: a push could send a pointer to
> missing data when the remote check could not run; a resumed freeze could tag a commit and leave its branch
> unpushed; `release load` could skip the data. They are fixed, and the third quote found nothing blocking. The
> orchestrator's last record supersedes its earlier one.

> **Decisions — 2026-12-01, the owner, asked before the first edit.** These answer §4 and win over the text below.
> **RD1:** a `DATA` column. **RD2:** no flag to skip the data. **RD3:** Git is kept; `pull` and restores exit
> non-zero and name the command to run; `bootstrap` and `initialise` from a `.cgs` keep DvcBackend D3 (exit 0, the
> data lines say what is missing). **RD4:** the command that fits. **RD5:** `RepoOutcome` per repository and
> `TreePartialFailure`. **RD6:** *on demand only*: R5's scenario and its two negative tests are marked `roundtrip`,
> and CI runs `-m "dvc and not roundtrip"`. This replaces R5's *"runs it on every push"*. **RD7:** yes,
> `pre_git_change` runs before `initialise` and `pull`; it warns. **RD8:** verify before any Git push. Because
> `release freeze` runs add, commit, pull and push before its tag pass, the data steps come before that push.
> **RD9:** the table gains `inspect` where it is asked, and a successful `materialize` is the proof for a restore;
> no second `inspect` follows. **Ceilings:** raised to the measured values, listed in `AdditionalSpecs.md`, and
> raised again for the review's fixes. **Added after the review:** the online check of a data remote gets a
> transfer's time limit (six hours) instead of 120 s.

> **Decisions — 2026-11-30, DEV1** (C1 to C7 after discussion with NF, as reported by DEV1; see
> [DataArchitecture](../openTickets/HT-BETA_2-6_DEV1_DataArchitecture_DevPlanTicket.md) §7). C1: the existing commands are extended,
> with no `cgitsync data …`. C4: no `verify` or `diff` command for the POC. **Scope added:** the input and output
> rules, the changed-data check, and the update of outputs DVC **already tracks** (R6, taken from DataWorkspace §A1).
> Tracking a new output, and `data.paths`, stay in DataWorkspace. RD2 is answered in part, and the new rules limit
> RD8 and RD9. **RD1 and RD3 to RD9 stay open.**

> **Ticket update — 2026-11-30, DEV1.** Checked against the command table shipped in 8.14.2 (`tree/data_command.py`).
> It differs from §1 in three places, now RD7 to RD9: `pre_git_change` before `initialise` and `pull`, the order of
> `release freeze`, and the online checks, which no command can run yet (DvcBackend D6). The steps also name the
> points of [DataArchitecture](../openTickets/HT-BETA_2-6_DEV1_DataArchitecture_DevPlanTicket.md) §7 they touch (C1, C4). Scope,
> rank and role are unchanged. Nothing open is decided here.

> **Ticket review — 2026-11-27, on the owner's request** *"shortTicket review and write DevPlanTickets in a proper
> order of execution. Merge paralell tasks in the same tickets. The goal is a CGS-HT-BETA ready for htbs."* This
> ticket is the second half of the short ticket
> [dvc-backend-registration](.closedUserTicket/20261127_dvc-backend-registration.md). It asks that
> `push`, `pull`, `status` and `release freeze` run the matching DVC phase, that a push whose pointers name data
> missing on the remote be refused, and that `status` report the data. DvcBackend is the first half.
>
> **What it takes from the data milestones.** The four commands are spread over three milestones that were planned
> to land one after the other. This ticket takes from each only what HTBS needs, so the commands land together:
> - from DataAuthoring (M3): WP-A5, the `status` data column, with its D1;
> - from DataMaterialisation (M4): WP-M1 (Git first, then data, for `bootstrap`, `initialise` and `pull`) and the
>   `.gts` restore part of WP-M5, with its D2 and D4;
> - from DataPublication (M5): WP-P1 (`push` publishes the objects, then the refs), and the `release freeze` part of
>   WP-P2 and WP-P3, with its D1 and D3;
> - from DataAcceptance (M6): WP-E1 to WP-E3 and WP-E5 (the scenario, its two negative tests and the CI job), with
>   its D1.
>
> Those tickets keep the rest (DataWorkspace, DataPublication, DataAcceptance), and say what moved here.

## Abstract — read this first

**The one-line version.** HTBS types three DVC rules by hand around cgitsync today (report
`20261125_Report_TwinLaunch.md` of `ht-synthcase-1`, steps F and G). `dvc push` comes before `cgitsync push`.
`dvc pull` comes after `cgitsync initialise`. `dvc status -c` is the only check before a State is frozen. This
ticket makes cgitsync do all three, in that order, for every repository that declares `data`, and refuse when the
data is not there.

**What this document is.** Six steps, R1 to R6. R1, R2, R3 and R6 can run in parallel. R4 needs R2 and R6, and R5
needs all of them. Each step names the decision it inherits from its source ticket, renamed RD1 to RD6 in §4. RD7 to RD9 are new.

**Why it exists.** A State is a promise that a tree can be rebuilt from it. With DVC in the tree, a Git push of a
`.dvc` pointer whose object never reached the remote breaks that promise silently. So does a restore that reports
`READY` with an empty cache, or a freeze of data that is only on one laptop. These are the failures DataArchitecture
was opened for. This ticket closes them for the four commands HTBS uses. It also closes a fourth failure: a new
result saved on disk but not in DVC (R6). It leaves the routing of new files by `add`, `rm`, offline `checkout`,
`merge` and `tag` for later.

**Who it is for.** The worker and orchestrator, and the owner, who answers §4.

**What you need to do with it.** Start once DvcBackend is archived. Answer what §4 leaves open, RD8 first, then
follow §2.

```mermaid
graph LR
    subgraph "R1, R2, R3 and R6, in parallel"
      ST["R1 status<br/>DATA column"]
      PU["R2 push:<br/>dvc push, then git push"]
      PL["R3 bootstrap / initialise / pull:<br/>git, then dvc pull"]
      CH["R6 changed data:<br/>inputs refused, outputs updated by add"]
    end
    CH --> FR
    CH --> AC
    PU --> FR["R4 release freeze:<br/>data verified (order: RD8),<br/>else no State"]
    ST --> AC["R5 real DVC,<br/>filesystem remote"]
    PL --> AC
    FR --> AC

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class FR here;
```

---

## 1. The order (from DataWorkspace §B1 and DataPublication §1)

| Command | Order | On a data failure |
|---|---|---|
| `bootstrap`, `initialise`, `pull` | Git first, then `materialize` (`dvc pull`) for the **final** revision | Git is not rolled back. The repository is `NOT_MATERIALIZED`, and the command it needs is named (RD3, RD4) |
| `push` | `publish` (`dvc push`) of the objects the **final** commit names, then the Git push | That repository's refs are not pushed. The rest of the tree follows `TreePartialFailure` (RD5) |
| `release freeze` | `verify_release` (`dvc status -c`) on every data repository, then the freeze | No `.gts` is written, and no ledger entry (RD5, as for any partial tree-wide write) |
| `status` | `inspect(offline=True)`. Offline, the remote is `UNKNOWN`, never assumed | — |
| `.gts` restore (`release load`, `bootstrap <.gts>`) | The recorded Git revision, then `materialize`, then a check that the bytes are there | `NOT_READY`, never `READY` |

A Git-only repository is never handed to a backend, and a Git-only tree behaves byte for byte as before.

**The command table.** `DataCommand` fixes each command's phases, and `dispatch` refuses any other:

| Command | Phases as built (2026-12-01) |
|---|---|
| `initialise` | `pre_git_change`, `configure`, `materialize`, `inspect` |
| `bootstrap` | `configure`, `materialize`, `inspect` |
| `pull`, `pull --force` | `pre_git_change`, `configure`, `materialize` |
| `release load` | `configure`, `materialize`. No `inspect`: nothing would call it (RD9) |
| `push` | `inspect` (offline, then online after `configure`), `configure`, `publish`, `verify_release` (before each repository's Git push; added after the first review) |
| `release freeze` | `inspect` (offline, then online), `configure`, `publish`, `verify_release`. No `pre_git_commit` |
| `add` | `prepare_staging` |
| `status` | `inspect`, always offline |

RD7 to RD9 are answered, and this table and `tree/data_command.py` agree. `release freeze` verifies after its
commits and before its Git push, not before the whole freeze as the first table says (RD8).

**No new command** (C1 and C4, answered). These steps extend the existing commands, and HT-beta calls those. For the
POC, results are compared with the pointers' MD5s, `dvc diff` and full SHA-256 checksums, outside cgitsync.

**Inputs and outputs** (C2, answered). The repository's role decides what may be written, **never whether a `.dvc`
file exists**. The role comes from the effective flags cgitsync already has:

| Role | Repository | cgitsync |
|---|---|---|
| **Input** | private and not writable | fetches its data; never runs `dvc add`, `dvc commit` or `dvc push` on it |
| **Output** | any other repository, private and writable ones included | may update its pointers and publish, within the scope of the command |

A role is for the whole repository, so inputs and outputs are kept in separate repositories. It can differ between
trees: one tree writes a simulation repository, and another reads it. `private` here is cgitsync's flag, not the
visibility on GitLab. It does not protect files from edits made by hand, which is why R6 checks them.

Updating an output's pointer loses nothing, provided three things hold: the old pointer is committed, its data was
pushed, and nobody has run `dvc gc --cloud`.

## 2. Steps

- **R1. `status` gains a `DATA` column** (DataWorkspace §A3, WP-A5, RD1). The column is printed only when the tree
  holds a data repository, with a legend. Its values are the `DataResult` states, offline. `--json` gains a field
  and reinterprets none. `view-tree` marks a data repository `[DVC]` without walking its files.
  `status_render.py` owns the words.
- **R2. `push` publishes first** (DataPublication §1, WP-P1, RD2). It publishes only repositories that declare `data`
  and are in the push's write scope, so never an input. Before each one's Git push, it calls
  `publish` for the objects the final local commit references. It runs R6's check first. If `publish` fails, that repository's refs are not
  pushed. A commit made outside cgitsync whose pointers name an object neither the cache nor the remote has is
  refused by name: repository, pointer file, *"not in the remote"*. The check needs `inspect(offline=False)`, which
  `push` cannot ask for yet (RD9). The refusal sits beside EncryptionGuard's, after the push preflight.
- **R3. `bootstrap`, `initialise`, `pull` and restore materialise last** (DataWorkspace §B1, WP-M1 and the
  restore part of WP-M5, RD3, RD4). After the Git side has settled on its final revision, `materialize` runs with
  the network allowed. A restore checks that the bytes are present before reporting `READY`
  (RD9). Whether `pre_git_change` runs before `initialise` and `pull` is RD7. The install report
  joins DvcBackend's S5 line, so one line per data repository says *remote answers / data present*, or what is
  missing.
- **R4. `release freeze` verifies before it writes** (DataPublication WP-P2 and WP-P3, freeze only, RD5).
  **The order is RD8, to settle first.** R6's check runs before any commit, tag or push, and the freeze never saves
  changed data itself. As first planned,
  `verify_release` runs on every data repository before anything is frozen. Any repository that is not available
  stops the freeze before the `.gts` and before the root's annotated tag. The report reuses `RepoOutcome` and names
  each repository. The State records the backend and the `service` alias and path that DataSchema and DvcBackend put
  on `repo_state`, and its name attests them (schema 2, DataArchitecture D6). It never records an object hash, an
  address or a credential.
- **R5. Acceptance with real DVC** (DataAcceptance §1 and §2, WP-E1 to E3 and E5, RD6). In `tests/integration/`,
  marked `dvc`, there are two local repositories (code, forcing), a temporary filesystem DVC remote, and a `.cgs`
  declaring `data = { backend = "dvc" }` on the forcing repository. The scenario:
  1. bootstrap, and dataset A is materialised;
  2. change the tracked dataset, `cgitsync add` (R6), `cgitsync commit`, `cgitsync push`. The first `dvc add`, which
     starts tracking the dataset, is done by hand when the fixture is made (DataWorkspace routes new files);
  3. `release freeze R1`;
  4. dataset B, then commit and push;
  5. a fresh `release load R1`, checking that the SHAs and the bytes are A's.

  Then the two negative tests. First, an object removed from the remote and the cache makes the restore fail as
  `NOT_READY`. Second, no object hash, credential or address appears in the `.gts`, the State, the ledger or the
  logs. The `dvc` CI job (DvcBackend A3) runs it on every push.

- **R6. Changed data is never missed, and tracked outputs can be updated** (new, 2026-11-30; the update comes from
  DataWorkspace §A1, case 2 and the data half of case 5).
  - **Why.** `dvc push` sends only what DVC has recorded. With DVC 3.67.1, an output changed without `dvc add` gave
    *"Everything is up to date"*, and the new data was not sent. R2's check passes too, because the old pointer's
    data is on the remote. A freeze would then record the old result.
  - **The check** is offline, and covers **every** data repository, inputs included, even though `push` writes to
    none of them:

    | Data that differs from its pointer | `push` | `release freeze` |
    |---|---|---|
    | In an output | Warns, then continues with the recorded version | Refuses |
    | In an input | Refuses | Refuses |

    It runs before anything is published, committed, tagged or pushed. A refusal stops the **whole** command, and
    names each repository and file. A check that cannot run, for example when `dvc` is missing, is reported and
    never counts as clean. Data that was never fetched is `NOT_MATERIALIZED`, not a change.
  - **The update.** `cgitsync add`, with a path or with none, updates the outputs a `.dvc` file already tracks, and
    stages only the metadata of those targets. It runs `dvc add` on them **even though a `.dvc` file exists**: that
    is how a new version is recorded. It never touches an input and never tracks a new file. An output of a DVC
    pipeline (`dvc.yaml`) is refused with an instruction (DataWorkspace §A1).
  - **Limits.** DVC can miss a change that keeps both the file's size and its modification time (tested). For the
    POC, SHA-256 checksums cover that case. Until DataWorkspace lands, a **new** output needs its first `dvc add`
    from `ht run` or by hand, and `cgitsync add` still hands new, untracked files to Git.
  - **Outside cgitsync.** HT-beta's `ht run` checks the inputs before and after a run. It starts only if existing
    outputs are saved and published, and then uses an empty output folder, because `dvc add` also records files
    left by an earlier run. After the run it always runs `dvc add` on the results. cgitsync does not launch the model.

## 3. Acceptance

- R5's scenario and its two negative tests pass in the `dvc` environment, and skip in the default one.
- A `git push` made by hand of a pointer to a missing object is caught by the next `cgitsync push`. The refusal
  names the repository and the pointer, and nothing is pushed for that repository.
- A tracked output changed without `add`: `push` warns and names it, and `release freeze` refuses, with no commit,
  tag, push, `.gts` or ledger entry. After `cgitsync add` and `commit`, both commands pass, and the earlier version
  can still be restored.
- A changed input makes `push` and `release freeze` refuse before anything is written, even when only an output was
  to be pushed. No test ever sees `dvc add`, `dvc commit` or `dvc push` run on an input.
- `cgitsync add` updates an existing pointer, creates none, and refuses a pipeline output.
- Every scenario above also passes with `data` declared on the root (ticket
  [DataOnRoot](20261130_DataOnRoot_DevPlanTicket.md)).
- `release freeze` with one data repository unavailable writes no `.gts`, no tag and no ledger entry, and names
  the repository.
- `status` of a Git-only tree is unchanged byte for byte. `status` of a data tree shows `DATA`, and its `--json`
  has the field.
- User guide: a section, *A tree with DVC data*, gives the order of §1, what each refusal means, and the command to
  run next. CHANGELOG entry. The README is not touched.
- `pixi run lint`, `pixi run test`, `pixi run check-ceilings`, and `cgitsync status` with `errors=0`.
- **HTBS check:** on `ht-synthcase-1`'s shape (a root repository holding DVC results), the hand steps F and G of
  the TwinLaunch report become `cgitsync add`, `commit`, `push`, `initialise` and `release freeze`. No `dvc` is
  typed, except the first `dvc add` of a new output. A State frozen before *DataOnRoot*, or built later from such a State's `.gts`, does not record the root's
  `data`, so restoring one still needs `dvc pull` by hand. Those States stay valid. Before this
  check, run `cgitsync pull <spec>.cgs` once in the existing workspace, so that new States record it.

## 4. Decisions

RD2 is answered in part. The others are open, for DEV1. RD8 comes first.

- **RD1** (DataWorkspace AD1). How does the data state reach `status`: a column, a suffix on `LOCAL`, or a second
  line? Its recommendation: a column, printed only when there is data.
- **RD2** (DataPublication D1). Does `push` publish data by default? Its recommendation: yes, with no flag to skip.
  The Git half alone is `git push`. **Answered in part, 2026-11-30 (C1):** yes, for every declared repository in the
  push's write scope. Whether there is a flag to skip it stays open.
- **RD3** (DataWorkspace MD2). `pull` when materialisation fails after a successful Git sync? Its
  recommendation: report partial readiness, never roll back Git, never report success.
- **RD4** (DataWorkspace MD4). Which command is named on a cache miss? Its recommendation: the one that fits
  (`pull`, or `release load` during a restore).
- **RD5** (DataPublication D3). The shape of a partial failure? Its recommendation: `RepoOutcome` per repository.
  This review adds: `TreePartialFailure` for the tree, as push already does.
- **RD6** (DataAcceptance D1). Does R5 run in CI or on demand? Its recommendation: in CI, in the `dvc` environment,
  on every push.
- **RD7** (new). Does `pre_git_change` run before `initialise` and `pull`, as in 8.14.2? Recommended: yes, so a
  repository with local data changes is reported before Git moves. Refusing the destructive commands
  (`pull --force`, `initialise --force-reclone`) stays in DataWorkspace §B3. If the answer is no, the 8.14.2 table
  changes.
- **RD8** (new). In what order does `release freeze` handle data? Today `freeze_release_tree` can commit, and it
  tags and pushes in one pass, repository by repository. A check before the freeze therefore misses a pointer the
  freeze itself commits. A check inside the pass comes after other repositories were already pushed. Recommended:
  split the pass. Run `pre_git_commit` and the commits for every repository, then `publish` and `verify_release` on
  the **final** revisions, and only then create the tags, push and write the `.gts`. A failure leaves local commits,
  which are reported, but no tag, no push and no `.gts`. The alternative is to refuse a freeze that has anything to
  commit in a data repository, then verify as first planned. That pass is simpler, but the command becomes stricter.
  **Limit set on 2026-11-30 (R6):** whatever the order, changed data refuses the freeze before its first commit, and
  `pre_git_commit` never saves changed data. The rest stays open.
- **RD9** (new). How do the checks in R2 and R3 run? This extends DvcBackend D6 to `push` and the restore commands.
  Recommended: the same mechanism, with each caller naming its phase. For a restore, also decide whether the
  answer of `materialize` is enough proof that the bytes are there, or a separate `inspect` must follow. Recommended:
  a separate `inspect`, since this ticket promises never to report `READY` without checking. **Note of 2026-11-30:**
  DvcBackend D6 is answered for `bootstrap` and `initialise` only, so `push` and the restore commands stay open here.
  R6's offline check also needs a phase that `push` and `release freeze` can run, on repositories outside their write
  scope, and DvcBackend D8 (answered) adds a `configure` phase to some of the same commands. Settle them together.
