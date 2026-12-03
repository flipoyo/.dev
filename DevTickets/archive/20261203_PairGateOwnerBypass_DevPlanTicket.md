# PairGateOwnerBypass — the owner can commit past the pair gate, the gate says why, `merge --into` reaches the private repositories, `push --all` cannot report a push it did not make, and a tree whose branches drifted is seen, refused and taken back

*Created: 2026-12-02*

*Branch: HT-BETA*

> **Implemented — 2026-12-03 (`cgitsync-9.1.0`), by a worker per lane (GATE, MERGE, PUSH, DRIFT, ADOPT, RECORDS, then WIRE) and a launched
> orchestrator; D1 to D10 were answered before the first edit.** The release is **MINOR, by the owner's exception** to the
> rule that a snapshot an older tool refuses is MAJOR: 9.0.2 had only just started. HTBS pins `HT-BETA-v9.0.2` and must not
> mix the two versions on one Operating Space. The owner refused every ceiling raise the lanes asked for, so each lane
> tightened its modules back to their baselines (new modules `gate_finding`, `merge_left_behind`, `snapshot_schema`,
> `branch_drift`, `push_outcome`, `branch_adopt`, `pending_self_history`); the owner approved only two rows after WIRE,
> `orchestre/client.py` and `orchestre/tree_commands.py`. **Left for a follow-up** (short ticket
> memory-branch-drift): the guard also checks `.memory` and `.self-history`, and `memory branch` does not rewrite the
> snapshot, so a push right after it can see the memory as drifted. Gate G8 is reached.

> **Ticket update — 2026-12-02, ORX** (short ticket
> [TreeBranchDrift](.closedUserTicket/20261202_TreeBranchDrift.md), from the same CaWaQS hand merge). Its
> four proposals join this plan as P5 to P8, with the owner's answers D7 to D10. The cause P4 was to look for is
> found in the code: `push` pushes the branch the snapshot records, not the one checked out
> (`tree/operations/push.py`, `_branch_to_push`), so after a hand checkout to `main` each repository pushed its unchanged
> `cawaqs_4X` line and was counted as pushed. P7 refuses that case; P4 keeps the true count and the log. P5 changes
> the `.gts` (D7), so the release is likely MAJOR.

> **From the owner, ORX, 2026-12-02** (short ticket
> [PairGateOwnerBypass](.closedUserTicket/20261202_PairGateOwnerBypass.md), seen in CaWaQS with cgitsync
> 9.0.2 while closing its `4X` line into `main`). All four proposals are in this plan, held by DEV2, placed before
> [HtbsReady](../openTickets/HT-BETA_1-6_ORX_HtbsReady_DevPlanTicket.md), which now waits for it (gate G8 of the
> [HTBS roadmap](../Roadmap/HTBS_Roadmap.md)).

## Abstract — read this first

**The one-line version.** Eight fixes found by one hand merge. The pair gate: an owner-only flag that lets
`cgitsync commit` pass it (P1), and a refusal that says why a record did not count (P2). The merge: `merge --into`
names the private/local repositories it leaves behind, and takes a side in a conflict (P3). The push: a count and a
log that are true (P4). The branches: a node checked out on another branch than its snapshot records is no longer
`[ALIGNED]` (P5), `cgitsync branch adopt` takes the live branches back (P6), every write command refuses a drifted
tree (P7), and a pending self-history record is folded or named, never silently left behind (P8).

**What this document is.** The eight steps, their acceptance, the lanes the work is cut into, and the owner's
answered decisions.

**Why it exists.** CaWaQS closed its `4X` line by hand, with plain `git checkout` and `git merge` in every
repository. Git stayed healthy, and cgitsync went wrong everywhere:

- the pair gate refused every `cgitsync commit`, and its refusal said "Launch the orchestrator", which had just run;
- `merge --into main` left the four private/local repositories on their old line;
- `push --all` ended `status: ok`, `pushed: 7`, while only the memory was pushed;
- `status` showed all 28 nodes `[ALIGNED]` on branches none of them was on;
- the only way out was a new Operating Space, and the pair-rule record of the ticket survived only because it was
  copied by hand.

