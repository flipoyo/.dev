# synthcase-poc-on-htb1 — the first proof of a distributed twin, on the synthetic case: computed and stored on HTB1, served by HTAS to cawaqsviz, restored elsewhere and graded, in the host's final layout

*Created: 2026-12-15*

*From: adminSys, roadmap TowardsHTBS, step 0, stage 0a (the first proof of concept, before HTBS,
the twin of a real basin), short ticket `ht-synthcase` (closed 2026-12-15)*

*Repository: `gitlab.com:htas1/ht-synthcase-1`. Each prototype is a branch.*

*Updated 2026-12-18 (DEV1), after test 10 (branch `10-synthcase-poc-htb1`, report
`20261217_Report_PocHTB1.md`, release `ht-synthcase-1-T10`). Points 2, 3 (served by HTAS 1.3.0),
4, 6 and 7, and point 5 on the laptop, are done. What is left: point 1 (G3), point 5 on MOLO1 (G4,
reached), and the geometry config of point 3 in the gis repository. Each point says its state.*

## What is already done

| Branch | Last commit | Proves |
|---|---|---|
| `twin-launch` | 2026-11-26 | the Operating Space is built from its `.cgs` (`.config/ht-testcase-*.cgs`) |
| `twin-data-round-01-dec` | 2026-12-01 | DVC data management: publish, release, restore |
| `twin-server-run-10-dec` | 2026-12-11 | DVC on HTB1 (test 8, `20261210_Report_ServerCompute.md`) |
| `9-twin-server-HTAS` | 2026-12-15 | HTAS on HTB1 serves cawaqsviz (test 9, `20261214_Report_BinHTAS.md`) |
| `10-synthcase-poc-htb1` | 2026-12-18 | computed, stored and served on HTB1; the laptop is only a client (test 10, `20261217_Report_PocHTB1.md`) |

**Test 8** computed the twin on HTB1, with the DVC store on a laptop reached through a reverse
tunnel:
- install, CaWaQS build, run (1970–1972), publish, `release freeze` S1;
- `release load S1` on the laptop gave back the server's 19 files byte for byte;
- HTB1 repeats its own run byte for byte with 24, 8 and 1 threads;
- AlmaLinux against Ubuntu, results differ by about 1e-4 (median relative, first simulated year)
  and converge by the end of the run. The cause is the platform, not the versions (28 of 28
  `check_versions.sh`).

**Test 9** put the DVC store on HTB1:
- the laptop published binary outputs to it;
- HTB1 restored release H1 byte for byte (24 of 24 files);
- HTAS (`120-poc-server-mask`, `d68ef1a`) served it, and cawaqsviz's notebook on the laptop got the
  same GeoPackage through an SSH tunnel.

**Test 10** (2026-12-17, steps 0 to 4 rerun on 2026-12-18) did the whole cycle on HTB1, the
laptop being only a client:
- install from branch `10-synthcase-poc-htb1` (26 repositories, 28 of 28 versions as H1's), build
  on AlmaLinux 10.3 with the `-fpermissive` wrapper, run 1970–1972 (24 files);
- published to a new DVC store on HTB1 (`~/10.testcase_synthcase_poc_htb1/TWIN10_DATASTORE`, 25
  objects), released as `ht-synthcase-1-T10` (root `5b7706a`, results `89fbe0f`, memory `975763b`);
- restored on the laptop by `bootstrap` from T10's State, 24 of 24 files byte for byte;
- graded against H1 (laptop): 14 files identical, 1 noise, 9 `.bin` numeric (year 1970–71 median
  relative 6e-6 to 4.6e-4, max absolute 0.026; year 1971–72 max absolute 1e-12);
- served by HTAS 1.3.0 (`c27a1e7`) on HTB1, nothing written under `OUTPUTS`; test 9's request from
  the laptop gives the same data tables as a local HTAS on the restored T10.

## What is needed

**1. Move the run into the host's final layout.** Tests 8 and 9 ran from one person's home and
accounts. The server's Git key has the rights of that person's GitLab and GitHub accounts. Once
adminSys has administered HTB1 (gate G3), run the twin as its own account, called by the ORX
account, with its files in the three places of AdditionalSpecs §8.13:

| Place | Holds |
|---|---|
| `/var/twin/<account>` | the sensitive data, if the synthetic case has any; say so if it has none |
| `/data/twin/<account>` | the DVC store, the restored workspace and the published `.bin`, readable by the twin's DEVX group only |
| `/home/<login>/twin/<account>` | the HTAS answer to a person |

**2. Make HTB1's store the twin's remote.** The DVC remote committed on `main` points to a laptop
folder (test 9, step 0), and test 8's store depends on a laptop and a tunnel being up. Name the
store on HTB1 as the remote of the twin's results branch, through an SSH alias in the `.cgs`,
never an address. **Done in test 10** (2026-12-17): the results branch
`ht-synthcase-1_10-synthcase-poc-htb1` is cut from test 9's `2c427fc`, its remote is
`TWIN10_DATASTORE` on HTB1 through the alias `WarsawServer`. H1 is superseded by T10: H1's store
on HTB1 went with the server's `~/Programmes`, so H1 is restorable from the laptop only. The
store path still holds the login's home; it moves to `/data/twin/<account>` with point 1. Test 9 also left symlinks in `~` (`~/TWIN9_DATASTORE`, `~/twin9-serve`,
`~/twin9-htas-work`), and its `.cgs` and release H1 name them. Say whether H1 is kept restorable
from the new place or superseded by a new release.

