# ParentScaleBranch — a subtree the tree only reads is named by the project that writes it

*Created: 2026-12-09*

*Branch: HT-BETA*

> **From the owner, 2026-12-09** (short ticket branch-resolution-scale): answer whether a light approach reconciles derived
> branches with pins, and place it after FinalHTBSReady as an option. Pile 2, on no roadmap. The answers given when it was
> written are in §5.1.

## Abstract — read this first

**The one-line version.** A `<project>_` prefix exists to keep two writers off one branch. A repository the tree cannot write
has one writer, its own project. So the tree reads it on the branch that project's own install gives (`cawaqs_4X`), records
it in the `.gts` by commit, and pins it by tag once that project releases. One rule, on the writability axis that already
exists, reconciles the derived branches and the pins. No mount categories are needed.

**What this document is.** The plan of an option placed after FinalHTBSReady. It covers the problem and the code that causes
it, the rule that answers it, what the rule gives each kind of mount, the work, its decisions, its acceptance and its lanes.

**Why it exists.** The owner named two strategies on 2026-12-09:

- **A. Mount categories.** A kind for each mount (agentic, data, computo), crossed with public, private/local and
  private/distant. It keeps CaWaQS's hand-compiled branch lines, but costs a lot of development and a MAJOR release.
- **B. Pin only.** HTBS pins `cawaqs` by tag and MerkleRoot, and discovery follows a `.gts`. This is light, and it is what
  FinalHTBSReady already expects.

The owner asked for a light way to reconcile the two. This ticket is that answer.

**What you will find.** §1 the problem. §2 the rule. §3 what the rule gives each kind of mount, the owner's categories
included. §4 the work. §5 the decisions. §6 the acceptance. §7 the lanes.

**Who it is for.** The owner, who decides when to promote it from pile 2. The worker and the orchestrator who will implement
it.

**What you need to do with it.** Nothing until it is promoted. FinalHTBSReady's path, where HTBS types the tag on `cawaqs`,
does not need it, and this ticket does not change that path: a tag wins outright (§2, point 6).

```mermaid
graph TD
    E["an entry of the tree"] --> T{"a tag typed<br/>or inherited?"}
    T -->|yes| P["pin: detached at the tag,<br/>checked against its release root<br/>(TagPin, MerkleRelease), unchanged"]
    T -->|no| W{"does this tree<br/>write it?"}
    W -->|"yes: the root, a public guest,<br/>a private/local agentic mount"| D["the tree's scale: main, &lt;tree&gt;_D,<br/>&lt;Parent&gt;_&lt;Project&gt;, the twin, unchanged"]
    W -->|"no, declared by the tree itself"| R["private/distant: its declared<br/>default_branch, unchanged"]
    W -->|"no, under a read-only<br/>nested Parent"| S["NEW: the Parent's scale,<br/>the branch the Parent's own install gives<br/>(cawaqs_4X), recorded by commit"]
    S -->|"the Parent tags that commit:<br/>the owner types the tag"| P

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class S here;
```

---

## 1. The problem, and the code that causes it

**What HTBS's tree gives today.** HTBS declares `cawaqs` with `private = true` (read-only, so private/distant) and
`default_branch = "4X"`, and reads its nested `.config/cawaqs.cgs`. Privacy propagates (`propagate_privacy`,
`tree/git_tree.py`): a parent defines its leaves, so the 18 libraries become private/distant too. `resolve_propagated_ref`
(`git_repo/git_branch.py`) then keeps each library on its declared `default_branch`, the bare `4X` passed down. The libraries
never had a `4X`, so the fallback chain lands them on `main` (HtbsReady §1.4, 2026-12-03). In CaWaQS's own tree the same
libraries are guests, on `cawaqs_4X`.

**Why the tool does not see `cawaqs` as a Parent.** `MountGuard.is_parent` (`tree/mount_guard.py`) leaves out every private
entry. `MountGuard.owner` gives a private parent's own Parent, which for `cawaqs` is `None`. So the libraries count as
declared by HTBS itself.

