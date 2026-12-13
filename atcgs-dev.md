# atcgs-dev — building, testing and finishing a change in atCGS

*Created: 2026-12-01*

*Fills in: ../../.distant/dev-sync/AgentConduct.md*

## Abstract — read this first

**What this document is.** atCGS's fill-in of the before-committing checklist, the commit
message, the pair rule and attribution that
[AgentConduct.md](../../.distant/dev-sync/AgentConduct.md) states in general: the commands,
paths and names. It restates none of the rules.

**Why it exists.** The shape of "finish a change" is shared; the commands are this project's.
This is the only place that holds them; `CLAUDE.md` keeps the step titles. It replaces
`cgitsync-dev.md`, ComplexGitSync's own fill-in, which this mount carried until 2026-12-01.

**What you will find.** The commands, the eight steps, the pair rule's fill-in, the
attribution fill-ins, and the testing layout.

**Who it is for.** Anyone, human or agent, changing code or docs in atCGS.

**What you need to do with it.** Follow it before every commit.

```mermaid
graph TD
    AC["AgentConduct.md<br/>the shape (shared)"] -->|"filled in by"| ME["atcgs-dev.md<br/>YOU ARE HERE"]
    ME --> V["Versioning.md<br/>step 4"]
    ME --> T["DevTickets/<br/>the pair rule"]
    CLAUDE["CLAUDE.md<br/>the step titles"] -->|"points here"| ME

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class ME here;
```

---

## Commands

```bash
pixi install                      # one environment: atCGS editable, ComplexGitSync on HT-BETA
pixi run lint                     # ruff check .
pixi run test                     # pytest tests: unit and integration (test_docs included)
pixi run test-unit                # tests/unit only: the fast run, no subprocess, network or ssh
pixi run test-integration         # tests/integration only
pixi run check-oo                 # the class-first ratchet over atcgs/ (the five lists stay empty)
pixi run check-spectree           # the spec tree: links, orphans, Fills in lines, digest
pixi run contract-inspect         # spec/contracts.toml against the code (.dev/scripts/contract_check.py)
pixi run cgs --help               # the command
pixi run bump-version {major,minor,patch} [--pre STAGE] [--release] [--dry-run]
pixi run cgitsync status          # the Operating Space; errors=0 before finishing
pixi run cgitsync commit --all "cgs-<version> ..."   # checks the message and the pair rule
```

The Operating Space is built with `pixi run cgitsync bootstrap .config/cgs-dev-beta.cgs cgs`
(or by `pixi run cgs OPX init`, which installs the same file). `pixi update complexgitsync`
moves the ComplexGitSync pin to the tip of `HT-BETA`; it is a change like any other, tested and
released.

## Before committing — this project's fill-ins

1. **`pixi run lint` and `pixi run test` pass.** A push of atCGS through `@cgs` is refused
   anyway while the tests fail (`tests_before_push`).
2. **`pixi run check-spectree` passes**, when a spec, a link or the manifest changed.
3. **`pixi run cgitsync status`, from the tree's root, shows `errors=0`.**
4. **Release what changed.** A change under `atcgs/`, `scripts/`, `spec/`, `examples/`,
   `.config/`, or to what `pixi run cgs` or a pixi task does, is released at `patch` at least:
   `pixi run bump-version <level>`, then the `CHANGELOG.md` entry for the new version. There is
   no build counter. Who chooses the level, and what each level means here:
   [Versioning.md](Versioning.md).
5. **Keep the documentation true, automatically where it can be.** `bump-version` writes the
   version into every document that states it (`tests/unit/test_version.py` checks them).
   `tests/unit/test_docs.py` fails when `TUTOS/operator/REFERENCE.md` misses a verb (§ 5), a login
   operation, a module, a script or a `.cgs` file (§ 9): add the row in the same change. A
   new use case gets its steps in a TUTO; the README stays a short front page.
6. **Keep the specs true.** A moved responsibility, a new public surface or a new security
   rule goes in `.agent/.local/.localSpec/AdditionalSpecs.md` and, if binding, a line of
   `digest.md`, in the same change; `check-spectree` then passes.
7. **`pixi run contract-inspect` passes** when `spec/contracts.toml` or what it describes
   changed.
