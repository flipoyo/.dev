# synthcase-molo1-cgs — a branch of ht-synthcase-1 whose .cgs deploys on MOLO1, as the twin's account, what test 10 did on HTB1, in the three places of the levels, and replays on HTB1 by changing only the server's name

*Created: 2026-12-16*

*From: adminSys, roadmap TowardsHTBS, step 1, plan Molo1Takeover (lane C1, since removed), short
ticket `molo1-first-deployment` (closed 2026-12-16). Rewritten 2026-12-18 for DEV1 by the plan
Molo1FirstDemo (MetaDevSpace), from the owner's answers D5 and D6: it passes from DEV2 to DEV1, and
DEV1 agreed.*

*Repository: `gitlab.com:htas1/ht-synthcase-1`, a new branch. The plans so far call it `MOLO1`;
its name is DEV1's (see* Open for DEV1*).*

## What it is for

MOLO1 (Debian) is the first host administered by adminSys (gate G4, reached 2026-12-16), and the
owner may break it. adminSys has made there ht-synthcase-1's account, its groups and its three
places. This branch deploys the twin on MOLO1 as that account. It ports what DEV1 built on HTB1 in
test 10, from DEV1's home and login, into the final layout and under the levels.

It is the first of three moves towards the demonstration of 2027-01-06 (gate GD):
1. DEV1 deploys the twin on MOLO1 (this ticket);
2. DEV2 restructures HTB1 to MOLO1's layout (adminSys's Htb1Takeover), and this branch's `.cgs`
   replays there by changing only the server's name: that is gate G3;
3. DEV1 splits the twin across MOLO1 and HTB1 (`0-5 synthcase-split-twin`), for GD.

So the branch is written once and must run on both hosts. It changes nothing on the branches of
tests 8 to 10.

## The layout it is written against

