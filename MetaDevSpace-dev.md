# MetaDevSpace-dev — finishing a change in MetaDevSpace (repository protoTw), in its own files or in a member

*Created: 2026-09-21*

*Fills in: ../../.distant/dev-sync/AgentConduct.md*

## Abstract — read this first

**What this document is.** MetaDevSpace's own fill-in for the before-committing checklist, the pair
rule and the testing section that `DevSpecs.md` and `AgentConduct.md` state in general: which
commands, which repository, which paths, which choices. It restates none of their rules.

**Why it exists.** MetaDevSpace ships no package. A change made from protoTw lands in one of three
places, and each has its own gates: MetaDevSpace's own files (its tree, `xos`, its rules), a
**member** on its own `HT-BETA` (whose own rules bind its files), or another Operating Space's
planning through an `.xos/` worktree (only when an owner command names it). This is the only place
that says which command checks what; `CLAUDE.md` keeps the step titles.

**What you will find.** The commands, where a change may land, the eight steps with what each means
in each place, the pair rule's fill-in (lanes without isolation), attribution, and testing.

**Who it is for.** Any agent, or the owner, finishing a change from protoTw.

**What you need to do with it.** Follow it before every commit message. Read `AgentConduct.md`
first for the reason behind a step, and [MetaDevSpace.md](../.localSpec/MetaDevSpace.md) for what
may be written where.

```mermaid
graph TD
    AC["AgentConduct.md<br/>the shape (shared)"] -->|"filled in by"| ME["MetaDevSpace-dev.md<br/>YOU ARE HERE"]
    ME --> OWN["MetaDevSpace's own files<br/>tree · xos · rules"]
    ME --> MEM["a member on HT-BETA<br/>its own gates, run from here"]
    ME --> XOS["another OSp's planning<br/>.xos/ worktree, owner command only"]
    OWN --> V["Versioning.md<br/>MetaDevSpace-&lt;version&gt;"]
    MEM -.->|"bump, CHANGELOG, tag:<br/>owed to its own OSp"| OSP["the member's OSp"]
    CLAUDE["CLAUDE.md<br/>the eight step titles"] -->|"points here"| ME

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class ME here;
```

---

## Commands

Every task runs in the `cgs` environment of the root `pixi.toml`; protoTw has no `lint`, `test`,
`bump-build` or `check-*` task of its own, because it holds no code but its three scripts.

```bash
pixi install -e cgs                       # after touching pixi.toml
pixi run cgitsync status                  # the whole tree, members included: errors=0
pixi run xos members status               # every member on HT-BETA: changes, to push, to pull
pixi run xos status                       # every worktree, then each Operating Space: changes, to push, to pull; last line yes/no
pixi run xos commit <OSp> -m "..." [--dry-run]   # one space, one message, checked first (MetaDevSpace.md §2.1); --push only on the owner's word
pixi run agentic --check                  # the manifest's owner commands and CLAUDE.md's orders agree
pixi run bump-version {major,minor,patch} [--dry-run]   # MetaDevSpace's version (Versioning.md)
python3 .agent/.distant/dev-sync/scripts/tree_integrity.py --repo <repository>   # AgentConduct §4.5

pixi run xos members pull --rebase [member ...]   # unpushed commits replayed on origin's HT-BETA

pixi run -m <member> lint                 # a member's own gates, as its pixi.toml declares them
pixi run -m <member> test
```

What each member declares (2026-12-18): `lint` and `test` in all six; `bump-build` in ComplexGitSync
and HydrologicalTwinAlphaSeries; `check-spectree`, `check-oo` in ComplexGitSync and atCGS,
`check-ceilings`, `check-tickets` in ComplexGitSync. A member's `bump-version` calls a script of its
own `.dev`, which is not mounted here: it is not run from protoTw (step 4).

**Installing the tree** is the root [README.md](../../../README.md), *Install*; it is not restated
here. Once per clone, in the root and in each `.agent/.local` mount an agent writes:
`python3 .agent/.distant/dev-sync/scripts/tree_integrity.py --install-hook` (hooks are not cloned).

## Where a change may land

| Place | Repositories | Written with | Its rules |
|---|---|---|---|
| **MetaDevSpace's own** | the root `protoTw` (`HT-BETA`); `.agent/.local/{.dev,.localSpec,.claude}`, `.omniscience` (`MetaDevSpace_HT-BETA`); the memory | `pixi run xos commit MetaDevSpace -m "..."` (it calls `cgitsync commit --all`; the memory stays `cgitsync`'s own) | this file, [MetaDevSpace.md](../.localSpec/MetaDevSpace.md), [Versioning.md](Versioning.md) |
| **A member** | adminSys, sshKeyGen, atCGS, ComplexGitSync, cawaqs, HydrologicalTwinAlphaSeries, HydrologicalTwinBetaSeries, each on its own `HT-BETA` | `pixi run xos commit <member> -m "..."` (`xos members commit` is kept one minor, then removed) | the member's own `CLAUDE.md` and `.localSpec`, read with `pixi run xos open <OSp> --repo .claude` and `--repo .localSpec` (the `CLAUDE.md` link at a member's root points into a mount that is not cloned here); they win for the member's files |
| **Another OSp's planning** | `.xos/<repo>/<OSp>/`, a worktree of `<project>_HT-BETA` | `pixi run xos commit <OSp> -m "..."` (its `.xos/` worktrees); a transfer: `xos transfer --apply --commit` | that OSp's rules; written only by `merge request` or an owner's word naming it ([MetaDevSpace.md](../.localSpec/MetaDevSpace.md) §2) |

