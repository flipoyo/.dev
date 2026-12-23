# TwConnect — `pixi run htbs tw-connect NAME`: a person asks a twin by its name, a GATE serves it, as-orx records its state; the TWX POC runs it on MOLO1 with `synthcase`

*Created: 2026-12-23*

*Branch: HT-BETA*

> **Roadmap:** TowardsHTBS (adminSys; `pixi run xos roadmap TowardsHTBS` from MetaDevSpace), milestone
> M1 on MOLO1, role DEV1, with DEV2 as ORX for the host side of the run. Ranked **1-1**, first in
> HTBS's pile: it takes the rank of TwinCli, which it supersedes.

> **From** the short ticket [poc-twin](../archive/.closedUserTicket/20261223_poc-twin.md), sent by
> MetaDevSpace on 2026-12-23 and archived in this change. It holds the owner's words and answers.

> **Supersedes** [TwinCli](../archive/20261223_TwinCli_DevPlanTicket.md) (`pixi run twin`), archived in
> this change. Carried over: the registration request (adminSys HostEntry I1), ssh faked in the tests,
> no address in any tracked file, every step printable as plain bash. Left there for a later plan: the
> four steps and `twin deploy manual` (TwinCli §2.4).

> **Owner answers — 2026-12-23**, asked while the request and this plan were written:
> - **Names.** `TW = PREFIX-NAME` (`ht-synthcase`); `TWX = NAME-$i`, `i` the count of the htbs commands
>   that changed the twin's state, recorded by as-orx as `NAME-$i.gts`. This replaces `ht-$TW-$i` with
>   `i` given.
> - **TS** is a timestamp, `htbs-YYYYMMDDhhmmss`, written once on the machine of X and once on the host.
> - **No ukey:** a registration request for ORX. The POC goes on: ORX registers X, X runs `tw-connect`
>   again and is served by as-usrx.
> - **X/.ukey** is sshKeyGen's store, `~/.cgs/.ukey/`. htbs gets its public parts through genkey and
>   never opens a secret.
> - **The host is reached** by ssh to as-usrx, whose forced command is `asys tw-connect`; asys asks
>   as-orx `whereis NAME`.
> - **Keys:** as-orx writes on the private/distant repository; as-devx and as-usrx read.
> - **`ht-synthcase`** is a new gitRepo on `gitlab.com/htas1`, made from ht-synthcase-1 by ORX by hand
>   (lane L0).
> - **The three parts of name.cgs:** `.pipeline` is `htas1/ht-synthcase-pipeline`, private on the
>   provider, written by as-orx; `.local` a private bare repository on MOLO1; `.cgs` is
>   `htas1/ht-synthcase`.
> - **The pipeline record** is NAME, ALIAS, PREFIX, STATE: for HTBS `HydrologicalTwinBetaSeries`,
>   `htbs` (`pixi run htbs`), `ht`, `flipoyo@github` (owner `flipoyo`, provider `github`), as
>   ComplexGitSync is `ComplexGitSync`, `cgitsync`, `cgs`, `flipoyo@github`.

## Abstract — read this first

**The one-line version.** HTBS gets its command, `pixi run htbs`, and its first verb, `tw-connect NAME`.
X runs it from the HTBS clone. htbs asks genkey who X is. With no ukey, X gets a registration request
to send to ORX. With a ukey, htbs opens ssh to as-usrx on the GATE, whose forced command is
`asys tw-connect`. as-orx finds the twin, records a new state with cgitsync and pushes it, and delivers
the twin to `/home/TWX`. htbs writes the answer in `$HOME/.cgs/htbs-TS/`, with `name.cgs` in three
parts.

**What this document is.** What exists (§1), the design (§2), the gitRepo of the POC (§3), the
acceptance (§4), the lanes, waves and gates (§5), the decisions for the owner (§6) and what stays out
(§7).

**Who it is for.** DEV1, who implements it. DEV2 as ORX, who makes `ht-synthcase` (L0) and runs the
host side of the POC. The lead, orchestrator and workers of `implement TwConnect`.

**What you need to do with it.** Answer D1 to D7 in wave 0. Run waves A and B on fakes. Run wave C on
MOLO1 once L0 is done and adminSys delivers what §2.4 asks.

