# sshKeyGen-dev — building, testing and finishing a change in sshKeyGen

*Created: 2026-12-01*

*Fills in: ../../.distant/dev-sync/AgentConduct.md*

## Abstract — read this first

**What this document is.** sshKeyGen's fill-in of the before-committing checklist, the
commit message, the pair rule and attribution that
[AgentConduct.md](../../.distant/dev-sync/AgentConduct.md) states in general: the commands,
paths and names. It restates none of the rules.

**Why it exists.** The shape of "finish a change" is shared; the commands are this
project's. This is the only place that holds them; `CLAUDE.md` keeps the step titles.

**What you will find.** The commands, the seven steps, the pair rule's fill-in, the
attribution fill-ins, and the testing layout.

**Who it is for.** Anyone, human or agent, changing code or docs in sshKeyGen.

**What you need to do with it.** Follow it before every commit.

```mermaid
graph TD
    AC["AgentConduct.md<br/>the shape (shared)"] -->|"filled in by"| ME["sshKeyGen-dev.md<br/>YOU ARE HERE"]
    ME --> V["Versioning.md<br/>step 3"]
    ME --> T["DevTickets/<br/>the pair rule"]
    CLAUDE["CLAUDE.md<br/>the step titles"] -->|"points here"| ME

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class ME here;
```

---

## Commands

```bash
pixi install                      # the default environment: genkey and its tests
pixi install -e cgs               # ComplexGitSync on HT-BETA, for the Operating Space
pixi run lint                     # ruff check .
pixi run test                     # pytest tests
pixi run genkey --help            # the command
pixi run bump-version {major,minor,patch} [--pre alpha|beta|rc] [--release] [--dry-run]
pixi run cgitsync status          # the Operating Space; errors=0 before finishing
pixi run agentic --help           # the owner commands; --check: the list and CLAUDE.md agree
python3 .agent/.distant/dev-sync/scripts/tree_integrity.py [--install-hook]   # the integrity guard
pixi run cgitsync commit --all "sshKeyGen-<version> ..."   # checks the message and the pair rule
```

The Operating Space is built with `pixi run cgitsync bootstrap .config/keygen-dev-beta.cgs`.
CI (`.github/workflows/ci.yml`) runs lint and test on Linux and macOS on every push.

## Before committing — this project's fill-ins

1. **`pixi run lint` and `pixi run test` pass.**
2. **`pixi run cgitsync status`, from the tree's root, shows `errors=0`, and the integrity guard
   passes** (AgentConduct §4.5): `python3 .agent/.distant/dev-sync/scripts/tree_integrity.py`
   from the root of every repository the change touched. A refusal blocks the commit message.
   The harness puts a lane's copy in `.claude/worktrees/` (ignored in `.gitignore`); the lead
   removes it and its branch once the lane is merged, before the orchestrator quotes the whole.
   The guard runs as the pre-commit hook (`--install-hook`, once per clone), in the orchestrator's
   checks, and in CI, where the public repository holds no mount: its step fails on any gitlink
   in the tip.
3. **Release what changed.** A change under `src/`, or to what `genkey`, `genkey.sh` or a
   pixi task does, is released at `patch` at least: `pixi run bump-version <level>`, then
   the `CHANGELOG.md` entry for the new version. There is no build counter. Who chooses
   the level, and what each level means here: [Versioning.md](Versioning.md).
4. **Keep the specs true.** A moved responsibility, a new public symbol or a new security
   rule goes in `.agent/.local/.localSpec/AdditionalSpecs.md` and, if binding, a line of
   `digest.md`, in the same change.
5. **Keep the front page short.** A new command or option is documented by its `--help`
   and, for a new use case, a step in its lifecycle card in `TUTOS/` (the contract is
   AdditionalSpecs §2.2) with one line in the README. The README
   holds no option list and stays under 150 lines.
6. **Deliver one commit message**, used unchanged in every repository the change touched
   (the public `sshKeyGen` and each private mount that changed). It starts with
   `sshKeyGen-<version>` (`genkey-<version>` is accepted too: `cgitsync commit` takes the
   distribution name or the command name), the version read after step 3. Plain English,
   three lines at most, no apostrophe, no double quote, no backtick, no `$`, no agent credit
   (AgentConduct §2: write `the version of the file`, not `the file's version`; check the
   message for these characters before delivering it). Whether to commit is the
   owner's call.

## The pair rule — this project's fill-in

Implementing a ticket takes a worker and an independent orchestrator
([AgentConduct.md](../../.distant/dev-sync/AgentConduct.md) §4). The orders are in
[CLAUDE.md](../.claude/CLAUDE.md). The orchestrator quotes the work against the steps
above and AdditionalSpecs §4–§5, chooses the level and runs `pixi run bump-version`, and
writes the record with `pixi run cgitsync self-history add --ticket <Name>` (score out of
100: 33 spec respect, 33 gating, 34 quality, always shown with its maxima).

**Parallel lanes** ([AgentConduct.md](../../.distant/dev-sync/AgentConduct.md) §4.3). A
ticket that lists lanes is implemented by one worker per lane, each launched with the Agent
tool and `isolation: "worktree"`, all ready lanes in one message. The orchestrator freezes
the shared interfaces in AdditionalSpecs first, quotes each lane and then the merged whole,
writes one record per lane, and runs `bump-version` once. Files several lanes add to
(`cli.py`'s subcommand table, `__init__.py`'s `__all__`) are reconciled at the merge.

**The gate.** `cgitsync commit` refuses to add a planning ticket archived on or after
2026-10-09 with no orchestrator's record (ComplexGitSync's `ticket_gate.py`; the date is
ComplexGitSync's and is not set per project). A ticket the owner dropped opens with
`> **Dropped — YYYY-MM-DD, owner's decision.**` and needs none.

A fix the owner asks for directly, with no ticket and no orchestrator, is bumped at
`patch` by the worker; if it adds or breaks something, the worker says so in its report
instead of choosing the level alone (shared `Versioning.md` §5).

## Tickets are anonymous (owner, 2026-12-02)

A ticket, open or closed, never holds a real e-mail address, forge account name, employer or
full name of a person. It writes a placeholder (`<pro-address>`, `<account>`, `<full name>`),
and the worker asks the owner for the value at execution with `AskUserQuestion`, before
using it. This is a rule about the planning surface, not about the product: genkey's own
tests use only the public test credentials of `tests/vectors.toml`. Archived tickets are
history and are not rewritten (TICKETLIFECYCLE §4.1); the owner decides case by case.

## Attribution — this project's fill-ins

- **Publication rule.** The agent is named in README's *LLM assistance* section and in no
  other public place.
- **Parametric names in the public repository.** In `sshKeyGen` itself (help text, docs,
  tests), an example that needs an agent's vendor or model writes `vendor-name` and
  `model-name`. In the private mounts, tickets and records name the real ones.
- **Accounting.** `cgitsync self-history add` writes to `.cgitsync/.memory`, which is
  private and never pushed to a public repository.

## Testing — this project's layout

- `tests/test_sshkeygen.py`, with `tests/conftest.py` giving each test a temporary `$HOME`
  and a private ssh-agent; `tests/vectors.toml` is shared with atCGS (C6).
- Tests need no network and no live remote.
- A secret in a test is passed through `--password-fd`, never as an argument (S6), and a
  test checks that it appears in no argv.
