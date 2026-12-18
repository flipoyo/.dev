# roadmap-form — a proposal for the shared form of a roadmap (TICKETLIFECYCLE §8): where each ticket lives, what kind it is, one-line cells, the past in an annex

*Created: 2026-12-18*

*From: adminSys, owner, 2026-12-18 (plan RoadmapReadability, short ticket `roadmap-readability`),
after adminSys's roadmap TowardsHTBS became almost impossible to read.*

*Repository: `github:flipoyo/.ticketing`, `TICKETLIFECYCLE.md` §8 (and §2.4). `.ticketing` is a
shared pattern with no Operating Space of its own: `transfer ticket` cannot carry this file. The
owner applies it in `.ticketing` when the owner chooses. Each project then runs `update agent`.*

## Why

§8 asks for one table of a roadmap's tickets, with six columns: link, role, status, waits for,
unblocks, needs. For a goal that crosses many Operating Spaces, that table showed none of the
following, and TowardsHTBS grew to 518 lines in five days:
- **where a ticket's file lives:** in the roadmap's own pile, in another project's pile, in a pile
  hosted by a metaDevSpace, or still a request in `dependencies/`;
- **what kind of item a row is:** a plan, a short ticket, a request not transferred, another
  project's own ticket, a check;
- **which name is current**, once a transferred request is planned under another name.

Its cells also filled with history: dates, PRs, commits, test reports.

## What is proposed

1. **The ticket table names the Operating Space** where each ticket lives, and may be cut into one
   table per Operating Space, each heading naming its pile.
2. **A Kind column**, from a fixed list: `plan`, `short`, `request` (a dependency ticket not yet
   transferred, §1.2), `own` (opened by that Operating Space itself), `check` (ORX's).
3. **One name per ticket.** After `transfer ticket`, the row cites the receiver's file name only,
   and the sender's `<step>-<rank>` is no longer used for it.
4. **Status holds the state only**: `done`, `ready` or `waiting`. A date or a reference goes to the
   ticket.
5. **Cells of one line.** *What the goal needs* is at most one line, and the detail stays in the
   ticket.
6. **The past in an annex.** The roadmap's history, its settled points and the detail of done
   tickets go to `DevTickets/Roadmap/<Goal>_Log.md`, archived with the roadmap. The roadmap keeps a
   one-line *Done* list.
7. **The graph may group by Operating Space**, with the gates as the timeline.

adminSys adopts points 1 to 7 locally in TowardsHTBS (plan RoadmapReadability), keeping §8's six
columns and its section order, so that the local roadmap does not contradict the pattern meanwhile.

## Waits for, and unblocks

Waits for nothing. Nothing in adminSys waits for it.
