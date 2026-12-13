# atcgs-gate — HTBS gets its atCGS gate, on the GATE

*Created: 2026-12-13*

*From: adminSys, roadmap TowardsHTBS (step 2 of atCGS's note Road to HTBS)*

## What is needed

- `.config/htbs.cgs` mounts HTBS, cawaqs and `.memory`, and no `.atcgs`. `htbs-dev-beta.cgs` adds
  `.omniscience`, still with no `.atcgs`. Add the read-only `.atcgs` mount, as atCGS's
  `examples/molo_*.cgs` do.
- On the GATE, as the HTBS twin account, install the Operating Space from `htbs.cgs`, then run
  `@cgs OPX init HydrologicalTwinBetaSeries`.
- **Done when** `@cgs OPX login HydrologicalTwinBetaSeries status` works on the GATE.

## Why

HTBS is the first twin the infrastructure deploys. Without its gate, nobody can be admitted at DEV
or USR, and the steps after this one (cawaqs reached, USRX proven, ht-synthcase-1 bit for bit)
cannot run.

## Which adminSys ticket needs it, and whether it waits

The `.atcgs` mount can be added now. The run on the GATE waits for the adminSys ticket FirstGate,
which gives HTBS its account, its areas and its `.ukey` place on a real GATE. The ORX ticket
TowardsHtbsCheck waits for both.