HtbsReady runs `cgitsync push` and reads `status`: neither may lie.

**Who it is for.** DEV2, who implements it; the orchestrator, who freezes the lane interfaces and quotes the work;
ORX, who answered D1, D2 (the pair rule) and D7 (a stored format).

**What you need to do with it.** §5 is answered (owner, 2026-12-02). Follow §4: the orchestrator freezes F1 to F6,
six lanes run in parallel, the wiring lane comes last.

```mermaid
graph LR
    S1["short ticket<br/>PairGateOwnerBypass"] --> T["PairGateOwnerBypass<br/>YOU ARE HERE"]
    S2["short ticket<br/>TreeBranchDrift"] --> T
    T --> G["GATE<br/>P1 core, P2"]
    T --> M["MERGE<br/>P3"]
    T --> P["PUSH<br/>P4"]
    T --> D["DRIFT<br/>P5, P7 core"]
    T --> A["ADOPT<br/>P6"]
    T --> R["RECORDS<br/>P8"]
    G --> W["WIRE<br/>CLI, client, tree_commands"]
    M --> W
    P --> W
    D --> W
    A --> W
    R --> W
    W --> H["HtbsReady (ORX), gate G8"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class T here;
```

---

## 1. Steps

### P1. An owner bypass for the pair gate

- `cgitsync commit` gains `--owner-override "<reason>"` (D1). It skips the pair gate (`TicketGate.require`, called
  from `TreeCommands.commit`) and nothing else: the commit-message policy, the ledger staging, the drift refusal (P7)
  and the one-message-everywhere rule still apply.
- An empty reason is refused. The run prints one line saying the gate was skipped and why, and the reason is kept in
  the run log and the ledger event of the commit, never in the commit message (D1).
- Nothing an agent runs by default sets it. A digest line says an agent never passes it, and the gate's refusal never
  suggests it (D2).

### P2. Say why a record does not count

- `TicketGate.require`'s refusal names, for each ticket, a record that names the ticket but fails the role test, and
  which test: orchestrator role not `Orchestration`, or worker role equal to orchestrator role. Only when no record
  names the ticket does it say "Launch the orchestrator".
- `cgitsync self-history add` refuses a record whose worker role equals its orchestrator role (D3), naming the gate
  that would not count it.

### P3. Private/local repositories in `merge --into`, and a side for conflicts

- `merge <b> --into <t>` plans only the project's repositories, so `.dev`, `.localSpec`, `.memory` and
  `.omniscience` stayed on `<project>_<b>`. `merge --into` already takes `--private` and `--all`, as `commit` does
  (`_add_scope_arguments`, `TreeCommands.merge_into`); the report did not use them. The plan proves them with a test
  (each private/local repository merges its own `<b>` line into its own `<t>` line, both resolved by
  `GitTreeBranches.target`), fixes them if the test fails, and makes the plain form name them (D4).
- `merge` and `merge --into` gain `--strategy-option ours|theirs` (D5), passed to `git merge -X`. The plan and the dry
  run say it, per repository.

### P4. `push --all` reports what it pushed

- **The cause is found.** `PushOperation` pushes `repo.resolved_ref_name`, the branch the snapshot records, when it
  is a branch (`tree/operations/push.py`, the docstring "the recorded ref wins"). After a hand checkout, that is the
  old line, already on its remote: nothing moves, and the repository counts as pushed. P7 refuses the drifted tree
  before any push; P4 makes the report true in every other case.
- An integration test reproduces the report: a tree bootstrapped on `4X`, hand `git checkout main` in every
  repository, then `push --all`. Before P7, it shows the false count; after, the refusal.
- Log one event per planned repository: its branch, its remote and its result (`pushed`, `up-to-date`,
  `skipped: <why>`, `failed: <why>`).
- `pushed` counts the repositories whose remote moved. A planned repository that did not push ends the run in error
  (D6).

### P5. Alignment compares the branch, not only the commit

