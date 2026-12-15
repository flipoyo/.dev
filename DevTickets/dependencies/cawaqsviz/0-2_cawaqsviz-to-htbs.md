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