**3. Serve the twin from the merged HTAS.** Once HTAS's `htas-remote-merge` is done, serve from
`HT-BETA` 1.3.0 with `temp_directory` set. Drop `config_geometries_htas.json` once the gis
repository's geometry config has its `ext*` keys. Fixing those keys is this Operating Space's job,
in its gis data repository. **Served from 1.3.0 in test 10** (2026-12-17, port 8010, `/health`
ready, `OUTPUTS` clean). **Open:** the `ext*` keys of `testcase-coupled-data-gis`, which has only
`main` and is used by CaWaQS's CI; its owners agree the change first.

**4. Grade each output in the roadmap's vocabulary.** HTBS chooses the threshold
(`htbs-poc-on-htb1` point 4). Until then, record:
- for each `.bin`, the distance between a run on HTB1 and the reference run on the laptop, on the
  same release;
- test 8's measure as the first data point: 13 files identical, `AQ_param_overview.txt` noise, 4
  numeric files about 1e-4, `HYD.FinState.bin` 25 of 608 bytes;
- the HTAS extraction, which is bit for bit (test 9).

These are the figures HTBS's threshold is chosen from. **Done in test 10** (2026-12-17): T10
(HTB1) against H1 (laptop), `CHECKS/compare_outputs.py`, `evidence/T10_vs_H1.txt`: identical 14,
noise 1, numeric 9, structure 0; year 1970–71 median relative 6e-6 (`AQ_H`) to 4.6e-4 (`HYD_Q`),
max absolute 0.026; year 1971–72 max absolute 1e-12; `WATBAL_MB` identical. The HTAS extraction
is equal table by table (test 10, step 9).

**5. Recompose elsewhere.** `release load` of a release made on HTB1 in the final layout gives the
same bytes on the laptop and, at G4, on MOLO1. **Laptop done in test 10** (2026-12-17): T10,
made on HTB1 (not yet in the final layout), restored by `bootstrap` from its State, 24 of 24 files
byte for byte. **Open:** MOLO1 (G4 reached 2026-12-16), and again once point 1 has run.

**6. Pin the versions.** Test 8 checks the 22 commits but pins none: no tag exists for the
reference commits. Tag them, or say why `check_versions.sh` against `CHECKS/versions.ref` is
enough. **Done in test 10:** the versions are pinned by the release tags `H1` and `T10`;
`check_versions.sh` on the restored T10 gives 28 of 28 once `CHECKS/versions.ref` holds H1's
`.COMM`.

**7. The history keeps a port.** Test 8 removed a port from the tracked files (`d07153e`), but it
stays in the history at `f37affd`. Say whether the history is rewritten or the port is changed on
the host. **Done in test 10:** branch `10-synthcase-poc-htb1` is cut from `main` with test 9's
files and no history, so `f37affd` is not one of its ancestors.

**Done when:**
- a release computed on HTB1 by the twin's account, in the final layout, is restored byte for byte
  on the laptop and on MOLO1;
- the HTAS server on HTB1 answers test 9's request (`CHECKS/mask_request.json`) to cawaqsviz on a
  laptop;
- point 4's grades are recorded with the release ids they compared;
- nothing sensitive is in a tracked file of the branch of record.

## Why

ht-synthcase-1 is the first proof of concept, before the twin of a real basin (owner, 2026-12-15).
Most of the cycle already works on HTB1. What is left is to run it in the layout and under the
accounts the proof of concept of HTBS will use, so that HTBS starts from a recipe that already ran
there.

## Which adminSys ticket needs it, and whether it waits

- adminSys's PocCheck checks it (§1, line 0).
- Points 2, 4, 6 and 7 are done (test 10, 2026-12-17), and point 3 is served from HTAS 1.3.0
  (`htas-remote-merge`, done); its gis keys are open.
- Point 1 waits for G3 (Htb1Takeover archived; it was HostTakeover's Gate A before the split of
  2026-12-16), and point 5 on MOLO1 for G4 (reached 2026-12-16).
- Htb1Takeover's first `asys plan` on HTB1 (its lane H0, formerly HostTakeover's) lists what
  tests 8 to 10 left there, and nothing of it is removed without DEV1's agreement (its D1):
  - test 10's folder `~/10.testcase_synthcase_poc_htb1` (the twin, `TWIN10_DATASTORE`,
    `htas-work`, `logs`, `tools/gcc`); its HTAS server `htas10` (port 8010) is stopped;
  - the server's `~/Programmes` was deleted, so test 9's server `htas9` cannot be restarted and
    H1's store is gone from HTB1. The links `~/8.*`, `~/9.*`, `~/TWIN9_DATASTORE`, `~/twin9-*`
    and `~/TEST_POC_TWIN_12.2026_APOUB` now point nowhere;
  - a key limited to `127.0.0.1`.
- Htb1Takeover's row 2 (test 9's request answers the same before and after) needs a server to ask:
  restart `htas10` from test 10, or reinstall H1 from the laptop.

*Transferred 2026-12-18 to ht-synthcase-1: `MetaDevSpace_HT-BETA`, `DevTickets/hosted/ht-synthcase-1/shortTickets/synthcase-poc-on-htb1.md` (`transfer ticket`, from MetaDevSpace).*
