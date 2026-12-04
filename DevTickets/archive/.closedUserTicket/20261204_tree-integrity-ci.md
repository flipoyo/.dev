# tree-integrity-ci — the integrity guard of AgentConduct §4.5 in CI and as a pixi task

*Created: 2026-12-04*

From the owner, in the session (`update agent`, 2026-12-04): AgentConduct §4.5 asks a project with CI to audit the branch tip
with `tree_integrity.py --rev HEAD`, and the guard should be one command. Add a CI step to `.github/workflows/ci.yml` that
runs `python .agent/.distant/dev-sync/scripts/tree_integrity.py --rev HEAD`, and a pixi task (for example `check-integrity`)
that runs the guard on the working tree and is also run by `check-spectree`. This changes what a pixi task does, so it is
released at `patch` at least. Cause: lanes left seven gitlinks to unpushed commits on `HT-BETA` in 9.1.0 and 9.2.0.

Closed 2026-12-04: planned as [CommitIntegrity](../../openTickets/HT-BETA_1-3_DEV2_CommitIntegrity_DevPlanTicket.md), a refusal in `cgitsync commit` instead of a CI audit (owner); the CI half became the short ticket `ci-scope`.
