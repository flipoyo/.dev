# HtbsPixiRebalance — ComplexGitSync and HTAS leave the GitTree for pixi, pinned by commit; cawaqs stays a mount, pinned by its release tag

*Created: 2026-12-09*

*Branch: HT-BETA*

*From the short ticket
[htbs-version-skew-and-pixi-rebalance](../archive/.closedUserTicket/20261209_htbs-version-skew-and-pixi-rebalance.md),
closed in the change that wrote this plan. Its recovery part (cgitsync 9.6.0, the cawaqs entry, HTBS's own agentic
branches) was done in 0.1.1; this plan carries the rest: the rebalance.*

## Abstract — read this first

**The one-line version.** A dependency HTBS only reads, that has a version and can be installed, goes into `pixi.toml`
pinned by commit (`rev`), not into the GitTree: ComplexGitSync and HTAS move, cawaqs stays a mount pinned by a release
tag that carries a release root, and the memory ledger of each dependency links its `rev` to a recorded state and a SemVer.

**What this document is.** The plan for that move: what is there today, the design, the decisions to ask before the
first edit (all answered on 2026-12-09), the lane and its waves with their gates, and what it does not do.

**Why it exists.** Today `pixi.lock` pins cgitsync while `htbs-dev-beta.cgs` mounts a second ComplexGitSync checkout
that nothing ties to it, and HTAS is a 1.2.4 Python package that HTBS clones as files. Two records of one dependency
drift apart (0.1.1 had to repair one such drift). With pixi as the one record of package versions, the GitTree keeps
only what HTBS writes or must read as files.

**What you will find.** §1 the facts. §2 the design, §2.3 the bridge from `rev` to state and SemVer. §3 decisions for
the owner. §4 lanes and waves. §5 what this plan does not do.

**Who it is for.** The owner, who answers §3; the agent that implements it.

**What you need to do with it.** Owner: give input 1 of §3.1 (input 2 is met), then say `implement`. Implementer:
run the waves of §4 in order; wave 1 starts only when input 1 is given.

```mermaid
graph LR
    subgraph today["GitTree today: 31 repositories"]
        C1["ComplexGitSync/<br/>HT-BETA"]
        H1["htas/<br/>HT-BETA"]
        W1["cawaqs/ + 18 libraries<br/>HT-BETA, cawaqs_HT-BETA"]
    end
    subgraph after["After: 28 repositories"]
        P["pixi.toml + pixi.lock"]
        W2["cawaqs/ + 18 libraries<br/>tag cawaqs-4.4.3"]
    end
    C1 -->|"wave 1: rev of the release ending FinalHTBSReady, dev feature"| P
    H1 -->|"wave 2: rev 75e2300 (1.2.4), default env"| P
    W1 -->|"wave 3: tag, its release root checked"| W2
    L["memory ledger<br/>flipoyo/.memory"] -.->|"rev to state to SemVer"| P

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class P here;
```

---

## 1. What is there today (2026-12-09, workspace `HydrologicalTwinBetaSeries-20261209145631`, READY)

