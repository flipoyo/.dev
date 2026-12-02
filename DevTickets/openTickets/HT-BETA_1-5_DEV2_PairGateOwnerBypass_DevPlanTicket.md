# PairGateOwnerBypass — the owner can commit past the pair gate, the gate says why, `merge --into` reaches the private repositories, and `push --all` cannot report a push it did not make

*Created: 2026-12-02*

*Branch: HT-BETA*

> **From the owner, ORX, 2026-12-02** (short ticket
> [PairGateOwnerBypass](../archive/.closedUserTicket/20261202_PairGateOwnerBypass.md), seen in CaWaQS with cgitsync
> 9.0.2 while closing its `4X` line into `main`). All four proposals are in this plan, held by DEV2, placed before
> [HtbsReady](HT-BETA_1-6_ORX_HtbsReady_DevPlanTicket.md), which now waits for it (gate G8 of the
> [HTBS roadmap](../Roadmap/HTBS_Roadmap.md)).

## Abstract — read this first

**The one-line version.** Four fixes found by one hand merge: an owner-only flag that lets `cgitsync commit` pass the
pair gate (P1), a gate refusal that says why a record did not count (P2), `merge --into` for the private/local
repositories and a side to take in a conflict (P3), and a `push --all` whose count and log are true (P4).

**What this document is.** The four steps, their acceptance, the lanes the work is cut into, and the owner's
decisions.

**Why it exists.** CaWaQS closed its `4X` line by hand. The pair gate then refused every `cgitsync commit`, and the
only way out was a plain `git commit` in each repository, which loses the ledger and the one-message rule. The gate
did not count a record because its worker and orchestrator had the same role, yet its refusal said "Launch the
orchestrator", which had just run. `merge --into main` left the four private/local repositories on their old line.
And `push --all` ended `status: ok`, `pushed: 7`, while only the memory was pushed: a tree that reports a push it did
not make is the defect HtbsReady can least afford, since its checks run `cgitsync push`.

**Who it is for.** DEV2, who implements it; the orchestrator, who freezes the lane interfaces and quotes the work;
ORX, who answers D1 and D2 because they touch the pair rule.

**What you need to do with it.** §5 is answered (owner, 2026-12-02). Follow §4: the orchestrator freezes F1 to F3, three lanes run in
parallel, the wiring lane comes last.

```mermaid
graph LR
    S["short ticket<br/>PairGateOwnerBypass"] --> T["PairGateOwnerBypass<br/>YOU ARE HERE"]
    T --> G["lane GATE<br/>P2 + P1 core"]
    T --> M["lane MERGE<br/>P3"]
    T --> P["lane PUSH<br/>P4"]
    G --> W["lane WIRE<br/>CLI, client, tree_commands"]
    M --> W
    P --> W
    W --> H["HtbsReady (ORX), gate G8"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class T here;
```

---

## 1. Steps

### P1. An owner bypass for the pair gate

- `cgitsync commit` gains `--owner-override "<reason>"` (name and wording: D1). It skips the pair gate
  (`TicketGate.require`, called from `TreeCommands.commit`) and nothing else: the commit-message policy, the ledger
  staging and the one-message-everywhere rule still apply.
- An empty reason is refused. The run prints one line saying the gate was skipped and why, and the reason is kept
  where D1 says.
- Nothing an agent runs by default sets it. A digest line says an agent never passes it, and the gate's refusal never
  suggests it (D2).

### P2. Say why a record does not count

- `TicketGate.require`'s refusal names, for each ticket, a record that names the ticket but fails the role test, and
  which test: orchestrator role not `Orchestration`, or worker role equal to orchestrator role. Only when no record
  names the ticket does it say "Launch the orchestrator".
- `cgitsync self-history add` refuses (or warns, D3) a record whose worker role equals its orchestrator role, since
  the gate will never count it.

### P3. Private/local repositories in `merge --into`, and a side for conflicts

- `merge <b> --into <t>` plans only the project's repositories, so `.dev`, `.localSpec`, `.memory` and
  `.omniscience` stayed on `<project>_<b>` and `status` reported the tree split across branches. `merge --into`
  already takes `--private` and `--all`, as `commit` does (`_add_scope_arguments`, `TreeCommands.merge_into`); the
  report did not use them. The plan proves them with a test (each private/local repository merges its own `<b>` line
  into its own `<t>` line, both resolved by `GitTreeBranches.target`), fixes them if the test fails, and makes the
  plain form name them (D4).
- `merge` and `merge --into` gain `--strategy-option ours|theirs` (D5), passed to `git merge -X`. The plan and the dry
  run say it, per repository.

### P4. `push --all` reports what it pushed

