# htbs-poc-on-htb1 — the proof of concept of a distributed twin: HTBS drives HTAS and cawaqs on HTB1, records each state, recomposes it elsewhere, grades the .bin, and keeps its sensitive data in a git-crypt repository

*Created: 2026-12-14*

*From: adminSys, roadmap TowardsHTBS, step 0 (the proof of concept of a distributed twin, early
January 2027)*

*Updated 2026-12-15 (owner, short ticket `ht-synthcase`).*
- *Step 0 now starts with a stage 0a on the synthetic case ht-synthcase-1 (`synthcase-poc-on-htb1`),
  which already ran most of this cycle on HTB1 (its tests 8 and 9). HTBS, the twin of a real
  basin, starts from its recipe.*
- *HTAS serves the twin over HTTP once `htas-remote-merge` is done.*
- *Re-ranked from `0-3` to `0-4`.*

## What is needed

**1. The `.cgs` puts each piece of data where the host's levels protect it.** On a host
administered by adminSys there are three levels: **ORX** (runs the host), **DEVX** (develops one
twin) and **USRX** (uses one twin). Each twin has its own DEVX and USRX groups. The data of a twin
sit in three places:

| Place | Holds | Who |
|---|---|---|
| `/var/twin/<account>` | sensitive data | the twin's account, under ORX; never DEVX or USRX |
| `/data/twin/<account>` | development data, and the outputs the pipeline publishes (`.bin`) | the twin's DEVX group; **no USRX access** |
| `/home/<login>/twin/<account>` | the twin's answer to a person (the HTAS API answer) | the twin writes, the person reads |

Write `htbs-dev-beta.cgs`, the only kind of install on a host (`<project>-dev-<branch>.cgs`), so
that each mount and each output follows that table. The pipeline runs as the twin's account,
called by the ORX account. DVC credentials stay in `.dvc/config.local`. If HTAS cannot write where
the table says, HTBS asks HTAS in HTAS's own channel. HTBS's plan HtbsPixiRebalance, which edited the same
`.cgs` files, is archived in HTBS (0.3.0): start from its result.

**2. Each change of state is a State.** HTBS drives HTAS, which orchestrates a cawaqs pipeline
that regenerates the `.bin`. Every change is captured the same way, with pixi tasks (owner,
2026-12-14): a sequence of `pixi run htas` or `pixi run htas-dev`, then `pixi run cgitsync ...` for
the new state. Name these tasks in HTBS's `pixi.toml`, so that a sequence is one command a person
can repeat. Each sequence leaves one State in the twin's `.memory`, naming the `.bin` it made, and
the State is pushed to the private remote.

ht-synthcase-1 already ran this cycle on HTB1: `cgitsync add`, `commit`, `push`, then
`release freeze` and `memory push` after each freeze, and `release load` to restore. Start from its
reports (`20261210_Report_ServerCompute.md`, `20261214_Report_BinHTAS.md`) and from what they warn
against:
- never run `dvc gc` or `--force`;
- create the results branch from a branch whose DVC remote is the host's store, never from `main`;
- run `cgitsync pull` after a change of branch.

**3. A State is recomposed elsewhere.** The same Operating Space is rebuilt from a State recorded
on HTB1, first on an Ubuntu laptop, then on MOLO1 (Debian). Say whether the `.bin` are fetched
from the DVC remote or regenerated there; regenerating is what point 4 compares.

**4. Each `.bin` is graded** against the original made on Ubuntu (owner, 2026-12-14):

| Grade | When |
|---|---|
| **premium twin** | bit for bit identical |
| **accepted twin** | not identical, but the measured distance is under a threshold that accepts rounding errors |
| **twin in progress** | otherwise |

Choose the distance and the threshold, write them in HTBS's spec with their reason, and make the
comparison a pixi task that prints each `.bin`'s grade, and its distance when not bit for bit.

The first measure is ht-synthcase-1's test 8 (AlmaLinux 10.3 and gcc 14.4.1 against Ubuntu 24.04
and gcc 13.3.0, the same 28 versions):
- 13 of 19 files bit for bit;
- 4 numeric files at about 1e-4 median relative difference in the first simulated year, converging
  after it;
- HTB1 repeats its own run byte for byte whatever the thread count.

Its `CHECKS/compare_outputs.py` classes (`identical`, `noise`, `numeric`, `binary`, `structure`) are
a starting point. A building of cawaqs on HTB1 needs gcc 14's implicit declarations made
non-fatal in `libgc`'s `spTest.c`, which is not linked: test 8 used a `gcc` wrapper adding
`-fpermissive`.

**5. The sensitive data are in a git-crypt repository.** The twin's sensitive data, the ones that
go to `/var/twin/<account>`, live in a Git repository encrypted with git-crypt, mounted by
`htbs-dev-beta.cgs`. On HTB1, and on each machine that recomposes a State, the twin's account
unlocks it with sshKeyGen's genkey (1.1.0 or later): `genkey crypt-init` or `crypt-add` once, which
keeps the git-crypt key in a crypt store beside the UniversalKey, then `genkey crypt-unlock` and
`genkey crypt-lock` for each session. On a host, the two sealed files go into the account's
`~/.cgs/.ukey/`, which adminSys makes empty (sshKeyGen's card 05, *On a host*, lists what remains
after a session). cgitsync already guards such a repository: `status` shows it
`locked` or `unlocked`, and nothing in clear is pushed under an encrypted path. The encryption on
disk of the DVC data is for later (step 2).

**Done when:**
- HTBS installed on HTB1 from `htbs-dev-beta.cgs` puts nothing sensitive under `/data` or
  `/home`;
- a sequence run twice from the same inputs gives two States with the same `.bin` hashes;
- a State is rebuilt on a laptop and on MOLO1;
- the grading task's output is recorded with the State ids it compared;
- the sensitive data's repository shows only `\0GITCRYPT` blobs on its remote, and `unlocked` in
  `cgitsync status` on HTB1.

## Why

It is the proof of concept of HTBS the owner wants for early January 2027: a twin whose changes of
state are recorded, recomposed on any machine of the infrastructure, compared bit for bit or within
rounding, and whose sensitive data never leave a host in clear.

## Which adminSys ticket needs it, and whether it waits

adminSys's PocCheck checks every point. It builds on ht-synthcase-1's `synthcase-poc-on-htb1`
(stage 0a), and serves through HTAS's `htas-remote-merge`. Points 2 and 4 can be developed now on
HTB1 as it is.
Point 1 waits for adminSys's HostLevels to freeze the table above with its exact group names (gate
G1). The run of record waits for HTB1's final layout (gate G3), and point 3 on MOLO1 waits for MOLO1
to be installed (gate G4). Point 5 no longer waits: sshKeyGen's `git-crypt-keys` is implemented (sshKeyGen 1.1.0). On HTB1,
its run of record also waits for G3, when the twin's account has its `~/.cgs/.ukey` place.

*Transferred 2026-12-20 to HydrologicalTwinBetaSeries: `HydrologicalTwinBetaSeries_HT-BETA`, `DevTickets/shortTickets/htbs-poc-on-htb1.md` (`transfer ticket`, from MetaDevSpace).*
