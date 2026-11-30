# DataArchitecture — data is a capability of a repository, not a kind of repository

*Created: 2026-09-16*

*Branch: HT-BETA*

> **Ticket update — 2026-11-30, DEV1.** The work of 2026-11-23 to 2026-11-25 was never pushed to `.dev`, so the
> review of 2026-11-27 below started from the older text. This update adds it back and keeps that review's names,
> ranks, roles, branch and grouping of milestones. D1 is answered, D2 is deferred, M2 is M2a and M2b, and §7 (C1 to
> C7, where this plan and the POC DevPlan disagree) is back, with its status today. D6 is new. Nothing open is
> decided here. The ranks in the 2026-11-23 and 2026-11-25 reviews are superseded.

> **Ticket review — 2026-11-27, on the owner's request** *"shortTicket review and write DevPlanTickets in a proper order of execution. Merge paralell tasks in the same tickets. The goal is a CGS-HT-BETA ready for htbs."* Renumbered `data-repo_2-6` → `HT-BETA_2-6`, and the workstream moves to `HT-BETA`: no `data-repo`
> branch was ever pushed, and M1 (DataSchema, 8.14.1) and most of M2 (DataBackendContract, 8.14.2) landed on
> `HT-BETA`. The milestones are regrouped by what can run together and by what HTBS needs first (§3, rewritten):
> **DvcBackend** (the rest of M2, and DataServerAddress), then **DataRoundTrip** (the HTBS slice of M3 to M6:
> `status`, `push`, `pull`, `release freeze`, and the real-DVC test), both in pile 1. Then, in pile 2,
> **DataWorkspace** (M3 and M4, merged because they run in parallel), **DataPublication** (the rest of M5) and
> **DataAcceptance** (the rest of M6). The safety argument of *The branch* (§3) now rests on each ticket's acceptance,
> as `memory-dev`'s did when it closed: nothing lands that a Git-only tree can see.
> **Short ticket `server-ip` — 2026-11-25.** A data repository names its DVC server by an alias, `service = "<alias>"`, and its address is never written in any file cgitsync writes: [DataServerAddress](HT-BETA_1-4_DEV1_DvcBackend_DevPlanTicket.md) (2-16). It lands after M2 and before M4 and M5, which need a remote. It proposes an answer to §7 C2, which `git_repo/data_spec.py` cites for `service`. *(Corrected 2026-11-30: this note said no version of this ticket had that section. The unpushed one did, and §7 is back.)*

> **Ticket review — 2026-11-11, owner's decision.** Renumbered `data-repo_2-1` → `data-repo_2-6`: ranked behind every other ticket: the data workstream comes later (owner: everything on data will come later). Its relative order within the seven is unchanged. The owner's priorities for the week: the MOLONARI achievement (Friday 2026-11-13) and atCGS running (`LinkAtCGS`).

> **Ticket review — 2026-10-27, seventh pass (short ticket `gitRepo`).**
> Ranks unchanged, binding all seven `data-repo` tickets. `GitRepo` becomes
> the dependency (SrcLayout's `GitRepo/`, which imports nothing back). So
> DataSchema's `DataSpec` and `GitRepo.data` (WP-S1) land in `GitRepo/`, as
> pure data with no import from the rest of the package. DataBackendContract's
> `DataManager` (WP-B2) dispatches processes and stays outside `GitRepo/`,
> under `Tree/`. The data work is in pile 2 and SrcLayout before beta, so it
> lands in the new folders.

> **Ticket review — 2026-10-27, sixth pass (short ticket `minimalism`).**
> Ranks unchanged, for all seven `data-repo` tickets; this note binds them
> all. Two constraints come from the owner's short ticket. First, any command
> the data layer adds or changes needs a row and a verdict in Minimalism's
> map, and must land at the ring interface the map names. Second, the data
> layer calls no Git host's API: a DVC remote is a storage backend, not a
> provider API. A remote that needs a provider (a host's LFS or package
> registry) is gx4g's (ProviderMigration).

> **Ticket review — 2026-10-20, owner's decision.** Renumbered `data-repo_2-3` → `data-repo_2-1`: Omniscience moved to priority 1, and pile 2 was compacted to run 1..N (TICKETLIFECYCLE §2.1). Pile 1 is the Omniscience workstream, split into Omniscience and its six milestone tickets PushAnchor, OperatingSpaceId, InclusionProofs, OmniscienceRegister, OmniscienceAppend, OmniscienceQuery (owner's short ticket `update-omniscience`). Pile 2 order: the seven data-repo tickets, WorkingAreaRename, StateLocking, BranchProtection; order unchanged within each workstream.

