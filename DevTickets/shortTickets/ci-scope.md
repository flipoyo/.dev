# ci-scope — what CI is supposed to do, what the agentic flow already does, and what remains

*Created: 2026-12-04*

From the owner, in `write DevPlanTicket` (2026-12-04): *"what does the ci.yml. I am not sure it should be maintained."* and
*"separate shortTicket that describe what the ci is supposed to do, what is done by agentic, and what remain. What should
remain in case of commit --human"*.

**What `.github/workflows/ci.yml` is supposed to do.** Four jobs, on a push or pull request to `main` or `lechat` only
(no `lechat` branch is left on `origin`; `HT-BETA` and `CGS-ALPHA` are never run):

1. `test`, on Linux, macOS and Windows: `pixi install`, `cgitsync initialise .config/cgitsync-alpha.cgs` (dogfood), `lint`,
   `test`.
2. `golden-vectors`, on the same three: the `golden` tests (Merkle vectors, the `.gts` document) agree on every platform.
3. `dvc`, on Linux: the `dvc` tests in the optional environment.
4. `versioning`: a pushed commit that raises `__build__` also raises `__version__` (`check-build-version`).

**Its state.** Each of the last 8 runs failed, from 2026-10-30 (8.6.1) to 2026-12-03 on `main`, the run of 8.9.4 that was
meant to fix it included. Nothing acted on it for five weeks.

**What the agentic flow already does, locally, on every change.** `lint` and `test` (step 1), `bump-build` then
`bump-version` by the orchestrator (steps 2 and 4), `status` with `errors=0` (step 3), `check-spectree`, `check-tickets`, the
pair gate in `cgitsync commit`, the commit-message rule, `EncryptionGuard` and `AddressGuard`, and since 2026-12-04
`tree_integrity.py` (orders and hook; CommitIntegrity puts it in `cgitsync commit`).

**What only CI does.** macOS and Windows; a clean checkout that proves nothing depends on the developer's own tree; the
golden vectors compared across platforms; the `dvc` environment; and a check made on the remote, which no local
`--no-verify` or missing hook can skip.

**With `commit --human`.** It skips the pair gate only, so nothing forces the steps an orchestrator runs: lint, test,
`status`, the version bump. What still runs is what `cgitsync commit` runs itself: the message rule, `EncryptionGuard`,
`AddressGuard`, and CommitIntegrity's guard once it lands. The question for the owner: what must still be checked when a
person commits past the agentic, and where (in `cgitsync commit --human` itself, or in a narrowed CI on every branch), and
whether the rest of `ci.yml` is repaired or retired.
