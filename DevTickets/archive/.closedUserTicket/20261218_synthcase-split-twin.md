# synthcase-split-twin — ht-synthcase-1 split across two hosts for the demonstration of 2027-01-06: a USRX's request computed on HTB1 from private data in /var, its .bin published to MOLO1, served by DEVX's HTAS on MOLO1

*Created: 2026-12-18*

*From: owner, 2026-12-18, answers D1 to D7 of the plan Molo1FirstDemo (MetaDevSpace), for the gate GD
of adminSys's roadmap TowardsHTBS, step 0, stage 0a. For DEV1, who holds it and agreed (answer D6).*

*Repository: `gitlab.com:htas1/ht-synthcase-1`, and a new git-crypt repository of the twin for its
private data (point 2).*

## What it is for

On **2027-01-06** (gate GD, rehearsed on **2027-01-05**), show a twin whose data are split by what
they are:
- the private data, the models' parametrisation, stay on HTB1, held by ORX;
- the twin computes on HTB1, where those data are;
- the outputs are published to MOLO1, and DEVX's HTAS server on MOLO1 serves them;
- a USRX asks from a laptop and gets the answer.

It builds on two things done before it:
- `1-1 synthcase-molo1-cgs`: the twin deployed on MOLO1 as its account, with the SSH alias as its
  only host-specific value;