```mermaid
sequenceDiagram
    participant X as X.env (DEV1)
    participant G as genkey (X)
    participant U as as-usrx (MOLO1)
    participant O as as-orx (MOLO1)
    participant R as htas1 (gitlab)
    X->>G: genkey where, then list --public
    G-->>X: no ukey
    X-->>X: registration request, exit 3
    Note over X,O: X sends it to ORX (DEV2), who runs asys register
    X->>U: ssh, forced asys tw-connect synthcase
    U->>O: whereis synthcase
    O->>R: cgitsync records synthcase-1.gts, push ht-synthcase-pipeline
    O->>U: delivers /home/synthcase-1
    U-->>X: the answer (TW, TWX, i, branch, three parts)
    X-->>X: $HOME/.cgs/htbs-TS/name.cgs
```

---

## 1. What exists today

- **HTBS 0.3.0** is a package with no code (`src/HydrologicalTwinBetaSeries/__init__.py`). It has the
  tasks `test`, `lint` and `agentic`, and the `dev` environment with ComplexGitSync 9.6.0. It has no
  command.
- **sshKeyGen 2.6.0**, read on 2026-12-23 after a pull. Three commands matter here:
  - `genkey where` lists the sealed files of `~/.cgs/.ukey/` and asks no password. An empty list
    means X has no ukey.
  - `genkey list --public` prints the public line of each key. It needs X's e-mail and master
    password, typed into genkey, never into htbs.
  - `genkey temp` (2.5.0) runs `create`, `list`, `revoke`, `expire` and `agent`. It makes one random
    key per name and repository under `DIR/<name>/<owner>/<repo>/`. It has **no built-in owner**, so
    give `--owner htas1 --provider gitlab` or `GENKEY_TEMP_OWNER`. It prints the public key, and the
    caller registers it. It advises a read-only deploy key, and a write key is ORX's choice at the
    provider. The agent runs as the account that works.
- **ComplexGitSync 9.7.0** has the local variables (`local_var` in a `.cgs`). HTBS pins 9.6.0.
- **adminSys 0.7.0** makes the profiles and the twins' accounts. HostEntry plans `asys register` and
  the registration request (I1); AccessProfiles plans `tw-connect` in its wave D. Neither plans yet a
  forced command on as-usrx, or `whereis`, or `/var/.cgs/htbs-TS/`.
- **ht-synthcase-1** is on `gitlab.com/htas1`, branches `main` and `HT-BETA`.

## 2. The design

### 2.1 Names and places, one class each

| Class | Holds | For HTBS, in the POC |
|---|---|---|
| `PipelineRecord` | `name`, `alias`, `prefix`, `state` (`owner@provider`), `default_branch`, `fallback_branch` | `HydrologicalTwinBetaSeries`, `htbs`, `ht`, `flipoyo@github`, `devx` (`HT-BETA` for the POC), `main` |
| `TwinName(record, name)` | `tw = prefix-name`; refuses a name not `^[a-z][a-z0-9]*$` | `ht-synthcase` |
| `TwinState(twin, i)` | `twx = name-i`, `gts = name-i.gts`, `i` an integer ≥ 1 | `synthcase-1`, `synthcase-1.gts` |
| `LocalSpace` | `$HOME/.cgs/htbs-TS/` with `.config/`, `.cgitsync/`, `env.toml`, `name.cgs` | `~/.cgs/htbs-20261223101500/` |
| `HostPlaces(twin, state)` | what the answer names, never built by htbs on the host: `/var/.cgs/htbs-TS/TW`, `/data/TWX`, `/home/TWX` | `/var/.cgs/htbs-…/ht-synthcase`, `/home/synthcase-1` |

The branch comes from STATE: `default_branch` names it (`devx`, which is `HT-BETA` for the POC) and
`fallback_branch` is `main` when the default does not exist.

### 2.2 `htbs tw-connect NAME`

1. **The local space.** Find `$HOME/.cgs/htbs-*/`, or make `htbs-<UTC now>` with its four entries, mode
   0700 (D1).
2. **whois(X).** Run `genkey where`. No sealed file means no ukey. Otherwise run
   `genkey list --public --email EMAIL`, where X types the master password into genkey, and keep the
   public line. htbs stores no secret and no e-mail in any tracked file.
3. **No ukey, or a key the host does not know.** Print the registration request and exit 3:
   - the format is HostEntry I1's, with `kind = "tw-connect"`, NAME, the GATE's alias and the public
     key;
   - with no ukey, it first names the genkey command that makes one (sshKeyGen README, card 01).
