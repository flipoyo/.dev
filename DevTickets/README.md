# DevTickets — taki2026-essd

*Created: 2026-12-18*

*Fills in: ../../../.distant/ticket/TICKETLIFECYCLE.md*

## Abstract — read this first

**What this document is.** Where the tickets of the paper *Hydrological
pathways* sit, and which branch their work lands on.

**Who it is for.** The owner, and any agent writing or implementing a ticket.

**What you need to do with it.** Follow
[TICKETLIFECYCLE.md](../../../.distant/ticket/TICKETLIFECYCLE.md). This file
only states this project's choices.

```mermaid
graph LR
    S["shortTickets/<br/>the owner's words"] -->|"write DevPlanTicket"| O["openTickets/<br/>main_P-R_Name_DevPlanTicket.md"]
    S -->|"same change"| C["archive/.closedUserTicket/"]
    O -->|"implement, orchestrator passed"| A["archive/ + .deepArchive/"]
```

---

## 1. Where the tickets sit

| Directory | Holds |
|---|---|
| `shortTickets/` | requests, in the owner's words |
| `openTickets/` | plans, `<branch>_<priority>-<rank>_<Name>_DevPlanTicket.md` |
| `archive/`, `archive/.deepArchive/`, `archive/.closedUserTicket/` | what is done or closed, stamped `<YYYYMMDD>_` |
| `dependencies/<OSp>/` | requests to another Operating Space, if one ever arises |

## 2. Branches

| What | Branch |
|---|---|
| the paper, `github:mrmtaki/Hydrological-pathways` | `main`, which every ticket here lands on |
| `.dev`, `.localSpec`, `.claude`, `.omniscience` | `anonymous-2`, the alias of this anonymous project |
| the memory | `ComplexGitSync_anonymous-2`, encrypted with git-crypt |

Every change to the paper follows `PaperSpec.md`: through `changes`, with
`[id=flipoyo]`, and no agent name anywhere.
