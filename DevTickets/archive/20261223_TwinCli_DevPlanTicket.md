# TwinCli — `pixi run twin`: a login connects to a host, then instantiates or reaches a twin, interacts with it and requests; `twin deploy manual` is test 12's bash for any twin

*Created: 2026-12-22*

*Branch: HT-BETA*

> **Superseded 2026-12-23** by [TwConnect](../openTickets/HT-BETA_1-1_DEV1_TwConnect_DevPlanTicket.md) (`pixi run htbs tw-connect NAME`),
> planned from the short ticket [poc-twin](.closedUserTicket/20261223_poc-twin.md) (owner, 2026-12-23). Not implemented.
> TwConnect carries over the registration request, the faked ssh and the by-hand rule; the four steps and
> `twin deploy manual` (§2.4) stay here for a later plan. The names `ht-$TW-$i` of this plan are replaced by
> `TW = PREFIX-NAME` and `TWX = NAME-$i`.

> **Roadmap:** TowardsHTBS (adminSys; `pixi run xos roadmap TowardsHTBS` from MetaDevSpace), step 1,
> role DEV1. Ranked **1-1**, first in HTBS's pile. Its waves A and B wait for nothing: they code
> against adminSys's frozen interfaces, with stubs. Its run on MOLO1 (wave C) waits for adminSys's
> HostEntry to be archived and for AccessProfiles' Gate D. It is not on the critical path to GD
> (2027-01-06).

> **From** the short ticket [htbs-twin-cli](.closedUserTicket/20261222_htbs-twin-cli.md),
> sent by MetaDevSpace on 2026-12-22 and archived in this change. It holds the owner's words. DEV1,
> HTBS's line owner, agreed that it be planned here (owner, 2026-12-22).

> **Owner answers — 2026-12-22**, asked while the request was written:
> - **Registration.** `twin host-connect HOST`, refused for an unknown login, prints a registration
>   request (login, public key, host). The person sends it to ORX, who runs `asys register LOGIN`. The
>   login enters as USRX, the lowest level. Nothing unauthenticated is open on a host.
> - **instantiate is ORX's.** It needs as-orx on the host. A DEVX or USRX who runs it gets a request
>   for ORX printed.
> - **adminSys's side is two plans there:** HostEntry (`asys update`, the login's profile,
>   `asys register`) and AccessProfiles §0 with its wave D (`tw-orx`, `tw-connect`).

## Abstract — read this first

**The one-line version.** HTBS gets its command, `pixi run twin`. A person runs `twin host-connect HOST`
first. On an administered host, adminSys recognizes the login and gives its profile, or the person gets a
registration request to send to ORX. Then come the twin's four steps:
1. `twin instantiate TW i`: ORX makes `$TWX = ht-$TW-$i`.
2. Or `twin reach TW i`: the HTBS register finds the host, and the twin's `/home/$TWX/README.md`
   opens.
3. `twin interact TW i`: a pipeline request for ORX.
4. `twin request TW i`: `htas` for a USRX, `htas-dev` for a DEVX.

`twin deploy manual` is ht-synthcase-1's test 12 bash, made generic: the by-hand deployment of any
twin, for when the tools or the agents fail.

**What this document is.** What exists (§1), the design (§2), how it meets adminSys (§3), the
acceptance (§4), the lanes, waves and gates (§5), the decisions for the owner (§6) and what stays out
(§7).

**Why it exists.** HTBS is the twins' execution environment. adminSys states the twin deployment
protocol (AccessProfiles §0) and makes the hosts; HTBS is what a person types to use a twin.

**Who it is for.** DEV1, who implements it; the lead, orchestrator and workers of
`implement TwinCli`; ORX, who runs instantiate and the manual deployment.

**What you need to do with it.** Answer D1 to D7 in wave 0, then run waves A and B. Wave C runs on
MOLO1 once adminSys's HostEntry is archived and AccessProfiles reaches Gate D.