| Dependency | How HTBS holds it | Version | Tag on its remote |
|---|---|---|---|
| ComplexGitSync | Twice: `[feature.dev.pypi-dependencies]` `branch = "HT-BETA"` (lock: `28a271e`), and a private/distant mount `ComplexGitSync/` in `htbs-dev-beta.cgs` | 9.6.0 | latest is `ComplexGitSync-9.0.2` |
| HTAS | Mount `htas/` on `HT-BETA` in both `.cgs` files, `nested_config = "disabled"` | 1.2.4 (`75e2300`), a hatchling package | none for 1.2.4 (`vCGS1` only) |
| cawaqs | Mount `cawaqs/` on `HT-BETA`, its 18 nested repositories on `cawaqs_HT-BETA` (ParentScaleBranch) | 4.4.2 (`e279312`, the tip of `HT-BETA`) | `cawaqs-4.4.0` and `cawaqs-4.4.2`, both frozen with cgitsync 9.2.0 (the lock of cawaqs's `cgs` environment): a `[tree_integrity] merkle_root`, but no `release_root`, the key the install checks (9.5.0). **`cawaqs-4.4.3`** (2026-12-09, owner): see §2.2 |

- The tree holds 31 repositories: the root, `htas/` and the stray `htas/ComplexGitSync` gitlink, `cawaqs/` and its 18,
  `ComplexGitSync/`, `.omniscience`, `.cgitsync/.memory`, three `.agent/.distant` and three `.agent/.local`.
- Both repositories are public on GitHub over https, so pixi can fetch them without credentials.
- HTBS's `src/` imports neither HTAS nor cgitsync yet.
- A `.cgs` entry pins by `tag` only: `resolve_declared_ref` takes `tag`, then `default_branch`; there is no commit key.
  A tag pin is fixed and detached, and `checkout` never moves it (TagPin). When the tag carries a release root, the
  install checks the cloned project against it (PinVerifier, MerkleCore 3.4); a tag without one installs with a warning.
- ComplexGitSync's FinalHTBSReady (1-7, its HTBS roadmap) expects HTBS to keep the tool mount on a protected release
  branch `HT-BETA-v9.x` (its item 2) and to type `tag = "cawaqs-4.4.0"` (its item 1). This plan answers item 1 with a
  later tag, and replaces item 2 with the pixi pin (owner, 2026-12-09): FinalHTBSReady is changed in ComplexGitSync's
  own space, not from here.
- `cgitsync status` warns about the stray `ComplexGitSync` gitlink inside `htas/`: HTAS's to fix, and gone from HTBS's tree
  once HTAS is a package.

## 2. The design

### 2.1 pixi pins by commit

pixi can pin a git dependency by `rev` (a commit SHA), `tag` or `branch`; `pixi.lock` records the commit in every case.
A `branch` pin moves at each `pixi update`, so it is not a pin. HTBS pins by `rev` (owner, 2026-12-09), and a `rev`
becomes a `tag` the day the dependency freezes one: then the release root of the tag is checked as well. The tool is
pinned once, in pixi; no `.cgs` mounts it (owner, 2026-12-09), so `pixi.lock` is its only record. Its `rev` is the commit
of the ComplexGitSync release that ends FinalHTBSReady (owner, 2026-12-09), not 9.6.0.

```toml
[pypi-dependencies]
HydrologicalTwinBetaSeries = { path = ".", editable = true }
HydrologicalTwinAlphaSeries = { git = "https://github.com/flipoyo/HydrologicalTwinAlphaSeries.git", rev = "75e2300038720ad4cafcb1b4fb4916f23ba10c82" }

[feature.dev.pypi-dependencies]
complexgitsync = { git = "https://github.com/flipoyo/ComplexGitSync.git", rev = "<commit of the release ending FinalHTBSReady>" }
```

HTAS goes into the default environment (owner, 2026-12-09): it is what HTBS couples, so every user of HTBS installs
it, with its geopandas, scipy and plotly, which pixi resolves from PyPI through the git package (D4). cgitsync stays a
developer tool in the `dev` feature.

### 2.2 cawaqs stays a mount, pinned by tag

cawaqs has no conda or pip package, so it stays in the GitTree, with its 18 libraries. Both `.cgs` files pin it:

```toml
{ repository = "gitlab:cawaqs/cawaqs", relative_path = "cawaqs", tag = "cawaqs-4.4.3", private = true, nested_config = ".config/cawaqs.cgs" },
```

The tag wins over any branch, so `default_branch` and `fallback_branch` leave the entry. The tag that `cgitsync
release freeze` writes records every library's commit, and with a release root the install checks all 19 repositories
against it. `cawaqs-4.4.2` has none, so the owner re-froze cawaqs with cgitsync 9.6.0 on 2026-12-09:

| `cawaqs-4.4.3`, checked 2026-12-09 | |
|---|---|
| Tag | annotated, on `36a6c91` (4.4.2 plus `pixi.toml` and `pixi.lock`: cgitsync 9.2.0 to 9.6.0); the libraries are those of 4.4.2 |
| Body | `made_with = 9.6.0`, `release_schema = 1`, `release_root = f514cd94447437fb0734ac74c84a7e9dd28af35113abac695383a2767d869944` |
| Root | recomputed with cgitsync 9.6.0 (`OperatingSpace.id_of`, `ReleaseLink.components`, `MerkleRoot.release_root`) over the 19 commits the body lists: equal |
| Repositories | cawaqs, 17 libraries and `scripts`; each commit is on `origin/cawaqs_HT-BETA` of its repository |
| Branch | `36a6c91` is on cawaqs's `main`; its `HT-BETA` is one commit behind, at 4.4.2. A tag pin ignores branches, so HTBS is not affected |

### 2.3 The bridge: `rev`, state and SemVer, from the ledger

A `rev` alone says which commit, not which version or when. The memory ledger already links the three (owner,
2026-12-09: the ledger records the time of each operation, and will land in omniscience). Each project's memory is a
branch `ComplexGitSync_<Project>_<branch>` of `flipoyo/.memory`:

- a ledger entry (`lgr/NNNNNN.toml`) records `recorded_at`, the command, the toolchain's cgitsync version, and a
  `state_id`;
- that state (`state/<hash>.gts`) records the `commit_sha` of every repository of the tree, and its hash is its
  `snapshot_hash`;
- the commit titles carry the SemVer (`<Project>-<version> …`).

Found on 2026-12-09:

| Dependency | `rev` | SemVer | Memory branch | State | Recorded |
|---|---|---|---|---|---|
| ComplexGitSync | `28a271e` | 9.6.0 | `ComplexGitSync_ComplexGitSync_HT-BETA` | `f2a63b0b…` | 2026-12-09T14:43:08Z, `commit`, cgitsync 9.6.0 |
| HTAS | `75e2300` | 1.2.4 | `ComplexGitSync_HydrologicalTwinAlphaSeries_HT-BETA` | `168db465…`, `00c090d5…` | 2026-11-26, `commit`, cgitsync 8.14.2 |

HTBS keeps this table, one row per pin, in `AdditionalSpecs.md` (D2), and updates it in the change that moves a pin;
the ComplexGitSync row then names the release commit of wave 1.
HTBS's own ledger closes the loop: each HTBS state records the root commit, whose `pixi.lock` holds the revs, and the
entry records the cgitsync that ran. No cgitsync command finds a state from a commit, and none is asked for (D3): the lookup is a
`git grep` on the memory branch:

```bash
git -C .cgitsync/.memory fetch -q origin ComplexGitSync_<Project>_<branch>
git -C .cgitsync/.memory grep -l <full-sha> FETCH_HEAD -- state      # the states that hold the commit
git -C .cgitsync/.memory grep -l <state-hash> FETCH_HEAD -- lgr      # the ledger entries that name them
```

## 3. Decisions for the owner

All answered by the owner on 2026-12-09, before the first edit (AgentConduct §4.1 step 2).

| # | Decision | Answer |
|---|---|---|
| D1 | The version level: HTAS joins what every HTBS user installs, and both Operating Spaces lose two mounts | MINOR, **0.3.0**: a capability is added (Versioning.md) |
| D2 | Where the pin table of §2.3 lives | `AdditionalSpecs.md`, a new section next to the components table |
| D3 | A cgitsync command resolving a `rev` to its states, ledger entries and SemVer | None asked: the `git grep` of §2.3 is enough |
| D4 | HTAS's dependencies (geopandas, shapely, scipy, plotly, …) | pixi resolves them from PyPI through the git package; conda-forge pins in `[dependencies]` only if the lock fails or installs a package twice |
| D5 | Without the `ComplexGitSync/` mount, the agent reads cgitsync's code in `.pixi/envs/dev/…/ComplexGitSync` only | Accepted: HTBS never writes there, and the user guide is on GitHub |
| D6 | The tag wave 3 pins | A `release freeze` tag of cawaqs made with cgitsync 9.5.0 or later, carrying a `release_root`: `cawaqs-4.4.3`, checked (§2.2) |
| D7 | How the tool is pinned, against FinalHTBSReady item 2 | Once, by `rev` in pixi; no mount, no release branch in a `.cgs` |
| D8 | Which tool commit | The release that ends FinalHTBSReady, not 9.6.0 |

### 3.1 The two inputs the owner gives before `implement`

1. **The ComplexGitSync release commit** (and its tag, if one is frozen), once FinalHTBSReady is closed. Wave 1 pins it,
   and §2.3's row is read from `ComplexGitSync_ComplexGitSync_HT-BETA`.
2. **The re-frozen cawaqs tag.** Met on 2026-12-09: `cawaqs-4.4.3`, checked as §2.2 records.

## 4. Lanes and waves

**One lane**, because every wave edits `pixi.toml`, `pixi.lock` and both `.cgs` files, and `pixi.lock` is rewritten
whole by `pixi install`: two lanes cannot merge it by hand. The lane owns root-repository files only (`implement`
step 7); the lead edits `.agent/` after the merge.

| Owner | Files |
|---|---|
| Lane A | `pixi.toml`, `pixi.lock`, `.config/htbs.cgs`, `.config/htbs-dev-beta.cgs`, `README.md`, `pyproject.toml`, `src/HydrologicalTwinBetaSeries/__init__.py`, `tests/unit/test_dependencies.py` (new) |
| Lead, after the merge | `.localSpec/AdditionalSpecs.md` (components table, pin table), `.localSpec/digest.md` (the read-only paths line), `.localSpec/audit.md`, `.claude/CLAUDE.md` (the read-only paths), `.dev/htbs-dev.md`, this ticket's archiving |

**Shared interface, frozen before wave 1:** the pins of §2.1 and §2.2, written as they are above. Nothing waits on a
stub: the waves run one after another.

| Wave | Does | Gate that closes it |
|---|---|---|
| 1 ComplexGitSync | **Waits** for input 1 of §3.1. Then its `rev` in the `dev` feature; the `ComplexGitSync` entry and its header lines leave `htbs-dev-beta.cgs` | `pixi install -e dev`; `pixi run -e dev cgitsync --version` says the release; `pixi.lock` names its commit |
| 2 HTAS | `HydrologicalTwinAlphaSeries` at `rev = "75e2300…"` in `[pypi-dependencies]`; the `htas` entry leaves both `.cgs` files; `test_dependencies.py`: HTAS imports at 1.2.4, every git dependency in `pixi.toml` carries `rev` or `tag` and never `branch`, no `.cgs` declares `htas` or `ComplexGitSync` | `pixi install`; `pixi run test` and `pixi run lint` green |
| 3 cawaqs | `tag = "cawaqs-4.4.3"` on the cawaqs entry of both `.cgs` files, without `default_branch` or `fallback_branch`; the test checks the tag | `git ls-remote --tags` finds it; its annotation has `made_with` 9.5.0 or later and a `release_root` |
| 4 the tree | README: the install section and the `.cgs` table (it still says CaWaQS 4X); the bump to 0.3.0 (D1) in its four copies | A fresh bootstrap of `htbs-dev-beta.cgs` in a new workspace: `status` READY with `errors=0`, no stray-gitlink warning, no unverified-pin warning, 28 repositories; `cgitsync checkout HT-BETA` leaves `cawaqs/` and its libraries at the tag; `pixi run agentic --check` and the integrity guard clean |

The lead then writes the pin table, updates the read-only paths in `digest.md` and `CLAUDE.md` (`htas/` and
`ComplexGitSync/` go, `.pixi/` comes), archives this ticket with its deep copy, and delivers one commit message for the
root, `.dev`, `.localSpec` and `.claude`. The current workspace is replaced by the fresh one of wave 4: in it,
`ComplexGitSync/` and `htas/` would stay as untracked directories.

## 5. What this plan does not do

- **Package cawaqs.** A conda build of cawaqs would remove its 19 repositories and bring the tree to about 9, as the
  short ticket hoped. That is cawaqs's work, not HTBS's: without it the tree goes from 31 to 28.
- **Tag ComplexGitSync or HTAS, or re-freeze cawaqs.** Their owners do; HTBS pins what they give.
- **Edit FinalHTBSReady.** Its item 2 no longer applies to HTBS (D7); the change is made in ComplexGitSync's space.
- **Fix HTAS's stray gitlink.** HTAS's to fix; HTBS stops seeing it.
- **Move `.agent/.distant`.** The specs are documents read as files, not packages.
