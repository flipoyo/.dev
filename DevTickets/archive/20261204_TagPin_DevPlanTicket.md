# TagPin — a `tag` on a `.cgs` entry installs, survives `checkout`, and is adopted when it runs the install

*Created: 2026-12-02*

*Branch: HT-BETA*

> **Implemented — 2026-12-04 (`cgitsync-9.4.0`), by five workers (lanes CHECKOUT, STATE, PUBLISHED, RUNNING and LIFT) under one
> launched orchestrator; every decision was answered before the first edit.** The release is **MINOR, by a third owner
> exception** (TD1): every `.gts` is now schema `1.3`, which 9.3.0 and earlier refuse by name. Four things changed from the plan
> during the run, all the owner's or the orchestrator's: the predicate is `bool(entry.pinned_tag)`, a new field set only by a
> declared pin, because a `release load` writes a tag target on every entry (found by the CHECKOUT lane); a tag on the
> **root** entry is not a pin (owner); the inherited tag is recursive and wins over a typed `default_branch` (owner); and
> `tree/operations/preflight.py` and `tree/cgs_format.py` joined the STATE lane. `release load` now leaves a pinned entry where it
> is, with a warning. Not covered by a test, left to the owner for HtbsReady: HTBS's real `htbs-dev-beta.cgs` with the tag
> `cawaqs-4.4.0` (never checked to exist on CaWaQS's remote), a pin kept after a `git fetch`, and a second `initialise`. Gate G10 is
> reached. The six `merge --strategy-option` tests that fail on `HT-BETA` before this change still fail (CiOnDemand S5).

> **CommitIntegrity is archived (2026-12-04, cgitsync 9.3.0): this ticket is ready.** It waited for it — 2026-12-04, owner. [CommitIntegrity](../archive/20261204_CommitIntegrity_DevPlanTicket.md)
> lands first: both edit `tree/operations/push.py` (its GUARD lane, this ticket's STATE lane), and this ticket's five lanes
> run in worktrees, which its guard keeps out of the commit. Its lanes follow AgentConduct §4.5: the lead removes each
> merged lane's worktree.

> **Re-ranked and widened — 2026-12-03, ORX: now `1-4`, before [HtbsReady](../openTickets/HT-BETA_1-6_ORX_HtbsReady_DevPlanTicket.md),
> which waits for it (gate G10).** The first run of HtbsReady §1.2 on HTBS's real `.cgs` found `checkout` failing on the
> CaWaQS libraries (short ticket [htbsready-checkout-fallback](.closedUserTicket/20261203_htbsready-checkout-fallback.md),
> HtbsReady §1.4): nested in HTBS, they were given the bare `4X`, which they never had; their line is `cawaqs_4X`. The owner's
> answer: *"the problem cannot be solved with branch. We must use tags instead and gts that do not refer to branch."* So HTBS
> pins its read-only dependencies by **tag**, and this ticket gains **T6**: a `.gts` that records such a dependency by its tag
> and commit, never by a branch, so no branch name has to be derived for it. TD1 and TD2 are answered (§4). The owner holds
> the general derivation rule for nested projects (HtbsReady §3); this ticket does not change it.

> **From the owner, ORX, 2026-12-02** (short ticket
> [pin-tool-version](.closedUserTicket/20261202_pin-tool-version.md), its option D). ORX placed this
> fix **after** the goal of the [HTBS roadmap](../Roadmap/HTBS_Roadmap.md): HTBS pins a release branch instead
> ([PinToolVersion](../archive/20261202_PinToolVersion_DevPlanTicket.md)), which refuses `tag` on an entry by name
> until this ticket lifts the refusal. Pile 2, DEV2, not needed by HTBS.

## Abstract — read this first

**The one-line version.** Fix the four causes that make a `tag` on a `.cgs` entry fail at install or get lost
without a warning, then lift PinToolVersion's refusal.

**What this document is.** The four fixes (T1 to T4), the lifting of the refusal (T5), their acceptance, and the
owner's decisions.

**Why it exists.** A tag is the obvious way to pin a dependency. Today it fails at `bootstrap` when the entry is not
private, and a private one loses its pin on the next `checkout` or `git fetch` while `status` says `errors=0`
(the short ticket's trials, 2026-11-30, cgitsync 8.16.2).

**Who it is for.** DEV2, the orchestrator, and ORX, who answers TD1 because it may change the branch-naming
contract.

**What you need to do with it.** Every decision of §5 is answered (2026-12-04). T2 first, because it is the guard that keeps unpublished work from
being deleted. T1, T3 and T4 in any order after it, then T5.

```mermaid
graph LR
    P["PinToolVersion<br/>(refuses tag on an entry)"] --> T["TagPin<br/>YOU ARE HERE"]
    T --> T6["T6 the .gts records a tagged<br/>dependency by tag and commit"]
    T6 --> H["HtbsReady (G10)"]
    T --> T2["T2 published = on a remote<br/>branch or a remote tag"]
    T2 --> T1["T1 no re-aim<br/>of a tagged entry"]
    T2 --> T3["T3 checkout keeps<br/>a declared tag"]
    T2 --> T4["T4 the running tool<br/>adopted on its tag"]
    T1 --> T5["T5 lift the refusal"]
    T3 --> T5
    T4 --> T5

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class T here;
```

---

## 1. Steps

- **T1. `Installer._reaim_parents`** (`orchestre/installer.py`) skips an entry whose target is a tag. Today it marks
  every fresh non-private entry to be cloned again on `<project>_<branch>`.
- **T2. `local_only_commit_count`** (`git_repo/git_runner.py`) also counts as published a commit that a **remote's**
  tag holds. A local tag that was never pushed must not count: this function is the guard of `CloneGuard` and
  `commits_force_pull_would_drop`, which stop the tool from deleting work that exists nowhere else. Fixing T2
  without T1 would let the re-aim replace the pinned version, so they ship together.
- **T3. `resolve_propagated_ref`** (`git_repo/git_branch.py`) keeps an entry's declared tag when the tree checks out a
  branch, private or not. `status` reports an entry that is off its declared tag (the `git fetch` case of the short
  ticket).
- **T4. `RunningInstall._record`** (`orchestre/running_install.py`) compares commits, not branch names, when the
  target is a tag. A tool checked out on its tag is `READY`. One checked out on another version is still reported.
- **T5.** Remove PinToolVersion's refusal (`EntryTag`, `tree/entry_tag.py`). It also closes an edge PinToolVersion's orchestrator found: a `.cgs` the tool writes from a tree whose dependency is on a tag (`cgs_format` writes `tag` for a tag target, and `memory reboot` exports one into the memory) is refused when read back. Until then, such an export is not a valid input. Remove PinToolVersion's refusal and update the user guide: a `tag` on an entry is a fixed, detached pin, and
  work starts from it with `branch create` then `checkout`.

- **T6. A `.gts` that does not refer to a branch for a tagged dependency.** For an entry whose target is a tag, the State
  records the tag and the commit, and no branch: no `default_branch`, `fallback_branch` or derived name is written for it,
  and `status` measures it against its tag and commit only. `bootstrap`/`initialise` from that `.gts`, `checkout <branch>`,
  `branch create`, `merge`, `push` and the drift guard of 9.1.0 leave it at its commit and never derive a branch for it (they
  skip it as they skip a detached release load). This is what makes HTBS's tree hold its CaWaQS libraries: each is pinned by a
  tag, and nothing asks for `4X` or `cawaqs_4X` in them. Whether the `.gts` schema moves (`1.3`) is the orchestrator's to
  decide, from the shape; a `1.2` snapshot keeps loading. **T6 covers tagged entries only** (TD4): a repository on a
  branch, private/distant included, keeps today's rule.

  **A nested project's tag is inherited** (TD5): HTBS types `tag = "cawaqs-4.4.0"` once, on the `cawaqs` entry, and every
  repository `cawaqs.cgs` declares is pinned to the same tag, recorded and skipped as above. A library that does not hold
  that tag is refused by name before anything is cloned, naming the repository and the tag. An entry of the nested `.cgs`
  that types its own `tag` keeps it.

## 2. Acceptance

One integration test per failing row of the short ticket's trials, now passing: `bootstrap` with a non-private
tagged entry; `checkout` to a new branch and back; the pin kept after a `git fetch`; a second `initialise`; nested
`initialise` with the tool on its tag. A commit held only by a local, unpushed tag is still refused before a
clone deletes it. A tag typed on a nested project's entry pins every repository its `.cgs` declares
(TD5), and a declared repository that lacks the tag is refused by name before anything is cloned. HTBS's real `htbs-dev-beta.cgs`, with the CaWaQS libraries
pinned by the tag `cawaqs-4.4.0` (TD3), bootstraps `READY`, and `branch create <new> --private`, `checkout <new>` and `checkout HT-BETA` all
end `READY` with every library at its tagged commit (the run of HtbsReady §1.4, now passing). The written `.gts` names no
branch for those libraries. Lint, test, `status` with `errors=0`.

## 3. Risks

- `git_runner.py` is at 1988 lines with four classes. Past 2000 it must become a directory (AdditionalSpecs,
  *Module shape*). Plan the split if T2 crosses it.
- T2 needs the remote's tags, which may cost a fetch or an `ls-remote`.

## 4. Lanes

| Lane | Steps | Owns (alone) |
|---|---|---|
| **PUBLISHED** | T2, then T1 (they ship together) | `git_repo/git_runner.py` (`local_only_commit_count`), `orchestre/installer.py` (`_reaim_parents`), their tests |
| **CHECKOUT** | T3 | `git_repo/git_branch.py` (`resolve_propagated_ref`), `tree/git_tree_branch.py`, their tests |
| **RUNNING** | T4 | `orchestre/running_install.py`, its tests |
| **STATE** | T6, the inherited tag | `tree/discovery.py` (the nested `.cgs` resolution), `tree/gts_document.py`, `tree/registry.py`, `tree/snapshot_schema.py`, the operations that skip a tagged entry (`tree/operations/branch.py`, `merge.py`, `push.py`, `tree/branch_drift.py`), their tests |
| **LIFT** | T5, last | `tree/entry_tag.py`, the tests of the refusal |

**Shared interfaces**, frozen by the orchestrator in AdditionalSpecs before any lane starts: what "an entry whose target is a
tag" is, an inherited tag included (TD5), (one predicate, in `git_branch.py`, which CHECKOUT owns and STATE and PUBLISHED call), and the `.gts` fields of a tagged
entry (STATE's, which CHECKOUT and RUNNING read). **Waves:** W0 the orchestrator freezes both; W1 PUBLISHED, CHECKOUT,
RUNNING and STATE in parallel; W2 LIFT on the merged W1; then the lead writes the user guide and the specs. The one file two
lanes would both want is `git_branch.py`, which is why the predicate is frozen first and owned by CHECKOUT.

## 5. Decisions for the owner

Answered by the owner, 2026-12-03 (TD1, TD2) and 2026-12-04 (TD3 to TD5):

| # | Question | Answer |
|---|---|---|
| TD1 | The release level | **MINOR by a third owner exception** (given for the fix of HtbsReady §1.4, which this ticket now is), written in `CHANGELOG.md` and `Versioning.md` like 9.1.0 and 9.2.0 |
| TD2 | Which branch | **`HT-BETA`**, pile 1, before HtbsReady |
| TD3 | Which tags pin the CaWaQS libraries | **`cawaqs-4.4.0`** (owner, 2026-12-04): HTBS's `.cgs` types `tag = "cawaqs-4.4.0"` once, on the `cawaqs` entry (TD5). Named by the owner as CaWaQS's existing release tag, so no dependency ticket asks CaWaQS to create it |
| TD4 | What T6 covers | **Tagged entries only, for now** (owner, 2026-12-04): a repository on a branch keeps today's rule. Later, a pin by MerkleRoot, the hash of a `.gts` State, a clear snapshot (not this ticket) |
| TD5 | How the libraries get the tag | **Once, inherited** (owner, 2026-12-04): typed on the `cawaqs` entry, applied to every repository `cawaqs.cgs` declares; a library without it is refused by name. Later, a MerkleRoot pin for the project and repository by repository (not this ticket) |

Nothing is open.

## 6. Former decisions (2026-12-02)

- **TD1. Is T3 a change to the branch-naming contract** (a MAJOR release, announced in `CHANGELOG.md`)? For ORX,
  because it changes which ref a repository lands on after `checkout`. Recommended: yes, a MAJOR release.
- **TD2. Which branch does this land on**, `HT-BETA` or `CGS-ALPHA`? Recommended: `HT-BETA`, where the refusal it
  lifts lives, until `HT-BETA` is merged into `CGS-ALPHA` (HtbsReady O1).