AdditionalSpecs §8.13.2 of adminSys, frozen at G1. `<account>` is `ht-synthcase-1` (Molo1Takeover's
D5); its groups are `devx-ht-synthcase-1` and `usrx-ht-synthcase-1`. The DVC store and cache are
`dvc-store/` and `.dvc-cache/` under `/data/twin/<account>` (Molo1Takeover's D3).

| Place | Owner:group, mode | Holds | Who |
|---|---|---|---|
| `/var/twin/<account>` | `<account>:<account>`, `0750` | nothing in this ticket (see point 2) | the account only |
| `/data/twin/<account>` | `<account>:devx-<account>`, `2770` | the DVC store and cache, the restored workspace, the published `.bin` | the account and the twin's DEVX group; never a USRX |
| `/home/<login>/twin/<account>` | `<login>:<account>`, `2770` | the HTAS answer to that person | the person reads, the account writes |
| `/home/<account>/.cgs/.ukey` | `<account>:<account>`, `0700` | the UniversalKey place genkey reads | the account |

**This is the layout of one host.** The same paths, account and groups exist on HTB1 once
Htb1Takeover is done. The split of one twin across MOLO1 and HTB1 (private data on HTB1, the `.bin`
on MOLO1, HTAS's temporary files on HTB1) is not this ticket's: it is `0-5 synthcase-split-twin`'s.

## What is needed

**1. The branch.** Cut it from test 10's branch, `10-synthcase-poc-htb1`, or say which one it
starts from and why. Test 10 is the last cycle that ran whole on HTB1, and its branch carries no
history before test 9's files (synthcase-poc-on-htb1, point 7). Test 9's branch is no longer the
base: its server `htas9` cannot be restarted and its store is gone from HTB1 (roadmap TowardsHTBS,
open point 21).

**2. A `.cgs` that installs as the twin's account, with one host-specific value.** It installs what
test 10 installed (26 repositories, the versions of T10), and builds cawaqs. It mounts each part in
its place of the table, through the twin's own paths, never a link in a person's home (test 10's
`~/10.testcase_synthcase_poc_htb1`, the dead links of tests 8 and 9). The rule that lets
Htb1Takeover replay it:
- the paths, the account and the groups are the same on both hosts;
- where the `.cgs` or the DVC configuration must name the host, it names it by its SSH alias,
  `molo1`, and by nothing else: no address, no login, no person's home, no port. At the replay,
  `molo1` becomes `htb1` (the names genkey's `Host` blocks give, Molo1Takeover's D6), and nothing
  else changes. Test 10's alias `WarsawServer` is not used;
- what test 10 added by hand travels in the branch: the `gcc` wrapper (`tools/gcc`, the
  `-fpermissive` flag HTB1's AlmaLinux needed) is kept, so that the replay on HTB1 builds as well;
  say whether MOLO1's Debian needs it.

List every place the alias appears, and anything written outside the three places and the Operating
Space itself.

The `.cgs` mounts nothing in `/var/twin/<account>`. The models' private parametrisation lives on
HTB1 only, and `0-5 synthcase-split-twin` lists its files (the owner's answer D2). If that list is
ready before this branch is pushed, the branch already leaves those files out.

**3. Git access as the twin's account.** It uses keys kept by genkey in `/home/<account>/.cgs/.ukey`,
through an SSH alias, never an address. It never uses a person's key: test 8's key had the rights of
a person's GitLab and GitHub accounts.

**4. The data on MOLO1.** The DVC store lives under `/data/twin/<account>`, as the layout says.
Release `ht-synthcase-1-T10` is restored there byte for byte: the SHA-256 of its 24 files equal to
T10's as test 10 recorded them. H1 is not the reference any more: T10 supersedes it, and H1 is on
the laptop only since HTB1's `~/Programmes` was deleted (open point 21). Say where T10 comes from:
- HTB1's `TWIN10_DATASTORE`, read without writing, before Htb1Takeover restructures HTB1;
- or the laptop's copy, restored by `bootstrap` in test 10.

HTB1 is never written from MOLO1. This also gives synthcase-poc-on-htb1 its point 5 on MOLO1 for
T10; DEV1 reports it there.

**5. The answer place.** HTAS 1.3.0 is merged (htas-remote-merge is done), so HTAS is served on
MOLO1 from `HT-BETA` 1.3.0, with `temp_directory` set inside the twin's places, never in a person's
home. Say where it was set: for the demonstration, that choice is still open in
`0-5 synthcase-split-twin`. Say which account runs the server. For the demonstration DEVX restarts
it (D4); the account it runs as is open in `split-twin-hosts`. Test 10's request (`CHECKS/mask_request.json`) is
answered into `/home/<login>/twin/<account>` of the person who asks. That person is the USRX test
login of Molo1Takeover's D8 (`apoub-usrx`). The answer gives the same data tables, table by table,
as test 10's answer from T10.

**6. Nothing private tracked.** No address, port, key or token in a tracked file of the branch:
MOLO1 is named by its SSH alias. The port left in the history at `f37affd` (synthcase-poc-on-htb1,
point 7) is not repeated.

**7. What HTB1 may lose.** Once this branch is pushed, DEV2 restructures HTB1 to MOLO1's layout
(Htb1Takeover). The rules of 2026-12-16 are lifted for HTB1 (owner, 2026-12-18): DEV2 saves HTB1
first, tells DEV1 before the first apply, and no longer asks DEV1 to sign each line. Before
reporting this ticket done, say what of test 10's folder on HTB1 must still be kept (its store,
`htas-work`, `logs`, `tools/gcc`, the server `htas10`), and copy it elsewhere if it is not already.

**Done when:**
- the branch's `.cgs` installs ht-synthcase-1 on MOLO1 as the twin's account, each mount in its
  place, with the SSH alias as its only host-specific value (point 2);
- release T10 is restored there byte for byte;
- point 5 is done;
- the branch is pushed, and its commit is reported to the roadmap TowardsHTBS (ORX): Htb1Takeover,
  and so G3, waits for it.

## Open for DEV1

- **The branch's name.** The plans so far call it `MOLO1`. The same branch is replayed on HTB1, so a
  name that does not name a host may fit better. DEV1 chooses, and the report gives the name.
- **Who replays the branch on HTB1** (DEV2, or DEV1 with DEV2): open in Htb1Takeover, not here.

## Why

ht-synthcase-1 is the first proof of concept. MOLO1 lets the twin run in the layout and under the
accounts of the levels for the first time, on a host nobody else uses, before anything moves on HTB1
(owner, 2026-12-16). Writing it so that only the server's name changes lets HTB1 be rebuilt to the
same layout and receive the same deployment, before the demonstration (owner, 2026-12-18).

## Which adminSys ticket needs it, and whether it waits

- The roadmap TowardsHTBS lists it in step 0's sequence, before Htb1Takeover. Htb1Takeover waits for
  it to be done, and Htb1Takeover's archiving is G3.
- adminSys's short ticket `synthcase-docs` (DEV2: the worked example of `docs/06`, `TUTOS` *Step 6*,
  Molo1Takeover's row 9, `genkey where` as the twin's account) starts once this branch has
  installed the twin on MOLO1.
- `0-5 synthcase-split-twin` builds on this branch's `.cgs`.
- It waits for nothing: G4 is reached, and Molo1Takeover's D3 and D5 are answered. The task
  `synthcase-readiness` closed on 2026-12-18 (owner's answer D6).
- It does not change synthcase-poc-on-htb1, except that point 4 above gives it T10 on MOLO1.

*Transferred 2026-12-18 to ht-synthcase-1: `MetaDevSpace_HT-BETA`, `DevTickets/hosted/ht-synthcase-1/shortTickets/synthcase-molo1-cgs.md` (`transfer ticket`, from MetaDevSpace).*