**Why the tree's prefix is wrong here and right elsewhere.** Had `cawaqs` been public, the guest rule would give
`HydrologicalTwinBetaSeries_4X`, the tree's prefix (the owner's "predated by the project name"). That is right for a line HTBS
writes. It is wrong for a line CaWaQS compiles by hand, which HTBS only reads. The same prefix is what keeps the agentic mounts
apart: `.memory` on `<Project>` or `ComplexGitSync_<Project>` (the twin), and a nested Parent's private/local repository on
`<Parent>_<Project>`. Those are written by this tree, so they need it.

**Why neither strategy alone is enough.**

- **A** adds a key to every entry, gives a rule for each of nine cells, and is MAJOR. Most of those cells already have a
  rule; only one is wrong.
- **B** is done for HTBS (FinalHTBSReady, item 1). But it stops following a line CaWaQS compiles by hand: every move of
  `cawaqs_4X` then needs a new tag in CaWaQS and an edit to HTBS's `.cgs`.
- **The rule already says it** (owner, 2026-12-03, kept in HtbsReady §3): CaWaQS's own tree is the reference, and a tree that
  nests `cawaqs` on `4X` must give the branches that CaWaQS's own install gives. Today it does not, unless it pins.

## 2. The rule

**What this tree writes is named at the tree's scale. What it only reads is named at its writer's scale.** The axis is
writability, which `propagate_privacy` already computes. No new category is needed.

1. **A scale Parent** is a repository that meets all of these:
   - it is not the root;
   - it holds a nested `.cgs` that discovery read in its own directory, whose project is not the tree's;
   - this tree does not write it (`effective_private` and not `effective_writable`);
   - no tag pins it.

   This is `MountGuard.is_parent` with the private exclusion lifted, and only for a repository the tree reads and does not
   write.
2. **Its subtree is resolved as the Parent's own nested install would resolve it.** This covers every repository the Parent's
   spec declares, and the specs nested below it, unless a tag pins the repository. `resolve_propagated_ref` is called with:
   - the Parent's project name;
   - the Parent's branch (its declared `default_branch`, `4X`) as the tree's branch;
   - the Parent as the root;
   - the privacy the Parent's own spec declares (`private`, `writable`), read before this tree's propagation.

   For `cawaqs` on `4X`, this gives:

   | Repository | Branch |
   |---|---|
   | the libraries | `cawaqs_4X` (guest rule) |
   | CaWaQS's own private/local agentic mounts | `cawaqs_4X` (`private_local_branch("cawaqs", "4X")`) |
   | `cawaqs` itself | `4X`, its declared default |

   The nearest scale Parent wins, so a scale Parent inside another one resolves its own subtree.
3. **What it resolves stays read-only here.** Propagation still caps writability. Nothing moves or writes such an entry:
   `branch create`, `checkout`, `merge`, `push` and `commit` all leave it alone. No `missing_branches` block offers
   `branch create` for it. A branch it lacks at the Parent's scale falls back by the existing chain. The fallback is
   reported, with the Parent's own command, to run in the Parent's tree.
