# cawaqsviz-to-htbs — cawaqsviz on a laptop shows the twin that runs on HTB1

*Created: 2026-12-14*

*From: adminSys, roadmap TowardsHTBS, step 0 (the proof of concept of a distributed twin)*

*Updated 2026-12-15 (owner, short ticket `ht-synthcase`):*
- *the remote client exists on branch `139-poc-server-mask` and was proven on HTB1 by
  ht-synthcase-1's test 9;*
- *re-ranked from `0-1` to `0-2`, because it waits for HTAS's `htas-remote-merge`.*

*Repository: `gitlab.com:cawaqs/gviz/cawaqsviz`, local clone `~/Programmes/CaWaQS-Viz/cawaqsviz`.
`transfer ticket` asks the owner which branch it lands on.*

## What is already done

The openspec change `remote-mask-internal-values` (`openspec/changes/`, 32 of 44 tasks checked) is
on branch `139-poc-server-mask` (`d9942b8`, version 004.12, baseline tag `CWV_004.11`). It adds:
- `interface/remote/`: a `RemoteHydrologicalTwinClient`, with no QGIS or Qt import, that mirrors
  the local client's `describe()` and `mask_internal_values(...)` and returns the same
  `MaskInternalValuesResult`;
- a `server` pixi environment (FastAPI, uvicorn) with a `serve` task, and `requests` in the
  notebook environment;
- the demo notebook `interface/notebooks/remote_mask_template.ipynb`;
- the HTAS submodule pointed at HTAS's branch `120-poc-server-mask`.

ht-synthcase-1's test 9 (2026-12-14) ran it from a laptop against HTAS on HTB1, through
`ssh -L 8000:localhost:8000`, and got the same GeoPackage as on the server.

## What is needed

**1. Merge `139-poc-server-mask`**, once HTAS's `htas-remote-merge` has put `remote/` on HTAS's
`HT-BETA`. Point the submodule at that commit, not at the branch.

**2. Finish the rehearsal (the change's tasks §6) on HTB1.** The design names `hydrotwin`, and
HTB1 is where the roadmap's proof of concept runs. Record the parity of local and remote
GeoPackages for the same polygon (task 6.3).

**3. Say which level of the host cawaqsviz needs, and why.** The connection uses what the host
gives a person: an SSH login at the DEVX or USRX level of the twin. A USRX reads the twin's answers
in `/home/<login>/twin/<account>`, never `/data`. Test 9 used one person's account for everything.

**4. Write the steps for a second person**: from a fresh Ubuntu laptop, the tunnel, the notebook
and the first request. The change's open question, whether a client will connect from their own
machine, decides whether authentication is needed (HTAS, `htas-remote-merge` point 5).

**Done when:**
- cawaqsviz, merged, on an Ubuntu laptop, displays a result that the twin produced on HTB1, first
  ht-synthcase-1 (stage 0a), then HTBS;
- the steps are written for a second person.

## Why

The owner's first priority: being able to connect cawaqsviz to HTB1 from a laptop, before
regenerating and comparing the `.bin`. The CaWaQS outputs, up to several GB per run, never leave
the host.

## Which adminSys ticket needs it, and whether it waits

- adminSys's PocCheck checks it (§1, line 1).
- Point 1 waits for HTAS's `htas-remote-merge`. Points 2 to 4 can run now against `d68ef1a`.
- It waits for nothing in adminSys: SSH access to HTB1 already works for the accounts of the proof
  of concept.

*Closed 2026-12-18 (DEV1): done in cawaqsviz, never transferred; dropped from
dependencies/cawaqsviz/.*
- *Point 1: merge request !102 merged `139-poc-server-mask` into `main` (`3fd819c`, closes issue
  #139, version 004.15, 2026-12-16). The HTAS submodule is pinned at 1.3.0 (`c27a1e7`) and tracks
  `HT-BETA`. The owner's question about the target branch is answered by the merge: `main`.*
- *Point 2: the rehearsal ran on HTB1 in ht-synthcase-1's test 10 (branch `10-synthcase-poc-htb1`,
  `20261217_Report_PocHTB1.md`, steps 8 and 9). HTAS 1.3.0 on HTB1 answered test 9's request
  (`CHECKS/mask_request.json`) through an SSH tunnel with a 5 169 152-byte GeoPackage. Every data
  table equals the one a local HTAS `c27a1e7` gave on the restored release T10. Only `provenance`
  and `gpkg_contents` differ (paths, times).*
- *Point 4: the steps from a laptop are in cawaqsviz's `interface/notebooks/README.md`, *Case C,
  remote mask extraction*, with the notebook `remote_mask_template.ipynb`.*
- *Point 3, the level a person needs, is not written in cawaqsviz. For step 0 the connection uses
  one person's SSH login, as in tests 9 and 10. The question moves to the roadmap's open point 14
  (who may call the HTAS server), which GateLevels reads.*
- *HTBS's own run through cawaqsviz is checked by PocCheck §1 line 1 and asked of HTBS in
  `htbs-poc-on-htb1`. Nothing of cawaqsviz waits for it.*