4. **Served.** Run `ssh <gate> tw-connect NAME`, where `<gate>` is an alias of X's `~/.ssh/config`
   (D2). The forced command on as-usrx is `asys tw-connect` and reads `SSH_ORIGINAL_COMMAND`. htbs
   sends only `tw-connect NAME` and reads the answer (I2), never a shell.
5. **Write the answer.**
   - `name.cgs` gets its three parts (`.pipeline`, `.local`, `.cgs`) and the branch.
   - `env.toml` gets the pipeline record, the GATE alias, the host TS, `TW`, `TWX` and `i`.
   - `.cgitsync/` gets the state's copy, read only.
   - Print where `/home/TWX` is and how to open it (VS Code remote ssh, QGIS).
6. **`--dry-run`** prints the plain bash of steps 1 to 5 and runs nothing (AccessProfiles §0.4: every
   step can be done by hand).

Exit codes: 0 served, 2 bad NAME, 3 registration needed, 5 the GATE refused or did not answer in time.

### 2.3 What the host does (adminSys's; written here so the fakes match)

- as-usrx's forced command runs `asys tw-connect NAME` for a registered key, and refuses any other
  command.
- asys asks as-orx `whereis NAME`. as-orx holds `/var/.cgs/htbs-TS/TW/`, made at the install of the
  pipeline on the host.
- as-orx counts the state change and writes `NAME-$i.gts` in `.cgitsync/.memory`. It records the state
  with cgitsync and pushes `.pipeline` with its write key.
- as-orx delivers `/var/.cgs/htbs-TS/TW/.cgs/TWX`: to as-usrx, mounted on `/home/TWX`; to as-devx,
  mounted on `/data/TWX`.
- The keys are adminSys's `tw-keys` lane, made with genkey 2.5.0 (§1). In the POC, ORX makes them by
  hand (§3).

### 2.4 What HTBS asks of adminSys

The lead writes this request in wave 0, `DevTickets/dependencies/adminSys/htbs-tw-connect-gate.md`, for
`merge request`. It asks for:
- **The forced command** on as-usrx.
- **`whereis NAME`.**
- **The place** `/var/.cgs/htbs-TS/TW`.
- **The `.gts` count**, kept by as-orx.
- **The deliveries** to `/home/TWX` and `/data/TWX`.
- **Registration by public key**, for HostEntry's `asys register`.
- **The answer I2**: one TOML document on stdout with `tw`, `twx`, `i`, `branch`, `pipeline`, `local`,
  `cgs`, `home` and `host_ts` (D3).

HTBS codes against a fake of I2 until adminSys freezes it.

## 3. Lane L0: the gitRepo `ht-synthcase` (ORX, DEV2, by hand)

No Operating Space holds `ht-synthcase` yet. ORX makes it once, by hand, and htbs only reads it.
Create the empty projects `htas1/ht-synthcase` and `htas1/ht-synthcase-pipeline` (private) on
gitlab.com first, then run:

```bash
git clone --branch HT-BETA git@gitlab.com:htas1/ht-synthcase-1.git ht-synthcase
cd ht-synthcase
git remote rename origin synthcase-1
git remote add origin git@gitlab.com:htas1/ht-synthcase.git
git push -u origin HT-BETA
git push origin synthcase-1/main:refs/heads/main
```

On MOLO1, as as-orx, run the following. The `ssh-keygen` call happens inside `genkey temp create`.
Register each public key genkey prints: orx with write access on `ht-synthcase-pipeline`, usrx
read-only on `ht-synthcase` (devx follows with D7).

```bash
TS=$(date -u +%Y%m%d%H%M%S)
install -d -m 0750 /var/.cgs/htbs-$TS/ht-synthcase
git init --bare /var/.cgs/htbs-$TS/ht-synthcase/.local.git
genkey temp create --name orx  --repo ht-synthcase-pipeline --owner htas1 --provider gitlab --dir /var/.cgs/.tempkeys
genkey temp create --name usrx --repo ht-synthcase          --owner htas1 --provider gitlab --dir /var/.cgs/.tempkeys
```

L0 is done when `git ls-remote` shows `main` and `HT-BETA` on `htas1/ht-synthcase`, and
`genkey temp list --dir /var/.cgs/.tempkeys` shows both names live.

## 4. Acceptance