```mermaid
graph TD
    L["login, on a laptop or a host"] -->|"twin host-connect HOST"| P{"asys-profile<br/>(adminSys HostEntry)"}
    P -->|"unregistered"| RQ["registration request,<br/>sent to ORX"]
    P -->|"orx · devx · usrx"| S
    subgraph S["the twin's four steps"]
        I["1. twin instantiate TW i<br/>ORX: tw-orx instantiate"]
        R["2. twin reach TW i<br/>register: host of TWX<br/>/home/TWX/README.md"]
        X["3. twin interact TW i<br/>a pipeline request for ORX"]
        Q["4. twin request TW i<br/>USRX: htas · DEVX: htas-dev<br/>through tw-connect"]
    end
    M["twin deploy manual STEP TW i<br/>test 12's bash, any twin"] -.->|"by hand, as ORX"| I

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class S here;
```

---

## 1. What exists today (0.3.0)

- **HTBS** is a package with no code: `src/HydrologicalTwinBetaSeries/__init__.py`, the tasks `test`,
  `lint` and `agentic`, and the `dev` environment with ComplexGitSync 9.6.0. It has no command.
- **HTAS** gives `htas` and `htas-dev` (`pyproject.toml` scripts, pixi tasks of the same names). HTBS
  depends on HTAS through pixi.
- **Test 12's script**, `tools/deploy.sh` of ht-synthcase-1 (on its `HT-BETA`, since `6b0f659`), is
  written by DEVX and run by ORX as the twin's account. It has the steps `check` (keys, alias, tools,
  store), `install` (ComplexGitSync and the repositories), `build` (cawaqs), `restore` (T10 from the
  store, byte for byte), `serve <port>` (HTAS in tmux), `deliver <request_id> <login>` and `stop`. It
  is written for one twin: the account, the `.cgs` and the list of repositories are in the script.
- **adminSys 0.7.0** makes the profiles as-orx ⊃ as-devx ⊃ as-usrx, each twin's account and groups,
  and the first `tw-connect`. AccessProfiles §0 states the protocol this plan follows. HostEntry adds
  `asys update`, `asys-profile` and `asys register`.

## 2. The design

### 2.1 The commands

| Command | Who | Runs where | Does |
|---|---|---|---|
| `twin host-connect HOST` | any login | its machine, then the host | `ssh HOST asys-profile` (D2); prints the login's profile, or, unregistered, the registration request of HostEntry I1 and exit code 3 |
| `twin instantiate TW i` | ORX | the host | `sudo tw-orx instantiate $TW $i`; then writes the twin's line in the register (D1). A DEVX or USRX gets a request for ORX (I1, `kind = "instantiate"`) and exit code 4 |
| `twin reach TW i` | any registered login | its machine, then the host | reads the register (D1), host-connects to the twin's host, opens `/home/$TWX/README.md`; a twin with no host in the register is named, with `twin instantiate` to ask |
| `twin interact TW i [STAGE]` | DEVX, USRX | its machine, then the host | a pipeline request for ORX (D3): which stage of AccessProfiles §0.3 (initiate, configure, ask, register) the login asks for |
| `twin request TW i [-- ARGS]` | DEVX, USRX | the host | `tw-connect $TW $i dev -- ARGS`, which runs `htas-dev` (DEVX); `tw-connect $TW $i -- ARGS`, which runs `htas` (USRX); the profile picks the mode (D6) |
| `twin deploy manual STEP TW i` | ORX | the host, as `$TWX` | the by-hand deployment (§2.4); `--print` shows the bash and runs nothing |

Every command checks `TW` (`^[a-z][a-z0-9]*$`) and `i` (an integer ≥ 1) and builds `$TWX`, its places
and its recipes through one class (§2.2), never by hand in two places. A command that needs the host
runs `ssh <alias>` unless it already runs on that host (D7).

### 2.2 The classes (DevSpecs: one class per concept)

- `TwinName(tw, i)`: `account` (`ht-$TW-$i`), `dev_recipe` (`$TW-dev-$i.cgs`), `public_recipe`
  (`$TW-$i.cgs`), `places` (`/var/twin/$TWX`, `/data/twin/$TWX`, `/home/$TWX`). It refuses a name
  without `i`.
- `TwinRegister`: reads and writes the register (D1). One line per `$TWX`: its host's alias, never an
  address.
- `HostSession(alias)`: one ssh connection, `profile()`, `run(cmd)`; the registration request.
- `TwinSteps(session, name)`: `instantiate()`, `reach()`, `interact(stage)`, `request(args)`.
- `ManualDeploy(name)`: the steps of §2.4, each `plan()` (the bash, printed) and `run()`.

Each is in `__all__` and documented. `cli.py` only parses and calls them.

### 2.3 Who may run what

