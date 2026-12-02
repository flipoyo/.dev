# SharedMainBranch — `main` is shared and never prefixed; every other line of a shared repository is `<project>_<D>`

*Created: 2026-12-02*

*Branch: HT-BETA*

> **Implemented — 2026-12-02 (`cgitsync-9.0.0`), by a worker and a launched orchestrator, its three decisions asked first.**
> SD1: 9.0.0. SD2: the owner found `branch` and `default_branch` confusing and chose to keep only `default_branch`; `branch`
> is refused on an entry by name and never written, which is stronger than the plan's "same as `default_branch`". SD3: two
> different typed values are refused by name (`BranchClash`). Four ceilings were raised to their measured values (owner).
> Two parts of the plan were **not** done, and are follow-ups, not blockers: **(1)** S5's report of an old `<project>` branch
> is in `status` only (`OldMainLine`), not in the end-of-install report; **(2)** the tutorials that show a library on
> `<project>` were not rewritten, only the user guide and the `.cgs` reference. The new tests are
> `tests/unit/test_shared_main_branch.py` and `tests/integration/test_shared_main_branch_trees.py`. The orchestrator's record is
> in the memory's `.self-history`.

> **From the owner, ORX, 2026-12-02, after a discussion with collaborators** (request
> [main-is-shared](../archive/.closedUserTicket/20261202_main-is-shared.md), closed with this ticket, the owner's
> words in French there): `<project>_main` is a serious mistake, because it amounts to a library dedicated to one
> project. `main` is never altered by a project's name. If a library is on `main`, no `<project>_main` branch is
> created: `libprint`'s `main` is shared by cawaqs `main` and prose-pa `main`. The specs must be corrected, and
> everything in `cgitsync` that goes against this found, with the reason it was introduced (§2, §3). Private
> repositories keep their strategy. This ticket replaces StrictDerivedBranch, dropped the same day. It is DEV2, rank
> 1-3 on the [HTBS roadmap](../Roadmap/HTBS_Roadmap.md). MergeIntoOpenLine follows it, then PinToolVersion, and
> CaWaQS's merge of `4X` into `main` waits for both of the first two.

> **Ticket update — 2026-12-02, owner: a leaf inherits its parent's D, not its parent's branch.** The request's rule
> ended with *"les branches des leafs suivent parent-repos"*. The owner made it precise: a parent's `default_branch`
> (D) is inherited by its leaves unless a leaf declares its own (E). That amounts to setting a leaf's `default_branch`
> to its parent's. The project's name is applied once, at the end, as it already is for the parent, so no name is
> ever stacked (`P_P_stable`, `Q_P_X`). That is what the no-chain rule (BehindGate Q1) protects, and it still holds:
> the inherited value is D, never a computed branch name. A first version of this note said a leaf never inherits.
> That is withdrawn.

## Abstract — read this first

**The one-line version.** A shared repository's branch is computed from one name, D: the `default_branch` its entry
declares, or else the project's branch. It is `main` when D is `main`, and `<project>_D` otherwise. A leaf inherits
its parent's D unless it declares its own. Private repositories do not change.

**What this document is.** The rule (§1), why the rule it replaces was introduced (§2), everything in `cgitsync` that
goes against it (§3), the steps (§4), the acceptance (§5), the risks (§6) and the decisions left (§7).

**Why it exists.** Since ProjectBranch4Parent and RootBareBranch (2026-11-23), a shared repository on the project's
`main` is put on a branch named after the project (`cawaqs`). Every project then has its own line in a library that
several projects share, and nobody's `main` is the library's `main`. CaWaQS could not merge `4X` into `main`
because of it, and its collaborators build on the libraries' own `main`.

**Who it is for.** DEV2, who implements it, the orchestrator, who quotes it and makes the MAJOR release, and ORX.

**What you need to do with it.** Answer §7, then S1 to S7.

```mermaid
graph LR
    D{"D = declared default_branch,<br/>else the parent's D,<br/>else the project's branch"} -->|"D = main"| M["main<br/>(shared by every project)"]
    D -->|"D = X"| P["&lt;project&gt;_X"]
    M --> L["a leaf inherits D, not a branch:<br/>the prefix is applied once"]
    P --> L
    Pr["private/local, private/distant,<br/>memory, tag"] --> U["unchanged"]
    T["SharedMainBranch<br/>YOU ARE HERE"] -.-> D

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class T here;
```

---

## 1. The rule (owner, 2026-12-02)

For a project `P` on branch `B`. This covers a shared repository: not the root, not private. That is a library, a
Parent (a repository that is itself a project, mounted in another), ComplexGitSync mounted by another project, and a
split of the same project.

- **D** is the `default_branch` the entry declares (E). If it declares none, D is its parent repository's D. A
  repository declared by the root's `.cgs` has the root as parent, whose D is the project's branch `B`.
