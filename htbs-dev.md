# htbs-dev — building, testing and finishing a change in HydrologicalTwinBetaSeries

*Created: 2026-12-09*

*Fills in: ../../.distant/dev-sync/AgentConduct.md*

## Abstract — read this first

**What this document is.** This project's own fill-in for the
before-committing checklist, the pair rule and the testing section that
`DevSpecs.md` and `AgentConduct.md` state in general: which commands, which
repository, which paths, which choices. It restates none of their rules.

**Why it exists.** The shape of "finish a change" is the same for every
project, so it is written once in `AgentConduct.md`. The commands are this
project's, and this is the only place that holds them; `CLAUDE.md` keeps
the step titles. It was adapted from HydrologicalTwinAlphaSeries's
`htas-dev.md` and cut down to what HydrologicalTwinBetaSeries actually has.

**What you will find.** The Pixi commands, how to bootstrap a working
checkout, the eight checklist steps with this project's commands, the
doc-impact map that step 7 reads, the pair rule's fill-in, the attribution
fill-ins, and the testing layout.

**Who it is for.** Anyone — human or agent — changing code or docs in this
repository. End users only need [README.md](../../../README.md).

**What you need to do with it.** Follow it before every commit.

```mermaid
graph TD
    AC["AgentConduct.md<br/>the shape (shared)"] -->|"filled in by"| ME["htbs-dev.md<br/>YOU ARE HERE"]
    ME --> V["Versioning.md<br/>step 4"]
    ME --> T["DevTickets/<br/>the pair rule"]
    CLAUDE["CLAUDE.md<br/>the eight step titles"] -->|"points here"| ME

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class ME here;
```

---

## Commands

A root `pixi.toml`, the Pixi manifest that holds the version, beside a
`pyproject.toml` kept for the Python build. Never bare `pip`/`venv`.

```bash
pixi install                         # the default environment: htbs, cgitsync and genkey
pixi install -e dev                  # the same, plus asys (adminSys, private: needs ssh access to it)
pixi run htbs tw-connect NAME        # the local client; --dry-run prints each step as bash
pixi run test                        # the unit tests alone, tests/unit; never the network
pixi run test-integration            # the hermetic tier, tests/integration: the real htbs in a sandbox, fake GATE; never the network
HTBS_LIVE=1 pixi run test-live       # the live tier: gitlab.com; owner only (the MOLO1 case also needs HTBS_LIVE_GATE=1)
pixi run -e dev test                 # the unit tests in the dev environment
pixi run lint                        # ruff check src tests
pixi run cgitsync status             # the tree; must end with errors=0
pixi run cgitsync version diagnose   # how the tree is versioned; reads only
pixi run agentic --help              # the owner commands; --check: they match the orders of CLAUDE.md
pixi run -e dev asys --version       # the back end's tool; htbs never runs it
python3 .agent/.distant/dev-sync/scripts/tree_integrity.py   # the integrity guard, from a repository root
```

**There is no CI**: the agent runs the gate on its own machine before every
commit and push. The gate is `pixi run lint`, `pixi run test`, `pixi run test-integration`,
`cgitsync status` and the integrity guard, which the `pre-commit` hook runs
in every repository of the tree.

### Bootstrapping a working checkout

A plain `git clone` gets the root but no mount. Bootstrap the developer
spec, `.config/htbs-dev-beta.cgs`, then adopt the twin's history once
(`cgitsync self-history adopt`). The `.cgs` carries no header: the commands
are here.

```bash
pixi run -e dev cgitsync bootstrap .config/htbs-dev-beta.cgs HydrologicalTwinBetaSeries
export CGSHOME=...      # copy it from bootstrap's own output
cd "$CGSHOME" && for r in . .agent/.local/.dev .agent/.local/.localSpec .agent/.local/.claude; do
  python3 .agent/.distant/dev-sync/scripts/tree_integrity.py --repo "$r" --install-hook
done
```

Hooks are not cloned: install the integrity guard once per clone, in the
root and in the three `.agent/.local` mounts
([AgentConduct.md](../../.distant/dev-sync/AgentConduct.md) §4.5, owner,
2026-12-09).

The private/local mounts (`.agent/.local/*`, `.omniscience`) are on
`HydrologicalTwinBetaSeries_HT-BETA`, derived by `cgitsync` from the tree;
the distant ones stay on `main`; HTAS and ComplexGitSync are Pixi
packages pinned in `pixi.toml`, and CaWaQS is not in the tree on
`HT-BETA`. A new HTBS branch of `.dev`, `.localSpec` and `.claude` starts from
`HydrologicalTwinBetaSeries_HT-BETA`, never from another project's branch:
a seed brings its tickets and its history with it.

## Before committing — this project's own fill-ins

Do all of these as part of the change, not as a follow-up. The shape is
[AgentConduct.md](../../.distant/dev-sync/AgentConduct.md) §1.

1. **`pixi run lint` and `pixi run test` must both pass.** Lint shows no new
   error: the errors it reported before the change are listed in the report,
   not hidden.
2. **Build counter.** HTBS has none yet; nothing to do.
3. **`cgitsync status`, run from this tree's own root, must show
   `errors=0`.** Fix a repository the change left unreadable before calling
   the task finished.