- A node whose checked-out branch is not the branch its snapshot records gets a state of its own,
  `SyncState.BRANCH_DRIFT`, shown by `status` as `[BRANCH-DRIFT] br=<recorded>, checked out <live>`, and **written
  in the `.gts`** (D7). A detached HEAD where a branch is recorded is a drift too.
- The tree is not `READY` while one node drifts.
- The `.gts` schema goes from `1.1` to `1.2`. A `1.1` snapshot is read as before. An older cgitsync reading a `1.2`
  snapshot with a drifted node refuses it by name (today `tree/registry.py` raises on an unknown state), so the
  version check of the snapshot must name the version it needs, never a bare `ValueError`.

### P6. `cgitsync branch adopt`: take the live branches back

- `cgitsync branch adopt` reads the branch checked out in each repository, and prints node by node what would change
  (recorded, live, commit). It changes nothing.
- `cgitsync branch adopt --apply` writes it (D8): a new `.gts` whose nodes record their live branch, and a ledger
  entry saying the snapshot was taken from the working tree, not from a `.cgs`.
- A drift it cannot explain is reported and not taken: a detached HEAD, or a branch absent from the remote. The run
  then ends in error naming them, and the others are still taken only with `--apply`.
- It never runs `git checkout`, `git merge` or `git push`: it moves the snapshot to the working tree, never the
  reverse. Moving the working tree is `checkout`.

### P7. Every write command refuses a drifted tree

- `commit`, `push`, `merge` (and `merge --into`), `tag` and `release freeze` check the live branches against the
  snapshot before acting, and refuse (D9), touching nothing, with a message naming each drifted node (recorded and
  checked out) and `cgitsync branch adopt`. `add` and `status` still run.
- The check is one function, in one module, called by every command it guards. No command reads the drift on its
  own.

### P8. Pending self-history records are folded, or named

- `push` folds pending records (`.cgitsync/.self-history/`) into the memory's `.self-history` repository when the
  `.cgs` declares one (D10), then pushes it with the memory.
- When none is declared, `push` and `status` print one line: how many records exist only in this Operating Space, and
  how to declare `.self-history`. Nothing is created that the `.cgs` did not declare.

## 2. Acceptance

- **P1.** A tree with an archived ticket and no record commits with `--owner-override "hand merge"`, prints the skip
  line, keeps the reason in the log and the ledger; without the flag, the refusal is unchanged; an empty reason is
  refused; the commit-message policy still refuses a bad message under the flag.
- **P2.** A record with worker and orchestrator both `Orchestration` gives a refusal naming that record and the role
  test; no record gives today's text; `self-history add` with equal roles writes nothing and says why.
- **P3.** On a test tree with private/local repositories on `<project>_<b>`, `merge <b> --into main --all` leaves
  `status` with no split, and so does the plain form followed by `--private`. The plain form and its dry run print
  the D4 line. A conflicting file merges with `--strategy-option theirs`, and the plan says so.
- **P4.** The reproduction of §1 P4 is an integration test. A repository whose push is refused ends the run in error,
  naming it. The log has one event per planned repository.
- **P5.** After a hand `git checkout` in one repository, `status` shows `[BRANCH-DRIFT]` on that node alone, the tree
  is not `READY`, and the written `.gts` holds the state. A `1.1` snapshot from 9.0.2 still loads.
- **P6.** `branch adopt` changes no file. `branch adopt --apply` writes a `.gts` on which `status` shows every node
  `[ALIGNED]` again, and a ledger entry; a detached node is reported and not taken.
- **P7.** Each of `commit`, `push`, `merge`, `tag` and `release freeze` on a drifted tree refuses and touches no
  repository; after `branch adopt --apply`, each runs.
- **P8.** With `.self-history` declared, a pending record is folded and pushed by `push`; without it, `push` and
  `status` print the count line.
- `pixi run lint`, `pixi run test`, `cgitsync status` with `errors=0`; user guide and API docs updated for every new
  flag, the new command and the new state (step 7 of the eight); a digest line for P1.

