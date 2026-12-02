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
    X["ComplexGitSync 9.x:<br/>SharedMainBranch,<br/>MergeIntoOpenLine"] -->|"external: MR0, MR4"| Q
    subgraph DEV1["DEV1 — everything before the merge"]
        L["1-1 LibprintReconcile"] --> Q["1-2 MainMergeReadiness<br/>installers build main<br/>on each library's main"]
        Q -->|"G2"| N["1-3 CgsReleasePin<br/>tool fixed on HT-BETA-v9.0.2"]
        N -->|"G2b"| R["1-4 MergeRehearsal"]
    end
    R -->|"G3"| M["1-5 Merge4XIntoMain (ORX)"]
    M -->|"G4"| Goal["main = 4X + main,<br/>released"]

    classDef done fill:#2E7D32,color:#fff,stroke:#111,stroke-width:2px;
    classDef ready fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    classDef waiting fill:#E0E0E0,color:#222,stroke:#777,stroke-width:1px;
    class L,Q,N,R,M,Goal,X done;
```

**Colors.** Green: archived. Blue: ready, every ticket it waits for is archived, so it can start now. Grey:
waiting. Whoever archives a roadmap ticket recolors its node and updates the *Status* column of §4 in the same
change (TICKETLIFECYCLE §8). *As of 2026-12-02, the goal is reached (G4): the owner merged `4X` into `main` by hand, release 4.4.0, and every ticket is archived. LibprintReconcile, MainMergeReadiness and CgsReleasePin are archived (G1, G2 and G2b reached). MergeRehearsal was dropped. The `cgs` pin is on ComplexGitSync 9.0.2, release branch `HT-BETA-v9.0.2`. CgsPinForMain is dropped.*

---

## 1. The roles

| Role | Holds | Who |
|---|---|---|
| **ORX** | The sync of the plans towards the goal: this roadmap, ticket reviews and ranks, the gates of §5, archiving, the answers to every decision that changes a shared rule, and the last ticket: the merge itself, run by hand with `cgitsync` | the owner |
| **DEV1** | Everything that can be done before the merge without moving any `main`: the `libprint` reconciliation on `cawaqs_4X`, the installers agreeing that CaWaQS's `main` uses each library's own `main`, and a full rehearsal of the merge in a throwaway workspace | the agent, in the owner's sessions |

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
also refuses the root, which has no local `main` yet. The three installers disagreed on a library's branch for
CaWaQS's `main`: the GitTree said `cawaqs` up to cgitsync 8.18.1, `make_Cawaqs_from_branches.sh -p cawaqs -b main`
says `cawaqs_main`, and the historic `make_Cawaqs.sh` builds on each library's own `main`. After a discussion with
collaborators, the owner settled it: a library's `main` is shared and never prefixed. `libprint`'s `main` serves
cawaqs `main` and prose-pa `main` alike, with no `cawaqs_main`. So `make_Cawaqs.sh` was right. ComplexGitSync
carries the rule (SharedMainBranch, 9.0.0) and a refusal that names `cgitsync branch create main`
(MergeIntoOpenLine), which together answer the request
[HT-BETA-20261202_SharedMainLine](../dependencies/ComplexGitSync/HT-BETA-20261202_SharedMainLine.md). MainMergeReadiness brings
the scripts and the `cgs` pin to it.

## 4. The tickets, and who waits for whom

| Ticket | Role | Status | Waits for | Unblocks | What the goal needs from it |
|---|---|---|---|---|---|
| [LibprintReconcile](../archive/20261202_LibprintReconcile_DevPlanTicket.md) | DEV1 | done (**archived 2026-12-02: gate G1 reached**) | — | MergeRehearsal | `libprint`'s `cawaqs_4X` holds `main`, at 1.26, so its merge into `main` is a fast-forward |
| [MainMergeReadiness](../archive/20261202_MainMergeReadiness_DevPlanTicket.md) | DEV1 | done (**archived 2026-12-02: gate G2 reached**) | — | MergeRehearsal (G2) | every installer building CaWaQS's `main` on each library's own `main`, the `cgs` pin on 9.x, the dry run clean |
| [CgsReleasePin](../archive/20261202_CgsReleasePin_DevPlanTicket.md) | DEV1 | done (**archived 2026-12-02: gate G2b reached**) | — | MergeRehearsal (G2b) | the `cgs` environment, the development `.cgs` and the tool clone on `HT-BETA-v9.0.2`; the dry run read again and equal to 9.0.1's |
| [MergeRehearsal](../archive/20261202_MergeRehearsal_DevPlanTicket.md) | DEV1 | done (**archived 2026-12-02, dropped: the owner merged by hand without it; G3 passed over**) | — | Merge4XIntoMain (G3) | The resolution guide checked: the merged tree builds and its regression cases match `main`'s |
| [Merge4XIntoMain](../archive/20261202_Merge4XIntoMain_DevPlanTicket.md) | ORX | done (**archived 2026-12-02: gate G4 reached**) | G3 | the goal (G4) | The merge, its release, and `4X` following `main` again |

**Dropped:** [CgsPinForMain](../archive/20261202_CgsPinForMain_DevPlanTicket.md) (2026-12-02, owner): it waited for a
ComplexGitSync release that the merge does not need.

**DEV1's tickets run one after the other.** The rehearsal runs on the tree the owner will merge, so it waits for
MainMergeReadiness, then CgsReleasePin, so that the rehearsal runs on the tool the owner will merge with (owner, 2026-12-02).

## 5. The gates — where ORX syncs the plan

| Gate | When | ORX does |
|---|---|---|
| **G0** (reached 2026-12-02) | This roadmap is written | The four answers of 2026-12-02 are recorded in the closed short ticket; the request goes to ComplexGitSync (§8) |
| **G1** (reached 2026-12-02) | LibprintReconcile archived | Check `libprint` 1.26 on `cawaqs_4X` is pushed. MergeRehearsal may start |
| **G2** (reached 2026-12-02) | MainMergeReadiness archived | The installers agree, the `cgs` pin is on cgitsync 9.x, and the dry run is clean on ORX's machine. MergeRehearsal may start |
| **G2b** (reached 2026-12-02) | CgsReleasePin archived | The tool is fixed on `HT-BETA-v9.0.2` in the three places, and the dry run reads as it did on 9.0.1. MergeRehearsal may start |
| **G3** (passed over 2026-12-02: the owner merged without the rehearsal) | MergeRehearsal archived | Read its report. If `origin/main` or `4X` moved since, the rehearsal is redone before G4 (§7, rule 3) |
| **G4** (reached 2026-12-02) | Merge4XIntoMain archived | Stamp and archive this roadmap (TICKETLIFECYCLE §8) |

At each gate ORX re-ranks the pile, updates §4, and commits the change in `.dev` with one message.

## 6. Where the roles touch the same files

| File | DEV1 | ORX |
|---|---|---|
| `src/Makefile` (root) | LibprintReconcile: `V_LP=1.26`, through `bump-build libprint` | Merge4XIntoMain: the `V_CAW` conflict and the release |
| `pixi.toml`, `src/param_caw.h`, `CITATION.cff`, `README.md` | LibprintReconcile's patch release, by its orchestrator | Merge4XIntoMain: the conflicts and the release |
| `scripts`' `parse_project_branch.sh`, `pixi.lock` (the `cgs` pin, MR0), and `src/make_Cawaqs.sh` if MD2 says so | MainMergeReadiness | — (merged as they are) |
| `pixi.toml` and `pixi.lock` (the `cgs` branch), `.config/cawaqs-dev-4X.cgs` (the tool entry), `install.sh` (one comment) | CgsReleasePin | — (merged as they are) |
| `libprint` `src/` | LibprintReconcile | — (fast-forward) |

Each row is in commit order: DEV1's tickets land on `4X` before the merge starts, so ORX merges what they
committed.

## 7. Working rules

1. **No `main` moves before Merge4XIntoMain.** DEV1 never checks out, merges into or pushes a `main` in the
   development workspace. Its rehearsal runs in a throwaway workspace and pushes nothing. Creating the local `main`
   from `origin/main` (`cgitsync branch create main`, MainMergeReadiness MR4) moves no `main`.
2. **One commit message per change**, `cawaqs-<SemVer>`, used unchanged in every repository the change touches.
   DEV1 delivers it; the owner commits and pushes (AgentConduct §1, §2).
3. **The rehearsal is only valid for the tips it rehearsed.** It records the commit of `origin/main` and of `4X`
   in every repository. If either moves before the merge, ORX asks for it again.
4. **Each DEV1 ticket follows the implement orders** of `CLAUDE.md`: worker, orchestrator, owner's decisions
   asked first. A lane touching `libprint` never runs in parallel.
5. **What the merge teaches about `cgitsync` goes to ComplexGitSync**, as a request in `dependencies/ComplexGitSync/`, never
   as a workaround in CaWaQS.
6. **Only ORX edits this file**, except that whoever archives a roadmap ticket recolors its node and sets its
   *Status* in §4, in the same change.

## 8. Open points for ORX

- **The request to ComplexGitSync is answered (2026-12-02).** SharedMainLine was transferred and closed there. The
  owner then settled the naming rule: a library's `main` is shared and never prefixed, and every other line is
  `cawaqs_<B>`. ComplexGitSync's SharedMainBranch carries it as a MAJOR release (9.0.0), followed by MergeIntoOpenLine,
  both in DEV2's lane of the HTBS roadmap. MainMergeReadiness MR0 moves the `cgs` pin to that release. The copy in
  `dependencies/ComplexGitSync/` waits for ORX to move it out.
- **`main` holds still from G2 to G4.** The other contributors to `main` are asked not to merge into it between
  the rehearsal and the merge (§7, rule 3).
- **Deferred until this goal is reached** (cawaqs 4.3.0 and 4.3.1): `make_Cawaqs_from_branches.sh -b <absent>`
  falling back to `main`. It becomes a ticket once `main` holds `scripts` 1.0.0.
