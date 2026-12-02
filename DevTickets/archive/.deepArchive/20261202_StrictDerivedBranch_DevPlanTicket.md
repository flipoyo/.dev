# StrictDerivedBranch — a shared dependency is on `<project>_<branch>` for every branch, `main` included

*Created: 2026-12-02*

*Branch: HT-BETA*

> **Dropped — 2026-12-02, owner's decision.** After a discussion with collaborators, the owner judged
> `<project>_main` a serious mistake: it amounts to a library dedicated to one project. `main` stays shared and is
> never prefixed. `libprint`'s `main` is shared by cawaqs `main` and prose-pa `main`, with no `cawaqs_main` or
> `prose-pa_main`. The rule that replaces this ticket is in
> [SharedMainBranch](../openTickets/HT-BETA_1-3_DEV2_SharedMainBranch_DevPlanTicket.md) (request
> [main-is-shared](.closedUserTicket/20261202_main-is-shared.md)).

> **From the owner, ORX, 2026-12-02** (request
> [strict-derived-branch](../archive/.closedUserTicket/20261202_strict-derived-branch.md), closed with this ticket):
> *"the management of main as special makes no sense because some dev may call it Master, or Main or other things.
> So the rule is strictly project-name_branch for dependencies. No exception."* Answered the same day: only shared
> dependencies change, and private/local mounts and the memory keep `<project>` on `main`. The ticket is DEV2,
> rank 1-3 on the [HTBS roadmap](../Roadmap/HTBS_Roadmap.md), before PinToolVersion, so the release HTBS pins already
> has the final rule. A branch with the old name is reported, never renamed. This reverses RootBareBranch Q1
> (2026-11-23) and the answer given to SharedMainLine S1 earlier on 2026-12-02. CaWaQS's merge of `4X` into `main`
> waits for this release (its MainMergeReadiness).

## Abstract — read this first

**The one-line version.** Today a shared dependency is on `<project>_<branch>`, except on `main`, where it is on
`<project>`. From this release it is on `<project>_<branch>` for every branch: `cawaqs_main`, `cawaqs_4X`,
`demo_master`.

**What this document is.** What changes (§1), the steps (§2), the acceptance (§3), the risks (§4) and the decisions
left to the owner (§5).

**Why it exists.** `main` is a name some projects use and others do not (`master`, `Main`, `trunk`). A rule with an
exception for one spelling is a rule a reader must memorise, and a build script must copy. CaWaQS's scripts already
compute `cawaqs_main` (`parse_project_branch.sh`), while `cgitsync` computes `cawaqs`. That mismatch is what blocked
CaWaQS's merge into `main`.

**Who it is for.** DEV2, who implements it, the orchestrator, who quotes it and makes the MAJOR release, and ORX,
who confirms the release level.

**What you need to do with it.** Answer §5, then do S1 to S4 in order.

```mermaid
graph LR
    T["StrictDerivedBranch (DEV2)<br/>YOU ARE HERE"] --> S1["S1 shared: P_main on main<br/>private/local: P, unchanged"]
    S1 --> S2["S2 old name P on a library:<br/>not a pin, reported"]
    S2 --> S3["S3 branch create starts P_main<br/>at the old P if present"]
    S3 --> S4["S4 contract, specs, digest,<br/>CHANGELOG: 9.0.0"]
    S4 --> Pin["PinToolVersion (DEV2)"]
    S4 --> Caw["CaWaQS: MainMergeReadiness"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class T here;
```

---

## 1. What changes

| Repository | Project branch `X` | Project branch `main` today | `main` after |
|---|---|---|---|
| the root | `X` | `main` | `main`, unchanged |
| a shared dependency: a library, a nested Parent and what its `.cgs` declares, a split of the same project, ComplexGitSync mounted by another project | `<project>_X` | `<project>` | **`<project>_main`** |
| private/local: `.dev`, `.localSpec`, `.claude`, `.omniscience`, a Parent's own (`<Parent>_<Project>`) | `<project>_X` | `<project>` | `<project>`, unchanged |
| the memory, and the `.self-history` it nests | as today | as today | unchanged |
| private/distant, a branch typed on the entry, a tag | as today | as today | unchanged |

