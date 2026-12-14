# TowardsHtbsCheck — check the goal: the first HTBS release, on a GATE administered by adminSys

*Created: 2026-12-13*

*Branch: HT-BETA*

> **Roadmap:** [TowardsHTBS](../Roadmap/TowardsHTBS_Roadmap.md), step 2 (2027), role ORX, the last
> ticket of the roadmap. It waits for every other row.

> **Re-ranked 2026-12-14 (owner):** pile 2, rank 2, when the roadmap was cut into three steps. Its
> gates are now G7 to G10. Steps 0 and 1 have their own checks, PocCheck and HostAdminCheck. The
> GATE is HTB1, administered since step 1, and the GATE ticket is GateLevels, which replaces
> FirstGate.

## Abstract — read this first

**The one-line version.** ORX holds the gates G7 to G10 of the roadmap TowardsHTBS, and closes it
by checking the goal on the GATE. HTBS's first release is installed from its tag as the HTBS twin
account and logs in through atCGS. It is ALIVE (ht-synthcase-1 bit for bit), a USRX reads it and
cannot push, and its States verify through atCGS and ComplexGitSync. Each of the seven steps of
atCGS's note Road to HTBS is quoted with its evidence.

**What this document is.** The gates ORX opens (§1), the check of the goal (§2), the one lane (§3),
the decisions for the owner (§4), what stays out (§5).

**Why it exists.** A roadmap's goal is reached only when someone checks it as a whole (TICKETLIFECYCLE
§8). Here the work spans five projects, and adminSys can speak to the four others only through
`DevTickets/dependencies/`. ORX reads their state and records it here.

**Who it is for.** The owner, who holds ORX.

**What you need to do with it.** Pile 2, rank 2: stand-by until 2027. At each ticket review,
mark the gates reached (§1). Run §2 only
when every row of the roadmap is `done`.

```mermaid
graph LR
    G6["G6 hosts administered<br/>(step 1)"] --> G8["G8 gated hosts<br/>GateLevels"]
    G7["G7 roles readable<br/>atCGS 2.1.0"] --> G8
    G8 --> G9["G9 HTBS gated,<br/>cawaqs reached"] --> G10["G10 ALIVE, USRX,<br/>verified"]
    G10 --> C["§2 the check<br/>first HTBS release"]

    classDef gate fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class C gate;
```

---

## 1. The gates ORX opens

ORX marks a gate in the roadmap, with its date, when its evidence is there. It reads the state of
another project in that project itself, never by writing there.

| Gate | Reached when | Opens |
|---|---|---|
| **G7** roles readable | atCGS 2.1.0 released (RolesClarification archived there) | GateLevels, sshKeyGen's HostLevelKeys |
| **G8** gated hosts | GateLevels archived (steps 1 and 4 of the note, on HTB1) | the run on the GATE of HTBS's `htbs-gated-release`, point 1 |
| **G9** HTBS gated | HTBS logs in through atCGS on the GATE, and a DEVX session clones cawaqs at its tag (steps 2 and 3) | atCGS's `htbs-on-atcgs` point 2, HTBS's `htbs-gated-release` point 2 |
| **G10** ALIVE and verified | steps 5, 6 and 7 done in their projects | HTBS's `htbs-gated-release` point 4, then §2 |

G1 to G6 belong to steps 0 and 1. They are marked by PocCheck and HostAdminCheck.

## 2. The check of the goal

On the GATE, with the HTBS release tag installed from `htbs.cgs` as the HTBS twin account. Each line
is quoted with the command that was run and its output, the GATE named by its family only.

| # | Step of atCGS's note | Evidence |
|---|---|---|
| 1 | A real GATE | a fresh `asys plan` with the GATE declaration ends `0 to add, 0 to change` |
| 2 | HTBS has its atCGS gate | `@cgs OPX login HydrologicalTwinBetaSeries status` on the GATE |
| 3 | cawaqs reached | a DEVX session clones `gitlab:cawaqs/cawaqs` at `cawaqs-4.4.3` |
| 4 | The operator's host level | `docs/02` states it, and the OPX of HTBS reaches HTBS's account and nothing else as root |
| 5 | USRX proven | from another host, a USR on HTBS fetches, pulls and reads `status`; a push is refused |
| 6 | ALIVE | ht-synthcase-1 resimulated bit for bit on the GATE, with HTBS's README saying ALIVE |
| 7 | Verified | `omniscience verify` on an HTBS State answers through atCGS, and HTBS mounts a tagged atCGS release |
| 8 | The release | the HTBS tag is the one installed, and every dependency ticket of the roadmap is closed here with the line saying where it went |

## 3. The lane

**One lane, on purpose**: every line of §1 and §2 writes the same two files, the roadmap and §2 of
this ticket. ORX writes nothing in another project; a line that fails becomes a short ticket here,
or a dependency ticket for the project that owns it.

| Lane | Waits for | Owns | Delivers |
|---|---|---|---|
| **C1** check | every row of the roadmap `done` | `DevTickets/Roadmap/TowardsHTBS_Roadmap.md`, this ticket | §2 quoted, the roadmap stamped and archived with its deep copy, this ticket archived |

## 4. Decisions for the owner

- **D1 — The `.memory` risk** of atCGS's note (a DEVX's `.memory` key opens every twin's memory
  branch). Options: (a) accepted for the first release, with a team of one, and said in the
  release's notes; (b) fixed in atCGS before G10, which needs a dependency ticket for atCGS.
  *Recommendation: (a), unless a DEVX from outside the team is admitted (GateLevels D6). It was
  accepted for the proof of concept of step 0 (owner, 2026-12-14).* **Blocks:** G10.
- **D2 — Where the check is recorded for others.** Options: (a) only here, private; (b) here and in
  adminSys's CHANGELOG under *Ran on*, the GATE named by its family only. *Recommendation: (b).*
  **Blocks:** C1.

## 5. Out of scope

- Any work of the steps themselves: each lives in its own ticket or dependency ticket.
- atCGS's papers (Merkle-DAG ledger, signed register merges, range reconciliation, Merkle Search
  Trees). atCGS's note says they are not urgent for the first deployment.
- sshKeyGen's GitIdentities: not on the road to this release.
