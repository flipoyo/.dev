# DataBackendContract — one dispatcher, one vocabulary, no DVC in the core

*Created: 2026-09-16*

*Branch: HT-BETA*

> **Branch — 2026-11-25, owner's decision.** Built on `HT-BETA`, not
> `data-repo`, which does not exist: renamed `data-repo_1-5` →
> `HT-BETA_1-5` (TICKETLIFECYCLE §3), links repaired.

> **Ticket review — 2026-11-25, owner's decision.** The 2026-11-23 ranking
> is the most recent and overrides NF's review of 2026-11-11 below, which the
> 2026-11-23 work had not seen: every open ticket is back at its 2026-11-23
> rank. Only NF's `main_` → `CGS-ALPHA_` prefix rename is kept, since it is
> a branch rule (DevTickets README), not a rank.

> **Ticket review — 2026-11-23, owner's decision (short ticket
> `data-shared-part`).** Renumbered `data-repo_2-3` → `data-repo_1-5` and
> **split**. This ticket keeps the part the HydrologicalTwin POC DevPlan
> and this workstream share:
> - the `DataBackend` protocol;
> - the status vocabulary;
> - `DataManager` and its backend registry;
> - the fake backend;
> - `version()`;
> - the seam in the orchestrator.
>
> It starts no process. The DVC half moves to
> [DvcBackend](../openTickets/HT-BETA_1-4_DEV1_DvcBackend_DevPlanTicket.md) in pile 2:
> - the process boundary (old §2, D1, WP-B1);
> - `DvcBackend` itself (WP-B3);
> - the optional Pixi feature (old §4, D5, WP-B5).
>
> D2 is updated for SrcLayout: `DataManager` lives under `tree/`.

> **Ticket review — 2026-11-11, owner's decision.** Renumbered `data-repo_2-3` → `data-repo_2-8`: ranked behind every other ticket: the data workstream comes later (owner: everything on data will come later). Its relative order within the seven is unchanged. The owner's priorities for the week: the MOLONARI achievement (Friday 2026-11-13) and atCGS running (`LinkAtCGS`).

> **Ticket review — 2026-10-20, owner's decision.** Renumbered `data-repo_2-5` → `data-repo_2-3`: Omniscience moved to priority 1, and pile 2 was compacted to run 1..N (TICKETLIFECYCLE §2.1). Pile 1 is the Omniscience workstream, split into Omniscience and its six milestone tickets PushAnchor, OperatingSpaceId, InclusionProofs, OmniscienceRegister, OmniscienceAppend, OmniscienceQuery (owner's short ticket `update-omniscience`). Pile 2 order: the seven data-repo tickets, WorkingAreaRename, StateLocking, BranchProtection; order unchanged within each workstream.

> **Ticket review — 2026-10-08, owner's decision.** Renumbered `data-repo_2-3` → `data-repo_2-5`: each priority is one pile counted across branches (TICKETLIFECYCLE §2), which this backlog had numbered per branch. Pile 2 order: AutofixBlindSpot, PackageHygiene, the seven data-repo tickets, Omniscience, WorkingAreaRename, StateLocking; order unchanged within its workstream.

> **Milestone M2a** of [DataArchitecture](../openTickets/HT-BETA_2-6_DEV1_DataArchitecture_DevPlanTicket.md),
> and the milestone every later one depends on. Analysed from §3, §3.1, §8
> and §9/P2 of the owner's short ticket,
> `.dev/DevTickets/archive/.closedUserTicket/20260916_DevPlanTicket_DataManager_DVC.md`.

## Abstract — read this first

**The one-line version.** `DataManager` dispatches per repository,
`DataBackend` says what a backend must answer, and a fake backend answers
it in tests without importing anything. No real backend exists yet, and
no process is started.

**What this document is.** The second milestone, first half: the layer
everything else calls. No command changes behaviour yet.

**Why it exists.** The moment a `dvc add` appears inside a CLI handler or
the tree model, the "generic data architecture" is a DVC integration with
extra words. This milestone is what makes the claim true rather than
aspirational. The interface is made of semantic phases, the status words
never flatter, and an orchestration test suite passes with no backend
installed at all. Writing it before DVC is the strongest form of that
proof: there is nothing DVC-shaped to draw a protocol around.

**What you will find.** §1 the interface and why it is phase-shaped. §2
the status vocabulary. §3 the fake backend, which is the proof. §4
decisions. §5 work packages. §6 acceptance. §7 what is left out.

**Who it is for.** Whoever takes M2a. This is the design-heavy one; the
milestones after it are mostly wiring.

