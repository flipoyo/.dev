# synthcase-molo1-cgs — a branch MOLO1 of ht-synthcase-1, whose .cgs deploys on MOLO1 what tests 8 and 9 did on HTB1, in the three places and under the access rights of the levels

*Created: 2026-12-16*

*From: adminSys, roadmap TowardsHTBS, step 1, plan Molo1Takeover (wave B, lane C1, since removed: now the roadmap task `synthcase-readiness`), short ticket
`molo1-first-deployment` (closed 2026-12-16)*

*Repository: `gitlab.com:htas1/ht-synthcase-1`, a new branch `MOLO1`.*

## What it is for

MOLO1 (Debian) is the first host administered by adminSys, and the owner may break it. Once
adminSys has made ht-synthcase-1's account, its groups and its three places on MOLO1 (gate G4),
this branch deploys the twin there. It does what tests 8 and 9 did on HTB1, from DEV1's home and
accounts, but in the final layout and under the levels. It changes nothing on the branches of tests
8 and 9, nor on HTB1.

The owner decides with DEV1 afterwards whether the branch steps up step 0 (synthcase-poc-on-htb1)
or stays a conformity check between step 0 and step 1.

## The layout it is written against

AdditionalSpecs §8.13.2 of adminSys, frozen at G1. `<account>` is the twin's account, as
Molo1Takeover's D5 decides (recommended: `ht-synthcase-1`). The DVC store and cache are placed as
its D3 decides (recommended: both under `/data/twin/<account>`).

| Place | Owner:group, mode | Holds | Who |
|---|---|---|---|
| `/var/twin/<account>` | `<account>:<account>`, `0750` | the sensitive data, if the synthetic case has any; say so if it has none | the account only |
| `/data/twin/<account>` | `<account>:devx-<account>`, `2770` | the DVC store and cache, the restored workspace, the published `.bin` | the account and the twin's DEVX group; never a USRX |
| `/home/<login>/twin/<account>` | `<login>:<account>`, `2770` | the HTAS answer to that person | the person reads, the account writes |
| `/home/<account>/.cgs/.ukey` | `<account>:<account>`, `0700` | the UniversalKey place genkey reads | the account |

## What is needed

**1. The branch.** Cut `MOLO1` from the branch of test 9 (`9-twin-server-HTAS`), or say which one
it starts from and why.

**2. A `.cgs` that installs as the twin's account.** It mounts each part in its place of the table,
through the twin's own paths, never a symlink in a person's home (test 9's `~/TWIN9_DATASTORE`,
`~/twin9-serve`, `~/twin9-htas-work`). Anything written outside the three places and the
Operating Space itself is listed.

**3. Git access as the twin's account.** It uses keys kept by genkey in `~/.cgs/.ukey`, through an
SSH alias, never an address. It never uses a person's key: test 8's key had the rights of a
person's GitLab and GitHub accounts.

**4. The data on MOLO1.** The DVC store lives under `/data/twin/<account>`, as the layout says.
Release H1 is restored there byte for byte: the SHA-256 of its 24 files equal to test 9's. Say
where H1 comes from (HTB1's store read without writing, a laptop, or a new release). HTB1 is never
written from MOLO1.

**5. The answer place.** If HTAS can be deployed on MOLO1, test 9's request
(`CHECKS/mask_request.json`) is answered into `/home/<login>/twin/<account>` of the person who asks.
That person is a USRX test login of Molo1Takeover's D8, and the answer gives the same GeoPackage
SHA-256 as test 9. If HTAS cannot be deployed before htas-remote-merge, say so: points 1 to 4 are
then the check.

**6. Nothing private tracked.** No address, port, key or token in a tracked file of the branch:
MOLO1 is named by its SSH alias. The port left in the history at `f37affd` (synthcase-poc-on-htb1,
point 7) is not repeated.

**Done when:**
- the `.cgs` of branch `MOLO1` installs ht-synthcase-1 on MOLO1 as the twin's account, each mount in
  its place;
- release H1 is restored there byte for byte;
- point 5 is done, or said impossible before htas-remote-merge;
- the branch is pushed, and the commit is reported to adminSys's Molo1Takeover.

## Why

ht-synthcase-1 is the first proof of concept, and HTB1 is in use. MOLO1 lets the twin run in the
layout and under the accounts of the levels for the first time, on a host nobody else uses, before
anything moves on HTB1 (owner, 2026-12-16).

## Which adminSys ticket needs it, and whether it waits

- It is checked by adminSys under the roadmap task `synthcase-readiness`, which also decides when it is transferred. Molo1Takeover is archived and no longer waits for it.
- It waits for G4 (Molo1Takeover's Gate A: the account and the places on MOLO1). Points 1 to 3 may
  be written before.
- It waits for Molo1Takeover's D3 and D5, answered before its transfer.
- It does not change synthcase-poc-on-htb1 (step 0). Whether it steps it up is decided with DEV1.
