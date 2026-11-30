# DataSchema — a snapshot must remember that a repository holds data

*Created: 2026-09-16*

*Branch: HT-BETA*

> **Ticket review — 2026-11-25, owner's decision.** The 2026-11-23 ranking
> is the most recent and overrides NF's review of 2026-11-11 below, which the
> 2026-11-23 work had not seen: every open ticket is back at its 2026-11-23
> rank. Only NF's `main_` → `CGS-ALPHA_` prefix rename is kept, since it is
> a branch rule (DevTickets README), not a rank.

> **Ticket review — 2026-11-23, owner's decision (short ticket
> `data-shared-part`).** Renumbered `data-repo_2-2` → `data-repo_1-4`: the
> HydrologicalTwin POC waits on it, and it is the first piece the POC
> DevPlan and this workstream share. The ticket was rewritten against the
> answers below:
> - **D1 is answered.** The declaration is a nested inline table,
>   `data = { backend = "dvc" }`, not the flat `data_backend`.
> - **`data_paths` leaves this milestone.** DataArchitecture D2 defers it
>   to DataAuthoring, which uses it, so the routing refusals and the old D2
>   (nested data paths) go with it.
> - **`service` is reserved and refused**, like `git-lfs`, until NF answers
>   DataArchitecture §7 C2.
> - **D4 is settled by its own rule.** MerkleRoot shipped in 8.0.1 with
>   `integrity_schema = 1`, so a field added to `repo_state` is
>   `integrity_schema = 2`, and schema 1 must stay verifiable.
> - **Paths follow SrcLayout's lowercase folders.**
>
> No DVC, no remote and no command is added.

> **Ticket review — 2026-11-11, owner's decision.** Renumbered `data-repo_2-2` → `data-repo_2-7`: ranked behind every other ticket: the data workstream comes later (owner: everything on data will come later). Its relative order within the seven is unchanged. The owner's priorities for the week: the MOLONARI achievement (Friday 2026-11-13) and atCGS running (`LinkAtCGS`).

> **Ticket review — 2026-10-20, owner's decision.** Renumbered `data-repo_2-4` → `data-repo_2-2`: Omniscience moved to priority 1, and pile 2 was compacted to run 1..N (TICKETLIFECYCLE §2.1). Pile 1 is the Omniscience workstream, split into Omniscience and its six milestone tickets PushAnchor, OperatingSpaceId, InclusionProofs, OmniscienceRegister, OmniscienceAppend, OmniscienceQuery (owner's short ticket `update-omniscience`). Pile 2 order: the seven data-repo tickets, WorkingAreaRename, StateLocking, BranchProtection; order unchanged within each workstream.

> **Ticket review — 2026-10-08, owner's decision.** Renumbered `data-repo_2-2` → `data-repo_2-4`: each priority is one pile counted across branches (TICKETLIFECYCLE §2), which this backlog had numbered per branch. Pile 2 order: AutofixBlindSpot, PackageHygiene, the seven data-repo tickets, Omniscience, WorkingAreaRename, StateLocking; order unchanged within its workstream.

> **Milestone M1** of [DataArchitecture](../openTickets/HT-BETA_2-6_DEV1_DataArchitecture_DevPlanTicket.md).
> Analysed from §2 and §9/P1 of the owner's short ticket,
> `.dev/DevTickets/archive/.closedUserTicket/20260916_DevPlanTicket_DataManager_DVC.md`.

## Abstract — read this first

**The one-line version.** One new declaration on a repository,
`data = { backend = "dvc" }`. It is parsed, validated, normalised,
round-tripped through `.cgs`, and carried in `.gts`, so a snapshot restores
a data-backed workspace on its own.

**What this document is.** The first milestone of the data workstream. It
writes no Git and runs no DVC; it is grammar, validation and persistence.

**Why it exists.** Everything after it needs to know which repositories
hold data. Getting that wrong in the file format is the one mistake the
later milestones cannot work around: a snapshot that forgets a repository
was DVC-backed restores a workspace full of dangling pointers and calls it
ready.

**What you will find.** §1 the declaration. §2 what validation must
refuse. §3 the `.gts` half, which is the one that must not be got wrong.
§4 decisions. §5 work packages. §6 acceptance. §7 what is left out.

**Who it is for.** Whoever takes M1. You will spend your time in
`git_repo/git_repo.py`, `tree/cgs_format.py`, `tree/gts_document.py`,
`tree/registry.py` and `merkle/merkle_root.py`.