The profile comes from the host, never from the client: `asys-profile` (HostEntry I1) on the host
prints `orx`, `devx`, `usrx` or `unregistered`. `instantiate` and `deploy manual` need `orx`.
`request` uses `dev` mode for `devx` and `orx`, `usr` mode for `usrx`. ORX runs no `htas` and no
`htas-dev` for a twin's work: `twin request` as ORX is refused with a message saying so (AccessProfiles
§0.2).

### 2.4 `twin deploy manual`: test 12's bash, for any twin

Test 12's `tools/deploy.sh` moves into the package as `deploy/manual.sh` (package data, plain bash,
readable on the host) with `ManualDeploy` as its front. What changes from the script:

- **The twin is a parameter.** `ACCOUNT=$TWX`, `BASE=/data/twin/$TWX`, the recipe `$TW-dev-$i.cgs`.
  The repositories `check` reads, and the store's alias and path, come from the recipe, never from a
  list in the script (D4).
- **The steps are kept:** `check`, `install`, `build`, `restore`, `serve <port>`, `deliver`, `stop`.
  `deliver` writes where adminSys's SplitTwinHosts D5 puts the answer (`/home/$TWX` if (a)) (D5).
- **Its rules are kept.** It runs as `$TWX` in `/data/twin/$TWX` (ORX with sudo), `umask 0007`, it
  pushes nothing, it writes logs next to the tree, and it stops at the first failure with `FAILED:`.
- **`--print`** prints the commands of a step and runs nothing. This is AccessProfiles §0.4's rule:
  every step can be done by hand in bash.
- **Without HTBS too.** `manual.sh` runs alone, with `TW` and `i` as arguments, on a host where HTBS
  is not installed, so a host can be repaired with one file.

## 3. How it meets adminSys, genkey and cgitsync

- **HTBS is a client.** It never runs asys, genkey or cgitsync to deploy: it calls adminSys's host
  commands, `asys-profile`, `tw-orx` and `tw-connect`, whose arguments and output adminSys freezes
  (HostEntry I1; AccessProfiles §0 and its F1). A change there is a new request to adminSys, written
  in `dependencies/adminSys/`.
