# split-twin-hosts — specify one twin split across two hosts, MOLO1 and HTB1

*Created: 2026-12-18*

Owner, 2026-12-18, answering D1, D5 and D7 of Molo1FirstDemo (MetaDevSpace), for the demonstration
of 2027-01-06. For DEV2. AdditionalSpecs §8.13 says where a twin's data sit and who may read them,
but its *What runs as whom* assumes one host. The demonstration splits one twin, ht-synthcase-1,
across two hosts. Specify that case in §8.13.

The owner's words:
- D1: for the demonstration, the computation runs on HTB1. Public data are served by MOLO1. Private
  data are on HTB1 in `/var`, held by ORX. The hypercubes stay in RAM. The temporary writes go to
  `/data`, readable by DEVX alone during the run, so HTAS's temporary files must be on `/data`,
  deleted after the run: on HTB1. The pipeline's output `.bin` land on `/data`, readable by DEVX
  only, never by USRX: on MOLO1.
- D5: HTB1 is restructured to MOLO1's layout, so that MOLO1's deployment redeploys on HTB1 by
  changing only the server's name. Then an infrastructure `.cgs` puts public data on MOLO1 (except
  the `.bin`, which are data, so DEVX only) and private data on HTB1.
- D7: the twin's account on HTB1 pushes to MOLO1's store with a genkey key of that account, through
  the alias `molo1`; never a person's key.

The places, as the owner set them (`<account>` is `ht-synthcase-1`):

| Place | Host | Holds | Who |
|---|---|---|---|
| `/var/twin/<account>` | HTB1 | the private data: the models' parametrisation, in a git-crypt repository unlocked by genkey | the twin's account, called by ORX; never DEVX, never USRX; it never leaves HTB1 |
| `/data/twin/<account>` | HTB1 | the run's temporary writes, HTAS's temporary files among them | DEVX only, during the run; deleted after it |
| RAM | HTB1 | the hypercubes | never written to disk |
| `/data/twin/<account>` (the DVC store) | MOLO1 | the published output `.bin` and the releases | DEVX only, never USRX |
| public inputs | MOLO1 | the inputs that are not private | open: where they sit is written in `0-5` |
| `/home/<usrx>/twin/<account>` | MOLO1 | the answer to that USRX | the USRX reads; which account writes is open (see the bullet below) |

What §8.13 must say:
- what runs as whom on each host: the twin's account and ORX on HTB1, DEVX's HTAS server on MOLO1,
  the USRX on the laptop;
- which keys go between the twin's two accounts, and which way: the genkey key of the HTB1 account
  through `molo1` (D7), and what MOLO1's account may do on HTB1, if anything;
- who deletes HTB1's `/data/twin/<account>` after a run, and how the deletion is checked;
- whether the run's outputs and the DVC cache count as such temporary writes until the push to
  MOLO1 (open in `0-5`; the owner decides);
- the account the HTAS server runs as on MOLO1, and so who writes the answer into
  `/home/<usrx>/twin/<account>`, which AdditionalSpecs §8.13.2 sets to mode `2770`.

The work in ht-synthcase-1 (the infrastructure `.cgs`, the spool of requests) is DEV1's `0-5
synthcase-split-twin`. This ticket is only adminSys's rule for it.

Planned on 2026-12-20 as [SplitTwinHosts](../../openTickets/HT-BETA_1-2_DEV2_SplitTwinHosts_DevPlanTicket.md) (owner: spec only, rank 1-2).
