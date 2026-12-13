# usrx-on-htbs — a USRX reads HTBS and is refused a push

*Created: 2026-12-13*

*From: adminSys, roadmap TowardsHTBS (step 5 of the note Road to HTBS)*

## What is needed

- No USR has logged in to a real twin yet. Prove it on HTBS: a person holding USR on
  HydrologicalTwinBetaSeries, on a host other than the GATE, fetches, pulls and reads `status`,
  and a push is refused.
- Name the profile in the vocabulary of RolesClarification: USR is the repository role, and USRX
  is the machine level it derives on the GATE. Record both outcomes, the repository side through
  the gate and the machine side through the GATE's account, with the commands that were run.

## Why

It is step 5 of atCGS's own note Road to HTBS. The goal TowardsHTBS needs readers of a released
HTBS who cannot write to it.

## Which adminSys ticket needs it, and whether it waits

The ORX ticket TowardsHtbsCheck waits for it. On the machine side, adminSys gives a USR on HTBS
the USRX level of that twin only, once atCGS 2.1.0 (`roles show`) is released. Run it after
that and after cawaqs is reachable (step 3).
