# HumanOverride — `commit --human` replaces `--owner-override`, and its reason is optional

*Created: 2026-12-03*

*Branch: HT-BETA*

> **Implemented — 2026-12-03 (`cgitsync-9.2.0`), by one worker (lane HUMAN) and a launched orchestrator; every decision was
> answered before the first edit.** The release is **MINOR, by a second owner exception** to the rule that a removed
> documented flag is MAJOR (`CHANGELOG.md` and `Versioning.md` say so). HTBS pins a release of 9.2.0 or later. Gate G9 is reached.

> **From the owner, ORX, 2026-12-03** (short ticket [human-override](.closedUserTicket/20261203_human-override.md),
> closed with this plan). Four answers: the old flag is **removed**; the ticket is **pile 1, before
> [HtbsReady](../openTickets/HT-BETA_1-6_ORX_HtbsReady_DevPlanTicket.md)**, which now waits for it (gate G9 of the
> [HTBS roadmap](../Roadmap/HTBS_Roadmap.md)); `--human` alone is the default reason, recorded as typed; the override is
> presented in the tutorials from the start.

## Abstract — read this first

**The one-line version.** The flag that lets a person commit past the pair gate is renamed `--human`, so it says who
uses it, and it takes its reason or not: `--human` alone means `--human "human override of the agentic"`.

**What this document is.** Three steps (H1 the flag, H2 the wording where the old name is written, H3 the tutorials),
their acceptance, one lane, and the decisions the owner answers before the first edit.

**Why it exists.** [PairGateOwnerBypass](20261203_PairGateOwnerBypass_DevPlanTicket.md) shipped
`commit --owner-override "<reason>"` in 9.1.0. The owner wants the flag to name the person, not a role, and to type
nothing more than `--human` when the reason is obvious. A new user must meet it in the first tutorials, because the
pair gate stops their first commit as soon as a ticket is archived.

**Who it is for.** DEV2 and the orchestrator. Every decision is answered (§5).

**What you need to do with it.** Implement H1 and H2 as one lane. H3 is a few paragraphs in the same lane,
because the tutorials are files of the root repository.

```mermaid
graph LR
    P["PairGateOwnerBypass<br/>--owner-override (9.1.0)"] --> H["HumanOverride<br/>YOU ARE HERE"]
    H --> H1["H1 --human [REASON]<br/>old flag removed"]
    H --> H2["H2 API, log, digest,<br/>specs, user guide"]
    H --> H3["H3 tutorials<br/>1 and 2"]
    H --> R["HtbsReady (ORX)<br/>waits: G9"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class H here;
```

---

## 1. Steps

- **H1. The flag.** `cli/write_options.py` `add_owner_override` becomes `add_human_override`: `--human [REASON]`,
  `nargs="?"`, `const` the default reason, `default=None`. One constant holds the text
  `human override of the agentic`, in one place (single implementation; the CLI and the API read it). `--owner-override`
  is removed: argparse refuses it, with no alias (owner). A reason that is given and blank (`--human " "`) is refused with
  `--human needs a reason or none`, before anything is read, as the blank `--owner-override` was.
