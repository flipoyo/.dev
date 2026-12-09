# DevTickets — where HydrologicalTwinBetaSeries's tickets sit, and which branches they name

*Created: 2026-12-09*

*Fills in: ../../../.distant/ticket/TICKETLIFECYCLE.md*

## Abstract — read this first

**The one-line version.** The owner writes a short ticket in
`shortTickets/`; on the owner's word the agent turns it into planning
tickets in `openTickets/`; finished work is stamped and archived. The loop
and every naming rule are
[TICKETLIFECYCLE.md](../../../.distant/ticket/TICKETLIFECYCLE.md) (§6.1 for
the loop). This file says only what is HydrologicalTwinBetaSeries's own.

**What this document is.** The fill-in of the ticket lifecycle: where
`DevTickets/` lives, which branches this project has and the filename prefix
each gives a ticket, and what does not belong here.

**Why it exists.** How HTBS is developed is private; the public repository
holds no tickets. HTBS's planning starts from zero on 2026-12-09, with the
`HT-BETA` branch: ComplexGitSync's tickets, which the first install seeded
this mount with, stay on ComplexGitSync's branch.

**What you will find.** §1 where the tickets sit, and the plan that is still
elsewhere. §2 the branches and their prefixes. §3 what does not belong here.

**Who it is for.** The owner, who writes short tickets, and the agent, who
turns them into plans.

**What you need to do with it.** Writing a request: put it in
`shortTickets/`. Acting on one, opening a plan or finishing one: follow
TICKETLIFECYCLE.md, using the branches in §2.

```mermaid
graph LR
    U["Owner"] -->|writes a request| S["shortTickets/<br/>name.md"]
    S -->|"owner says: do it"| O["openTickets/<br/>HT-BETA_1-1_Name_DevPlanTicket.md"]
    S -->|"work done"| C["archive/.closedUserTicket/<br/>YYYYMMDD_name.md"]
    O -->|implemented| A["archive/<br/>YYYYMMDD_Name_DevPlanTicket.md"]
    W["work another space must do"] --> D["dependencies/&lt;project&gt;/<br/>name.md"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class S here;
```

---

## 1. Where the tickets sit

`DevTickets/` is in the `.dev` mount (`.agent/.local/.dev/DevTickets/`),
private and writable.

| Directory | Holds | Written by |
|---|---|---|
| `shortTickets/` | Open requests, in the owner's own words | The owner |
| `openTickets/` | Planning tickets: `<branch>_<priority>-<rank>_<Name>_DevPlanTicket.md` | The agent, on the owner's word |
| `archive/` | Planning tickets whose work has landed, or that were dropped: `YYYYMMDD_<Name>_DevPlanTicket.md` | The agent, in the commit that finishes the work |
| `archive/.closedUserTicket/` | Short tickets acted on: `YYYYMMDD_<name>.md` | The agent, when the request is satisfied |
| `archive/.deepArchive/` | The immutable copy of each archived ticket, as it was the day it was archived | The agent, in the same change that archives it |
| `dependencies/<project>/` | Short tickets for another Operating Space HTBS depends on (`ComplexGitSync`, `HTAS`, `cawaqs`), until the owner's `transfer ticket` moves them | The agent |
| `Roadmap/` | One roadmap per goal several people share (TICKETLIFECYCLE §8), written by the owner command `plan` | ORX |

`DevTickets/` holds nothing else. The list of open tickets is the sorted
`openTickets/` directory.

**HTBS's plan is still in HTAS's space.** HtbsFirstSpecs, the plan that
builds HTBS and makes it ALIVE, sits in HTAS's `DevTickets/dependency/HTBS/`
on `HydrologicalTwinAlphaSeries_HT-BETA`. It moves here when the owner
transfers it (its §7.1 step 5), and only then.

## 2. Branches and ticket prefixes

**`HT-BETA` is where HydrologicalTwinBetaSeries's work lands.** `main` stays
the published line: it is reached from `HT-BETA` by a merge the owner makes,
and no ticket lands on it directly.

| Workstream | Branch | Ticket filename prefix |
|---|---|---|
| Everything, until the owner opens another workstream | `HT-BETA` | `HT-BETA_` |

An open ticket is named `<branch>_<priority>-<rank>_<Name>_DevPlanTicket.md`
and carries `*Branch: <branch>*` under its `*Created:*` line
(TICKETLIFECYCLE.md §2.3 and §3). The prefix is always written out. A
ticket a roadmap lists carries its role after the rank,
`<branch>_<priority>-<rank>_<ROLE>_<Name>_DevPlanTicket.md` (§2.4).

### 2.1 Roadmaps

None yet. Each roadmap `plan` writes is registered here, with its goal, its
file in `Roadmap/` and who holds ORX (TICKETLIFECYCLE.md §8).

**The private configuration repositories keep their own branches.** `.dev`,
`.localSpec`, `.claude` and `.omniscience` sit on
`HydrologicalTwinBetaSeries_HT-BETA`, and the shared `DevSpec`,
`.ticketing` and `DocSpec` on `main`. A ticket's branch line names the
branch of the project's own repository, never theirs.

## 3. What does not belong here

Specifications and living documents are not tickets (TICKETLIFECYCLE §7).
In this project:

| Belongs in | Not in `DevTickets/` |
|---|---|
| `.agent/.local/.localSpec/AdditionalSpecs.md` | The components, the Operating Spaces, what HTBS may write |
| `.agent/.local/.localSpec/audit.md` | Findings and open risks |
| `.agent/.local/.localSpec/AGENT.md` | The agent roles and how they hand off |
| `.agent/.distant/` | The project-agnostic rules |
| The public repository | Anything a user of HTBS needs |
| Another project's `DevTickets/` | That project's own plans: HTBS never writes there |
