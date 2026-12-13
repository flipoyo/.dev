# machine-levels — ORX, DEVX and USRX on a GATE, per twin, read from atCGS

*Created: 2026-12-13*

*From: atCGS, plan RolesClarification (HT-BETA 1-2)*

## What is needed

- **Rename the machine levels** from ORX, DEV, USR to **ORX, DEVX, USRX**. The X suffix marks
  the machine axis only; OPX, DEV, USR and PUB stay the repository roles atCGS publishes. This
  answers AsPackage D3.
- **Split a GATE per twin**: `/data/<twin>`, one Unix group per twin and level, so that DEVX on
  one twin gives nothing on another.
- **Derive per twin, never widen.** On a GATE hosting twin T: OPX on T gives DEVX on T's area
  and restarting T's services; DEV gives DEVX on T's area; USR gives USRX; PUB gives no account.
  **ORX is never derived**: it is granted only in a GATE declaration signed by the Owner (the
  key pinned by atCGS). This replaces "the highest profile wins", which applies the highest role
  across every hosted twin to the whole GATE.
- **Read the roles from atCGS, never write them**: `cgs <LAYER> roles show --json` (atCGS 2.1.0)
  returns, per twin, the repository role and the machine level it derives, and the Owner's key
  fingerprint.
- **Fix AsPackage §3.3**: it writes `/dat` for ORX and `/data` for DEV; one of them is a typo.

## Why

One name for both axes is how data leaks: a GATE hosts several twins, and a level taken from the
highest role on any of them gives the developer of twin A write access to the data of twin B.

## Which atCGS ticket needs it, and whether it waits

RolesClarification (HT-BETA 1-2) defines the vocabulary and the read interface. It does not wait
for this ticket; this ticket can start once atCGS 2.1.0 is released, and its names are cited
from atCGS's specification, not copied.

Closed 2026-12-13: carried into the plan `MachineLevels` (open ticket), which owns each item of this request.
