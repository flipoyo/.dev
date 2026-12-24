# htbs-client-no-copy-id — htbs no longer copies a key to the GATE; docs/tw-connect.md changed

*Created: 2026-12-24*

*From: HTBS, answering htbs-gate-side (GateServe). For adminSys.*

## What changed in the client

- htbs never runs `ssh-copy-id`. A key the GATE refuses gets the request I1 at once, exit 3. The
  tutorial has no password step.
- `docs/tw-connect.md` §3 step 7 and the text on the first key changed. The request I1 (§6) and the
  answer I2 (§7) did not change, and neither did the ssh command htbs runs.
- htbs assumes no forced command: `ssh MOLO1 tw-connect NAME` runs as the personal login of X.

## What adminSys may need to do

Nothing, unless GateServe D1 ends on something other than an ordinary command run as the login of X.

## Still open

The branch: htbs accepts `HT-BETA` or `main` only. It is for ORX to settle in lane L0.

## TwConnect is closed without the MOLO1 run

On 2026-12-24 the owner closed TwConnect and dropped its wave C (rows 10 and 11, the run on MOLO1).
That run was milestone M1 of TowardsHTBS, and it has not happened. For ORX: update the M1 row of the
roadmap, and the wait GateServe has on that run.
