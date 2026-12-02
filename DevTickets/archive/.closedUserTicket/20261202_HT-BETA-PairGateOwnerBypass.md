A generic proposal for ComplexGitSync HT-BETA, seen with cgitsync 9.0.2 (HT-BETA-v9.0.2, `da22647`), 2026-12-02. The workspace is cited only as an example.

| # | Proposal | Kind |
|---|---|---|
| P1 | The owner can commit by hand through `cgitsync commit` without the pair rule | a missing escape |
| P2 | The pair rule's record check says what is wrong with a record | ergonomics |
| P3 | `merge --into` for the private/local repositories, and a way to take a side | a gap |
| P4 | `push --all` reports ok and pushed=7 while it pushed one repository | a defect |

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

## P4. `push --all` said ok and pushed almost nothing

After a hand merge, `pixi run cgitsync push --all` (twice) ended `status: ok`, `push_end pushed: 7`, and `cgitsync status` kept `ahead(+19)` on the root, `ahead(+2)` on `scripts` and `libprint`, and `no-upstream` on `.omniscience`, `.localSpec`, `.dev` and `.claude`. The remote `main` of the root was unchanged (`5d4e7d5`). The log (`push-20261202T195001389760Z.log`) holds one push event, `memory_push` for `.memory`, and no event for any other repository. `push --all --dry-run` planned all 23 repositories, and a plain `git push` (or `git push -u origin cawaqs`) in each of them succeeded at once, so nothing refused them.

- Log one event per repository, with its branch, the remote and the result, so a skipped one cannot pass as pushed.
- Make `pushed` count the repositories whose remote moved, and end with an error when a planned repository did not push.
- Find why they were skipped: the run happened right after a manual `git checkout` and `git merge` of the private repositories, outside the ledger (`recorded_mismatch=0`), and with the tree on `main`.

Needed by: a development workspace closing its `4X` line into `main` (example: CaWaQS 4.4.0, Merge4XIntoMain).

Transferred to ComplexGitSync HT-BETA (DevTickets/shortTickets/), 2026-12-02, unchanged. Closed here.
