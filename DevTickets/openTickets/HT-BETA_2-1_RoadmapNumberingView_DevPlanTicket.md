# RoadmapNumberingView — xos checks that a roadmap's ticket names and numbering stay coherent after a merge request, and prints where each ticket of a roadmap lives

*Created: 2026-12-20*

*Branch: HT-BETA*

> **Role:** none (MetaDevSpace's own work, not on the roadmap TowardsHTBS), priority 2, rank 1.
> **From:** the short ticket [roadmap-numbering-and-view](../archive/.closedUserTicket/20261220_roadmap-numbering-and-view.md),
> addressed by adminSys (plan RoadmapReadability, 2026-12-18) and transferred here by the plan
> [RoadmapTransfers](../archive/20261220_RoadmapTransfers_DevPlanTicket.md) on 2026-12-20.
> Implemented in this repository (`github:flipoyo/protoTw`): `scripts/xos.py` and its tests.

## Abstract — read this first

**The one-line version.** Two read-only commands, `pixi run xos check-roadmap <GOAL>` and
`pixi run xos road <GOAL>`, read a roadmap from its own Operating Space and each member's pile, and say
whether every ticket name matches one file and where each ticket lives; `merge request` runs the check
at its end.

**What this document is.** The plan of the short ticket's five points: the two commands, the rules the
check applies after a move, the row form `merge request` writes, and the stability of the hosted path.

**Why it exists.** After the transfers of 2026-12-18 one piece of work carried up to three names. ORX
compared names and dates by hand. MetaDevSpace moves the tickets, so it keeps the names coherent.

**Who it is for.** The owner, who runs `merge request` as ORX; the agent that runs it.

**What you need to do with it.** Read the *Decisions*, then run `implement HT-BETA_2-1_RoadmapNumberingView`.
It does not wait for the rank-1 plan of ht-synthcase-1, and nothing waits for it.

```mermaid
graph TD
    W0["W0 orchestrator<br/>MetaDevSpace.md section 2.2 frozen:<br/>row form, rules, outputs, exit codes"] --> LX["LX · xos.py<br/>check-roadmap, road, row parser"]
    W0 --> LT["LT · tests<br/>scratch roadmap and piles"]
    W0 --> LD["LD · docs<br/>README, dev guide, CLAUDE.md, audit"]
    LX --> G1{{"G1 · test-xos, dry runs on TowardsHTBS,<br/>agentic check"}}
    LT --> G1
    LD --> G1
    G1 --> W2["W2 orchestrator<br/>minor bump, record, one message"]

    classDef ready fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    classDef waiting fill:#E0E0E0,color:#222,stroke:#777,stroke-width:1px;
    class W0 ready;
    class LX,LT,LD,G1,W2 waiting;
```

*State of 2026-12-20. Blue: can start now. Grey: waiting.*

---

## 1. What the commands do (to be frozen in W0)

The roadmap lives in another Operating Space (TowardsHTBS in adminSys): both commands only **read**
it. They write nothing in the roadmap, in a pile or in a worktree; the rows stay edited by hand under
`merge request` step 3 (the owner as ORX).

**Where they read.** The roadmap by the same lookup as `xos roadmap <GOAL>` (`origin/<project>_HT-BETA`
after a `fetch`); with `--worktree`, the open `.xos/.dev/<OSp>/` copy instead, so a row just edited can
be checked before it is committed (D1). Each ticket's pile: the sender's `DevTickets/dependencies/<TO>/`
for a request; the receiver's `DevTickets/shortTickets/`, `openTickets/`, `archive/`,
`archive/.closedUserTicket/` on its planning branch; for a hosted member (`xos.toml` `[hosted]`) the same
four places under MetaDevSpace's `.dev` `DevTickets/hosted/<member>/`.

### 1.1 `xos check-roadmap <GOAL> [--worktree]`

The rules, from the short ticket's point 1 and 2:

| # | Rule | Reported as |
|---|---|---|
| R1 | Every ticket name in the roadmap's §3 matches **exactly one** file | `no-file <name>`, `several-files <name>` |
| R2 | A row whose Kind is not `request` cites the receiver's file name only: no `dependencies/` link and no `<step>-<rank>_` prefix, in the row or in the roadmap's prose | `old-name <name> at <line>` |
| R3 | Among requests still waiting (`dependencies/*/`), no two share a `<step>-<rank>` | `duplicate-rank <step>-<rank>` |
| R4 | A rank freed by a transfer is not reused (D2) | `reused-rank <step>-<rank>` |
| R5 | The count of requests waiting that the roadmap states equals the files found, if it states one (D3) | `count <stated> <found>` |

**Exit codes:** 0 coherent, 1 at least one finding (all listed), 2 the roadmap or a pile could not be
read (no goal found, a branch missing, no network after a fetch). Output: one `OK <GOAL>: <n> tickets`
line, or one `<rule> ...` line per finding, as the table above, then `FAIL <GOAL>: <k> findings`.

### 1.2 `xos road <GOAL> [--worktree]`

For each ticket of the roadmap, in the order of §3, one line: the Operating Space and the path of its
pile; its current file name; its state, one of `request` (waiting in the sender's `dependencies/`),
`short`, `open`, `archived` (in `archive/`, or `archive/.closedUserTicket/` for a short ticket). A
ticket with no file is `MISSING`. It ends with the counts per state. It exits 0 unless a pile cannot be
read (2). ORX compares it with the roadmap's *Status* column at each review (D4: it does not print the
*Status* itself).

### 1.3 The row form, which `merge request` step 3 writes

TowardsHTBS §3, rewritten by plan RoadmapReadability, is one table per Operating Space with the columns
Step, Ticket, Kind (`plan`, `short`, `request`, `own`, `check`), Role, Status, Waits for, Unblocks,
Needs. The parser reads that form only (D5): the Ticket cell is a link or a bare name. §3's text of
`merge request` step 3 states the form and that the section numbers 1 to 7 do not change, so *TowardsHTBS
§6* still holds. Step 4 of `merge request` gains: run `xos check-roadmap <GOAL> --worktree` and put its
last line in the report.

### 1.4 The hosted path (point 5)

`DevTickets/hosted/ht-synthcase-1/` in MetaDevSpace's `.dev` is stable: it is `xos.toml`'s `[hosted]`
value, and the commands read it from there, never from a literal. A member that gets its own planning
branch moves with `transfer ticket` and its `[hosted]` line goes; the roadmap's path for it then changes
in the same change as the move. MetaDevSpace.md says so, and the answer to adminSys is that it is stable
until that move.

## 2. Decisions for the owner

Nobody answers now; each is asked before the lane it blocks.

| | Question | Recommended | Blocks |
|---|---|---|---|
| **D1** | Does the check read the pushed branch, or may it read the worktree? | **Both:** `origin` by default (what ORX sees), `--worktree` for the check made before the commit | LX |
| **D2** | How does R4 know a rank was freed? A transferred request's file leaves `dependencies/` with its prefix stripped | **From the git history of the sender's planning branch** (`log --diff-filter=D` on `dependencies/`): read-only, nothing to keep. The alternative, a line of retired ranks in the roadmap's Log, would be one more thing written by hand | LX |
| **D3** | R5 (the count of requests waiting, open point 1 of TowardsHTBS) is settled today and has moved to the Log | **Check it only if the roadmap states one**, in a line the form of §1.3 names; silent otherwise | LX |
| **D4** | Does `road` print the roadmap's *Status* column beside the state it finds? | **No.** The short ticket says ORX compares the two; printing both hides the mismatch it exists to show | LX |
| **D5** | Does the parser also read the old row form (one table, no Kind column)? | **No.** Plan RoadmapReadability rewrites TowardsHTBS in the new form first; the parser fails with exit 2 and names the missing column | LX, LT |
| **D6** | Is the check run by `merge request` step 4 only, or also by `xos list`? | **Step 4 only.** `xos list` stays as it is; `check-roadmap` is the command ORX runs at a review | LD |
| **D7** | Version | **Minor bump** (two new commands, `pixi run bump-version minor`), as `xos commit` did | W2 |

## 3. Lanes

| Lane | Owns (no other lane touches these files) | Done when |
|---|---|---|
| **LX** code | `.agent/.local/.dev/scripts/xos.py`: `cmd_check_roadmap`, `cmd_road`, one shared reader of the roadmap's rows and one of the piles, the two sub-parsers and help text, the module docstring | compiles; `xos check-roadmap TowardsHTBS` and `xos road TowardsHTBS` run on the live roadmap and print what §1 says (the check may report real findings) |
| **LT** tests | `.agent/.local/.dev/tests/test_xos_roadmap.py` and its fixtures; no other file (the `test-xos` task already globs `test_xos*.py`) | one test per rule R1 to R5, one per state of `road`, the exit codes, `--worktree`, a hosted ticket; each on scratch repositories in a temporary directory, with a bare remote, no network and no member of the tree |
| **LD** docs | the root `README.md` (*Commands*); [MetaDevSpace-dev.md](../../MetaDevSpace-dev.md) (*Commands*); [audit.md](../../../.localSpec/audit.md) and [digest.md](../../../.localSpec/digest.md) (any line naming `roadmap` commands); [CLAUDE.md](../../../.claude/CLAUDE.md) (its `merge request` line and the commands list) | every place that lists the `xos` commands names the two new ones; the check of step 4 is in the order |

**The frozen interface.** In W0, before any lane starts, the orchestrator writes into
[MetaDevSpace.md](../../../.localSpec/MetaDevSpace.md) a new §2.2, *Reading a roadmap*, with §1.1's
rules and their output lines, §1.2's four states, the exit codes, the row form of §1.3 and the stable
path of §1.4; and in §3 step 3 and step 4 of `merge request` the row form and the check. LX codes
against it, LT tests against it, LD cites it. No lane edits MetaDevSpace.md. The roadmap is another
Operating Space's file: no lane writes it, and LT's roadmap is a fixture.

**Why three lanes.** Each lane writes its own files: `xos.py`, one test file, the prose. A single lane
would be LX alone only if it also wrote the tests; the one file both could edit would be `xos.py`'s
test-facing helpers, so LT imports `xos` and edits none of it.

**Waves and gates.**

| Wave | Who | Gate that closes it |
|---|---|---|
| W0 | orchestrator | MetaDevSpace.md §2.2 written, D1 to D6 answered in it |
| W1 | LX, LT, LD in parallel, no isolation, in the main tree ([MetaDevSpace-dev.md](../../MetaDevSpace-dev.md), *The pair rule*) | **G1:** `pixi run test-xos` passes; `python3 -I -m py_compile .agent/.local/.dev/scripts/*.py`; both commands run read-only on TowardsHTBS (`git status` unchanged in adminSys's worktree); `pixi run agentic --check`; `cgitsync status` `errors=0`; `xos members status` all on `HT-BETA` |
| W2 | orchestrator | `pixi run bump-version minor`; `tree_integrity.py` in every repository touched; the record with `cgitsync self-history add`; the ticket archived with its deep copy; one message |

The first use on the real roadmap comes after it lands, on the owner's word. No member is written and no
`.xos/` worktree is opened by this plan.

## 4. Done when

- `xos check-roadmap <GOAL>` reports a name with no file, an old name, a duplicate rank and a reused
  rank, and exits 0, 1 or 2 as §1.1 says;
- `xos road <GOAL>` prints each ticket's Operating Space, pile, file name and state;
- both write nothing, in the roadmap's Operating Space or elsewhere;
- MetaDevSpace.md §2.2 and §3, MetaDevSpace-dev.md, CLAUDE.md, the README and audit.md agree with it;
- `pixi run test-xos` passes; nothing committed or pushed without the owner's word.

## 5. Commit message (made only on the owner's word)

```
MetaDevSpace-0.6.0 xos check-roadmap GOAL reports a ticket name with no file, an old name, a duplicate or reused rank; xos road GOAL prints where each ticket of a roadmap lives, both read-only
merge request step 4 runs the check; MetaDevSpace.md 2.2 freezes the row form and the hosted path
Tests in .dev/tests/test_xos_roadmap.py
```