> **Ticket review — 2026-10-08, owner's decision.** Renumbered `data-repo_2-1` → `data-repo_2-3`: each priority is one pile counted across branches (TICKETLIFECYCLE §2), which this backlog had numbered per branch. Pile 2 order: AutofixBlindSpot, PackageHygiene, the seven data-repo tickets, Omniscience, WorkingAreaRename, StateLocking; order unchanged within its workstream.

> **Ticket review — 2026-09-22.** The seven `data-repo` tickets renumbered
> from `2-3..2-9` to `2-1..2-7` — compacting a pre-existing gap, order
> unchanged — on the owner's request to reorganise the whole backlog as:
> finalize the agentic, then what's important before data-repo, then
> data-repo, then Omniscience. `data-repo` is that third bucket: real,
> analysed work (priority 2, stand-by) that nothing outside this
> workstream is waiting on yet, ranked as a block behind the `main`-branch
> items promoted ahead of it and ahead of
> [Omniscience](../archive/20261027_Omniscience_DevPlanTicket.md).

> **The umbrella ticket of the data workstream.** Analysed from the owner's
> short ticket
> `.dev/DevTickets/archive/.closedUserTicket/20260916_DevPlanTicket_DataManager_DVC.md`,
> which is the authoritative statement of what was asked for. This ticket
> holds the decision and the shape; six milestones hold the work.

## Abstract — read this first

**The one-line version.** ComplexGitSync learns to synchronise an
application's *data* across its tree the way it already synchronises its
code — through one CGS-owned `DataManager` that dispatches per repository,
with DVC as the first backend and Git LFS as a backend it must not block.

**What this document is.** The architecture and the milestone map for the
data workstream. M1 (8.14.1) and M2a (8.14.2) are built. Nothing runs DVC yet.

**Why it exists.** A scientific project is code plus datasets, and CGS
today only knows about the code half. The owner's example is a
hydrological twin: a model repository, a forcing repository holding
hundreds of megabytes of SAFRAN and climate data, and a private parameter
repository. Cloning that tree gives you the code and a set of dangling
pointers. Freezing a release records commits that cannot be reconstituted.
The data is the part the science depends on, and it is the part CGS drops.

**What you will find.** §1 the decision. §2 the boundary — what CGS owns
and what a backend owns. §3 the six milestones and the order they land in.
§4 the decisions the owner must make. §5 what this architecture refuses to
do. §6 acceptance for the workstream as a whole. §7 where the
HydrologicalTwin POC DevPlan asks for something this plan does not have,
or refuses.

**Who it is for.** Whoever picks up any milestone, and the owner, who
answers §4. NF answers §7.

**What you need to do with it.** Read this before any milestone ticket.
Answer §4 before the first one starts, because D1 and D2 change what the
first milestone writes to disk.

```mermaid
graph TD
    CLI["cgitsync command"] --> ORCH["GitTree orchestrator<br/>scope, order, preflight, release"]
    ORCH --> A["GitRepo A<br/>Git only"]
    ORCH --> B["GitRepo B<br/>data = { backend = dvc }"]
    ORCH --> C["GitRepo C<br/>data = { backend = git-lfs }<br/><i>rejected, not implemented</i>"]
    B --> DM["DataManager<br/>CGS-owned dispatch<br/>YOU ARE HERE"]
    DM --> BE["DataBackend protocol"]
    BE --> DVC["DvcBackend<br/>DVC CLI, cache, remote"]
    BE --> LFS["GitLfsBackend<br/><i>future</i>"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class DM here;
```

