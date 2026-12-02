# Merge4XIntoMain Roadmap — how ORX and DEV1 bring `4X` into `main` with `cgitsync merge`

*Created: 2026-12-02*

## Abstract — read this first

**What this document is.** The coordination plan for one goal: `4X` merged into `main` across the whole CaWaQS
tree (the root, 17 libraries and `scripts`) by the owner's own `cgitsync merge 4X --into main`, after `main`
moved on its own. It says who holds which ticket, who waits for whom, and the gates where the plan is synced. It
holds no design: each ticket holds its own.

**Why it exists.** `main` was not reached from `4X` before other contributors released on it: cawaqs 4.1.0 and
4.1.1 (2026-11-30 and 12-01), and a `libprint` 1.25 that is not 4X's `libprint` 1.25. The owner runs the merge
with `cgitsync` by hand, because this tree is the most complicated Operating Space there is to test it on
(short ticket [merge-4XintoMain](../archive/.closedUserTicket/20261202_merge-4XintoMain.md)). Everything that
can be settled before that merge is DEV1's, so that the merge tests `cgitsync` and nothing else.

**What you will find.** §1 the roles. §2 how to read a ticket's name. §3 the state of the tree on 2026-12-02.
§4 the tickets, with what each waits for. §5 the gates. §6 the files two roles touch. §7 the working rules. §8
what is still open.

**Who it is for.** ORX and DEV1, and whoever picks this up in a later session.

**What you need to do with it.** Find your role in §4. Start the first ticket whose status is `ready`. Follow §7
at every commit.

```mermaid
graph LR
    subgraph DEV1["DEV1 — everything before the merge"]
        L["1-1 LibprintReconcile"] --> R["1-2 MergeRehearsal"]
        P["1-3 CgsPinForMain"]
    end
    X["ComplexGitSync HT-BETA:<br/>SharedMainLine released"] -->|"external"| P
    R -->|"G2"| M["1-4 Merge4XIntoMain (ORX)"]
    P -->|"G3"| M
    M -->|"G4"| Goal["main = 4X + main,<br/>released"]

    classDef done fill:#2E7D32,color:#fff,stroke:#111,stroke-width:2px;
    classDef ready fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    classDef waiting fill:#E0E0E0,color:#222,stroke:#777,stroke-width:1px;
    class L done;
    class R ready;
    class P,M,Goal,X waiting;
```

**Colors.** Green: archived. Blue: ready, every ticket it waits for is archived, so it can start now. Grey:
waiting. Whoever archives a roadmap ticket recolors its node and updates the *Status* column of §4 in the same
change (TICKETLIFECYCLE §8). *As of 2026-12-02: LibprintReconcile is archived (G1 reached), so MergeRehearsal is the one ticket ready. CgsPinForMain
waits for a ComplexGitSync release, which no ticket of this project can make.*

---

## 1. The roles

| Role | Holds | Who |
|---|---|---|
| **ORX** | The sync of the plans towards the goal: this roadmap, ticket reviews and ranks, the gates of §5, archiving, the answers to every decision that changes a shared rule, and the last ticket: the merge itself, run by hand with `cgitsync` | the owner |
| **DEV1** | Everything that can be done before the merge without moving any `main`: the `libprint` reconciliation on `cawaqs_4X`, a full rehearsal of the merge in a throwaway workspace, ComplexGitSync's request and the pin that brings its fix in | the agent, in the owner's sessions |

A role is a lane, not a person. Each ticket names one.

## 2. How to read a ticket's name

```
openTickets/<branch>_<priority>-<rank>_<ROLE>_<Name>_DevPlanTicket.md
            4X_1-1_DEV1_LibprintReconcile_DevPlanTicket.md
```

- `<branch>` is `4X`: every ticket's work lands on `4X` and `cawaqs_4X`, as for any CaWaQS ticket. The ORX ticket
  is the owner's merge into `main`, the one way `main` is reached (DevTickets README §2).
- `<ROLE>` is `ORX` or `DEV1` (TICKETLIFECYCLE §2.4). Within a role, the rank is the order of work. Between roles,
  the *Waits for* column of §4 says who waits for whom.
- On archiving, the branch, rank and role are dropped: `archive/YYYYMMDD_<Name>_DevPlanTicket.md`.

## 3. The tree on 2026-12-02

Measured after `git fetch` in every repository, and by trial merges in throwaway clones (no working tree of the
development workspace was touched).

| Repository | `4X` / `cawaqs_4X` against `origin/main` | What the merge does |
|---|---|---|
| cawaqs root | 13 ahead, 7 behind (base `943eeac`) | Conflicts in `src/param_caw.h`, `src/Makefile`, `src/input.y`, `CITATION.cff`, `README.md`: the resolution guide is in Merge4XIntoMain §2 |
| `libprint` | 1 ahead, 2 behind (base `819ee66`) | Conflicts in `src/function_lprint.h` and `src/usual_functions.c`: two different `libprint` 1.25 (LibprintReconcile §1) |
| `scripts` | 1 ahead, 0 behind | `main` takes `scripts` 1.0.0 (Merge4XIntoMain OD4) |
| `libaq`, `libfp`, `libio`, `libnsat`, `libspa` | 0 ahead, 2 behind | Nothing to merge: `main` already holds `cawaqs_4X` |
| the 11 other libraries | even | Nothing to merge |

