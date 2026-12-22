A generic proposal for ComplexGitSync HT-BETA, seen with cgitsync 9.0.2 (HT-BETA-v9.0.2, `da22647`), 2026-12-02. The workspace is cited only as an example.

| # | Proposal | Kind |
|---|---|---|
| P1 | The owner can commit by hand through `cgitsync commit` without the pair rule | a missing escape |
| P2 | The pair rule's record check says what is wrong with a record | ergonomics |
| P3 | `merge --into` for the private/local repositories, and a way to take a side | a gap |

## P1. An owner bypass for the pair rule

`cgitsync commit --all "<message>"` refuses, nothing committed, when a planning ticket was archived without an orchestrator's record. The owner closed a roadmap by hand (a plain `git merge`, then the ticket archive), so the work has one agent and the gate has nothing to find. The owner's only way out is a plain `git commit` in each repository, which loses the ledger's staging and the one-message-everywhere rule.

- Add `--owner-override "<reason>"` to `commit`: it skips the pair gate only, writes the reason into the commit log line, and prints one line saying the gate was skipped.
- The override is a flag the owner types. Nothing an agent runs by default sets it.

## P2. Say why a record does not count

`ticket_gate.unrecorded` counts a record only when `orchestrator.role == Orchestration` and `worker.role != orchestrator.role`. A record written by one agent that is both (worker and orchestrator `Orchestration`, as `cgitsync self-history add` produced here for `Merge4XIntoMain`) is silently not counted, and the refusal then says "Launch the orchestrator", which is what had just run.

- The refusal names a record that matches the ticket but fails the role test, and says which test.
- `self-history add` refuses (or warns) at write time when worker role equals orchestrator role, since the gate will not count it.

## P3. Private/local repositories and a side for conflicts

- `merge <b> --into main` plans only the project's repositories. The private/local ones (`.dev`, `.localSpec`, `.memory`, `.omniscience`) stay on `<project>_<b>` and the tree reports "split across branches" after the merge. A `--private` form of `merge` (`cawaqs <- cawaqs_<b>`), as `checkout` already has, would finish the job.
- The dry run lists five conflicting files and cannot go on. Offer `--strategy-option theirs|ours` on `merge`, passed to `git merge -X`, with the plan saying so.

Needed by: a development workspace closing its `4X` line into `main` (example: CaWaQS 4.4.0, Merge4XIntoMain).

*Transferred 2026-12-22 to ComplexGitSync: `ComplexGitSync_HT-BETA`, `DevTickets/shortTickets/HT-BETA-20261202_PairGateOwnerBypass.md` (`transfer ticket`, from MetaDevSpace).*