---

## 1. The decision

**CGS gains a native data-management layer.** The orchestrator dispatches
each relevant command per Git repository to its Git operation *and* to the
data-backend operations that repository needs. DVC is the first concrete
backend; the interface is backend-neutral from the start.

**`data` is a capability of a `GitRepo`, not a third kind of repository.**
The existing `project` / `private` classification and its write permissions
are untouched. A repository can be private *and* data-backed — the owner's
example has exactly that — and nothing about data changes who may write
where.

**Data authoring is part of CGS orchestration.** A user who runs
`cgitsync add`, `rm` or `commit` does not run DVC by hand for the supported
lifecycle. This is not the same as putting DVC's CLI under `cgitsync`:
pipelines, `repro`, experiments, remotes and garbage collection stay
outside.

## 2. The boundary

| CGS owns | The backend owns |
|---|---|
| Which repositories a command touches, and in what order | Content hashes |
| Path ownership: Git-owned source versus backend-owned data | Its cache and its metadata format |
| Preflight, refusal, and what a failure means | Remote transfers and credentials |
| Reporting, and what a release may advertise | Its own CLI semantics |

Two rules keep that line from eroding:

**One subprocess boundary.** Data backends run processes; the project
already has exactly one module allowed to (`git_runner.py`). Whatever the
milestones decide, they must not scatter `subprocess` calls into `cli/`,
the `.cgs` parser, or the domain model. Argument arrays, explicit
`cwd=repo.root`, no shell interpolation.

**No backend verbs in the CLI.** The existing commands are extended. There
is no `cgitsync data-add`. A capability that needs a new verb is a sign the
capability was modelled wrong. The POC DevPlan asks for `cgitsync data …`
commands: that is §7 C1, open.

One thing crosses into the memory workstream: **a backend must be able to
say which version of itself it is.** The memory system records the
toolchain of every entry it writes — cgitsync, git, pixi, and dvc or
git-lfs where they were used — so `DataBackend` grows a `version()` that
answers cheaply and says `none` when the tool is not installed.
[DataBackendContract](../archive/20261125_DataBackendContract_DevPlanTicket.md) D6
owns the mechanism;
[OneRegister](../archive/20260916_OneRegister_DevPlanTicket.md) §3.1 owns what is
recorded.

## 3. The milestones, and the tickets that carry them

*Rewritten at the ticket review of 2026-11-27.* The six milestones M1–M6 stay the architecture. The tickets that
carry them are regrouped so that what can run together is in one ticket, and what HTBS needs comes first.

| Order | Ticket | Milestones | What lands | Needs |
|---|---|---|---|---|
| done | [DataSchema](../archive/20261125_DataSchema_DevPlanTicket.md) | M1 | `data = { backend = "dvc" }` in `.cgs`, `DataSpec`, the `.gts` carrying it (8.14.1) | — |
| done | [DataBackendContract](../archive/20261125_DataBackendContract_DevPlanTicket.md) | M2a (WP-B2, B4, B6, B7) | `DataManager`, the protocol, the results, the fake backend, the client seam (8.14.2) | M1 |
| 1 | [DvcBackend](HT-BETA_1-4_DEV1_DvcBackend_DevPlanTicket.md) | M2b (WP-B1, B3, B5, B8), and the server alias (its Part B) | the process boundary, `DvcBackend` registered, the `dvc` Pixi feature and CI job; `service = "<alias>"` and no address in clear | M2a; MergeDataEncrypt (done, 8.16.0); the decisions its §3 names per step |
| 2 | [DataRoundTrip](HT-BETA_1-5_DEV1_DataRoundTrip_DevPlanTicket.md) | the HTBS slice of M3–M6 | `status` column, `push` publishes first, `bootstrap`/`initialise`/`pull`/restore materialise last, `release freeze` verifies; the real-DVC scenario | DvcBackend |
| 3 | [DataWorkspace](HT-BETA_2-7_DEV1_DataWorkspace_DevPlanTicket.md) | rest of M3 and M4, in parallel | `add`/`rm`/`commit` routing, offline `checkout`, `merge`, `launch-release`, the destructive preflight | DataRoundTrip |
| 4 | [DataPublication](HT-BETA_2-8_DEV1_DataPublication_DevPlanTicket.md) | rest of M5 | `tag` verification, revalidation, the retry path, `artefact:data` | DataWorkspace |
| 5 | [DataAcceptance](HT-BETA_2-9_DEV1_DataAcceptance_DevPlanTicket.md) | rest of M6 | the private-repository scenario, the tutorial, the gate before `HT-BETA` merges into `CGS-ALPHA` | DataPublication |