| # | Row | Evidence | Lane |
|---|---|---|---|
| 1 | `pixi run htbs --help` lists `tw-connect`, and `htbs tw-connect --help` gives an example | `tests/test_cli.py` | CLI |
| 2 | `PipelineRecord` reads HTBS's record, D4; `TwinName` gives `ht-synthcase` and refuses a bad NAME; `TwinState` gives `synthcase-1` and `synthcase-1.gts` and refuses `i < 1`; the branch falls back to `main` | `tests/test_names.py` | NAMES |
| 3 | `LocalSpace` makes `htbs-<TS>` once, with its four entries, 0700, and finds it again; D1's rule for several | `tests/test_local.py` (a temporary `HOME`) | LOCAL |
| 4 | whois: `genkey where` empty means no ukey; with a store, the public line from `genkey list --public`; htbs never reads `~/.cgs/.ukey/` itself | `tests/test_whois.py` (genkey faked) | WHOIS |
| 5 | No ukey, or a key the GATE refuses, prints the registration request in I1's format and exits 3 | `tests/test_connect.py` (ssh faked) | CONNECT |
| 6 | Served, htbs sends only `tw-connect NAME`, reads I2, and writes `name.cgs` with its three parts and branch, and `env.toml`; a bad answer exits 5 and writes nothing | `tests/test_connect.py` | CONNECT |
| 7 | `--dry-run` prints plain bash for every step and writes nothing | `tests/test_connect.py`; `bash -n` on the output | CONNECT |
| 8 | README: install, `pixi run htbs tw-connect NAME`, the three answers (refused, registration, served), at most 250 lines; `docs/tw-connect.md`: the places, I2, the by-hand path | the files; every command named exists | DOC |
| 9 | AdditionalSpecs §4 names `htbs` as public interface; a §6 says what htbs calls (genkey, ssh) and what it never runs (asys, cgitsync on the host); the digest follows | the diff | F0 |
| 10 | **POC on MOLO1, host level.** DEV1, no ukey, gets the request; DEV2 registers DEV1; DEV1's second `tw-connect synthcase` is served by as-usrx; `/var/.cgs/htbs-TS/ht-synthcase/.cgitsync/.memory/synthcase-1.gts` exists, and `/home/synthcase-1` is reachable by VS Code remote ssh | DEV1's and DEV2's runs, quoted | R1 |
| 11 | **POC, gitRepo level.** `htas1/ht-synthcase-pipeline` has the commit of `synthcase-1.gts`, pushed by as-orx's key; DEV1's `name.cgs` names the three parts and `HT-BETA` | `git log` of the pipeline repository, quoted | R1 |
| 12 | lint, test, `cgitsync status` `errors=0`, `agentic --check`, `tree_integrity.py` | the orchestrator's quote | orchestrator |

## 5. Lanes

**Nobody writes outside this tree**: lead, orchestrator and workers. L0 and the host side are ORX's,
by hand, outside the repository.

| Wave | Lane | Waits for | Owns | Delivers |
|---|---|---|---|---|
| 0 | the lead | — | `DevTickets/dependencies/adminSys/htbs-tw-connect-gate.md`; asks D1 to D7 | the answers, the request |
| 0 | **L0** ORX (DEV2) | — | nothing in the repository | §3 done |
| F0 | the orchestrator | wave 0 | `.agent/.local/.localSpec/AdditionalSpecs.md` (§4, §6), `.agent/.local/.localSpec/digest.md`, the record of D4 | row 9; the interfaces below, frozen |
| A | **NAMES** | F0 | new `src/HydrologicalTwinBetaSeries/names.py`, new `tests/test_names.py` | row 2 |
| A | **LOCAL** | F0 | new `src/HydrologicalTwinBetaSeries/local.py`, new `tests/test_local.py` | row 3 |
| A | **WHOIS** | F0 | new `src/HydrologicalTwinBetaSeries/whois.py`, new `tests/test_whois.py` | row 4 |
| A | **CONNECT** | F0 | new `src/HydrologicalTwinBetaSeries/connect.py`, new `tests/test_connect.py` | rows 5 to 7 |
| A | **CLI** | F0 | new `src/HydrologicalTwinBetaSeries/cli.py`, `src/HydrologicalTwinBetaSeries/__init__.py` (`__all__`), new `tests/test_cli.py` | row 1 |
| B | **DOC** | Gate A | `README.md`, new `docs/tw-connect.md` | row 8 |
| C | **R1** POC on MOLO1 | Gate B; L0; adminSys delivers §2.4 | nothing in the repository but the *Ran on* line of `docs/tw-connect.md` | rows 10, 11 |

