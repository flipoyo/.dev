# htas-remote-merge — HTAS serves a twin over HTTP from HT-BETA: branch 120-poc-server-mask merged, packaged, its files placed by the host's levels

*Created: 2026-12-15*

*From: adminSys, roadmap TowardsHTBS, step 0 (the proof of concept of a distributed twin, early
January 2027), short ticket `ht-synthcase` (closed 2026-12-15)*

*Repository: `github.com:flipoyo/HydrologicalTwinAlphaSeries`, branch `HT-BETA`.*

## What is already done

On branch `120-poc-server-mask` (`d68ef1a`, on top of the baseline tag `pre-remote-1.2.5`,
`60a33d9`), HTAS gained `remote/`, an L0 HTTP adapter beside `cli/` and independent of it. It
serves one preloaded `HydrologicalTwinClient`: `GET /health`, `GET /describe`,
`POST /mask/internal_values` (GeoPackage mode), `GET /files/{request_id}/{filename}`. The branch is
add-only, and its design is cawaqsviz's openspec change `remote-mask-internal-values` (design D0
to D11).

ht-synthcase-1's test 9 (2026-12-14, `20261214_Report_BinHTAS.md` on its branch
`9-twin-server-HTAS`) ran it on HTB1:
- HTAS was started on a restored release (`ht-synthcase-1-H1`);
- a laptop sent a polygon through an SSH tunnel and got a 5.2 MB GeoPackage back in 1.7 s;
- the server's extraction and the laptop's extraction are identical, apart from the `provenance`
  timestamps. HTAS only decodes the same binaries, so it does not have CaWaQS's cross-OS spread
  of about 1e-4.

## What is needed

**1. Merge `120-poc-server-mask` into `HT-BETA`.** These are the merge-time tasks of the openspec
change (its tasks §7):
- one version bump to 1.3.0 (`bump-build` and `bump-version`);
- the docs that still say "no HTTP interface" (`docs/api_capabilities.md`,
  `docs/canonical_monolith.md`);
- `remote/` in the layer tables of `docs/developer_guide.md`.

Agree with the owner of `cli/` whether `htas-server.toml` and `htas.toml` stay two files (task
7.5).

**2. Declare the server's dependencies in pixi.** FastAPI and uvicorn go in a `server` feature, so
that test 9's step 5 needs no `uv pip install` line. Add a task that starts the server, so that a
person on a host runs one `pixi run` command, as `htas-poc-on-htb1` point 2 asks of HTBS.

**3. Keep the cache and the requests out of the outputs.** Add `temp_directory` to
`htas-server.toml`. Today HTAS writes its `.npy` cache into the restored `OUTPUTS`, so a served
workspace must never be committed from.

**4. Put each file the server writes in its place on the host.** A host administered by adminSys
has three places per twin (AdditionalSpecs §8.13, frozen at G1):

| Place | Holds | Who |
|---|---|---|
| `/var/twin/<account>` | sensitive data | the twin's account, under ORX |
| `/data/twin/<account>` | development data and the published `.bin` | the twin's DEVX group, no USRX |
| `/home/<login>/twin/<account>` | the twin's answer to a person | the twin writes, the person reads |

Say where `work_root`, the cache and each request's GeoPackage go in that table. The GeoPackage
is an answer to a person, so it belongs in the third place unless HTAS says why not.

**5. Say who may call the server.** The server binds `127.0.0.1` without authentication, and the
SSH tunnel is its only boundary (design D10). On a host shared by several twins and levels, any
local account can reach `127.0.0.1:8000`. Choose one, and write it in HTAS's spec:
- accept it for the proof of concept;
- bind a Unix socket that only the twin's groups can open;
- add authentication.

**Done when:**
- `HT-BETA` carries `remote/` at version 1.3.0, and `pixi run` starts the server with nothing
  installed by hand;
- test 9's request (`CHECKS/mask_request.json` of ht-synthcase-1) gives the same GeoPackage SHA-256
  from the merged version as from `d68ef1a`;
- nothing is written under the restored `OUTPUTS`;
- the table of point 4 is answered in HTAS's docs.

## Why

It is the piece that lets cawaqsviz reach a twin without the outputs leaving the host: only a
526-byte request and the answer cross the network. cawaqsviz's `cawaqsviz-to-htbs`, ht-synthcase-1's
`synthcase-poc-on-htb1` and HTBS's `htbs-poc-on-htb1` all run the HTAS server. They need it on
`HT-BETA` rather than on a branch.

## Which adminSys ticket needs it, and whether it waits

- adminSys's PocCheck checks it through §1 line 1.
- It waits for nothing in adminSys and can start now. Point 4 cites the table frozen at G1
  (reached 2026-12-14).
- HostTakeover's acceptance row 2 replays test 9's request on HTB1 before and after the takeover.
  Until the merge it uses `d68ef1a`.

*Closed 2026-12-16 (DEV1): implemented in HTAS 1.3.0 on `HT-BETA`. Never transferred from here;
dropped from dependencies/HydrologicalTwinAlphaSeries/.*
- *Points 1 to 5: PR #121 merged `120-poc-server-mask`; PR #122 (`c27a1e7`) did the rest:
  version 1.3.0, the pixi `server` environment and `pixi run serve`, `[server] temp_directory`
  (default `<work_root>/cache`, refused inside `out_caw`), and in HTAS's `docs/remote.md` the
  table of the three places and who may call the server (local access accepted for step 0).*
- *Test 9's request, replayed on DEV1's laptop on a copy of release H1's outputs, with `d68ef1a`
  and with `c27a1e7`: every data table of the GeoPackage is identical between the two and with
  test 9's evidence of 2026-12-14. The SHA-256 cannot be equal: `provenance` records the input
  path and the time of the request, and `gpkg_contents.last_change` the time of writing. The
  criterion is read as "the same tables apart from these two".*
- *`c27a1e7` wrote nothing under `OUTPUTS` (24 files unchanged, its 20 `.npy` in
  `<work_root>/cache`); `d68ef1a`, run the same way, wrote its 20 `.npy` under `OUTPUTS`.*
- *Evidence: `TESTING/9.testcase_bin+HTAS_server/evidence_20261216_htas-1.3.0/` on DEV1's laptop.*
- *Not done here: task 7.5, whether `htas-server.toml` and `htas.toml` share one reader, is left
  to DEV1 and the owner of `cli/`; nothing in step 0 waits for it.*