M2 is two tickets since 2026-11-23: M2a is the shared contract and starts no process, and M2b is the DVC half.
Every later milestone runs DVC, so it needs both.

**The branch.** Every ticket lands on `HT-BETA`, where M1 and M2 already are. The reason the workstream had a
branch of its own still holds: a half-built data layer must not stage a two-gigabyte NetCDF file into Git by
accident. Each ticket now carries that guarantee in its acceptance (a Git-only tree is unchanged byte for byte),
as `memory-dev`'s tickets did after that branch closed. `HT-BETA` is a working branch, not the mirror: nothing
reaches `main` before DataAcceptance's gate.

*The table before 2026-11-27, for history:* M1 DataSchema, M2 DataBackendContract, M3 DataAuthoring and M4
DataMaterialisation (parallel), M5 DataPublication, M6 DataAcceptance, each on `data-repo`.

## 4. Decisions — your call

### D1. Is `data_backend` the key, and is `"dvc"` its only value now?

**Answered, 2026-11-23 (owner, short ticket `data-shared-part`), and shipped
in 8.14.1.** The key is a nested inline table, `data = { backend = "dvc" }`,
the spelling of the POC DevPlan §3.3, not the flat `data_backend`, which is
refused by name. The table has room for `service` (§7 C2) and `paths` (D2).
`"dvc"` is the only accepted value, and `"git-lfs"` is reserved and refused.
DataSchema D1 records the same answer.

The original analysis follows. The short ticket proposes `data_backend = "dvc"` on a repository entry,
with `"git-lfs"` reserved in the type contract but **rejected at parse
time** as not implemented. Recommendation: yes to both. Reserving the name
while refusing the value is what stops a user's `.cgs` from silently
behaving like plain Git. M1 cannot start until this is settled — it is the
key that goes into every `.cgs` and every `.gts` from then on.

### D2. Does `data_paths` stay a routing rule rather than a manifest?

**Deferred, 2026-11-23.** `data_paths` left M1: only the routing of `add`
uses it, and the POC's data repositories are data as a whole. DataAuthoring
takes it back, with this decision. Since 2026-11-27 that is DataWorkspace
Part A, whose §A8 declares it as `data.paths`. Until then `data.paths` is
refused as not implemented.

`data_paths` says which *new, untracked* paths CGS may enroll in the
backend. It is not a list of datasets and it holds no hashes — DVC's own
metadata stays authoritative for what is tracked. Recommendation: keep it
exactly that narrow. The moment CGS keeps its own idea of which files are
data, it owns a second source of truth that will disagree with DVC's.

### D3. Is DVC optional at runtime?

**Settled by the short ticket (§3.1):** `DvcBackend` requires the `dvc`
executable; the CGS Pixi workspace SHOULD provide an optional `dvc` feature
carrying a tested version; DVC MUST NOT be in the mandatory runtime. A
Git-only project installs no DVC. Confirm the version pin (`>=3.67,<4`)
when M2b starts, since it will be months old by then. Whether the feature
also carries `dvc-ssh` is §7 C6 (DvcBackend D7).