- **H2. Every place the old name is written.**
  - API: `ComplexGitSyncClient.commit(..., human: str | None = None)` and `TreeCommands.commit`, replacing
    `owner_override`. `None` runs the gate; a string (the CLI passes the default when `--human` has no value) skips
    `gate.require` and nothing else. The Python caller who wants the default imports the constant.
  - The printed line becomes `pair gate skipped by a human: <reason>`; the run-log key `owner_override` becomes `human`
    (a typed reason and the default are logged alike, D3); the ledger keeps the reason through `argv`, which now holds
    `--human` as typed, or alone.
  - Text: the digest line (an agent never passes `--human`, and the gate's refusal never suggests it), the
    AdditionalSpecs section F1, the user guide and API docs, `CHANGELOG.md`, `Versioning.md`'s note if the level moves,
    and the tests that name the old flag (`test_owner_override.py` becomes `test_human_override.py`, and the two
    `owner-override` checks of `test_ticket_gate.py`).
- **H3. The tutorials present it from the start.** [tutorial 1](../../../../../tutorials/01_first_multi_repo_workspace.md)
  §5 *What you have now* and [tutorial 2](../../../../../tutorials/02_working_with_a_tree.md) at its first `commit`
  (*Steps 4 and 5*) say, in a few lines: if cgitsync refuses a commit because the pair gate wants an orchestrator record,
  a person commits with `pixi run cgitsync commit "<message>" --human`, or `--human "<their reason>"`; the reason goes in
  the log and the ledger, never in the commit message; an agent never types it. `docs/Text/getting_started.tex` repeats
  it in *Day-to-day work*, and the user guide's `commit` paragraph is renamed. The `docs/` files are written by the lead,
  after the lane's merge.

## 2. Acceptance

- `commit "<message>" --human` on a tree with an archived ticket and no record commits, prints
  `pair gate skipped by a human: human override of the agentic`, and the `commit_start` event and the ledger `argv` hold
  it. `--human "hand merge"` does the same with that reason. Without `--human` the refusal is unchanged and does not name
  the flag.
- `--human " "` is refused, and nothing is read. `--owner-override "x"` is refused by argparse. The commit-message policy
  still refuses a bad message under `--human`.
- `ComplexGitSyncClient.commit` has `human` and no `owner_override`; a client call `human=HUMAN_REASON` skips the gate.
- Both tutorials show the flag, and every command block of them runs as written (the tutorial test, if one exists, passes).
- `pixi run lint`, `pixi run test`, `pixi run check-spectree`, `pixi run check-ceilings`, `cgitsync status` with
  `errors=0`. A grep of the tree for `owner.override` finds only history (archived tickets, the closed short ticket,
  `CHANGELOG.md`'s earlier entry).

## 3. Risks

- **A released flag is removed**, which Versioning calls MAJOR. The owner made it MINOR (9.2.0) by exception (TD1); the
  flag has been out since 9.1.0 and only the owner is told to type it.
- **`--human` alone is one keystroke.** It lowers the cost of skipping the pair gate. The digest line and the gate's
  silence about the flag keep agents off it; nothing in the tool can prove who typed it (the same limit as P1 of
  PairGateOwnerBypass).
- `cli/expert.py`, `orchestre/tree_commands.py` and `orchestre/client.py` have ceiling baselines. This change renames
  and removes lines; it must not add more than it frees, or the owner is asked for a raise.
- argparse prefix matching: with `--human` and no other flag that starts with `--h`, `--hum` also works, and `--help`
  is not affected; the test checks `--help` still prints.

## 4. Lanes

One lane, **HUMAN**, because the CLI, the API and the command are the same few lines of three files.

| Lane | Steps | Owns (alone) |
|---|---|---|
| **HUMAN** | H1, H2 (code, tests), H3 (the two tutorials) | `cli/write_options.py`, `cli/commit_command.py`, `cli/expert.py`, `cli/help_text.py`, `orchestre/client.py`, `orchestre/tree_commands.py`, `tests/`, `tutorials/01_*.md`, `tutorials/02_*.md`, `CHANGELOG.md` |

A second lane would edit one of those files, which is why there is none. **No shared interface** needs freezing except the
constant's name and place, which the orchestrator writes in AdditionalSpecs before the worker starts (W0).

**The waves.**

1. **W0, the orchestrator.** Writes the interface (the constant, the keyword `human`, the log key) in AdditionalSpecs, and
   the digest line.
2. **W1, the HUMAN worker**, in one worktree. Gate: the orchestrator quotes it against the eight steps.
3. **After the merge, the lead** writes `docs/` (user guide, API docs, getting started, PDFs rebuilt by the
   orchestrator's `bump-version`), `.agent/` and `.dev` (this ticket's archive, the roadmap, HtbsReady's wait).

## 5. Decisions for the owner

Answered by the owner, 2026-12-03:

| # | Question | Answer |
|---|---|---|
| D1 | The old flag | **Removed**, no alias |
| D2 | Where the ticket sits | **Pile 1, before HtbsReady** (`HT-BETA_1-5_DEV2`), gate G9 |
| D3 | The default reason | `--human` alone is `--human "human override of the agentic"`, **recorded exactly as a typed reason** (no marker) |
| D4 | Where it is presented | **At the beginning of the tutorials**, so a new user appropriates it |

Answered by ORX, 2026-12-03:

| # | Question | Answer |
|---|---|---|
| TD1 | The release level | **MINOR, 9.2.0, by a second owner exception** to the rule that a removed documented flag is MAJOR. The orchestrator runs `bump-version minor`; `CHANGELOG.md` and `Versioning.md`'s exception note say so, like the 9.1.0 one. HTBS pins a release of 9.2.0 or later |
| TD2 | Where the tutorials say it | **Both**: tutorial 1 §5 (met first) and tutorial 2 at its first `commit` (the command in context) |

No decision is open.