- **First, find the cause**, before changing any count. Reproduce on a tree shaped like the report: a hand
  `git checkout` and `git merge` of the private repositories outside the ledger, the tree on `main`, then
  `push --all`. The report: 23 repositories planned by the dry run, one `memory_push` event logged, `pushed: 7`,
  `status` still `ahead` and `no-upstream` on the others, and a plain `git push` succeeding at once in each.
- Log one event per planned repository: its branch, its remote and its result (`pushed`, `up-to-date`, `skipped: <why>`,
  `failed: <why>`).
- `pushed` counts the repositories whose remote moved. A planned repository that did not push ends the run as D6 says.

## 2. Acceptance

- P1: a tree with an archived ticket and no record commits with `--owner-override "hand merge"`, prints the skip line,
  keeps the reason where D1 says; without the flag, the refusal is unchanged; an empty reason is refused; the
  commit-message policy still refuses a bad message under the flag.
- P2: a record with worker and orchestrator both `Orchestration` gives a refusal naming that record and the role test;
  no record gives today's text; `self-history add` with equal roles does what D3 says.
- P3: on a test tree with private/local repositories on `<project>_<b>`, `merge <b> --into main --all` leaves
  `status` with no split, and so do the plain form followed by `--private`; the plain form and its dry run print the
  D4 line; a conflicting file merges with `--strategy-option theirs` and the plan says so.
- P4: the reproduction of §1 P4 is an integration test that fails before the fix and passes after; a repository whose
  push is refused gives the D6 outcome; the log has one event per planned repository.
- `pixi run lint`, `pixi run test`, `cgitsync status` with `errors=0`; user guide and API docs updated for every new
  flag (step 7 of the eight); a digest line for P1.

## 3. Risks

- `git_repo/git_runner.py` is at 1988 lines. P3 adds `-X` to `merge`; past 2000 lines it must become a directory
  (AdditionalSpecs, *Module shape*). Keep the change to the signature and one argument.
- `cli/expert.py` (2530 lines) and `orchestre/tree_commands.py` (1209) have ceiling baselines. A raise is asked of the
  owner, as always.
- P4's cause may lie outside `push.py` (the ledger's view after a hand merge, or the push loop in `tree_commands.py`).
  The PUSH lane reports it; the orchestrator moves the fix to the lane that owns the file.
- P1 weakens the pair rule by design. It turns "impossible without a plain `git commit`" into "possible, named and
  kept". The digest line and D2 keep agents off it; nothing in the tool can prove who typed it.

## 4. Lanes

Three files are needed by every proposal: `cli/expert.py` (the flags), `orchestre/client.py` (the API that mirrors
the CLI) and `orchestre/tree_commands.py` (the commands). One lane, WIRE, owns all three and runs last. The other
lanes own the ring-1 modules and code against the frozen interfaces.

| Lane | Proposals | Owns (alone) |
|---|---|---|
| **GATE** | P2, P1's gate side | `tree/ticket_gate.py`, `tree/memory/self_history.py`, their unit tests |
| **MERGE** | P3 | `tree/operations/merge.py`, `tree/operations/merge_target.py`, `git_repo/git_runner.py` (`merge` only), their tests |
| **PUSH** | P4 | `tree/operations/push.py`, the P4 integration test |
| **WIRE** | P1, and the wiring of P2 to P4 | `cli/expert.py`, `cli/help_text.py`, `orchestre/client.py`, `orchestre/tree_commands.py`, `CHANGELOG.md`, `scripts/ceiling_baseline.json` |

**The interfaces two lanes share**, frozen by the orchestrator in AdditionalSpecs before any lane starts:

- **F1 (GATE to WIRE).** `TicketGate.require(paths)` keeps its signature; WIRE skips the call under the override and
  prints the line. The P2 text is GATE's alone. The self-history refusal is raised from `SelfHistoryRecord`, so the
  `self-history add` command needs no change in WIRE.
- **F2 (MERGE to WIRE).** The keywords WIRE passes to the merge plan and run: the existing `private` and `all_writable` scopes and
  `strategy_option: Literal["ours", "theirs"] | None = None`. Stub: WIRE passes them through and the tests of the
  MERGE lane cover their effect.
- **F3 (PUSH to WIRE).** `push.py` returns one outcome per planned repository with its branch, remote and result (§1
  P4), and `acted` true only when the remote moved. WIRE logs one `push_repo` event per outcome, computes `pushed` from
  it, and ends the run as D6 says.

**The waves.**

1. **W0, the orchestrator.** Freezes F1 to F3 in AdditionalSpecs. No code.
2. **W1, GATE, MERGE and PUSH in parallel**, each in its own worktree. Gate: the orchestrator quotes each lane; the
   lead merges a lane only once it has passed.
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