- **`manual.sh` is the exception, and the by-hand path:** it runs cgitsync as `$TWX`, as test 12 does.
  The keys come from the agent that ORX starts (sshKeyGen's ProfileKeys, deploy mode), or from the
  account's own key until that plan is archived.
- **No address in HTBS.** Hosts are aliases in the person's `~/.ssh/config` (D2), as everywhere in
  the tree (AdditionalSpecs §3: secrets never enter a `.cgs`; the same rule for the register).

## 4. Acceptance

| # | Row | Evidence | Lane |
|---|---|---|---|
| 1 | `pixi run twin --help` lists `host-connect`, `instantiate`, `reach`, `interact`, `request` and `deploy manual`; each has its own `--help` with an example | `tests/test_cli.py` | CLI |
| 2 | `TwinName` builds `$TWX`, the recipes and the places, and refuses a bad `TW`, a missing or bad `i` | `tests/test_twin.py` | TW |
| 3 | The register reads and writes one line per twin, an alias and never an address; `reach` names a twin the register does not hold | `tests/test_register.py` | TW |
| 4 | `host-connect` prints the profile `asys-profile` gives; unregistered, it prints the registration request of HostEntry I1 and exits 3 | `tests/test_host.py` (ssh faked) | HOST |
| 5 | `instantiate` as `orx` calls `tw-orx instantiate $TW $i` and writes the register; as `devx` or `usrx` it prints a request for ORX and exits 4 | `tests/test_steps.py` | STEPS |
| 6 | `reach` opens `/home/$TWX/README.md` on the register's host; `interact` produces the pipeline request of D3; `request` calls `tw-connect` in the mode of the profile, passes `ARGS` unchanged, and is refused as `orx` | `tests/test_steps.py` | STEPS |
| 7 | `deploy manual` keeps test 12's seven steps; `--print` prints their bash and runs nothing; `manual.sh` runs alone, with no HTBS installed, for any `TW` and `i`; no repository, account or host is written in it | `tests/test_manual_deploy.py`; `bash -n`; a diff against test 12's script, quoted | DM |
| 8 | The README says the four steps for a user, after `host-connect`, in a short list (no command table, 250 lines at most); `docs/twin.md` holds the commands, the profiles and the by-hand path | the files; every command named exists | DOC |
| 9 | AdditionalSpecs §4 names `twin` as public interface; a new §6 says what HTBS calls on a host and what it never runs; the digest gains its lines | the diff | F0 |
| 10 | **On MOLO1**, after HostEntry and AccessProfiles' Gate D: an unknown login is refused with its request; a USRX reaches `synthcase 1` and requests with `htas`; a DEVX requests with `htas-dev`; ORX instantiates a test twin; `deploy manual check synthcase 1` passes, run by hand from `manual.sh` alone | DEV1's run, quoted | R1 |
| 11 | lint, test, `cgitsync status` `errors=0`, `agentic --check`, `tree_integrity.py` | the orchestrator's quote | orchestrator |

## 5. Lanes

**Nobody writes outside this tree**: lead, orchestrator and workers. This is repeated in every launch
prompt. adminSys's host commands are adminSys's, asked by a dependency ticket when they lack
something. A lane owns only root-repository files; the lead makes the `.agent/` and ticket edits after
the merge.

| Wave | Lane | Waits for | Owns | Delivers |
|---|---|---|---|---|
| 0 | the lead | — | nothing in the repository; asks D1 to D7 with `AskUserQuestion`; reads test 12's `tools/deploy.sh` in full | the answers |
| F0 | the orchestrator | wave 0 | `.agent/.local/.localSpec/AdditionalSpecs.md` (§4, new §6), `.agent/.local/.localSpec/digest.md` | row 9; the interfaces below, frozen |
| A | **TW** names and register | F0 | new `src/HydrologicalTwinBetaSeries/twin.py`, new `src/HydrologicalTwinBetaSeries/register.py`, the register file of D1, new `tests/test_twin.py`, new `tests/test_register.py` | rows 2, 3 |
| A | **HOST** the host session | F0 | new `src/HydrologicalTwinBetaSeries/host.py`, new `tests/test_host.py` | row 4 |
| A | **STEPS** the four steps | F0 | new `src/HydrologicalTwinBetaSeries/steps.py`, new `tests/test_steps.py` | rows 5, 6 |
| A | **DM** the manual deployment | F0, test 12's script read | new `src/HydrologicalTwinBetaSeries/deploy/__init__.py`, new `src/HydrologicalTwinBetaSeries/deploy/manual.py`, new `src/HydrologicalTwinBetaSeries/deploy/manual.sh`, new `tests/test_manual_deploy.py` | row 7 |
| A | **CLI** the command | F0 | new `src/HydrologicalTwinBetaSeries/cli.py`, `src/HydrologicalTwinBetaSeries/__init__.py` (`__all__`), new `tests/test_cli.py` | row 1 |
| B | **DOC** | Gate A | `README.md`, new `docs/twin.md` | row 8 |
| C | **R1** run on MOLO1 | Gate B; adminSys HostEntry archived; AccessProfiles Gate D | nothing in the repository but the *Ran on* line of `docs/twin.md`; the root steps are ORX's | row 10 |

**Interfaces frozen by F0**, which two lanes share:
- `twin.py` (TW → HOST, STEPS, DM, CLI): `TwinName(tw: str, i: int)` with `account`, `dev_recipe`,
  `public_recipe`, `places`; `TwinNameError`.
- `register.py` (TW → STEPS): `TwinRegister.host_of(name) -> str | None`, `TwinRegister.add(name,
  alias)`.
- `host.py` (HOST → STEPS): `HostSession(alias)`, `profile() -> Literal["orx", "devx", "usrx",
  "unregistered"]`, `run(argv) -> CompletedProcess`, `registration_request(login, pubkey) -> str`.
- `steps.py` (STEPS → CLI): `TwinSteps(session, name)` and its four methods, their exit codes (0, 3
  unregistered, 4 refused for the profile).
- `deploy/manual.py` (DM → CLI): `ManualDeploy(name).plan(step) -> list[str]`, `.run(step, *args)`.
- From adminSys, read and not frozen here: HostEntry I1 (`asys-profile`'s output, the request
  format), AccessProfiles §0 and its F1 (`tw-orx` verbs, `tw-connect` arguments, the places).

Each wave-A lane codes against stubs of the others, and against fakes of `ssh` and of adminSys's host
commands, until they merge.

**Files two lanes would both edit.** `__init__.py` is CLI's only: the other lanes give their names to
`__all__` through the orchestrator's merge note. `pyproject.toml` (`[project.scripts] twin`) and
`pixi.toml` (the task `twin`, and `manual.sh` as package data) belong to no lane. The orchestrator
changes them at Gate A, with the version bump, because both are `bump-version` targets.

**Gates.**
- *Gate A*: lint, the whole suite on fakes, rows 1 to 7 and 9. Release proposed: **minor** (0.4.0), a
  new public command.
- *Gate B*: row 8, every link resolving, every command named in a document present in `cli.py`.
  Release: patch.
- *Gate C*: row 10 quoted from DEV1's run, row 11. This plan is archived, and its row on TowardsHTBS
  turns `done` in the same change, through ORX.

## 6. Decisions for the owner

Asked with `AskUserQuestion` in wave 0, before F0.

- **D1 — The HTBS register.**
  - (a) `.config/twins.toml` in HTBS's root: one table per `$TWX` with its host's alias, written by
    `twin instantiate`, readable and editable by hand.
  - (b) HTBS's `.omniscience`, through `cgitsync omniscience register` and `get`, where the pipeline's
    register stage records States.

  *Recommendation: (a). `reach` must work before a twin's first State, and a TOML file meets the
  by-hand rule. (b) can mirror it later.* **Blocks:** TW, STEPS.
- **D2 — How `host-connect` reaches a host.**
  - (a) `ssh <alias>`, the alias from the person's `~/.ssh/config` (sshKeyGen deploys it); HTBS holds
    no address and no port.
  - (b) The register also holds the address and port.

  *Recommendation: (a). HTBS's root is public, and the tree keeps addresses out of every tracked
  file.* **Blocks:** HOST.
- **D3 — What `interact` sends.**
  - (a) A pipeline request printed for ORX, in HostEntry I1's format with `kind = "pipeline"` and the
    stage, sent as the registration is; ORX runs `tw-orx`.
  - (b) A request file left on the host, in a place ORX reads (AccessProfiles D17 b, a spool).

  *Recommendation: (a), as the owner chose for registration. It needs no new place on the host, and
  (b) can follow once AccessProfiles D17 is answered.* **Blocks:** STEPS.
- **D4 — How generic `deploy manual` is.**
  - (a) One script for any twin: the account, the places and the recipe from `TW` and `i`, and the
    repositories, the store's alias and its path read from the recipe.
  - (b) HTBS runs the twin's own `tools/deploy.sh`, and each twin keeps its script.

  *Recommendation: (a). One script to keep for every twin, and test 12's own checks stay as they are.*
  **Blocks:** DM.
- **D5 — Where `deploy manual deliver` writes the answer.** It follows adminSys's SplitTwinHosts D5:
  `/home/$TWX` (a) or `/home/<login>/twin/$TWX` (b). *No choice of its own; DM codes both and F0 keeps
  the one SplitTwinHosts gives.* **Blocks:** DM.
- **D6 — `request`'s arguments.**
  - (a) Everything after `--` goes to `htas` or `htas-dev` unchanged.
  - (b) A fixed set of HTBS options, translated.

  *Recommendation: (a). HTAS's CLI stays the one reference, and HTBS adds nothing to keep in step.*
  **Blocks:** STEPS, CLI.
- **D7 — Where `twin` runs.**
  - (a) The same command on a laptop and on a host: a step that needs the host runs `ssh <alias>`
    unless it already runs there.
  - (b) Two commands: a client `twin` and a host-side `twin-host`.

  *Recommendation: (a). One command to learn, and `deploy manual` already needs to run on the host.*
  **Blocks:** HOST, CLI.

## 7. Out of scope

- adminSys's host side: `asys update`, `asys-profile`, `asys register` (HostEntry); `tw-orx`,
  `tw-connect` and the places (AccessProfiles). Requests go to `dependencies/adminSys/`.
- The keys (sshKeyGen's ProfileKeys) and the `DATA` variable (ComplexGitSync's LocalVariables).
- HTAS's own CLIs, `htas` and `htas-dev`, and the channels they use between levels (adminSys's
  AccessProfiles D17).
- HTBS's own recipe and resimulation spaces: HtbsFirstSpecs, in HTAS's space.
- ht-synthcase-1's `tools/deploy.sh` itself: it stays in the twin until DEV1 removes it.