cawaqsviz is on its own line and is never written; ht-synthcase-1 is on its own `HT-BETA` since
2026-12-22. The tickets of both are hosted in `DevTickets/hosted/<member>/`. A member's work that needs its own spec or planning changed becomes a
dependency ticket, `DevTickets/dependencies/<OSp>/`, never an edit of that OSp's planning.

## Before committing — this project's own fill-ins

Do all of these as part of the change, not as a follow-up. The shape is
[AgentConduct.md](../../.distant/dev-sync/AgentConduct.md) §1.

1. **Lint and tests pass, in each place the change touched.**
   - A member: `pixi run -m <member> lint` and `pixi run -m <member> test`, and every other check its
     own rules ask before a commit (`check-spectree`, `check-oo`, `check-ceilings`, …). A failure that
     was already there before the change is named in the report, not hidden.
   - MetaDevSpace's scripts (`xos.py`, `agentic.py`, `bump_version.py`), which have no test suite yet
     ([audit.md](../.localSpec/audit.md)): `python3 -I -m py_compile .agent/.local/.dev/scripts/*.py`,
     then the dry run of what changed (`pixi run xos --version`, `xos spaces`, `xos list`,
     `xos transfer ...` without `--apply`, `bump-version patch --dry-run`).
   - Any change to `CLAUDE.md` or to the manifest: `pixi run agentic --check`.
2. **The build counter.** MetaDevSpace has none. A member that has `bump-build` (ComplexGitSync,
   HydrologicalTwinAlphaSeries) gets `pixi run -m <member> bump-build` for any change under its
   `src/`, as its own rules say: it is the worker's step and its script is in the member.
3. **`pixi run cgitsync status`, from protoTw's root, shows `errors=0`**; `pixi run xos members
   status` shows every member on `HT-BETA`; `pixi run xos status` ends `everything committed and pushed: yes`, or names
   the spaces whose work the report does not. `pixi run xos members pull` comes **before** writing a member, and
   `pixi run xos members pull --rebase <member>` after its commit and before its push: the same
   `HT-BETA` is checked out in its own OSp and by DEV1 ([MetaDevSpace.md](../.localSpec/MetaDevSpace.md)
   §2). A conflict it reports is named in the report and left to the owner.
4. **The version.**
   - MetaDevSpace: `pixi run bump-version {major,minor,patch}` when its public interface moved (the
     tree, `merge request`, `xos`: [Versioning.md](Versioning.md) §1), never otherwise; tickets, rules
     and prose move no version. The level is the orchestrator's call; never hand-edit a version field.
   - A member: **never bumped from protoTw** ([MetaDevSpace.md](../.localSpec/MetaDevSpace.md) §5;
     owner, 2026-12-18). The orchestrator decides the level its rules call for and the report lists it
     as owed: `bump-version <level>`, its CHANGELOG entry, its PDFs if it has docs, its tag, all made
     in the member's own OSp.
5. **Docs.** MetaDevSpace has no built document. A member's built docs are rebuilt with its bump, in
   its OSp (step 4).
6. **The spec.** When what MetaDevSpace does moves (its tree, `xos`, `merge request`, who writes
   where), [MetaDevSpace.md](../.localSpec/MetaDevSpace.md) changes in the same change. When a
   member's architecture moves, its spec lives in its own `.localSpec`: a dependency ticket asks for
   the update.
7. **A new command.** An `xos` command or flag: the root [README.md](../../../README.md)'s
   *Commands* table, `xos.py`'s own help, and [MetaDevSpace.md](../.localSpec/MetaDevSpace.md) where
   it changes a step. An owner command: a row in [AgenticManifest.md](../.localSpec/AgenticManifest.md)'s
   *Owner commands* and a `## When the owner says` section in [CLAUDE.md](../.claude/CLAUDE.md), in
   the same change, checked by `pixi run agentic --check`. A member's command: where the member's
   own rules say.