**What you need to do with it.** Land [DataSchema](20261125_DataSchema_DevPlanTicket.md)
first: `DataManager` reads `repo.data`. Then settle D4 before writing the
interface.

```mermaid
graph TD
    ORCH["orchestrator"] --> DM["DataManager<br/>backend_for / dispatch"]
    DM --> PROTO["DataBackend protocol<br/>inspect, plan_add, plan_remove,<br/>prepare_staging, pre_git_commit,<br/>pre_git_change, materialize,<br/>publish, verify_release, version"]
    PROTO --> FAKE["FakeBackend<br/>records calls, imports nothing<br/>YOU ARE HERE"]
    PROTO -.-> DVC["DvcBackend<br/><i>DvcBackend ticket, later</i>"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class FAKE here;
```

---

## 1. The interface, and why it is phase-shaped

```python
class DataBackend(Protocol):
    def inspect(self, repo, *, offline: bool) -> DataStatus: ...
    def plan_add(self, repo, paths) -> DataPlan: ...
    def plan_remove(self, repo, paths) -> DataPlan: ...
    def prepare_staging(self, repo, plan) -> DataResult: ...
    def pre_git_commit(self, repo, *, no_stage: bool) -> DataResult: ...
    def pre_git_change(self, repo, *, destructive: bool) -> DataResult: ...
    def materialize(self, repo, *, allow_network: bool) -> DataResult: ...
    def publish(self, repo, *, revisions) -> DataResult: ...
    def verify_release(self, repo, *, revision) -> DataResult: ...
    def version(self) -> str: ...

class DataManager:
    def backend_for(self, repo) -> DataBackend | None: ...
    def dispatch(self, command, repo, context) -> DataResult: ...
```

Signatures are a sketch to fit to the project's conventions; the *shape* is
the requirement. The methods are **semantic phases, not CLI verbs**,
because the two backends in view do the same job at different moments: DVC
needs explicit `add`/`commit`/`push` calls, while Git LFS rides on Git's
own filters and push. A method called `dvc_add` would have to be a no-op in
half the implementations, which is how an interface stops being one.

Whatever NF decides about `cgitsync data …` commands (DataArchitecture §7
C1), they would call these phases. A `data pull` is `materialize`, a
`data verify` is `inspect` or `verify_release`. This interface does not
depend on that answer.

## 2. The status vocabulary must not flatter

`DataResult` states are `READY`, `DIRTY`, `NOT_MATERIALIZED`,
`MISSING_CACHE`, `REMOTE_UNAVAILABLE`, `UNSUPPORTED`, `FAILED` and
`UNKNOWN`. A clean Git tree is never evidence for any of the good ones.
A result records the backend, the repository, the operation, the step
attempted, whether a retry is safe, and diagnostics with secrets scrubbed.
`UNKNOWN` is a real answer: for remote availability, offline, it is the
only honest one.

These are the words the POC's "READY only if every md5 matches" (DevPlan
§3.4) is reported in, whichever command ends up reporting it.

## 3. The fake backend is the proof

A test backend that records the semantic calls it receives and imports
nothing. **The orchestration tests must pass against it**, which is the
only real evidence that the orchestrator is backend-neutral rather than
DVC-shaped with a protocol drawn around it. It can be told which state to
answer, so every branch of the vocabulary is reachable in a test.

It is also what DataAuthoring and DataMaterialisation test against, so it
is part of this milestone's deliverable and not an afterthought in the
last one.

## 4. Decisions — your call

### D1. Where does the data subprocess live? — moved

To [DvcBackend](../openTickets/HT-BETA_1-4_DEV1_DvcBackend_DevPlanTicket.md) D1. This
ticket starts no process.

### D2. Where does `DataManager` sit? — answered (owner, 2026-11-25)

**The recommendation: `tree/data_manager.py`.**

