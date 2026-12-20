# htbs-gated-release — HTBS gets its atCGS gate on the GATE, becomes ALIVE there, encrypts its DVC data on disk, and makes its first release

*Created: 2026-12-13*

*From: adminSys, roadmap TowardsHTBS, step 2 (2027): steps 2 and 6 of atCGS's note Road to HTBS,
and the release*

*Merged 2026-12-14 (owner: one request per project and step) from the requests `atcgs-gate`,
`synthcase-on-gate` and `first-release`, with the encryption of the DVC data on disk added.*

## What is needed

**1. HTBS's atCGS gate (step 2 of the note).** `.config/htbs.cgs` mounts HTBS, cawaqs and
`.memory`, and no `.atcgs`; `htbs-dev-beta.cgs` adds `.omniscience`, still with no `.atcgs`. Add the
read-only `.atcgs` mount, as atCGS's `examples/molo_*.cgs` do. On the GATE (HTB1), as the HTBS twin
account, install the Operating Space and run `@cgs OPX init HydrologicalTwinBetaSeries`. *Done
when* `@cgs OPX login HydrologicalTwinBetaSeries status` works on the GATE.

**2. ALIVE on the GATE (step 6 of the note).** Resimulate `ht-synthcase-1` from its invariant
data and the compiled forward model (CaWaQS `cawaqs-4.4.3`), on the GATE, in the HTBS Operating
Space installed there, and compare it bit for bit with the reference. The grading of step 0
(premium twin, accepted twin, twin in progress) applies: AlmaLinux against Ubuntu differs by about
1e-4 in the first year (ht-synthcase-1's test 8), so the reference made on the GATE's own platform
is the one to expect bit for bit. Record where it ran (the GATE, its
family, the HTBS version, the cawaqs tag) and the comparison. The README's status moves from
ALPHA to ALIVE.

**3. The DVC data encrypted on disk.** The proof of concept of step 0 encrypts the sensitive data
in a git-crypt repository only. Here, the DVC data on the host's disk and on the DVC remote are
encrypted too, with keys kept by sshKeyGen. Say how, and what it costs in time and space.

**4. The first release.** Once HTBS is ALIVE and its States verify through atCGS (atCGS's step 7),
choose its version, tag it, and pin the atCGS gate release it mounts. Install that tag on the GATE
as the HTBS twin account, and show `@cgs OPX login HydrologicalTwinBetaSeries status` and one
verified State there.

## Why

HTBS is the first twin the infrastructure deploys. Without its gate nobody can be admitted at DEV
or USR, and the steps after it cannot run. ALIVE is the HTBS README's own definition of a working
twin. This release is the goal of the roadmap TowardsHTBS: a first HTBS release on hosts
administered by adminSys, in the atCGS ecosystem.

## Which adminSys ticket needs it, and whether it waits

- adminSys's TowardsHtbsCheck, the last ticket of the roadmap, checks every point.
- The `.atcgs` mount (point 1) can be added at any time. The run on the GATE waits for adminSys's
  GateLevels, which makes HTB1 a GATE: persons read from atCGS and ORX signed by the Owner.
- Point 2 needs cawaqs reached from a DEVX session (atCGS's request `htbs-on-atcgs`, point 1).
- Point 4 needs atCGS's step 7 (the same request, point 3).

*Transferred 2026-12-20 to HydrologicalTwinBetaSeries: `HydrologicalTwinBetaSeries_HT-BETA`, `DevTickets/shortTickets/htbs-gated-release.md` (`transfer ticket`, from MetaDevSpace).*