### D4. Is a seven-ticket workstream the right size?

This is the second-largest thing in the pile after the memory workstream,
and the two now sit side by side at priority 2 with eleven tickets between
them. Two honest alternatives: cut M6 down to the round-trip test and drop
the documentation into M5, or defer M4's `merge` handling into a ticket of
its own. Recommendation: keep the six and re-rank the pile at the next
Ticket review rather than shrinking the analysis.

### D5. Where does the data workstream sit against memory?

Both are large, both are on their own branch, and both change what a `.gts`
must carry. M1 writes a new field into the snapshot; the memory
workstream's StateIdentity renames the state directory and redefines the
snapshot's content hash. **They must not be in flight at the same time
without one knowing about the other.** Recommendation: memory first, as
ranked today, and M1 reads StateIdentity before it touches `.gts`.
StateIdentity is archived; the hash work in flight is now
[GtsHashRepoPrecision](../archive/20261008_GtsHashRepoPrecision_DevPlanTicket.md),
and M1 reads that instead.

*Status 2026-11-30:* M1 did so. It shipped `integrity_schema = 2` for a State
that holds data, with schema 1 still verifiable (8.14.1).

### D6. What happens to the integrity schema when `data` gains a key? (new, 2026-11-30)

`service` (DvcBackend S1) and `paths` (DataWorkspace §A8) would both be added
to the `data` table of `repo_state`. Schema 2 is specified as `{ backend }`
and nothing else. But `GtsDocument.repo_leaf` copies the whole table into the
hashed leaf, so a new key would change what schema 2 hashes without anyone
deciding it. The digest says a released schema is immutable. This changes a
stored format, so it is asked of ORX too (roadmap §6, rule 6).

- **(a) Extend schema 2.** Only possible if ORX rules that 8.14.1 to 8.16.2
  on `HT-BETA` do not count as released. A build that reads only
  `{ backend }` would refuse the new State for an unknown key, rather than
  ask for an upgrade.
- **(b) A schema 3**, declared only when some repository holds a new key.
  Git-only States stay 1 and `{ backend }` States stay 2, byte for byte. An
  older build refuses by name and asks for an upgrade.
- **(c) Keep the new keys in `repo_state` but out of the leaf**, as
  `private` and `writable` are. The schema does not change, but the State's
  name no longer attests the new keys.

Recommendation: **(b)**. Settle `service` and `paths` together, so that two
tickets do not each add a schema. Whatever the answer, the leaf names its
`data` keys explicitly instead of copying the table, and the schema-1 and
schema-2 golden vectors do not move.

## 5. What this architecture refuses to do

* **Own a second repository hierarchy.** No `DataRepo`, no separate
  discovery, no second dispatcher.
* **Compute its own content hashes.** No CGS-owned DVC hashes, no
  object-level manifests in `.gts`, no `state(hash)_i` for data.
* **Store credentials.** Never in `.cgs`, `.gts`, `.cgitsync` or a log.
  Backend-native credential configuration only.
* **Install anything silently.** A selected DVC repository with no `dvc`
  executable is a precise per-repository error, never an auto-install.
* **Claim atomicity it cannot deliver.** Independent Git and object-store
  remotes give no cross-repository transaction. A partial publication is
  reported as one, in detail, with an idempotent retry.
* **Run pipelines.** No `dvc repro`, no experiments, no garbage collection,
  no data transformation.
* **Implement Git LFS.** The contract must accommodate it; this workstream
  must not enable it.

## 6. Acceptance for the workstream

The milestones carry their own criteria. The workstream is done when:

- A tree mixing Git-only, DVC-backed and private DVC-backed repositories is
  cloned, authored, published, frozen and restored by `cgitsync` alone,
  with no hand-run DVC command in the supported lifecycle.
- A Git-only project's behaviour is byte-for-byte what it is today, and its
  environment holds no `dvc`.
- The orchestration tests pass against a fake backend that never imports
  DVC — the proof that the orchestrator is not DVC-shaped.