It holds the tree and drives the backends, which puts it beside
`operations/` and `git_tree_branch.py`. Recommendation: `tree/data_manager.py`
(DataArchitecture, seventh pass; SrcLayout's lowercase folders), called
from `orchestre/`, never importing it. Adding a module means the
responsibility tables in `.localSpec/AdditionalSpecs.md` and `CLAUDE.md`
change in the same commit.

### D3. Does `DataManager` know DVC exists? — answered (owner, 2026-11-25)

**The recommendation: no.** A registry; `DataManager` never imports a
backend; `"dvc"` resolves to `UNSUPPORTED`.

Recommendation: no. It maps `repo.data.backend` to a backend through a
registry, the way `git_repo.py` already maps a provider name to a provider.
`import DvcBackend` inside `DataManager` is the shape to avoid. In this
milestone the registry holds no real backend: `"dvc"` resolves to "not
installed", reported per repository as `UNSUPPORTED`, and tests register
the fake.

### D4. What does `dispatch` take? — answered (owner, 2026-11-25)

**An enum**, one member per command of the matrix. The owner left the
choice to the agent that prepared the handoff, and it chose the enum.

The short ticket sketches `dispatch(command, repo, context)`.
Recommendation: settle whether `command` is a string or an enum before
writing it — a string spreads unchecked literals through five modules, and
this interface is called from every command in the matrix.

### D5. Confirm the DVC version pin — moved

To [DvcBackend](../openTickets/HT-BETA_1-4_DEV1_DvcBackend_DevPlanTicket.md) D2.

### D6. How does a backend report its own version, and what does asking cost? — settled (owner, 2026-09-16)

The memory workstream records the toolchain in every ledger entry — the
owner's
`.dev/DevTickets/archive/.closedUserTicket/20260916_memory-dependencies.md`
asks for cgitsync, git, pixi, dvc and git-lfs — so `DataBackend` needs a
way to say which version it is.

Two things make this more than a getter. `dvc --version` starts a Python
interpreter and takes about a second, so it must be read **once per
process** and never per entry or per repository. And a backend that is
configured but not installed has no version: the answer is `none`, the
owner's word, settled on 2026-09-16 — which is what
[OneRegister](20260916_OneRegister_DevPlanTicket.md) §3.1 records.

Settled by the owner on 2026-09-16: a `version()` on the protocol, asked
at most once per command and the answer reused, returning `none` when the
tool is not installed. A backend is asked only when the command actually
touched a repository that uses it — a Git-only tree must not pay a second
to record that it has no DVC. In this milestone every real backend answers
`none`, and the caching is tested against the fake.

### Ceilings — answered (owner, 2026-11-25)

The rule of two or three classes per file split the contract across three
new modules. They are `tree/data_manager.py` (150 LOC, 2 public symbols,
8 internal imports), `tree/data_result.py` (54, 3) and
`tree/data_command.py` (103, 3). The owner approved all three at their
measured size, with the 8 imports asked separately. The seam left
`orchestre/orchestre.py` smaller, 28 → 24.

## 5. Work packages

| WP | Depends on | Touches | Deliverable |
|---|---|---|---|
| **WP-B2** | DataSchema, D2, D3, D4 | `tree/data_manager.py` (new) | `DataManager`, the `DataBackend` protocol, `DataStatus`/`DataPlan`/`DataResult`, and the backend registry |
| **WP-B4** | WP-B2 | `tests/unit/` | The fake backend, and the orchestration tests that prove neutrality |
| **WP-B6** | WP-B2 | `orchestre/` | The client-side seam the later milestones call. No command behaviour changes here |
| **WP-B7** | all | `.localSpec/AdditionalSpecs.md`, `CLAUDE.md`, `scripts/ceiling_baseline.json` | The new module in both responsibility tables, the ring table and the dependency diagram; baselines recorded |

WP-B1, WP-B3 and WP-B5 moved to DvcBackend, which keeps their names.

## 6. Acceptance

- A Git-only tree never constructs a backend; a test asserts no backend
  module is imported.
- `pixi run test` passes in the default environment, which contains no
  `dvc`.
- The orchestration tests pass against the fake backend, and every state of
  §2 is reachable through it.
- A repository declared `data = { backend = "dvc" }` gets one
  per-repository `UNSUPPORTED` answer naming the repository — no
  traceback, no install attempt, no process.
- `--dry-run` through the dispatcher writes nothing anywhere, proven by a
  filesystem snapshot before and after.
- A failure in one repository names that repository and that phase.
- `DataBackend.version()` is asked at most once per process, proven by
  counting calls, and reports `none` rather than raising.
- No module in `cli/`, `tree/cgs_format.py` or `tree/git_tree.py` imports
  `subprocess` because of this work.
- `pixi run lint`, `pixi run test` and `pixi run check-ceilings` pass.

## 7. What this milestone does not cover

* **Any process, and any real backend.** DvcBackend.
* **Any command behaving differently.** `add`, `pull`, `push` and `status`
  are untouched until DataAuthoring, DataMaterialisation and
  DataPublication.
* **Path ownership rules.** DataAuthoring decides which path belongs to
  which side; this milestone only provides `plan_add`/`plan_remove` for it
  to fill.
* **Git LFS.** The protocol must fit it; nothing implements it.