**One blocker is not in CaWaQS.** `pixi run cgitsync merge 4X --into main --dry-run` (cgitsync 8.18.1) refuses
for all 18 libraries and `scripts`: it derives their target for the project branch `main` as a branch named
`cawaqs` (`git_branch.private_local_branch`: `main` gives `<project>`), when a shared repository's `main` line is
its own `main`. It also refuses the root, which has no local `main` yet. The request is
[HT-BETA-20261202_SharedMainLine](../dependency/CGS/HT-BETA-20261202_SharedMainLine.md).

## 4. The tickets, and who waits for whom

| Ticket | Role | Status | Waits for | Unblocks | What the goal needs from it |
|---|---|---|---|---|---|
| [LibprintReconcile](../archive/20261202_LibprintReconcile_DevPlanTicket.md) | DEV1 | done (**archived 2026-12-02: gate G1 reached**) | — | MergeRehearsal | `libprint`'s `cawaqs_4X` holds `main`, at 1.26, so its merge into `main` is a fast-forward |
| [4X_1-2 MergeRehearsal](../openTickets/4X_1-2_DEV1_MergeRehearsal_DevPlanTicket.md) | DEV1 | ready | LibprintReconcile archived (G1) | Merge4XIntoMain | The resolution guide checked: the merged tree builds and its regression cases match `main`'s |
| [4X_1-3 CgsPinForMain](../openTickets/4X_1-3_DEV1_CgsPinForMain_DevPlanTicket.md) | DEV1 | waiting | A ComplexGitSync `HT-BETA` release that carries SharedMainLine (external) | Merge4XIntoMain | The `cgs` environment pins that release, and the dry run plans `main <- cawaqs_4X` for every library |
| [4X_1-4 Merge4XIntoMain](../openTickets/4X_1-4_ORX_Merge4XIntoMain_DevPlanTicket.md) | ORX | waiting | G2 and G3 | the goal (G4) | The merge, its release, and `4X` following `main` again |

**The two DEV1 chains run side by side.** CgsPinForMain touches only `pixi.lock`, and LibprintReconcile and
MergeRehearsal never touch it.

## 5. The gates — where ORX syncs the plan

| Gate | When | ORX does |
|---|---|---|
| **G0** (reached 2026-12-02) | This roadmap is written | The four answers of 2026-12-02 are recorded in the closed short ticket; the request goes to ComplexGitSync (§8) |
| **G1** (reached 2026-12-02) | LibprintReconcile archived | Check `libprint` 1.26 on `cawaqs_4X` is pushed. MergeRehearsal may start |
| **G2** | MergeRehearsal archived | Read its report. If `origin/main` or `4X` moved since, the rehearsal is redone before G4 (§7, rule 3) |
| **G3** | CgsPinForMain archived | The dry run is clean on ORX's machine |
| **G4** | Merge4XIntoMain archived | Stamp and archive this roadmap (TICKETLIFECYCLE §8) |

At each gate ORX re-ranks the pile, updates §4, and commits the change in `.dev` with one message.

## 6. Where the roles touch the same files

| File | DEV1 | ORX |
|---|---|---|
| `src/Makefile` (root) | LibprintReconcile: `V_LP=1.26`, through `bump-build libprint` | Merge4XIntoMain: the `V_CAW` conflict and the release |
| `pixi.toml`, `src/param_caw.h`, `CITATION.cff`, `README.md` | LibprintReconcile's patch release, by its orchestrator | Merge4XIntoMain: the conflicts and the release |
| `pixi.lock` | CgsPinForMain | — |
| `libprint` `src/` | LibprintReconcile | — (fast-forward) |

Each row is in commit order: DEV1's tickets land on `4X` before the merge starts, so ORX merges what they
committed.

## 7. Working rules

1. **No `main` moves before Merge4XIntoMain.** DEV1 never checks out, merges into or pushes a `main` in the
   development workspace. Its rehearsal runs in a throwaway workspace and pushes nothing.
2. **One commit message per change**, `cawaqs-<SemVer>`, used unchanged in every repository the change touches.
   DEV1 delivers it; the owner commits and pushes (AgentConduct §1, §2).
3. **The rehearsal is only valid for the tips it rehearsed.** It records the commit of `origin/main` and of `4X`
   in every repository. If either moves before the merge, ORX asks for it again.
4. **Each DEV1 ticket follows the implement orders** of `CLAUDE.md`: worker, orchestrator, owner's decisions
   asked first. A lane touching `libprint` never runs in parallel.
5. **What the merge teaches about `cgitsync` goes to ComplexGitSync**, as a request in `dependency/CGS/`, never
   as a workaround in CaWaQS.
6. **Only ORX edits this file**, except that whoever archives a roadmap ticket recolors its node and sets its
   *Status* in §4, in the same change.

## 8. Open points for ORX

- **The request to ComplexGitSync.** SharedMainLine waits in `dependency/CGS/` for ORX to transfer it to
  ComplexGitSync's own tickets (`HT-BETA`). CgsPinForMain cannot start before that release.
- **`main` holds still from G2 to G4.** The other contributors to `main` are asked not to merge into it between
  the rehearsal and the merge (§7, rule 3).
- **Deferred until this goal is reached** (cawaqs 4.3.0 and 4.3.1): `make_Cawaqs_from_branches.sh -b <absent>`
  falling back to `main`. It becomes a ticket once `main` holds `scripts` 1.0.0.