**What you need to do with it.** Every decision in §4 is answered (owner,
2026-11-23 and 2026-11-25). Read
[DataArchitecture](../openTickets/HT-BETA_2-6_DEV1_DataArchitecture_DevPlanTicket.md) §7
too: none of its open points blocks this ticket, but C2 explains why
`service` is refused.

```mermaid
graph LR
    CGS[".cgs<br/>data = { backend = dvc }"] --> SPEC["DataSpec<br/>normalised, validated"]
    SPEC --> REPO["GitRepo.data"]
    REPO --> GTS[".gts repo_state<br/>backend<br/>YOU ARE HERE"]
    GTS -->|"restore with no .cgs present"| BACK["a DVC-backed workspace"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class GTS here;
```

---

## 1. The declaration

The example is the `results` repository of the testcase twin
(`TESTING/4.testcase_twin_17.11.2026/testcase-twin-cgs`), which already
holds `output_folder/` under DVC, set up by hand:

```toml
repos = [
    { repository = "gitlab:mazzarelli12/testcase-twin-cgs", relative_path = "." },
    { repository = "gitlab:mazzarelli12/testcase-twin-results-cgs", relative_path = "results",
      data = { backend = "dvc" } },
    { repository = "gitlab:cawaqs/cawaqs", relative_path = "software/cawaqs",
      private = true, nested_config = "disabled" },
]
```

**`data`** is absent for an ordinary Git repository. When present it is an
inline table, and in this milestone it holds exactly one key:

| Key | Accepted | Meaning |
|---|---|---|
| `backend` | `"dvc"` | The tool that manages this repository's data bytes. `"git-lfs"` exists in the type contract and is **refused as not implemented**: it is never silently treated as Git or as DVC |

A repository can be private **and** data-backed. `data` changes nothing
about `private`, `writable` or who may write where.

The runtime shape, architectural rather than literal:

```python
@dataclass(frozen=True)
class DataSpec:
    backend: str                    # only "dvc" is accepted
```

`GitRepo` gains `data: DataSpec | None`. Existing fields do not move.
`DataSpec` lives in `git_repo/` and imports nothing from the rest of the
package (DataArchitecture, seventh pass).

## 2. What validation must refuse

Offline, deterministic, with no Git and no DVC process — `validate` keeps
working on a machine that has neither.

| Case | Answer |
|---|---|
| `data` is not a table (`data = "dvc"`, `data = true`) | Refuse, showing the expected `data = { backend = "dvc" }` |
| `data = {}`, no `backend` | Refuse: a data repository must name its backend |
| `backend = "git-lfs"` | Refuse: reserved, not implemented |
| Any other backend | Refuse, naming the accepted values |
| `service` inside `data` | Refuse: reserved, not implemented yet (DataArchitecture §7 C2) |
| `paths` or `data_paths` | Refuse: reserved for DataAuthoring, not implemented yet |
| Any other key inside `data` | Refuse, naming the accepted keys |
| The flat spelling `data_backend = …` on a repository | Refuse, pointing at `data = { backend = … }`, so the old proposal's spelling never parses silently as an unknown key |

Every refusal names the repository it is about. `parse_repo_id()` stays
the only repository-identifier parser, and this work adds no second one.

## 3. The `.gts` half

**A `.gts` must restore a data-backed workspace without a `.cgs` present.**
That is the milestone's real deliverable and the easiest to under-build:
the snapshot is the attested state, the register hash-chains it, and
`registry.py`'s rule is that the `.gts` prevails. If the backend identity
lives only in the `.cgs`, then restoring from a snapshot quietly produces a
Git-only tree.

So every `repo_state` of a data repository carries its backend. It does
**not** carry `.dvc` hashes, data bytes, remote addresses, credentials, or
a CGS-invented `state(hash)_i` for data. Git commit identifiers stay
authoritative for revisions: the `.dvc` files are committed, so the commit
already pins the bytes, and the MerkleRoot covers them through it.

Backward compatibility is mandatory in both directions that matter: an
existing `.gts` with no data field loads and verifies unchanged, and a new
one is refused politely by an older CGS rather than misread.

## 4. Decisions — your call

### D1. The key — answered

**`data = { backend = "dvc" }`** (owner, 2026-11-23). The original
recommendation was the flat keys `data_backend` and `data_paths`, because
the parser had no nested repository table. The nested table wins on two
counts. It is the spelling of the POC DevPlan §3.3. It also gives `service`
and a later `paths` a place to go, without a second grammar change to every
`.cgs` and `.gts`. The parser gains one nested shape, used for `data` only.

### D2. Nested data paths — moved out

It belonged to `data_paths`, which DataAuthoring now carries
(DataArchitecture D2).

### D3. How does `.gts` carry the capability? — answered