8. **Deliver the commit messages.** First run `tree_integrity.py --repo <repository>` for every
   repository the change touched: while it refuses, no message is delivered
   ([AgentConduct.md](../../.distant/dev-sync/AgentConduct.md) §4.5); `xos commit` runs it itself in each
   dirty repository before it writes, and refuses on failure.

   **One message per Operating Space touched, used unchanged in every repository of that Operating
   Space** (this project's exception to AgentConduct §1 step 4, as `merge request` already does,
   [MetaDevSpace.md](../.localSpec/MetaDevSpace.md) §3 step 4): each starts with that project's name
   and version, three lines at most, plain English, and holds **no apostrophe, no double quote, no
   backtick and no `$`** ([AgentConduct.md](../../.distant/dev-sync/AgentConduct.md) §2).
   - MetaDevSpace: `MetaDevSpace-<version>`, the version of the root `pixi.toml` after step 4
     ([Versioning.md](Versioning.md) §5: not `protoTw-`). `xos commit MetaDevSpace -m "..."` commits every
     repository of the space with it (through `cgitsync commit --all`) and checks it.
   - A member: `<its project>-<its current version>`, read from its own `pixi.toml` (no bump from
     here), for `pixi run xos commit <member> -m "..."`, which checks it (name, version, no quote
     character, three lines).
   - Another OSp's planning: the messages `merge request` §3 step 4 gives; `xos commit <OSp>` or
     `xos transfer --apply --commit` commits them.

   Deliver them as text in the report. **Whether to commit and whether to push is the owner's call**,
   each time: `xos commit ... --push`, `cgitsync push [--private]` and `xos members push` only on the owner's word.

## The pair rule — this project's fill-in

The rule in full is [AgentConduct.md](../../.distant/dev-sync/AgentConduct.md) §4. Implementing a
ticket from [DevTickets/openTickets/](DevTickets/openTickets/) (or a hosted member's `openTickets/`)
takes a worker that makes the change and an independent orchestrator that quotes it against the
steps above, makes the version call for MetaDevSpace (and states the level owed by each member),
writes the record (`pixi run cgitsync self-history add`; its score is out of 100, 33 spec respect +
33 gating + 34 quality, always shown with its maxima) and proposes the messages of step 8. Drafting,
ranking or closing a ticket is orchestration already and needs no second orchestrator.

**The orders are in [CLAUDE.md](../.claude/CLAUDE.md)**, *When the owner says `implement <ticket>`*;
they are not restated here. **The gate**: `cgitsync commit --private` refuses a planning ticket
archived on or after 2026-10-09 in `.agent/.local/*/DevTickets/archive` with no orchestrator's record,
unless it opens with `> **Dropped — YYYY-MM-DD, owner's decision.**`. protoTw has no
`check-tickets` task: that refusal is the gate.

**Lanes run without isolation, on disjoint files** (owner, 2026-12-18). The Agent tool's
`isolation: "worktree"` copies only protoTw's light root, so a lane in a member would get an empty
copy. Each lane is therefore a worker in the main tree, launched at once with the others, owning
files no other lane touches (a different member, or disjoint files of one member). Two lanes that
would edit one file are one lane. This is this project's departure from AgentConduct §4.3's isolated
copies: what isolation protects (a failing check traced to one lane) is kept by checking each lane on
its own files, and no working copy is ever made inside the tree, so §4.5's leftover copies cannot
happen. `git worktree list` in the root shows the main tree only; the `.xos/` worktrees are `xos`'s
own and listed by `xos status`.

## Whose data this is, and attribution — this project's fill-ins

[AgentDataContract.md](../../.distant/dev-sync/AgentDataContract.md) states the owner's intent; the
signed record is under `.agent/.distant/dev-sync/agent-contracts/`, read by
`cgitsync self-history add`. [AgentConduct.md](../../.distant/dev-sync/AgentConduct.md) §3 states the
two attribution rules. This project's fill-ins:

- **No public front.** protoTw and every MetaDevSpace mount are private, so specs, tickets and
  records name the real vendor and model. In a member, the member's own rule applies (ComplexGitSync's
  public repositories, for one, write `vendor-name` and `model-name`).
- **No credit on a commit**, in any repository, MetaDevSpace's or a member's: no co-authorship
  trailer, no "generated with" line.
- **Accounting.** What each agent did goes in `.cgitsync/.memory/.self-history`, on
  `ComplexGitSync_MetaDevSpace_HT-BETA`, private; nothing in it is copied into a member or any public
  repository.

## Testing — this project's own layout

[DevSpecs.md](../../.distant/dev-sync/DevSpecs.md) *Testing* is the rule.

- MetaDevSpace's scripts have no suite yet: step 1's compile and dry runs stand in for it, and
  [audit.md](../.localSpec/audit.md) tracks the gap. A test added later lives in `.dev/tests/`, runs
  without network or live remote (a scratch clone of `.dev`, as `xos transfer` was first tried), and
  gets a pixi task in the root.
- A member's suite is its own, run with `pixi run -m <member> test`; its layout is in its own spec.
- `cgitsync status` from protoTw's root is the dogfooding check (AgentConduct §1 step 2): it proves
  the tree is still describable, members included.