- A release that cannot produce its data fails as not-ready rather than
  reporting success.
- `pixi run lint`, `pixi run test` and `pixi run check-ceilings` pass, and
  DataAcceptance's gate before `HT-BETA` merges into `CGS-ALPHA` is met.

## 7. Open against the HydrologicalTwin POC DevPlan — waiting for NF

The POC DevPlan (`20261118_DevPlan_HydrologicalTwin_POC.md`, TwinSync
workspace, outside this tree; §3.3, §3.5, §4 WP3) agrees with this plan on
the principles: data is a capability of the CGS tree (its D2), DVC is the
backend (D4) and stays optional (R14), the MerkleRoot covers the bytes
through committed `.dvc` files rather than through hashes CGS computes, and a
restore is READY only when the data is there. It disagrees on the points
below. NF owns the CGS core and the DevPlan's WP0 ticket (`DataLeaf`), so NF
answers them. **The last column says where each point stands. It is not an
answer.**

| # | The DevPlan asks for | This plan says | Touches | On 2026-11-30 |
|---|---|---|---|---|
| **C1** | `cgitsync data status \| pull \| push \| verify \| diff`, with JSON, called by HT-beta in a subprocess | §2: no backend verbs; the existing commands are extended. A new command needs a row in Minimalism's map | DataRoundTrip, DataWorkspace, DataPublication | **Open.** DataRoundTrip plans the extended commands. NF confirms that HT-beta calls those instead |
| **C2** | A `[services]` table: one remote URL per service, a `service` key in `data = {…}`, CGS writing `.dvc/config.local`, a local override in `CGSHOME` | Backends own their remotes. `service` is reserved and refused | DvcBackend | **Open, with a proposal:** `service` is an SSH alias and DVC keeps the remote (DvcBackend SD1, SD2, D5). It would replace `[services]`, the written `.dvc/config.local` and the `CGSHOME` override. SSH aliases cover separate ports and servers. They do not cover the DevPlan's read-only `https` service (`obs`), and SD5 recommends SSH only |
| **C3** | The `htdata-1` contract, `DataAsset` and `DataLeaf` moved from HTAS, read from `htdata.toml`; `state (md5 DVC)` among CGS's generic fields | §5: no CGS-owned hashes and no manifest beside DVC's metadata (D2) | No open ticket | **Open.** Nothing shipped or planned includes it |
| **C4** | `data verify` (recompute and compare md5) and `data diff A B` (the byte-for-byte oracle of its WP9) | `verify_release` and `inspect` cover part of `verify`; nothing covers `diff` | DataRoundTrip; none for `diff` | **Open.** DataRoundTrip adds the release check and the `status` column. `dvc status -c` compares the cache with the remote; it is not shown to recompute every md5. No ticket carries `diff`, which WP9 needs |
| **C5** | An isolated subpackage `ComplexGitSync/data/` (its R13) | `DataSpec` in `git_repo/`, `DataManager` under `tree/` (seventh pass) | Shipped code | **Built as this plan says** (8.14.1, 8.14.2). NF confirms, and the DevPlan is updated |
| **C6** | A Pixi feature `data` with `dvc` and `dvc-ssh`; an integration test over `ssh` on a non-standard port | A feature `dvc` with `dvc` alone; DataAcceptance runs with no network | DvcBackend, DataAcceptance | **Open** (DvcBackend D7, DataAcceptance D4). `dvc-ssh` is a separate package, and the SSH remotes of C2's proposal need it |
| **C7** | Short branches `<initials>/<ticket>`, a PR reviewed by NF, a major release `9.0.0` for the data class | The orchestrator decides the version level | All | **Partly overtaken:** both lanes commit to `HT-BETA`, with no developer branch (owner, 2026-11-27; roadmap §6). NF's review and `9.0.0` stay open |

The `data = {…}` table leaves room for `service` (C2), but adding it needs
D6. The status words are what a `verify` command or a `status` column would
report (C1, C4). M1 and M2a added no command.