- The repository is on **`main` when D is `main`**, and on **`P_D`** otherwise.
- **A leaf inherits D, never a branch name.** A leaf (a repository a parent's nested `.cgs` declares) that declares
  no `default_branch` takes its parent's D. The project's name is applied once, to D, so a leaf is never on
  `P_P_stable` or `Q_P_X`. The no-chain rule (BehindGate Q1) is kept: what passes down the tree is a value of D,
  never a computed branch.

| Example, project `cawaqs` | Branch |
|---|---|
| on `4X`, `libprint` declares no `default_branch` | `cawaqs_4X` |
| on `main`, `libprint` declares no `default_branch` | `main` (shared with prose-pa's `main`) |
| `libprint` declares `default_branch = "main"`, project on any branch | `main` |
| `libprint` declares `default_branch = "stable"`, project on any branch | `cawaqs_stable` |
| a leaf declaring no `default_branch`, under a parent declaring none, project on `4X` | `cawaqs_4X` |
| a leaf declaring no `default_branch`, under a parent declaring none, project on `main` | `main` |
| a leaf declaring no `default_branch`, under a parent declaring `default_branch = "stable"`, project on any branch | `cawaqs_stable` (D inherited) |
| a leaf declaring no `default_branch`, under a parent declaring `default_branch = "main"` | `main` (D inherited) |
| a leaf declaring `default_branch = "dev"` (E), under a parent declaring `"stable"` | `cawaqs_dev` (its own E wins) |

**Unchanged:**
- the root, on the project's bare branch;
- a private/local repository (`.dev`, `.localSpec`, `.claude`, `.omniscience`, a Parent's own `<Parent>_<P>`),
  still on `P` on `main` and `P_X` otherwise;
- a private/distant repository, on its declared branch;
- the memory and its `.self-history`;
- a tag, which still wins outright.

## 2. Why the rule it replaces was introduced

- **ProjectBranch4Parent, Q3 (2026-11-23).** The ticket's aim was that two projects on the same branch (`dev`,
  `HT-BETA`) do not write to the same branch of a Parent they both mount. For `main`, it took `P` only to have
  "one rule on every branch", as `private_local_branch` gives a private/local repository. No other reason was given.
- **RootBareBranch, Q1 (2026-11-23).** It extended that to every shared repository. It rejected "leaves stay on
  `main` when the project is on `main`" because *"two projects on `main` share a library's `main` again"*. That
  sharing is exactly what the owner now wants. `main` is the published line every project shares. A project's own
  work is on `P_X`.
- **StrictDerivedBranch (2026-12-02, dropped the same day)** went the other way, `P_main`, which the owner rejected
  for the same reason.
- **Typed branches.** RootBareBranch Q4 and ParentBranch Q6 made a branch typed on an entry win as written
  (`stable`). The owner's rule replaces that for shared repositories: a typed `default_branch` is D, so it gives
  `main` or `P_D`.

## 3. What goes against the rule in `cgitsync` (inventory of 2026-12-02, cgitsync 8.18.1)

| Where | What it does today | What changes |
|---|---|---|
| `git_repo/git_branch.py`, `resolve_propagated_ref`, the *guest* case | `private_local_branch(P, B)`: `P` on `main` | the shared rule of §1. `private_local_branch` stays for private/local only |
| `git_repo/git_branch.py`, `_declared_pin` and *pinnable* | a typed `default_branch` or `branch` wins as written | a typed `default_branch` is D. A bare `P` or a name in `P_…` is still a derived, tool-owned name |
| `tree/git_tree_branch.py`, `declare_targets` | writes the derived name back into a shared entry's `default_branch` | must not turn a typed D into a derived-looking `P_D` that is then read as tool-owned, which would lose D (§6) |
| `tree/git_tree_branch.py`, `GitTreeBranches.target` and `guest` | a leaf derives from the tree's branch, never from its parent's | computes D down the tree (E, else the parent's D, else B), then applies the prefix once |
| `tree/discovery.py`, a Parent that redeclares itself | keeps the branch the mounting Project asked for | unchanged, with D computed from it |
| `tree/operations/branch.py`, `NewBranch.start` | starts a missing `P_X` at the tip of the bare `X` | unchanged. A missing `P_D` for a typed D starts at the tip of `D` if the repository holds it |
| the install's `missing_branches`, `status`, the dead-branch findings (`tree/branch_findings.py`) | report a shared repository on `main` as off target (wanted `P`) | on `main` a shared repository is on target. An old `P` branch is reported (S5) |
| `orchestre/anonymise.py`, `orchestre/anonymous_install.py` | an alias renames `P` on `main` in shared repositories | `P` on `main` is no longer a shared repository's line, so only the private/local case and `P_X` remain |
| tests | `test_root_bare_branch.py`: `test_on_main_a_plain_library_targets_the_project_name`, `test_a_branch_typed_on_the_librarys_entry_wins` (`stable`). `test_parent_branch.py`: `test_on_main_the_parent_targets_the_project_name`. `test_git_tree_branch.py`: `docs` on `main` → `Demo` (l. 204). Every ParentBranch Q6 test of a typed branch | rewritten to §1 |
| specs | digest: the lines on the root's bare branch (RootBareBranch, "`<project>` on `main`"), on a typed branch winning (CheckoutBareTip), and on ComplexGitSync mounted by another project. `AdditionalSpecs.md`: *Only the root is on the project's bare branch*, *Where a derived branch begins*, and the ParentBranch paragraph | rewritten to §1 |
| user documentation | `docs/Text/user_guide.tex`, *The branch-naming contract* ("and on `demo` when the branch is `main`"), the passage on a Parent, the tutorials that show a library on `P` | rewritten to §1 |
| `install.cgs` (user install, project on `main`) | DocComplexGitSync targets the branch `ComplexGitSync` | targets `main`. No change to the file |

No `.cgs` in `install.cgs`, `.config/` or `examples/` types a `default_branch` or `branch` on a shared entry, so
none needs editing.

## 4. Steps

- **S1. The shared rule.** In `git_branch.py`, the guest case computes D and gives `main` or `P_D`. The name is still
  composed only in `git_branch.py`, the single implementation of the fallback chain and the privacy rule.
- **S2. A typed `default_branch` is E, and `branch` is gone** (SD2). `CgsDocument.validate` refuses `branch` on an
  entry by name. `cgs_format._repo_data_from_tree` no longer writes it, and `resolve_declared_ref` and
  discovery no longer read it. A typed `default_branch` is D. `_declared_pin` no longer returns a typed name as the branch. It returns D.
  A derived name (`P`, `P_…`) is still not D.
- **S3. D passes down the tree, never a branch.** `GitTreeBranches.target` computes a shared repository's D as its
  own E, else its parent repository's D, else B. It then applies the rule once. The parent is the repository whose
  nested `.cgs` declared it, on the DAG `fix_circularities` leaves. Tests cover:
  - every inheritance row of §1;
  - a Parent inside a Parent, which never stacks a prefix;
  - a repository declared under two parents with different D (SD3);
  - a cross-declaration that `fix_circularities` cuts.
- **S4. `declare_targets` keeps D.** A typed D survives a round trip through the `.cgs` and the State. The `.gts`
  keeps schema 1.
- **S5. An old `P` branch is reported, nothing is touched** (owner). A shared repository that still holds a branch
  named `P`, the old line for `main`, with commits that `main` lacks, is named by the install and by `status`. They
  also give the `git` command that would merge it into `main`. Nothing is renamed, deleted, merged or pushed.
- **S6. Every caller follows** through `GitTreeBranches.target`: `checkout`, `branch create`, `merge`,
  `merge --into`, `merge --resolve`, `pull --private`, `status`, the install, the findings. Check each against
  §1 with a test.
- **S7. Contract, specs and release.** Update everything in §3's specs and documentation rows, and announce a
  breaking change in `CHANGELOG.md`. A change to the branch a repository is derived onto is a MAJOR release. The
  PDFs are rebuilt.

## 5. Acceptance

- Every row of §1's example table is an integration test, for a library and for a Parent.
- On the project's `main`, `branch create main` creates no `P_main` and no `P` in a shared repository. If the
  repository holds `main` only on its remote, it creates the local `main` from it.
- Two projects on `main` mounting one library both land on its `main`. On `dev`, they land on `P1_dev` and `P2_dev`.
- A private/local repository and the memory target exactly what they target in 8.18.1, on `main` and on `X`.
- A shared repository holding an old `P` branch with commits `main` lacks is reported with the `git` command, and
  nothing moves.
- CaWaQS's shape (root `cawaqs`, a library on `cawaqs_4X`): `merge 4X --into main --dry-run` plans
  `main <- cawaqs_4X` in the library.
- `pixi run lint`, `pixi run test`, and `cgitsync status` with `errors=0`.

## 6. Risks

- **A typed D must survive `declare_targets`.** Today the write-back is how the tool marks an entry as its own. If
  it writes `P_stable` back, the next run reads a derived name and falls back to `P_B`, losing D. The worker
  chooses how to record a typed D, with a test of the round trip.
- **`default_branch = "main"` on a shared entry fixes the repository on `main` on every project branch.** A
  `commit` on `4X` then writes to the library's shared `main`. That is what the rule says, and the user guide must
  say it plainly.
- **Existing trees on `main`.** A shared repository on `P` is now off target and reported. Work on `P` is kept and
  named (S5).
- `git_repo/git_branch.py` is at its public-symbol ceiling, so prefer a parameter or a private helper to a new
  public function.

## 7. Decisions for the owner

Answered by the owner on 2026-12-02, at `implement`:

- **SD1. The version: `9.0.0`.**
- **SD2. `branch` is removed from the entries of a `.cgs`; `default_branch` is the one key.** The two keys meant the
  same thing to a user, except that `branch` outranked `default_branch`, and the tool wrote `branch` back into a
  `.cgs` when the landed branch differed. A `.cgs` that writes `branch` on an entry is refused by name, as the
  removed `pinned` already is (*"uses the removed key 'branch'; use 'default_branch'"*). The tool never writes
  `branch` again. `tag` stays. `[project].default_branch` keeps its name. The `.gts` does not change: it stores
  the target ref, not a `branch` key.
- **SD3. A repository declared with two different `default_branch` values by two `.cgs` is refused by name**, naming
  the repository and both files, before anything is cloned. Two parents that mount the same repository at two
  paths are two leaves, each with its own D.
