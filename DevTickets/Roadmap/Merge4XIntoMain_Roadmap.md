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
    X["ComplexGitSync 9.0.0:<br/>StrictDerivedBranch"] -->|"external: MR0, MR1"| Q
    subgraph DEV1["DEV1 — everything before the merge"]
        L["1-1 LibprintReconcile"] --> Q["1-2 MainMergeReadiness<br/>cawaqs opened everywhere,<br/>scripts build on it"]
        Q -->|"G2"| R["1-3 MergeRehearsal"]
    end
    R -->|"G3"| M["1-4 Merge4XIntoMain (ORX)"]
    M -->|"G4"| Goal["main = 4X + main,<br/>released"]

    classDef done fill:#2E7D32,color:#fff,stroke:#111,stroke-width:2px;
    classDef ready fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    classDef waiting fill:#E0E0E0,color:#222,stroke:#777,stroke-width:1px;
    class L done;
    class Q ready;
    class R,M,Goal,X waiting;
```

**Colors.** Green: archived. Blue: ready, every ticket it waits for is archived, so it can start now. Grey:
waiting. Whoever archives a roadmap ticket recolors its node and updates the *Status* column of §4 in the same
change (TICKETLIFECYCLE §8). *As of 2026-12-02: LibprintReconcile is archived (G1 reached). MainMergeReadiness, added the same day, is the one
ticket ready, for its steps MR2 to MR4. Its MR0 and MR1 wait for ComplexGitSync 9.0.0 (StrictDerivedBranch), which
no ticket of this project can make. MergeRehearsal waits for it. CgsPinForMain is dropped, and its pin step is now
MainMergeReadiness MR0.*

---

## 1. The roles

| Role | Holds | Who |
|---|---|---|
| **ORX** | The sync of the plans towards the goal: this roadmap, ticket reviews and ranks, the gates of §5, archiving, the answers to every decision that changes a shared rule, and the last ticket: the merge itself, run by hand with `cgitsync` | the owner |
| **DEV1** | Everything that can be done before the merge without moving any `main`: the `libprint` reconciliation on `cawaqs_4X`, the `cawaqs_main` line opened in every library with the scripts building on it, and a full rehearsal of the merge in a throwaway workspace | the agent, in the owner's sessions |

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

**The blocker is CaWaQS's own (owner, 2026-12-02).** `pixi run cgitsync merge 4X --into main --dry-run`
(cgitsync 8.18.1) refuses the 17 libraries and `scripts` because their `main` line, `cawaqs` in 8.18.1, exists nowhere. It
also refuses the root, which has no local `main` yet. The GitTree names a library's line for CaWaQS's `main`
`cawaqs` up to cgitsync 8.18.1, the historic `make_Cawaqs.sh` builds on each library's own `main`, and
`make_Cawaqs_from_branches.sh -p cawaqs -b main` asks for `cawaqs_main`. The owner then made the rule strict:
`<project>_<branch>` with no exception for `main`, so the line is `cawaqs_main` from cgitsync 9.0.0 (StrictDerivedBranch). The request
[HT-BETA-20261202_SharedMainLine](../dependency/CGS/HT-BETA-20261202_SharedMainLine.md) was answered by ComplexGitSync
with no change: `cgitsync branch create main` opens the line, and the merge then runs. The owner's convention, and
the work, are in MainMergeReadiness: a library's reference branch is named after the project, and its `main`
follows `cawaqs_main`. In the table above, "against `origin/main`" stays right for the libraries, because `cawaqs_main`
starts at that commit.

## 4. The tickets, and who waits for whom

| Ticket | Role | Status | Waits for | Unblocks | What the goal needs from it |
|---|---|---|---|---|---|
| [LibprintReconcile](../archive/20261202_LibprintReconcile_DevPlanTicket.md) | DEV1 | done (**archived 2026-12-02: gate G1 reached**) | — | MergeRehearsal | `libprint`'s `cawaqs_4X` holds `main`, at 1.26, so its merge into `main` is a fast-forward |
| [4X_1-2 MainMergeReadiness](../openTickets/4X_1-2_DEV1_MainMergeReadiness_DevPlanTicket.md) | DEV1 | ready | ComplexGitSync 9.0.0, for MR0 and MR1 only (external). **Added 2026-12-02** | MergeRehearsal (G2) | `cawaqs_main` in every library and `scripts`, the scripts and `make_Cawaqs.sh` building the `main` line on it, the dry run clean |
| [4X_1-3 MergeRehearsal](../openTickets/4X_1-3_DEV1_MergeRehearsal_DevPlanTicket.md) | DEV1 | waiting | LibprintReconcile (G1, archived) and MainMergeReadiness (G2) | Merge4XIntoMain (G3) | The resolution guide checked: the merged tree builds and its regression cases match `main`'s |
| [4X_1-4 Merge4XIntoMain](../openTickets/4X_1-4_ORX_Merge4XIntoMain_DevPlanTicket.md) | ORX | waiting | G3 | the goal (G4) | The merge, its release, each library's `main` following `cawaqs_main`, and `4X` following `main` again |

**Dropped:** [CgsPinForMain](../archive/20261202_CgsPinForMain_DevPlanTicket.md) (2026-12-02, owner): it waited for a
ComplexGitSync release that the merge does not need.

**DEV1's tickets run one after the other.** The rehearsal runs on the tree the owner will merge, so it waits for
MainMergeReadiness (owner, 2026-12-02).

## 5. The gates — where ORX syncs the plan

| Gate | When | ORX does |
|---|---|---|
| **G0** (reached 2026-12-02) | This roadmap is written | The four answers of 2026-12-02 are recorded in the closed short ticket; the request goes to ComplexGitSync (§8) |
| **G1** (reached 2026-12-02) | LibprintReconcile archived | Check `libprint` 1.26 on `cawaqs_4X` is pushed. MergeRehearsal may start |
| **G2** | MainMergeReadiness archived | `cawaqs_main` is pushed in every library and `scripts`, and the dry run is clean on ORX's machine. MergeRehearsal may start |
| **G3** | MergeRehearsal archived | Read its report. If `origin/main`, `cawaqs_main` or `4X` moved since, the rehearsal is redone before G4 (§7, rule 3) |
| **G4** | Merge4XIntoMain archived | Stamp and archive this roadmap (TICKETLIFECYCLE §8) |

At each gate ORX re-ranks the pile, updates §4, and commits the change in `.dev` with one message.

## 6. Where the roles touch the same files

| File | DEV1 | ORX |
|---|---|---|
| `src/Makefile` (root) | LibprintReconcile: `V_LP=1.26`, through `bump-build libprint` | Merge4XIntoMain: the `V_CAW` conflict and the release |
| `pixi.toml`, `src/param_caw.h`, `CITATION.cff`, `README.md` | LibprintReconcile's patch release, by its orchestrator | Merge4XIntoMain: the conflicts and the release |
| `src/make_Cawaqs.sh`, and `pixi.lock` (the `cgs` pin, MR0) | MainMergeReadiness (`make_Cawaqs_from_branches.sh` and `scripts` are only checked) | — (merged as they are) |
| `libprint` `src/` | LibprintReconcile | — (fast-forward) |

Each row is in commit order: DEV1's tickets land on `4X` before the merge starts, so ORX merges what they
committed.

## 7. Working rules

1. **No `main` moves before Merge4XIntoMain.** DEV1 never checks out, merges into or pushes a `main` in the
   development workspace. Its rehearsal runs in a throwaway workspace and pushes nothing. Opening `cawaqs_main` and the
   root's local `main` (MainMergeReadiness MR1) moves no `main`: it creates branches at their tips.
2. **One commit message per change**, `cawaqs-<SemVer>`, used unchanged in every repository the change touches.
   DEV1 delivers it; the owner commits and pushes (AgentConduct §1, §2).
3. **The rehearsal is only valid for the tips it rehearsed.** It records the commit of `origin/main` (the root) or
   `origin/cawaqs_main` (a library) and of `4X` in every repository. If either moves before the merge, ORX asks for it again.
4. **Each DEV1 ticket follows the implement orders** of `CLAUDE.md`: worker, orchestrator, owner's decisions
   asked first. A lane touching `libprint` never runs in parallel.
5. **What the merge teaches about `cgitsync` goes to ComplexGitSync**, as a request in `dependency/CGS/`, never
   as a workaround in CaWaQS.
6. **Only ORX edits this file**, except that whoever archives a roadmap ticket recolors its node and sets its
   *Status* in §4, in the same change.

## 8. Open points for ORX

- **The request to ComplexGitSync is answered (2026-12-02).** SharedMainLine was transferred and closed there. The
  owner then made the naming rule strict: a shared dependency is on `<project>_<branch>` for every branch, so the
  line for CaWaQS's `main` is `cawaqs_main`. ComplexGitSync's StrictDerivedBranch carries it, first in DEV2's lane of
  the HTBS roadmap, as a MAJOR release (9.0.0). MainMergeReadiness MR0 moves the `cgs` pin to it. The copy in
  `dependency/CGS/` waits for ORX to move it out.
- **`main` holds still from G2 to G4.** The other contributors to `main` are asked not to merge into it between
  the rehearsal and the merge (§7, rule 3).
- **Deferred until this goal is reached** (cawaqs 4.3.0 and 4.3.1): `make_Cawaqs_from_branches.sh -b <absent>`
  falling back to `main`. It becomes a ticket once `main` holds `scripts` 1.0.0.
