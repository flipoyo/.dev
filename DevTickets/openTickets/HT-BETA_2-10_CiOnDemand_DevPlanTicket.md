# CiOnDemand — CI keeps only what no local run can check, and runs when `cgitsync push --ci` asks for it

*Created: 2026-12-04*

*Branch: HT-BETA*

> **From the owner, 2026-12-04** (short ticket [ci-scope](../archive/.closedUserTicket/20261204_ci-scope.md), written in
> `write DevPlanTicket` CommitIntegrity). Pile 2, no role: not on the HTBS roadmap. It waits for
> [CommitIntegrity](../archive/20261204_CommitIntegrity_DevPlanTicket.md) and [TagPin](../archive/20261204_TagPin_DevPlanTicket.md),
> which edit `tree/operations/push.py` before it. Since 2026-12-05 it also waits for
> [MerkleRelease](../archive/20261205_MerkleRelease_DevPlanTicket.md), whose FREEZE lane edits `push.py` if its MR2 is answered
> *annotated* (owner's order of the pile).

## Abstract — read this first

**The one-line version.** `ci.yml` keeps only the checks a developer's own machine cannot make, stops running on every push
to `main`, and runs when `cgitsync push --ci` pushes a `ci-*` tag; a push that sends a `--human` commit without `--ci` says
so.

**What this document is.** The new scope of CI (S1), its trigger (S2), `push --ci` (S3), the reminder for a human commit
(S4), the repair of what fails today (S5), the docs (S6), the acceptance, the lanes and the owner's decisions.

**Why it exists.** `ci.yml` runs only on `main` and `lechat` (gone), never on `HT-BETA` or `CGS-ALPHA` where the work is.
Its last 8 runs failed (2026-10-30 to 2026-12-03), each at the test step only, on all three systems, and nothing acted on
it for five weeks. Meanwhile the agentic flow runs lint, test, `status`, the version bump and the integrity guard locally on
every change. What is left that only CI does is small, and it matters most when a person commits past that flow with
`commit --human` (owner: CI on the pushed commit is the safety net for a human commit).

**Who it is for.** The developer who implements it, the orchestrator who quotes it, and the owner, who runs `push --ci`.

**What you need to do with it.** Every decision of §6 is answered: implement it, in the lanes of §4.

```mermaid
graph LR
    S["ci-scope<br/>(short ticket)"] --> C["CiOnDemand<br/>YOU ARE HERE"]
    C --> S1["S1 CI keeps the<br/>local-blind checks"]
    C --> S3["S3 cgitsync push --ci<br/>pushes a ci-* tag"]
    S3 -->|"git only, no host API"| S2["S2 ci.yml runs<br/>on a ci-* tag"]
    S1 --> S2
    C --> S4["S4 a --human commit<br/>pushed without --ci: said"]
    C --> S5["S5 the failing tests<br/>fixed"]
    CI["CommitIntegrity, TagPin<br/>(push.py)"] -->|"land first"| C

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class C here;
```

---

## 1. Steps

- **S1. What CI keeps** (owner: only what is local-blind). What no local run can check: the test suite on macOS and
  Windows, each from a clean checkout that rebuilds the developer tree (`cgitsync initialise .config/cgitsync-alpha.cgs`, the
  dogfood); the `golden` tests on the three systems; and the `versioning` check. The Linux test job and the `dvc` job run
  locally already (`pixi run test`, `pixi run -e dvc python -m pytest -m dvc`), so they leave CI (CS1, owner).
- **S2. When CI runs** (owner: on demand, not on every push). `ci.yml` triggers on a pushed tag matching `ci-*` and keeps
  `workflow_dispatch`, which starts it by hand from GitHub. The `push` and `pull_request` triggers on `main` and `lechat`
  go.
- **S3. `cgitsync push --ci`** (owner). An option of `push`, not a subcommand: `push` acts itself, and a command never both
  acts and has subcommands (DevSpecs, *CLI Grammar*). It pushes as `push` does, then pushes one new lightweight tag
  `ci-<branch>-<sha7>` on the root's pushed commit to the root's remote, and to no other repository (CS4). **Git only**: a call to a Git host's API is gx4g's
  privilege (AdditionalSpecs, *Responsibility boundaries*), so `cgitsync` never runs `gh workflow run`. **No force**: the tag
  is new. When the commit already has its tag, `push --ci` pushes none and names it (CS3); a re-run is GitHub's *Re-run
  jobs*. Every `ci-*` tag is kept, as the record of when CI ran. `--dry-run` prints the tag it would push. The client's `push` gains
  the same parameter (`ci=True`), as the CLI mirrors the API.
- **S4. A human commit pushed without `--ci`** (owner: only with `--ci`, never automatic). When the commits `push` sends
  hold one made with `commit --human` (the reason HumanOverride keeps in the ledger), and `--ci` was not given, `push`
  prints one line naming the commit and the command `cgitsync push --ci`. It pushes as usual and triggers nothing.
- **S5. Make CI pass.** First run (W0, `workflow_dispatch` by the owner, or `push --ci` once S3 lands): every failing test
  is listed and fixed, with the three `tests/integration/test_merge_strategy.py` failures `HT-BETA` already shows locally
  (they expect `conflicts` and get the merge refusal, 2026-12-04). The job logs of the last run on `main` (8.9.4) have
  expired, so the list is made from a new run.
- **S6. Docs**, by the lead after the merge: `push --ci` and S4's line in the user guide's `push` passage, the client
  parameter in the API docs, `cgitsync-dev.md` (what CI checks and how to start it), `CHANGELOG.md`.

## 2. Acceptance

- `cgitsync push --ci` against a local bare remote: the branches are pushed, then exactly one tag `ci-<branch>-<sha7>` on
  the root's pushed commit; nothing is forced; `--dry-run` prints the tag and pushes nothing.
- No `gh`, `glab` or `tea` is run (a test asserts it, as the provider rule's tests do).
- A push sending a `--human` commit without `--ci` prints the reminder naming the commit; with `--ci` it does not.
- `push --ci` a second time on the same commit: no tag pushed, the existing one named.
- The `versioning` job reads from the previous `ci-<branch>-*` tag, else the last release tag.
- `ci.yml` triggers on `ci-*` tags and `workflow_dispatch` only; `tests/unit/test_ci_workflow.py` checks it, and still
  checks that every test path and marker it names exists.
- One CI run started by `push --ci` passes on macOS and Windows, with the golden and versioning jobs.
- Lint, test (the three `test_merge_strategy` failures fixed), `check-ceilings`, `check-oo`, `check-spectree`, `status`
  with `errors=0`.

## 3. Risks

- **Tags accumulate**, one per CI run, all kept (CS3): every clone fetches them.
- **A tag-triggered run has no `before`.** The `versioning` job reads from the previous `ci-<branch>-*` tag, else the last
  release tag (CS2), so its checkout fetches every tag (`fetch-depth: 0`).
- **macOS and Windows may fail on more than today's three tests.** S5's list is unknown until W0's run; a long list becomes
  its own ticket rather than holding S3.
- `cli/expert.py` (2172 lines) and `orchestre/client.py` are under ceilings: S3 adds an option and a parameter; a raise is
  asked of the owner.

## 4. Lanes

| Lane | Steps | Owns (alone) |
|---|---|---|
| **WORKFLOW** | S1, S2 | `.github/workflows/ci.yml`, `tests/unit/test_ci_workflow.py` |
| **PUSH** | S3, S4 | `cli/expert.py` (`_register_push`), `cli/push_command.py`, `orchestre/client.py` (`push`), `orchestre/tree_commands.py` (`push`), `tree/operations/push.py`, a new `tree/ci_trigger.py` (`CiTrigger`: the tag name and the human-commit lookup), their tests |
| **FIX** | S5 | the files W0's run names; `tests/integration/test_merge_strategy.py` and whatever it tests |

**Shared interfaces**, frozen by the orchestrator in `AdditionalSpecs.md` before any lane starts: the tag pattern (`ci-*`,
the name `ci-<branch>-<sha7>`, how a branch holding `/` is written), which WORKFLOW listens to and PUSH pushes; and how
`push` finds a `--human` commit among those it sends (the ledger field HumanOverride writes), which PUSH reads.
**Waves:** W0, the orchestrator freezes both and the owner starts one run by hand, which gives FIX its files; W1,
WORKFLOW, PUSH and FIX in parallel; W2, the lead merges, removes the worktrees (AgentConduct §4.5), the orchestrator quotes
the whole, and the owner runs `push --ci` once as the acceptance. No file is edited by two lanes; if W0's run shows a
failure in a file PUSH owns, that fix moves to PUSH.

## 5. What this ticket does not do

- It adds no check to `cgitsync commit --human`: the owner chose CI on the pushed commit as the net for a human commit.
- It starts no CI automatically for a human commit: S4 only says so (owner).

## 6. Decisions for the owner

Answered by the owner, 2026-12-04, in `write DevPlanTicket`:

| # | Question | Answer |
|---|---|---|
| — | Branch and rank | **`HT-BETA`, pile 2, rank 10, no role** |
| — | What CI keeps | **Only what is local-blind**, run on demand, not on every push |
| — | How it starts | **`cgitsync push --ci`**, pushing a `ci-*` tag with Git alone (the owner asked for `push with-ci`; a subcommand of `push` breaks the CLI grammar, an option does not) |
| — | The net for `commit --human` | **CI on the pushed commit** |
| — | A push of a `--human` commit | **CI only with `--ci`**; `push` prints a reminder without it |
| CS1 | Which jobs stay | **Yes, as recommended** (owner, 2026-12-04): the test suite on macOS and Windows (each a clean checkout with the dogfood), the `golden` tests on the three systems, `versioning`; the Linux test job and the `dvc` job leave CI |
| CS2 | The `versioning` range on a tag-triggered run | **Since the previous CI tag** (owner, 2026-12-04): from the previous `ci-<branch>-*` tag to the tagged commit, the commits no CI run has checked yet; the first run of a branch starts at the last release tag |
| CS3 | A tag that already exists, and old tags | **Say so, keep every tag** (owner, 2026-12-04): `--ci` on a commit that already has its tag pushes none and names it (a re-run is GitHub's *Re-run jobs*); old tags stay as the record of when CI ran |
| CS4 | Which repository gets the tag | **The root only** (owner, 2026-12-04), where `ci.yml` lives, in every project |
| CS5 | The release level | **Left to the orchestrator** (owner, 2026-12-04) |

Nothing is open.