4. **Bump the version for every change under `src/`** and every change to
   what an Operating Space installs, `patch` at least. The level is the
   orchestrator's call ([Versioning.md](Versioning.md)). The four copies
   change together; `test_version.py` proves it. Nothing automatic writes
   one.
5. **User guide.** HTBS has none yet; nothing to rebuild.
6. **Update [AdditionalSpecs.md](../.localSpec/AdditionalSpecs.md)** if a
   component, an Operating Space or what HTBS may write changed, in the same
   change. A deferred clean-up goes in `audit.md` or a ticket, never only in
   a commit message.
7. **Update every document the doc-impact map names for the change**
   (below), in the same change. `src/` and `.config/` are the reference: a
   document names no path, module, class, task, command or `.cgs` that the
   repository does not have. The root `README.md` is the user's front page,
   at most 250 lines: no method or command table, no developer material.
8. **Deliver one commit message** and use it unchanged in every repository
   the change touched: `HydrologicalTwinBetaSeries-<version>`, plain
   English, three lines at most, the version read from `pixi.toml` after
   step 4, with no apostrophe, double quote, backtick or `$`
   ([AgentConduct.md](../../.distant/dev-sync/AgentConduct.md) §2). Run the
   integrity guard first: no message while it refuses a touched repository.
   Deliver it as text; committing and pushing are the owner's call.

## The doc-impact map — step 7

A change to the left-hand column updates, in the same change, every
document on its right.

| A change to | Updates |
|---|---|
| `.config/`: an Operating Space added, removed or changed | README *Operating Spaces*, `AdditionalSpecs.md` §2, the `.cgs` header comments, `AgenticManifest.md` when an `.agent/` mount changes |
| A component added, moved to a Pixi dependency, or removed | `AdditionalSpecs.md` §1, README introduction |
| A version bump (step 4) | The four copies of [Versioning.md](Versioning.md), never anything else |
| `pixi.toml` tasks, the install | README *Installation* and *Development*, this file's *Commands* and *Testing* |
| `tests/integration/` (a fixture, a shim, a case) | this file's *Testing* |
| `src/`: a public symbol | `AdditionalSpecs.md` §4 |
| `src/`: a command, option, exit code or printed output of `htbs` | `TUTOS/Tw-connect.md`, `docs/tw-connect.md`, README *Usage*, `AdditionalSpecs.md` §4.1 |

## The pair rule — this project's fill-in

The rule in full is [AgentConduct.md](../../.distant/dev-sync/AgentConduct.md)
§4. Implementing a ticket from [DevTickets/openTickets/](DevTickets/openTickets/)
takes a worker agent that makes the change and an independent orchestrator
agent that quotes it against this checklist, runs step 4, and writes the
record with `cgitsync self-history add` once `self-history adopt` has been
run. Drafting, ranking or closing a ticket is orchestration already. **The
orders are in [CLAUDE.md](../.claude/CLAUDE.md)**, *When the owner says
`implement <ticket>`*.

**Lanes** ([AgentConduct.md](../../.distant/dev-sync/AgentConduct.md) §4.3).
The harness tool is the Agent tool with `isolation: "worktree"`; its copies
go under `.claude/worktrees/` at the HTBS root, which the root `.gitignore`
lists from the change that first runs lanes. A lane owns only
root-repository files (`src/`, `tests/`, `.config/`, `pixi.toml`); the lead
makes the `.agent/` and ticket edits after the merge (owner, 2026-12-09).

## Attribution — this project's fill-ins

[AgentConduct.md](../../.distant/dev-sync/AgentConduct.md) §3 states the
rules; [AgentDataContract.md](../../.distant/dev-sync/AgentDataContract.md)
the owner's intent.

- **No agent credit on a commit**, merge or pull request, in any repository
  of the tree.
- **Public front.** The project's own public repository is
  `HydrologicalTwinBetaSeries`. An example there that needs an agent's vendor
  or model writes `vendor-name` and `model-name`.
- **Private repositories** (`.localSpec`, `.claude`, `.dev`, `.omniscience`,
  `.memory`, `.self-history`) name the real vendor and model.
- **Accounting.** What an agent did goes in `.cgitsync/.memory/.self-history`
  only, never into a public repository.

## Testing — this project's own layout

[DevSpecs.md](../../.distant/dev-sync/DevSpecs.md) *Testing* is the rule.

- Unit tests: `tests/unit/`, `pixi run test`. `pytest` runs with `pythonpath = ["src"]`.
- Integration tests: `tests/integration/`. **Hermetic tier** (`pixi run test-integration`): the real `htbs`,
  genkey and git-crypt in a sandbox (a temporary `HOME`, `ssh -F`, shims first on the `PATH`), a fake GATE;
  every fake (keys, ukeys, registry, local spaces, processes) is destroyed after each test, and a session
  check proves the real `~/.ssh`, `~/.cgs` and agent are untouched. The FAKE keys and the encrypted FAKE
  registry are made once by `tests/integration/make_fakes.py` into `tests/integration/.fakes/`, ignored by
  git. It needs `git-crypt >= 0.7`, which `pixi.toml` holds. **Live tier** (`HTBS_LIVE=1 pixi run test-live`):
  gitlab.com for C1 and C13, MOLO1 for C5 only with `HTBS_LIVE_GATE=1`; **the owner runs it, no agent sets
  either variable.**
- Only the live tier reaches the network; the unit and hermetic tiers never do.