Today both rows go through `git_branch.private_local_branch` (`main` gives `<project>`, `X` gives `<project>_X`).
`resolve_propagated_ref` calls it for a shared repository (*guest*, `behind_gate`) and for a private/local one.

## 2. Steps

- **S1. The shared rule has no exception.** The guest case of `resolve_propagated_ref` (`git_repo/git_branch.py`)
  derives `<project>_<branch>` for every branch. The private/local case keeps `private_local_branch` as it is. The
  name is still composed in `git_branch.py` only, which is the single-implementation rule for the branch fallback
  chain. Every caller follows automatically, because they all ask `GitTreeBranches.target`: `checkout`,
  `branch create`, `merge`, `merge --into`, `merge --resolve`, `pull --private`, `status`, the install's
  `missing_branches`, and the dead-branch findings.
- **S2. An old name is not a pin.** `declare_targets` wrote the derived name into a shared entry's `default_branch`.
  So a `.cgs` or State made before this release may say `default_branch = "<project>"` on a library. Today
  `_declared_pin` would read that as typed by the user, because `<project>` is not in `<project>_…`. While the tree's
  project is the same, the bare `<project>` on a shared entry counts as a derived, tool-owned name. The entry
  therefore targets `<project>_main`. A `default_branch` the user really typed (any other name) still wins.
- **S3. Report, never rename.** A library still on `<project>` lands where it is. The install and `status` report it
  off its target, with `cgitsync branch create main && cgitsync checkout main`. `branch create` (`NewBranch.start`)
  starts `<project>_main` at the tip of the old `<project>` when the repository holds it, locally or on its remote,
  so no commit is left behind. Otherwise it starts at the bare `main`, as CheckoutBareTip does today. Nothing is
  renamed, deleted or pushed.
- **S4. Contract, specs and release.** Update:
  - the user guide's *The branch-naming contract* (`docs/Text/user_guide.tex`: "and on `demo` when the branch is
    `main`" becomes `demo_main`, with private/local stated apart);
  - `AdditionalSpecs.md` *Only the root is on the project's bare branch* (RootBareBranch), and the private/local
    paragraph above it;
  - the digest line that says "(`<project>` on `main`)";
  - the tutorials and examples that show a library on `<project>`.

  `CHANGELOG.md` announces a breaking change, and the release is MAJOR: a change to the branch a repository is
  derived onto (Versioning, *The public interface*). The PDFs are rebuilt.

## 3. Acceptance

- On a project's `main`, a plain library, a nested Parent and a mounted ComplexGitSync target `<project>_main`.
  `test_root_bare_branch.py`'s `test_on_main_a_plain_library_targets_the_project_name` is replaced by its
  `<project>_main` version. On `X`, nothing changes.
- On `main`, a private/local mount and the memory target what they target today.
- A tree whose library sits on `<project>` with a commit `main` lacks: the install reports it with the command, and
  `branch create main` starts `<project>_main` at that commit. Nothing is renamed or pushed.
- A `.cgs` whose library entry carries `default_branch = "<project>"` (written by an older install) targets
  `<project>_main`. One that carries a typed name keeps it.
- CaWaQS's shape (root `cawaqs`, a library on `cawaqs_4X`): `branch create main` gives the library `cawaqs_main` at
  the tip of its `main`, and `merge 4X --into main` plans `cawaqs_main <- cawaqs_4X`.
- `pixi run lint`, `pixi run test`, and `cgitsync status` with `errors=0`.

## 4. Risks

- `git_repo/git_branch.py` is at its public-symbol ceiling (NestedInstall). A new public function needs the owner's
  raise, so prefer a parameter or a private helper.
- Trees already on `main` with libraries on `<project>` (any user install of a project on `main`) see them reported
  off target after upgrading. This is the cost of the MAJOR release, and S3 keeps every commit.
- `.gts` States keep schema 1. A State records the branch each repository was on, so an older State still loads
  as it was recorded.

## 5. Decisions for the owner

- **SD1. The version.** Recommended: `9.0.0`, as the contract requires. ORX confirms, because it is the first major
  release on `HT-BETA`.
- **SD2. Does a merged-away `<project>` branch on a library get a closing hint?** Recommended: no. `branch close`
  already handles a project branch, and nothing deletes the old one in this ticket.