## 3. Risks

- **P5 is a stored-format change.** A `1.2` `.gts` cannot be read by 9.0.2. HTBS pins `HT-BETA-v9.0.2`; it must not
  mix the two versions on one Operating Space. The orchestrator decides the level; a snapshot an older tool refuses
  is the case Versioning calls MAJOR. `CHANGELOG.md` announces it.
- `git_repo/git_runner.py` is at 1988 lines. P3 adds `-X` to `merge`; past 2000 lines it must become a directory
  (AdditionalSpecs, *Module shape*). Keep the change to the signature and one argument.
- `cli/expert.py` (2530 lines), `orchestre/tree_commands.py` (1209) and `orchestre/client.py` (1675) have ceiling
  baselines, and WIRE adds a flag, a command and four calls of the drift check. A raise is asked of the owner, as
  always.
- P7 adds a Git read per repository to every write command (the checked-out branch). On a tree of 30 repositories
  that is 30 `git symbolic-ref` calls; the check must reuse a read the command already makes when there is one.
- P1 weakens the pair rule by design. It turns "impossible without a plain `git commit`" into "possible, named and
  kept". The digest line and D2 keep agents off it; nothing in the tool can prove who typed it.

## 4. Lanes

Three files are needed by almost every proposal: `cli/expert.py` (the flags and `branch adopt`),
`orchestre/client.py` (the API that mirrors the CLI) and `orchestre/tree_commands.py` (the commands). One lane,
WIRE, owns all three and runs last. The other lanes own the ring-1 modules and code against the frozen interfaces.

| Lane | Proposals | Owns (alone) |
|---|---|---|
| **GATE** | P1's gate side, P2 | `tree/ticket_gate.py`, `tree/memory/self_history.py`, their unit tests |
| **MERGE** | P3 | `tree/operations/merge.py`, `tree/operations/merge_target.py`, `git_repo/git_runner.py` (`merge` only), their tests |
| **PUSH** | P4 | `tree/operations/push.py`, the P4 integration test |
| **DRIFT** | P5, P7's check | `git_repo/git_repo.py` (`SyncState`), `tree/registry.py`, `tree/gts_document.py`, the new `tree/branch_drift.py`, `tree/git_tree.py`, `status_render.py`, `orchestre/reporting.py`, their tests |
| **ADOPT** | P6 | the new `tree/operations/branch_adopt.py`, its tests |
| **RECORDS** | P8 | `orchestre/memory_commands.py`, `tree/memory/pending.py`, their tests |
| **WIRE** | P1, and the wiring of P2 to P8 | `cli/expert.py`, `cli/help_text.py`, `orchestre/client.py`, `orchestre/tree_commands.py`, `orchestre/release_commands.py`, `CHANGELOG.md`, `scripts/ceiling_baseline.json` |

**The interfaces two lanes share**, frozen by the orchestrator in AdditionalSpecs before any lane starts:

- **F1 (GATE to WIRE).** `TicketGate.require(paths)` keeps its signature; WIRE skips the call under the override and
  prints the line. The P2 text is GATE's alone. The self-history refusal is raised from `SelfHistoryRecord`, so the
  `self-history add` command needs no change in WIRE.
- **F2 (MERGE to WIRE).** The keywords WIRE passes to the merge plan and run: the existing `private` and
  `all_writable` scopes and `strategy_option: Literal["ours", "theirs"] | None = None`, and the D4 line the plan
  returns when private/local repositories stay behind.
- **F3 (PUSH to WIRE).** `push.py` returns one outcome per planned repository with its branch, remote and result (§1
  P4), and `acted` true only when the remote moved. WIRE logs one `push_repo` event per outcome, computes `pushed`
  from it, and ends the run in error when one did not push (D6).
