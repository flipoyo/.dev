# TagPin — a `tag` on a `.cgs` entry installs, survives `checkout`, and is adopted when it runs the install

*Created: 2026-12-02*

*Branch: HT-BETA*

> **From the owner, ORX, 2026-12-02** (short ticket
> [pin-tool-version](../archive/.closedUserTicket/20261202_pin-tool-version.md), its option D). ORX placed this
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

**What you need to do with it.** Answer §4. T2 first, because it is the guard that keeps unpublished work from
being deleted. T1, T3 and T4 in any order after it, then T5.

```mermaid
graph LR
    P["PinToolVersion<br/>(refuses tag on an entry)"] --> T["TagPin<br/>YOU ARE HERE"]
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

## 2. Acceptance

One integration test per failing row of the short ticket's trials, now passing: `bootstrap` with a non-private
tagged entry; `checkout` to a new branch and back; the pin kept after a `git fetch`; a second `initialise`; nested
`initialise` with the tool on its tag. A commit held only by a local, unpushed tag is still refused before a
clone deletes it. Lint, test, `status` with `errors=0`.

## 3. Risks

- `git_runner.py` is at 1988 lines with four classes. Past 2000 it must become a directory (AdditionalSpecs,
  *Module shape*). Plan the split if T2 crosses it.
- T2 needs the remote's tags, which may cost a fetch or an `ls-remote`.

## 4. Decisions for the owner

- **TD1. Is T3 a change to the branch-naming contract** (a MAJOR release, announced in `CHANGELOG.md`)? For ORX,
  because it changes which ref a repository lands on after `checkout`. Recommended: yes, a MAJOR release.
- **TD2. Which branch does this land on**, `HT-BETA` or `CGS-ALPHA`? Recommended: `HT-BETA`, where the refusal it
  lifts lives, until `HT-BETA` is merged into `CGS-ALPHA` (HtbsReady O1).
