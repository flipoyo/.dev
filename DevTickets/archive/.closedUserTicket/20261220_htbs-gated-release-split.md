# htbs-gated-release-split — plan htbs-gated-release as two plans, so that the atCGS gate comes first and the release comes last

*Created: 2026-12-20*

*From: MetaDevSpace, the owner, 2026-12-20, breaking the circular wait of the roadmap TowardsHTBS between
`htbs-gated-release` and `htbs-on-atcgs`. For DEV1, who plans it in HTBS.*

## What is needed

When `htbs-gated-release` (received in `shortTickets/` on 2026-12-20) is planned, it is cut into two plans,
the cut being between its points 1 and 2:

1. **The gate (point 1).** The `.atcgs` mount in `.config/htbs.cgs` and `htbs-dev-beta.cgs`, then
   `@cgs OPX init HydrologicalTwinBetaSeries` on the GATE. It waits for gate G8 (GateLevels archived), and
   for nothing in atCGS's `htbs-on-atcgs`. It unblocks `htbs-on-atcgs`.
2. **The release (points 2, 3 and 4).** ALIVE on the GATE, the DVC data encrypted on disk, the first
   release. It waits for the gate plan, gates G9 and G10, and `htbs-on-atcgs`. It unblocks adminSys's
   TowardsHtbsCheck.

Point 3 depends on sshKeyGen's `git-crypt-gpg`, not on atCGS, so DEV1 may put it in either plan.
The ticket already received is not edited: the split is made in the plans.

## Why

The roadmap read `htbs-gated-release` as waiting for `htbs-on-atcgs`, while `htbs-on-atcgs` waits for
point 1 of it: neither could start. Point 1 needs the gate only, and points 2 to 4 need what
`htbs-on-atcgs` delivers. Two plans, one wait each, remove the cycle.

## Which ticket of MetaDevSpace needs it, and whether it waits

None of MetaDevSpace's own. In adminSys, the roadmap TowardsHTBS still shows one row for it and the cycle. Once
this is planned, its row is split into two, at the owner's word (ORX).

*Transferred 2026-12-20 to HydrologicalTwinBetaSeries: `HydrologicalTwinBetaSeries_HT-BETA`, `DevTickets/shortTickets/htbs-gated-release-split.md` (copied by hand, as the ticket was not pushed: `xos transfer` reads the remote).*