- **F4 (DRIFT to ADOPT, WIRE and RECORDS' status line).** `SyncState.BRANCH_DRIFT`; `BranchDrift.nodes(tree,
  git_runner) -> list[Drift]`, each `Drift` with the repository, the recorded branch, the live branch (or `None` when
  detached) and whether the live branch exists on the remote; `BranchDrift.refuse(drifts, command) -> None`, which
  raises the P7 message. WIRE calls `refuse` in `commit`, `push`, `merge`, `merge --into`, `tag` and
  `release freeze`, before anything else touches a repository.
- **F5 (ADOPT to WIRE).** `BranchAdopt.plan(tree, git_runner) -> AdoptPlan`, with the drifts it takes and those it
  refuses and why; `AdoptPlan.apply(tree)` sets each taken node's recorded branch to its live one. WIRE prints the
  plan, writes the `.gts` and the ledger event `branch_adopt` (source `working-tree`) under `--apply`.
- **F6 (RECORDS to WIRE and DRIFT).** `PendingSelfHistory(cgitsync_dir)`: `count() -> int`, `declared() -> bool`,
  `fold() -> int` (the records folded). WIRE calls `fold` in `push` before the memory is pushed; DRIFT's `status`
  prints the count line from `count` and `declared`.

**The waves.**

1. **W0, the orchestrator.** Freezes F1 to F6 in AdditionalSpecs. No code.
2. **W1, GATE, MERGE, PUSH, DRIFT, ADOPT and RECORDS in parallel**, each in its own worktree. ADOPT codes against
   F4's stub, RECORDS and DRIFT against F6's. Gate: the orchestrator quotes each lane; the lead merges a lane only
   once it has passed.
3. **W2, WIRE**, on the merged W1. Gate: the orchestrator quotes the lane, then the merged whole, and makes the release
   call once.
4. **After the merge, the lead** writes what a worktree cannot reach: the user guide and API docs (`docs/`), the
   digest line and AdditionalSpecs (`.agent/.local/.localSpec`), the archive of this ticket and the roadmap (`.dev`).

## 5. Decisions for the owner — answered by the owner, 2026-12-02

| # | Question | Answer |
|---|---|---|
| D1 | The flag, and where its reason is kept | `--owner-override "<reason>"`. The reason is kept in the run log and the ledger event of the commit, and printed; it is **never** added to the commit message, which stays the same three lines in every repository |
| D2 | Does the gate's refusal mention the flag? | **No.** The refusal keeps telling an agent to launch the orchestrator; the owner finds the flag in the user guide. A digest line says an agent never passes it |
| D3 | `self-history add` with equal worker and orchestrator roles | **Refuse**, nothing written, naming the gate that would not count the record |
| D4 | The private/local repositories in `merge --into` | **Keep the existing `--private` and `--all`**, as `commit` has them, and keep the plain form's meaning. When the plain form leaves private/local repositories on the source line, it and its dry run print one line naming them and the command that finishes them (`... --into <t> --private`, or `--all` next time). No change of behaviour |
| D5 | `--strategy-option` | **One value per run** (`ours` or `theirs`, passed to `git merge -X`) on `merge` and `merge --into`, shown per repository in the plan and the dry run. `merge --resolve` stays for files one side does not fit |
| D6 | A planned repository that did not push | **An error**: the run pushes every other repository, then ends `status: error` with exit 1, naming each one not pushed and why. `pushed` counts only repositories whose remote moved |
| D7 | Where the drift state lives (P5) | **Also written in the `.gts`**, as `SyncState.BRANCH_DRIFT`, schema `1.2`: a stored-format change (roadmap §6 rule 6, ORX), which an older cgitsync cannot read |
| D8 | The form of the take-back command (P6) | **`cgitsync branch adopt`** shows the plan and changes nothing; **`--apply`** writes the `.gts` and the ledger entry. No prompt |
| D9 | Write commands on a drifted tree (P7) | **Refuse every write**: `commit`, `push`, `merge`, `tag`, `release freeze`, naming each drifted node and `cgitsync branch adopt`. `add` and `status` still run |
| D10 | Pending self-history records (P8) | **Fold if declared, else name them**: `push` folds into a declared `.self-history`; without one, `push` and `status` print how many records exist only here and how to declare it |
