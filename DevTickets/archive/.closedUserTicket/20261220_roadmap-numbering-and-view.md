# roadmap-numbering-and-view — after each merge request, MetaDevSpace keeps the roadmap's numbering and names coherent, and gives ORX a generated view of where each ticket lives

*Created: 2026-12-18*

*From: adminSys, roadmap TowardsHTBS, owner, 2026-12-18 (plan RoadmapReadability, short ticket
`roadmap-readability`). For the owner, who runs MetaDevSpace's `merge request` as ORX.*

*Repository: `github:flipoyo/protoTw` (the project MetaDevSpace), its `.dev` and
`.agent/.local/.dev/scripts/xos.py`.*

## Why

The roadmap TowardsHTBS stays in adminSys, and MetaDevSpace's `merge request` moves its requests:
it transfers a request, plans it in the receiving Operating Space, and updates the roadmap's row.
After the three transfers of 2026-12-18, one piece of work carried up to three names:
- the request `0-3 synthcase-poc-on-htb1` is now the hosted plan
  `HT-BETA_1-2_DEV1_SynthcasePocOnHtb1`;
- `1-1` names a request, a hosted plan and a rank in sshKeyGen's pile.

The owner keeps the `<step>-<rank>_` prefix of a request (2026-12-18). Keeping the numbering
coherent after a move becomes MetaDevSpace's duty, since MetaDevSpace is what moves the tickets.

## What is needed

1. **After each `merge request` or transfer, the numbering stays coherent** in the roadmap's own
   Operating Space:
   - the row of a transferred request cites the receiver's file name only, and the roadmap's prose
     drops the old `<step>-<rank>` for it;
   - among the requests still waiting (`dependencies/*/`), no two share a `<step>-<rank>`;
   - a rank freed by a transfer is not reused, so an old citation never means a new ticket;
   - open point 1 (the count of requests waiting) is updated in the same change.
2. **A check**, for example `pixi run xos check-roadmap <GOAL>`, read-only: every ticket name in
   the roadmap's §3 matches one existing file, either a request in the sender's `dependencies/` or
   a ticket in a member's pile. It reports a duplicate `<step>-<rank>`, and a name with no file.
3. **A generated view**, for example `pixi run xos road <GOAL>`, read-only. For each ticket of the
   roadmap, it prints:
   - its Operating Space and the path of its pile;
   - its current file name;
   - its state: request waiting, short, open, archived.

   It reads each member's pile itself. ORX compares it with the roadmap's *Status* column at each
   review, instead of keeping dates and links by hand.
4. **The roadmap's new row form.** Plan RoadmapReadability rewrites TowardsHTBS §3 as one table
   per Operating Space, with these columns: Step, Ticket, Kind (`plan`, `short`, `request`, `own`,
   `check`), Role, Status, Waits for, Unblocks, Needs. Step 3 of `merge request` in
   `MetaDevSpace.md` should write rows in that form. The section numbers 1 to 7 do not change, so
   its citation *TowardsHTBS §6* still holds.
5. **The hosted pile's path.** The roadmap will name ht-synthcase-1's pile as MetaDevSpace's
   `.dev`, `DevTickets/hosted/ht-synthcase-1/`. Say if that path is not stable.

## Waits for, and unblocks

Waits for nothing. Plan RoadmapReadability does not wait for it: its rewrite uses today's names,
and ORX starts comparing with point 3's view once it exists.

*Transferred 2026-12-20 to MetaDevSpace: `MetaDevSpace_HT-BETA`, `DevTickets/shortTickets/roadmap-numbering-and-view.md` (`transfer ticket`, from MetaDevSpace).*