4. **It is recorded by commit.** The `.gts` records the entry's commit and the Parent's project (`scale_project`). So
   `bootstrap <.gts>`, `release freeze` and `release load` restore and verify it by commit, never by a branch re-derived at
   this tree's scale. The `.gts` reads at the Parent's scale: the branch name is where discovery looks, and the commit is the
   truth (the owner's ".gts philosophy").
5. **It can be frozen into a pin.** When a tag of the Parent's root peels to the commit the tree follows, `status` and the
   install report say so. They give the one line to type, `tag = "<tag>"` on the Parent's entry. That turns the follow into
   TagPin's pin and, when the tag carries a release root, into MerkleRelease's verified pin. Nothing is typed for the owner.
6. **A tag wins outright**, as today (TagPin F1). A pinned Parent is never a scale Parent. FinalHTBSReady's path is
   unchanged.

**What this changes in the branch-naming contract.** Digest line "The base is always the tree's project, never the Parent's"
becomes "for what the tree writes; what it only reads under a nested Parent is named at that Parent's scale". This is a change
to the branch-naming rule. The owner releases it as **MINOR by a fifth owner exception**, because 9.x is very transient
(§5.1). `CHANGELOG.md` announces it as a branch-naming change.

## 3. What the rule gives each kind of mount — the owner's categories

| Mount (owner's kind) | Written by this tree? | Branch | Changed? |
|---|---|---|---|
| Agentic, private/local (`.claude`, `.localSpec`, `.dev`, `.memory`, `.self-history`) | yes | `<Project>[_X]`, the twin `ComplexGitSync_<Project>`, `<Parent>_<Project>` | no: the twin's memory is kept |
| Agentic, private/distant, declared by the tree (`dev-sync`, `ticket`, `documentation`) | no | its declared `default_branch` (`main`) | no |
| Computo: the root, and a public library the tree writes | yes | the root on `X`; a guest on `main` or `<tree>_D` | no |
| Computo or agentic, under a read-only nested Parent (`cawaqs` private/distant in HTBS: its libraries, its own agentic mounts) | no | **the Parent's scale**: what `initialise` in the Parent gives (`cawaqs_4X`) | **yes**: the one cell that was wrong |
| Anything a tag pins (typed or inherited) | no | detached at the tag, verified against its release root | no |
| Data (DVC) | — | the data's address is not a branch; its Git repository follows the rows above | no |

The owner's three kinds are answered by writability alone: agentic mounts are the private/local case, computo is the library
case, and data lives outside branches. That is why no new key is needed, and why this is lighter than strategy A.

## 4. The work

- **P1. The rule.**
  - `ParentScale` (`tree/parent_scale.py`, new) finds an entry's nearest scale Parent and resolves the entry at its scale,
    through `resolve_propagated_ref`, with no second derivation.
  - `GitTreeBranches.target` asks it after the tag check and before every other rule. `declare_targets` sets
    `scale_project`.
  - `BranchSource.PARENT_SCALE` names the source.
- **P2. The record.**
  - `WorkingRepo.scale_project` is written to `[[repo_state]]` by `RegistryTranslator` and read back by the loader. Like
    `pinned_tag`, it is not hashed (`GtsDocument.repo_leaf` is unchanged), so no State hash moves.
  - The schema moves to `1.5`, refused by name by a `1.4` build (PD1).
- **P3. The report.**
  - The install's end block and `status` name each followed line once, by Parent: "read at `cawaqs`'s scale".
  - `missing_branches` and its `branch create` line skip such entries.
  - The freeze hint names a Parent tag that peels to the followed commit.
  - It reads through the existing `GitRunner` queries, with no new `GitRunner` method (`git_runner.py` is near its 2000-line
    rule).
- **P4. The documents** (the lead, after the merge):
  - the user guide's "The branch-naming contract" gains the read-only Parent row;
  - `AdditionalSpecs.md` gains *Parent scale (ParentScaleBranch)*, the frozen interfaces of §7;
  - `digest.md` line 167 is rewritten and a line is added for §2's points 3 to 5;
  - `CHANGELOG.md`, and the PDFs.

## 5. Decisions for the owner

### 5.1 Answered when the plan was written (2026-12-09)

- **W1. Position.** Pile 2, rank 2-13, after FinalHTBSReady, on no roadmap and with no role.
- **W2. Design.** The Parent-scale follow, frozen into a pin later. Mount categories are not built.
- **W3. Reach and release.** The rule applies by default to every read-only nested Parent, with no opt-in key. It is released
  as MINOR by the owner's exception ("flag MINOR as 9.x is very transient"), although it changes the branch-naming contract.

### 5.2 To ask before the first edit

- **PD1. Is the record a new `.gts` field?**
  - (a) `scale_project`, not hashed, with schema `1.5` refused by name by an older build. **Recommended**: a 9.5.x build
    reading the entry would otherwise re-derive the bare `4X` and re-aim it silently, the same loss that moved the schema to
    `1.3`.
  - (b) No field: re-derive from the `.cgs` at every load.
- **PD2. What does `pull` do to a followed line?**
  - (a) Fast-forward it to the Parent's tip, read-only. **Recommended**: following is the point.
  - (b) Leave it at the recorded commit until `pull --private`.
- **PD3. How is a followed line frozen into a pin?**
  - (a) The hint, and the owner types the tag. **Recommended**: no new command, no row in Minimalism's map.
  - (b) A new command that writes the tag into the `.cgs`.
- **PD4. A Parent's own memory, read inside the subtree.**
  - (a) The Parent's nested Project branch (`cawaqs` or `cawaqs_4X`), never a twin. **Recommended**: the twin is
    ComplexGitSync's own, and only for a standalone install.
  - (b) Not mounted at all inside another tree.
- **PD5. A library the Parent's line lacks.**
  - (a) The existing fallback chain, reported with the Parent's command. **Recommended**: as the install does today.
  - (b) Refused by name before cloning.
- **PD6. Ceiling raises.** These are measured by the orchestrator at W0 for `git_tree_branch.py`, `mount_guard.py`,
  `registry.py`, `gts_document.py` and `installer.py`, and asked of the owner before the merge. A lane never raises a
  baseline.

## 6. Acceptance

- **The reproduction of HtbsReady §1.4, with no tag.** A fixture tree nests a read-only Parent on `4X` whose libraries hold
  only `<parent>_4X`. `bootstrap` ends `READY` with `errors=0`, and the libraries are on `<parent>_4X`. Then
  `branch create X --private`, `checkout X` and `checkout` back all end `READY`, and the libraries never move.
- **The reference.** The same fixture installed with the Parent as its own root gives the same branch for every repository
  of the subtree (owner, 2026-12-03: CaWaQS's own tree is the reference).
- **Unchanged:**
  - Every existing derivation test passes untouched: guest, private/local, twin, `<Parent>_<Project>`, tag.
  - This project's developer `.cgs` gives the same branch to every repository.
  - A tree with no read-only nested Parent writes the same `.gts`, apart from `schema_version`.
  - No State hash moves.
- **A pin still wins.** The same fixture with a tag on the Parent installs exactly as 9.5.1 does.
- **The record.**
  - A `1.5` `.gts` restores the followed commits through `bootstrap <.gts>`.
  - A `1.4` build refuses it by name.
  - A `1.4` `.gts` loads unchanged.
- **The freeze.** The hint appears when a tag of the Parent peels to the followed commit, and not otherwise.
- **A read-only run on HTBS's file.** The run uses a copy of `htbs-dev-beta.cgs` with no tag (`cawaqs` on
  `default_branch = "4X"`). The libraries are on `cawaqs_4X`, and the `checkout` round trip ends `READY`.
- **The gates.** `pixi run lint`, `pixi run test`, `cgitsync status` with `errors=0`, `pixi run check-tickets` and
  `pixi run check-spectree` all pass.

## 7. Lanes

Three lanes, all in the root repository, and none edits another's file. HTBS and CaWaQS are not lanes. If HTBS later chooses
to follow rather than pin, that is HTBS's own change, written as a dependency ticket in `dependencies/HTBS/`.

| Lane | Owns, alone |
|---|---|
| **RULE** (P1) | `tree/parent_scale.py` (new, `ParentScale`, Ring 2), `tree/mount_guard.py`, `tree/git_tree_branch.py`, `git_repo/git_branch.py` (`BranchSource.PARENT_SCALE` only), `tests/unit/test_parent_scale.py`, `tests/integration/test_parent_scale.py` (the fixture of §6) |
| **RECORD** (P2) | `git_repo/git_repo.py` (the field), `tree/registry.py`, `tree/gts_document.py` (the loader; `repo_leaf` untouched), `tree/snapshot_schema.py`, `tests/unit/test_scale_project_gts.py` |
| **REPORT** (P3) | `orchestre/installer.py`, `orchestre/reporting.py`, `tests/integration/test_parent_scale_report.py` |
| the lead, after the merge | `docs/`, `.agent/` (`AdditionalSpecs.md`, `digest.md`), this ticket, `scripts/ceiling_baseline.json` once the owner has raised it |

**The interfaces two lanes share.** The orchestrator freezes them in `AdditionalSpecs.md` before any lane starts:

- `WorkingRepo.scale_project: str | None = None`. RECORD adds it, RULE sets it in `declare_targets`, REPORT reads it. Until
  the merge, RULE and REPORT use `getattr(entry, "scale_project", None)` in a stub they do not deliver.
- `ParentScale.of(tree, entry) -> ScaleParent | None`, where `ScaleParent` holds `repo_id`, `project` and `branch`. RULE owns
  it, and REPORT calls it for the Parent's command, against a stub.
- `BranchSource.PARENT_SCALE = "parent_scale"`. RULE owns it.
- The `.gts` key `scale_project` and schema `"1.5"` (or no key, by PD1). RECORD owns them.
- The texts of the report line, of the fallback notice and of the freeze hint, written out word for word at W0. REPORT owns
  them.

**Waves and gates.**

- **W0.** The orchestrator freezes the interfaces above and measures the ceilings (PD6). The owner answers PD1 to PD6.
  Gate: the frozen section exists and every PD is answered.
- **W1.** The lead launches RULE, RECORD and REPORT in one message, each with `isolation: "worktree"`. Gate G1: the
  orchestrator passes each lane.
- **W2.** The lead merges each lane that passed, then removes its working copy and branch. The lead then writes P4, and the
  orchestrator quotes the merged whole and runs §6. It makes the release call, MINOR by W3, runs `bump-version`, rebuilds the
  PDFs and writes the record. Gate G2: §6 passes, and `tree_integrity.py` passes in every repository touched.

## 8. Outcome (archived 2026-12-09, cgitsync 9.6.0)

Released as MINOR by the owner's fifth exception. The owner answered PD1 (field `scale_project`, schema 1.5, not hashed), PD2 (a plain
`pull` fast-forwards a followed line), PD3 (hint only), PD4 (the Parent's project branch, never a twin), PD5 (the existing fallback,
reported) and PD6 (the six ceiling raises, `registry.py` at 489 against 487 estimated, the helper needed by ruff's complexity limit).

What differs from the plan:

- **A fourth step in RULE's lane.** The first RULE worker found two gaps outside its files, which the orchestrator ruled belong to RULE:
  `tree/discovery.py` (a nested private scale Parent is recorded on the outer scale) and `tree/operations/branch.py` (`checkout_tree`
  skips a followed entry, so a missing Parent line no longer blocks `checkout`, as PD5 says). The test that asserted the old `4X`
  behaviour in `test_nested_config_dir.py` now asserts `cawaqs_4X`.
- **The loader is in `tree/registry.py`**, not `tree/gts_document.py`, which stays untouched. `tree/git_tree.py` gained `propagated_flags`,
  one extracted function, so the privacy rule is stated once.
- **The integration test of RULE is `test_parent_scale_install.py`**, since two files named `test_parent_scale.py` collide in pytest.
- **Not run:** the read-only run on a copy of HTBS's own `.cgs` of section 6. It needs the owner's file and remotes. The fixture tests
  cover its three claims (no tag, the Parent as its own root, a tag still winning). The owner runs it once, from a clean directory.
- **Working copies.** Three lane worktrees were first created from the wrong repository and two from an old commit. Nothing was written
  there; the lanes were relaunched and each checked its base.
