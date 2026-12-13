# synthcase-on-gate — ht-synthcase-1 resimulated bit for bit on the GATE: HTBS becomes ALIVE

*Created: 2026-12-13*

*From: adminSys, roadmap TowardsHTBS (step 6 of atCGS's note Road to HTBS)*

## What is needed

- Resimulate `ht-synthcase-1` from its invariant data and the compiled forward model (CaWaQS
  `cawaqs-4.4.3`), **on the GATE**, in the HTBS Operating Space installed there, and compare it bit
  for bit with the reference.
- Record where it ran (the GATE, its family, the HTBS version, the cawaqs tag) and the comparison.
  The README's status moves from ALPHA to ALIVE.

## Why

It is the acceptance test of the deployment in atCGS's note, and the HTBS README's own definition
of ALIVE. The goal TowardsHTBS is a first HTBS release that runs on a server adminSys administers.

## Which adminSys ticket needs it, and whether it waits

The ORX ticket TowardsHtbsCheck waits for it. It needs HTBS's atCGS gate (request `atcgs-gate`)
and cawaqs reachable from a DEVX session (atCGS's step 3).