**Interfaces frozen by F0.**
- `names.py`: `PipelineRecord.load() -> PipelineRecord`, `TwinName(record, name)`,
  `TwinState(twin, i)`, `TwinNameError`.
- `local.py`: `LocalSpace.find_or_make(home) -> LocalSpace`, `.write_cgs(parts, branch)`,
  `.write_env(...)`.
- `whois.py`: `whois() -> Whois(has_ukey: bool, public_key: str | None)`.
- `connect.py`: `GateSession(alias).tw_connect(name) -> Answer | Refused`, `Answer` parsed from I2,
  `registration_request(...) -> str`, exit codes of §2.2.
- From adminSys, read and not frozen here: HostEntry I1, and I2 until adminSys freezes it.

**Files two lanes would both edit.** `__init__.py` belongs to CLI. `pyproject.toml` (`[project.scripts]
htbs`) and `pixi.toml` (the task `htbs`, and ComplexGitSync's pin, D5) belong to the orchestrator, at
Gate A, with the version bump.

**Gates.**
- *Gate A*: lint, the suite on fakes, rows 1 to 7 and 9. Release proposed: **minor** (0.4.0), a new
  public command.
- *Gate B*: row 8, links resolving. Release: patch.
- *Gate C*: rows 10 and 11 quoted, row 12. This plan is archived. Its row on TowardsHTBS turns `done`
  in the same change, through ORX.

## 6. Decisions for the owner

Asked with `AskUserQuestion` in wave 0, before F0.

- **D1 — Several `htbs-*` folders in `$HOME/.cgs`.**
  - (a) Refuse and name them.
  - (b) Take the newest.

  *Recommendation: (a). One machine, one HTBS space, and a choice stays the person's.*
  **Blocks:** LOCAL.
- **D2 — How htbs names the GATE.**
  - (a) `--gate ALIAS`, kept in `env.toml` after the first success. The alias is in X's
    `~/.ssh/config`, never an address.
  - (b) A fixed alias per pipeline in the record.

  *Recommendation: (a). The POC has one GATE, MOLO1, and HTB1 comes next.* **Blocks:** CONNECT.
- **D3 — The answer I2.**
  - (a) One TOML document on stdout.
  - (b) JSON.

  *Recommendation: (a). The tree's files are TOML, and the format is readable by hand. adminSys
  freezes it.* **Blocks:** CONNECT.
- **D4 — Where the pipeline record lives.**
  - (a) `.config/pipeline.toml` of HTBS: `name`, `alias`, `prefix`, `state`, `default_branch`,
    `fallback_branch`.
  - (b) `[tool.htbs.pipeline]` in `pyproject.toml`.

  *Recommendation: (a). It is readable by hand, and the same file shape fits ComplexGitSync's record
  later.* **Blocks:** NAMES.
- **D5 — ComplexGitSync's pin.** Move the dev environment from 9.6.0 to 9.7.0 (local variables), or
  keep 9.6.0. htbs runs no cgitsync in this plan.

  *Recommendation: 9.7.0, so the `name.cgs` htbs writes is read by the same cgitsync as on the host.*
  **Blocks:** F0.
- **D6 — Which commands count as a state change.**
  - (a) Only a served `tw-connect` that changes the twin. The first one makes `synthcase-1`, and a
    repeated `tw-connect` gives the same TWX.
  - (b) Every served `tw-connect`.

  *Recommendation: (a). `i` counts state, not visits. The count is as-orx's; htbs only reads it.*
  **Blocks:** CONNECT, adminSys's request.
- **D7 — as-devx.**
  - (a) The POC serves as-usrx only, and `--dev` (as-devx, `/data/TWX`, `htas-dev`) is a later wave.
  - (b) Both in this plan.

  *Recommendation: (a). The POC needs only USRX (DEV1).* **Blocks:** CONNECT, CLI.

## 7. Out of scope

- **adminSys's host side.** The forced command, `whereis`, `asys register`, the profiles, the places
  and the keys' `tw-keys` lane are adminSys's. They are asked in §2.4.
- **genkey and cgitsync themselves.** A lack there is a request to sshKeyGen or ComplexGitSync.
- **HTAS's `htas` and `htas-dev`**, and what X does in `/home/TWX`.
- **TwinCli's four steps and `twin deploy manual`**, left in the archived TwinCli for a later plan.
- **The rename of `TWX` in the roadmap and other tickets** (`ht-$TW-$i` to `NAME-$i`). It is owed by
  ORX in TowardsHTBS and the adminSys plans.