**Answered (owner, 2026-11-25): the recommendation below.**

Recommendation: a field on `repo_state`, beside `private`/`writable`,
which are the existing precedent for a per-repository capability flag.
Spell it as the `.cgs` does, `data = { backend = "dvc" }`, absent for a
Git-only repository, so a Git-only `.gts` is byte for byte what it is
today. Use the document's existing extensibility rather than a new section.

### D4. Does the content hash change — answered by the rule

**Its remaining choice is answered (owner, 2026-11-25): yes.** A Git-only
tree's new `.gts` keeps declaring `integrity_schema = 1`; `2` is declared
only when some repository holds data, so a Git-only snapshot stays byte for
byte the same.

[GtsHashRepoPrecision](20261008_GtsHashRepoPrecision_DevPlanTicket.md)
§6: a field added to `repo_state` enters the repository's leaf hash. Before
the first release that changes `integrity_schema = 1`; after it,
`integrity_schema = 2` with schema 1 still verifiable. MerkleRoot shipped
in `cgitsync-8.0.1`, so this is the second case:

- `merkle/merkle_root.py` gains schema 2, in which a data repository's leaf
  includes its `data` field;
- a Git-only repository's leaf is the same under both schemas, so whether a
  new `.gts` of a Git-only tree declares 1 or 2 is part of this decision;
  the recommendation is to declare 2 only when some repository holds data,
  so a Git-only snapshot stays byte for byte what it is today;
- every existing `.gts` and register entry, schema 1, still verifies.

Say in the code that this ticket settled it.

### D5. The branch — answered

**`HT-BETA` (owner, 2026-11-25)**, not `data-repo`, which does not exist.
The filename prefix and the `*Branch:*` line changed with it
(TICKETLIFECYCLE §3). A ceiling raise is asked when the work needs one,
never assumed (owner, 2026-11-25).

## 5. Work packages

| WP | Depends on | Touches | Deliverable |
|---|---|---|---|
| **WP-S1** | D1 | `git_repo/git_repo.py` | `DataSpec` and `GitRepo.data`. Pure, offline, imports nothing back |
| **WP-S2** | WP-S1 | `tree/cgs_format.py` | Parsing, normalisation, authoring grammar and every refusal in §2, each with its own message |
| **WP-S3** | WP-S1, D3, D4 | `tree/gts_document.py`, `tree/registry.py`, `merkle/merkle_root.py` | Snapshot round trip, both directions, the standalone-restore guarantee, and `integrity_schema = 2` with schema 1 still verifiable |
| **WP-S4** | WP-S2 | `cli/configuration.py` | `configure`/`create-cgs` preserve the declaration they read and can write it. This changes what an existing command writes: check its row in Minimalism's map (`.localSpec/AdditionalSpecs.md`) |
| **WP-S5** | all | `tests/unit/`, `tests/integration/` | §6's cases |
| **WP-S6** | all | `docs/Text/user_guide.tex`, `.localSpec/AdditionalSpecs.md` | The declaration documented for users, the `.gts` field and schema 2 in the format section, and the responsibility table updated if any module's job moved |

## 6. Acceptance

- A Git-only `.cgs` parses, validates and round-trips exactly as it does
  today, byte for byte, and its `.gts` is byte for byte what it is today.
- A project repository with `data = { backend = "dvc" }` and a private
  writable one both parse, and the private one keeps its scope unchanged.
- `backend = "git-lfs"`, `service = …` and `paths = …` are each refused
  with a message saying *not implemented*, not with a traceback.
- Every refusal in §2 has a test and a message naming the repository.
- A `.cgs` round-trips through `to_cgs()` with the declaration intact.
- **Restoring from a `.gts` with no `.cgs` anywhere still yields a
  DVC-backed repository**, and a test proves it by deleting the `.cgs`
  first.
- A `.gts` holding a data repository declares `integrity_schema = 2` and
  verifies; every schema-1 `.gts` and register entry in the test fixtures
  still verifies.
- `cgitsync validate` works on a machine with no DVC installed and no
  network.
- An existing snapshot from before this change still loads.
- `pixi run lint`, `pixi run test` and `pixi run check-ceilings` pass.

## 7. What this milestone does not cover

* **Running DVC.** No process is started here. That is DvcBackend.
* **`data_paths` and path routing at `add` time.** DataAuthoring.
* **`service`, `[services]` and remote addresses.** Refused until NF
  answers DataArchitecture §7 C2.
* **Any command's behaviour.** Nothing in the dispatch matrix changes yet;
  `status` reporting data readiness is DataBackendContract and
  DataAuthoring.