- G3 (adminSys's Htb1Takeover): HTB1 restructured to MOLO1's layout, and `1-1`'s `.cgs` replayed
  there by changing only the server's name.

adminSys's side of the split, the rule for one twin on two hosts (what runs as whom, which keys go
between the twin's accounts), is adminSys's short ticket `split-twin-hosts` (DEV2).

## The places

`<account>` is `ht-synthcase-1`. "DEVX only" means the twin's account and its group
`devx-<account>`, as AdditionalSpecs §8.13.2 sets `/data/twin/<account>` (`2770`): never a USRX.

| Place | Host | Holds | Who |
|---|---|---|---|
| `/var/twin/<account>` | HTB1 | the private data: the models' parametrisation (point 1), in a git-crypt repository unlocked by genkey | held by ORX: only the twin's account, called by ORX, reads it; never DEVX, never USRX; its clear text never leaves HTB1 |
| `/data/twin/<account>` | HTB1 | the run's temporary writes, HTAS's temporary files (`temp_directory`) among them | DEVX only, during the run; **deleted after it** |
| RAM of HTB1 | HTB1 | the hypercubes | never written to disk |
| `/data/twin/<account>` (`dvc-store/`, `.dvc-cache/`, workspace) | MOLO1 | the DVC store: the published output `.bin` and the releases | DEVX only, **never USRX** |
| public inputs | MOLO1 | the inputs that are not private, served by MOLO1 | **open** (see *Open*) |
| `/home/<usrx>/twin/<account>` | MOLO1 | the answer (GeoPackage) to that USRX | the USRX reads; which account writes is open (see *Open*) |

## What is needed

**1. The private files** (answer D2). List the files of `DATA/` that are the models'
parametrisation (for example `HYDRO_COUPLED.COMM`, `inputs_C365/PARAM_NSAT.txt`), and say for each
why it is private. Those files leave the tracked tree of the branch used for the demonstration. Say
whether its history keeps them, as synthcase-poc-on-htb1's point 7 did for a port.

**2. The git-crypt repository.** A new repository of the twin holds the files of point 1, encrypted
on its remote. On HTB1 it is checked out under `/var/twin/<account>`, as the twin's account, and
unlocked by `genkey crypt-unlock` with the keys in `/home/<account>/.cgs/.ukey`. Say where its
remote is, who may edit it, and when it is locked again (`genkey crypt-lock`). It is never checked
out on MOLO1.

**3. The run on HTB1.** ORX calls the twin's account, which computes from `/var/twin/<account>` and
the public inputs (fetched from MOLO1 through the alias `molo1`):
- the hypercubes stay in RAM;
- the run's temporary writes go to HTB1's `/data/twin/<account>`, readable by DEVX only during the
  run; HTAS's `temp_directory` is there;
- after the run, that place is emptied, and the report shows it empty;
- whether the run's outputs and its DVC cache count as such temporary writes until the push to
  MOLO1 is open (see *Open*).

**4. Publishing to MOLO1** (answer D7). The twin's account on HTB1 pushes the output `.bin` and the
release to MOLO1's store, `/data/twin/<account>/dvc-store`. It uses a genkey key of that account,
through the alias `molo1`: never a person's key, never an address. On MOLO1 the `.bin` stay DEVX
only.

**5. The request** (answer D3). A USRX drops a request file by SSH into a spool on HTB1. ORX runs it
with one script of ht-synthcase-1: the script reads the request, runs point 3, publishes (point 4),
and has the answer delivered (point 6). No new server before 2027-01-06; an HTTP endpoint may come
later. Say:
- where the spool is on HTB1, who may drop a file there, and with which key;
- what a request holds (test 10's `CHECKS/mask_request.json` is the first);
- if the spool needs a place the three places do not give, tell adminSys (`split-twin-hosts`).

**6. Serving the new release** (answer D4). DEVX restarts its HTAS server on MOLO1 on the new
release; HTAS is not changed. A reload endpoint is an HTAS request, after the demonstration. Say how
DEVX learns that a release is ready. The answer, a GeoPackage, is written into the USRX's `/home/<usrx>/twin/<account>` on MOLO1, and the USRX reads it from the laptop (cawaqsviz). Which account writes it is open (see
*Open*).

**7. The infrastructure `.cgs`.** One `.cgs` puts the public data on MOLO1 and the private data on
HTB1, the `.bin` being DEVX only. It starts from `1-1`'s `.cgs`, and names each host by its SSH alias
only (`molo1`, `htb1`). Say which mount goes on which host.

**8. Nothing private tracked.** No address, port, key or token in a tracked file, and no clear-text
parametrisation in any repository but the git-crypt one.

**Done when:**
- on a laptop, a USRX's execution request returns an answer computed on HTB1 from `/var`, its `.bin`
  published to MOLO1's store, and served by DEVX's HTAS on MOLO1, through the infrastructure `.cgs`;
- HTB1's `/data/twin/<account>` is empty after the run;
- a USRX is refused a read of the `.bin` on MOLO1, and a DEVX a read of `/var/twin/<account>` on
  HTB1;
- it was rehearsed on 2027-01-05;
- the commits are reported to the roadmap TowardsHTBS (ORX), for GD.

## Open

Not answered by the owner. DEV1 proposes, and the owner decides; none is decided here.
- **Where the serving HTAS on MOLO1 puts its own `temp_directory`.**
- **Where the public inputs sit on MOLO1.** They are set apart from the `.bin`, which are DEVX only.
- **Whether the run's outputs and its DVC cache on HTB1 count as temporary writes** of
  `/data/twin/<account>`, deleted after the run, until the push to MOLO1. The natural reading is yes,
  but the owner did not say it.
- **Which account the HTAS server runs as on MOLO1**, and so who writes the answer into
  `/home/<usrx>/twin/<account>` (`<usrx>:<account>`, `2770`, AdditionalSpecs §8.13.2). Open in
  adminSys's `split-twin-hosts`.

## Why

The owner shows on 2027-01-06 what the levels are for: private data that never leave their host,
outputs that only developers read, and a user who gets an answer without seeing either (owner,
2026-12-18). The synthetic case is the first twin where this can be shown, before HTBS follows the
same recipe.

## Which adminSys ticket needs it, and whether it waits

- Its run on HTB1 (point 3, then the done-when) waits for G3: Htb1Takeover archived.
- What needs neither HTB1 nor G3 may start at once, with `1-1 synthcase-molo1-cgs`: the list of
  private files (point 1), the git-crypt repository (point 2), the spool script (point 5), and the
  MOLO1 side (points 4 and 6, on MOLO1).
- It reaches GD. adminSys's PocCheck checks it in its line 0, and `0-4 htbs-poc-on-htb1` follows its
  recipe after GD.
- adminSys's `split-twin-hosts` (DEV2) writes the rule it runs under.

*Transferred 2026-12-18 to ht-synthcase-1: `MetaDevSpace_HT-BETA`, `DevTickets/hosted/ht-synthcase-1/shortTickets/synthcase-split-twin.md` (`transfer ticket`, from MetaDevSpace).*
