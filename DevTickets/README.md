# DevTickets — MetaDevSpace's own tickets, and the ones it hosts

*Created: 2026-12-18*

*Fills in: ../../../.distant/ticket/TICKETLIFECYCLE.md*

## Abstract — read this first

**The one-line version.** protoTw is the project MetaDevSpace, on `HT-BETA`
([MetaDevSpace](../../.localSpec/MetaDevSpace.md)). Its job is inter-Operating-Space tasks: the owner
command `merge request` moves a dependency ticket from its sender to its receiver and plans it there.
Those tickets and plans live in **their** Operating Spaces, never here. This `DevTickets/` holds only
protoTw's own work and the tickets of members that have no Operating Space yet.

**Who it is for.** The owner, and the agent running `merge request`.

**What you need to do with it.** To see what waits between Operating Spaces: `pixi run xos list`.

## 1. Where the tickets sit

| Directory | Holds |
|---|---|
| `shortTickets/`, `openTickets/`, `archive/` | protoTw's own requests and plans (its tooling, `xos`, this rule), as TICKETLIFECYCLE says |
| `hosted/<member>/shortTickets/`, `hosted/<member>/openTickets/` | the tickets received for a member with no planning branch of its own (`scripts/xos.toml` `[hosted]`: cawaqsviz, ht-synthcase-1), until it gets one; then moved there by `transfer ticket` |
| `dependencies/<OSp>/` | protoTw's own requests to an Operating Space outside it, as TICKETLIFECYCLE §1.2 says |

Every other Operating Space's tickets are on its own planning branch, `<project>_HT-BETA` of this same
`.dev` repository, reached with `pixi run xos open <OSp>`.

## 2. Branches and ticket prefixes

| What | Branch |
|---|---|
| protoTw's root repository | `HT-BETA` (light: `.cgs`, pixi files, `.gitignore`, `README.md`) |
| every member | its own `HT-BETA`, written by `pixi run xos members` (cawaqsviz, ht-synthcase-1: their own line, not written) |
| this `.dev`, `.localSpec`, `.claude`, `.omniscience` | `MetaDevSpace_HT-BETA` |
| the memory | `ComplexGitSync_MetaDevSpace_HT-BETA` (a standalone install) |

A ticket here is named `HT-BETA_<priority>-<rank>_<Name>_DevPlanTicket.md`: its work lands on
`HT-BETA` of the members it names (the root holds no work).

## 3. Roadmaps

None here. TowardsHTBS stays in adminSys (`pixi run xos roadmap TowardsHTBS`), with ORX the owner;
`merge request ... following roadmap TowardsHTBS` updates its rows there, in adminSys's worktree.
