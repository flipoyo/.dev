# cawaqsviz-to-htbs — cawaqsviz on a laptop shows the twin that runs on HTB1

*Created: 2026-12-14*

*From: adminSys, roadmap TowardsHTBS, step 0 (the proof of concept of a distributed twin)*

*Repository: `gitlab.com:cawaqs/gviz/cawaqsviz`. No Operating Space of cawaqsviz is known on this
machine: `transfer ticket` asks the owner where it goes.*

## What is needed

- From an Ubuntu laptop, cawaqsviz connects to the twin on HTB1 (AlmaLinux) and shows its results.
  DEV1 is working on it (owner, 2026-12-14), first against HTAS and, for the proof of concept,
  against HTBS.
- The connection uses what the host gives a person: an SSH login at the DEVX or USRX level of the
  twin. A USRX reads the twin's answers in `/home/<login>/twin/<account>`, never `/data`. Say which
  level cawaqsviz needs, and why.
- **Done when** cawaqsviz on a laptop displays a result the twin produced on HTB1, and the steps are
  written for a second person.

## Why

The owner's first priority: being able to connect cawaqsviz to HTB1 from a laptop, before
regenerating and comparing the `.bin`.

## Which adminSys ticket needs it, and whether it waits

adminSys's PocCheck checks it. It waits for nothing in adminSys: SSH access to HTB1 already works
for the accounts of the proof of concept.