8. **Deliver one commit message**, used unchanged in every repository the change touched (the
   public `atCGS` and each private mount that changed). It starts with `cgs-<version>`
   (`atcgs-<version>` is accepted too: `cgitsync commit` takes the distribution name of
   `pyproject.toml` or its console-script name), the version read after step 4. Plain English,
   three lines at most, no apostrophe, no double quote, no backtick and no `$` (the owner
   commits it from a shell, and pixi quotes task arguments), no agent credit. Check the text
   for these characters before delivering it. Whether to commit is the owner's call.

## The pair rule — this project's fill-in

Implementing a ticket takes a worker and an independent orchestrator
([AgentConduct.md](../../.distant/dev-sync/AgentConduct.md) §4). The orders are in
[CLAUDE.md](../.claude/CLAUDE.md). The orchestrator quotes the work against the steps above and
AdditionalSpecs §4–§5, chooses the level and runs `pixi run bump-version`, and writes the record
with `pixi run cgitsync self-history add --ticket <Name>` (score out of 100: 33 spec respect, 33
gating, 34 quality, always shown with its maxima).

**Parallel lanes** ([AgentConduct.md](../../.distant/dev-sync/AgentConduct.md) §4.3). A
ticket that lists lanes is implemented by one worker per lane, each launched with the Agent
tool and `isolation: "worktree"`, all ready lanes in one message. The orchestrator freezes the
shared interfaces in AdditionalSpecs first, quotes each lane and then the merged whole, writes
one record per lane, and runs `bump-version` once. A lane's worktree is a copy of the public
atCGS only: it holds no `.agent/` mount and no `./ComplexGitSync`, so a lane owns files of
atCGS, never a spec, a ticket or a version file; those stay with the lead and the
orchestrator. Files several lanes add to (`REFERENCE.md`, `CHANGELOG.md`) are reconciled at the
merge. A lane is never worth it when two lanes would edit the same file.

**The gate.** `cgitsync commit` refuses to add a planning ticket archived on or after
2026-10-09 at the top of `DevTickets/archive/` with no orchestrator's record (ComplexGitSync's
`TicketGate`). A ticket the owner dropped opens with
`> **Dropped — YYYY-MM-DD, owner's decision.**` and needs none. The tickets atCGS archived
before it adopted the pair rule are kept apart, in `archive/.beforeHT-BETA/`
([DevTickets/README.md](DevTickets/README.md) §1).

A change the owner asks for directly, with no ticket and no orchestrator, is bumped at `patch`
by the worker; if it adds or breaks something, the worker says so in its report instead of
choosing the level alone (shared `Versioning.md` §5), unless the owner named the level.

## Attribution — this project's fill-ins

- **Publication rule.** The agent is acknowledged in README's *LLM assistance* section, which
  names no vendor or model, and in no other public place.
- **Parametric names in the public repository.** In `atCGS` itself (help text, docs, tests), an
  example that needs an agent's vendor or model writes `vendor-name` and `model-name`. In the
  private mounts, tickets and records name the real ones.
- **Accounting.** `cgitsync self-history add` writes to `.cgitsync/.memory`, which is private
  and never pushed to a public repository.

## Testing — this project's layout

- `tests/unit/` (no subprocess, network, ssh or real `~/.cgs`: an autouse fixture makes them raise) and
  `tests/integration/` (ssh-agent, sshd, git, `gh` doubles, `pixi run` tasks, marked `integration` by
  folder); one file per area (`test_identity_layer`, `test_ownerinit`, `test_ukeygen`, `test_layers`,
  `test_docs`, `test_version`, `test_cli_grammar`, `test_api_mirror`, …). `pixi run test` runs both and
  never the suite of the `./ComplexGitSync` mount; `pixi run test-unit` is the fast run.
- Tests need no network and no live remote: remotes are bare repositories in a temporary
  folder, `gh` is a fake.
- Every test that touches a UniversalKey, a register or a tree sets `ATCGS_UKEYS`,
  `ATCGS_REGISTER`, `ATCGS_TREES` to a temporary folder, and uses the `test` KDF profile
  (`ATCGS_KDF_PROFILE=test`): the suite never reads or moves the real `~/.cgs`.
- `tests/fixtures/genkey-0.4.3.ukey` is a file sealed by genkey with the public test
  credentials; it must keep opening (AdditionalSpecs §3).
- `tests/unit/test_bump_version.py` skips where the private `.dev` mount is absent (CI, a gate).
