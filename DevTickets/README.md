# DevTickets — where atCGS's tickets sit, and which branches they name

*Created: 2026-12-01*

*Fills in: ../../../.distant/ticket/TICKETLIFECYCLE.md*

## Abstract — read this first

**The one-line version.** The owner writes a short ticket in `shortTickets/`; on the owner's
word the agent turns it into planning tickets in `openTickets/`; finished work is stamped and
archived. The loop and every naming rule are
[TICKETLIFECYCLE.md](../../../.distant/ticket/TICKETLIFECYCLE.md) (§6.1 for the loop). This
file says only what is atCGS's own.

**What this document is.** The fill-in of the ticket lifecycle: where `DevTickets/` lives,
which branches this project has and the filename prefix each gives a ticket, the history that
predates the lifecycle, and what does not belong here.

**Why it exists.** atCGS became a ComplexGitSync Operating Space with the agentic layout on
2026-12-01 (`.config/cgs-dev-beta.cgs`, branch `HT-BETA`). Its tickets used to sit in the
public repository, under `local/.dev/.ticket/`; they were moved here, unedited, the same day,
and `local/` was removed from the public repository.

**What you will find.** §1 where the tickets sit. §2 the branches and their prefixes. §3 what
does not belong here.

**Who it is for.** The owner, who writes short tickets, and the agent, who turns them into
plans.

**What you need to do with it.** Writing a request: put it in `shortTickets/`. Acting on one,
opening a plan or finishing one: follow TICKETLIFECYCLE.md, using the branches in §2.

```mermaid
graph LR
    U["Owner"] -->|writes a request| S["shortTickets/<br/>name.md"]
    S -->|"owner says: do it"| O["openTickets/<br/>HT-BETA_1-1_Name_DevPlanTicket.md"]
    S -->|"work done"| C["archive/.closedUserTicket/<br/>YYYYMMDD_name.md"]
    O -->|implemented| A["archive/<br/>YYYYMMDD_Name_DevPlanTicket.md"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class S here;
```

---

## 1. Where the tickets sit

`DevTickets/` is in the `.dev` mount (`.agent/.local/.dev/DevTickets/`), private and writable.

| Directory | Holds | Written by |
|---|---|---|
| `shortTickets/` | Open requests, in the owner's own words | The owner |
| `openTickets/` | Planning tickets: `<branch>_<priority>-<rank>_<Name>_DevPlanTicket.md` | The agent, on the owner's word |
| `Roadmap/` | `<Goal>_Roadmap.md`, when several people share a goal; none yet | The agent, on the owner command `plan`, acting as ORX |
| `dependencies/<name>/` | Short tickets for another Operating Space (`sshKeyGen`, `ComplexGitSync`, `adminSys`), in the words of that space; no priority, rank or branch line | The agent, never in the other space; only the owner command `transfer ticket` moves one (TICKETLIFECYCLE §1.2) |
| `archive/` | Planning tickets whose work has landed, or that were dropped: `YYYYMMDD_<Name>_DevPlanTicket.md` | The agent, in the commit that finishes the work |
| `archive/.closedUserTicket/` | Short tickets acted on: `YYYYMMDD_<name>.md` | The agent, when the request is satisfied |
| `archive/.deepArchive/` | The immutable copy of each archived ticket, as it was the day it was archived | The agent, in the same change that archives it |
| `archive/.beforeHT-BETA/` | atCGS's tickets up to 1.13.2-alpha (planning tickets, a CorrPlan and closed short tickets), moved from the public `local/.dev/.ticket/` unedited | Nobody: read only |

`DevTickets/` holds nothing else. The list of open tickets is the sorted `openTickets/`
directory.

**`archive/.beforeHT-BETA/` is this project's exception** (2026-12-01). Those tickets were
done by one agent, without the pair rule, before atCGS adopted it: none has an orchestrator's
record, so they are kept out of `archive/`, where `cgitsync commit`'s gate would refuse them.
They are history, not a precedent: every ticket archived from now on goes to `archive/` with
its record. Quoting them after the fact, as sshKeyGen did for KeyGenPackage, is the owner's
call (`audit.md`, A2).

## 2. Branches and ticket prefixes

**`HT-BETA` is where atCGS's work lands** since 2026-12-01 (owner). `main` stays the published
line (`cgs-x.y.z` releases): it is reached from `HT-BETA` by a merge the owner makes, and no
ticket lands on it directly. `CGS-ALPHA` is retired.

| Workstream | Branch | Ticket filename prefix |
|---|---|---|
| Everything, until the owner opens another workstream | `HT-BETA` | `HT-BETA_` |

An open ticket is named `<branch>_<priority>-<rank>_<Name>_DevPlanTicket.md` and carries
`*Branch: <branch>*` under its `*Created:*` line (TICKETLIFECYCLE.md §2.3 and §3). The prefix
is always written out.

**The private configuration repositories keep their own branches.** `.dev`, `.localSpec`,
`.claude` and `.omniscience` sit on `cgs_HT-BETA`, the memory on `ComplexGitSync_cgs_HT-BETA`,
and the shared `DevSpec`, `.ticketing` and `DocSpec` on `main`. A ticket's branch line names
the branch of atCGS itself, never theirs.

## 3. What does not belong here

Specifications and living documents are not tickets (TICKETLIFECYCLE §7). In this project:

| Belongs in | Not in `DevTickets/` |
|---|---|
| `.agent/.local/.localSpec/AdditionalSpecs.md` | Architecture, the public interface, the security rules |
| `.agent/.local/.localSpec/audit.md` | Findings and open risks |
| `.agent/.distant/` | The project-agnostic rules |
| `TUTOS/`, `README.md`, `CHANGELOG.md` (public) | Anything a user or an operator of atCGS needs |
