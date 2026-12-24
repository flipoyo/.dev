# TwConnect — `pixi run htbs tw-connect NAME`: a person asks a twin by its name, a GATE serves it, as-orx records its state; the TWX POC runs it on MOLO1 with `synthcase`

*Created: 2026-12-23*

*Branch: HT-BETA*

> **Closed — 2026-12-24, on the owner's order** ("drop it no real case run", then "archive the ticket
> on my command"). Waves 0 to B and the client fix of 2026-12-24 landed (htbs 0.7.1; `pixi run test`
> 487 passed, `pixi run test-integration` 42 passed). **Wave C is dropped: rows 10 and 11 were never
> run.** htbs has not been run against a real GATE, and nothing below is evidence that it was. No
> other ticket takes rows 10 and 11 over. Lane L0 and the roadmap row of milestone M1 are ORX's.

> **Status — 2026-12-23: open.** Waves 0, F0, A1 (NAMES, LOCAL, WHOIS, CLI), A2 (CONNECT) and B (DOC)
> are done, and Gates A and B passed: HTBS 0.4.0, one release for both, no tag. Wave C (R1, rows 10
> and 11, the POC on MOLO1) waits for L0 and for adminSys to deliver §2.4. The plan is archived at
> Gate C.
>
> **Re-ranked 2026-12-23 from 1-1 to 1-2** (owner, `write DevPlanTicket`): the plan
> TwConnectIntegration comes first. Its live tier covers the cases that end at the request I1 (no ukey, an unregistered ukey); a served case at MOLO1 is not in it (owner, 2026-12-23): wave C (rows 10 and 11) is run by DEV1 and ORX with the keys.

> **Roadmap:** TowardsHTBS (adminSys; `pixi run xos roadmap TowardsHTBS` from MetaDevSpace), milestone
> M1 on MOLO1, role DEV1, with DEV2 as ORX for the host side of the run. Ranked **1-1**, first in
> HTBS's pile: it takes the rank of TwinCli, which it supersedes.

> **From** the short ticket [poc-twin](.closedUserTicket/20261223_poc-twin.md), sent by
> MetaDevSpace on 2026-12-23 and archived in this change. It holds the owner's words and answers.

> **Supersedes** [TwinCli](20261223_TwinCli_DevPlanTicket.md) (`pixi run twin`), archived in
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

> **Owner answers — 2026-12-23, wave 0 of `implement TwConnect`.** Asked with `AskUserQuestion`.
> Where they differ from the block above or from §2 to §6, they win, and F0 rewrites those sections:
> - **STATE** is `$PREFIX-$NAME-$i.gts` (`ht-synthcase-1.gts`): the GitTree State of the twin,
>   identified by its Merkle root (`[tree_integrity] merkle_root`, as ComplexGitSync's `GtsDocument`
>   recomputes it). It replaces `NAME-$i.gts`.
> - **`i`** is the counter of TWX. It counts every `.gts` emitted, whatever the branch: each GitTree
>   State that devx builds is a change of state. It only grows: a `cgitsync release freeze` of `i`,
>   then `i++`. This replaces D6.
> - **The record field `state`** is the release tag of a Merkle root, and it leads straight to a
>   GitTree State. It is the tag that `cgitsync release freeze` writes for `i`, and the back end can
>   be asked by htbs to make it. Tags are made by cgitsync only, for a release. This replaces
>   `owner@provider`.
> - **htbs runs genkey and ssh, never asys.** `tw-connect` is understood by asys: asys consumes NAME
>   and serves TWX. htbs is the local client, and it triggers pixi actions on the back end. On X,
>   ComplexGitSync only checks the Merkle root of the STATE the answer names.
> - **The five modules of §5 stay**, `TwinState` in `names.py`.
> - **D1** (a) refuse and name them. **D2** (a) `--gate ALIAS`. **D3** (a) TOML; I2 also carries `state`
>   (the STATE file name) and `merkle_root`. **D4** (a) `.config/pipeline.toml`. **D7** (a) as-usrx only.
> - **D5.** Pin by `branch = "HT-BETA"`, the state of the branch; `pixi.lock` records the commit. A tag
>   is made only for a release, with cgitsync. This reverses HtbsPixiRebalance's never-by-branch rule
>   for the tools, and `tests/unit/test_dependencies.py` follows.
> - **The pixi aliases** (the lead's reading of the answers): `cgitsync` (ComplexGitSync) and `genkey`
>   (sshKeyGen), both on `HT-BETA`, join the default environment with the task `htbs`, because the
>   local client needs them; `asys` (adminSys, private, over ssh), on `HT-BETA`, is the back end's
>   and goes in the `dev` feature. The tests live in `tests/unit/`.

> **Amended 2026-12-24** (short ticket htbs-gate-side, points 1 to 3; owner: fix the client for
> MOLO1). htbs never runs `ssh-copy-id`: a refused key gets I1 at once. Nobody logs in as `as-usrx`,
> a locked profile: X has a personal login, member of it. htbs assumes no forced command (GateServe
> D1, adminSys). Where §2.2, §2.3 and the diagram say otherwise, this block wins. Point 4, the branch,
> is ORX's in L0.

## Abstract — read this first

**The one-line version.** HTBS gets its command, `pixi run htbs`, and its first verb, `tw-connect NAME`.
X runs it from the HTBS clone. htbs asks genkey who X is. With no ukey, X gets a registration request
to send to ORX. With a ukey, htbs opens ssh to as-usrx on the GATE, whose forced command is
`asys tw-connect`. as-orx finds the twin, records a new state with cgitsync and pushes it, and delivers
the twin to `/home/TWX`. htbs checks the Merkle root of the STATE it receives, `ht-synthcase-1.gts`,
and writes the answer in `$HOME/.cgs/htbs-TS/`, with `name.cgs` in three parts.

**What this document is.** What exists (§1), the design (§2), the gitRepo of the POC (§3), the
acceptance (§4), the lanes, waves and gates (§5), the decisions for the owner (§6) and what stays out
(§7).

**Who it is for.** DEV1, who implements it. DEV2 as ORX, who makes `ht-synthcase` (L0) and runs the
host side of the POC. The lead, orchestrator and workers of `implement TwConnect`.

**What you need to do with it.** D1 to D7 are answered (§6) and the interfaces are frozen (§5). Run
waves A1, A2 and B on fakes. Run wave C on MOLO1 once L0 is done and adminSys delivers what §2.4 asks.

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
    O->>R: cgitsync records ht-synthcase-1.gts, release freeze 1, push ht-synthcase-pipeline
    O->>U: delivers /home/synthcase-1
    U-->>X: the answer I2 (TW, TWX, i, branch, three parts, STATE, Merkle root)
    X-->>X: Merkle root checked, then $HOME/.cgs/htbs-TS/name.cgs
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

Rewritten by F0 on 2026-12-23 to agree with the wave-0 answers. §5 freezes the code that carries it.

### 2.1 Names and places, one class each

| Class | Module | Holds | For HTBS, in the POC |
|---|---|---|---|
| `PipelineRecord` | `names.py` | `name`, `alias`, `prefix`, `owner`, `state`, `default_branch`, `fallback_branch`, read from `.config/pipeline.toml` (D4 a) | `HydrologicalTwinBetaSeries`, `htbs`, `ht`, `flipoyo@github`, `""`, `HT-BETA`, `main` |
| `TwinName(record, name)` | `names.py` | `tw = PREFIX-NAME`; refuses a NAME not `^[a-z][a-z0-9]*$` | `ht-synthcase` |
| `TwinState(twin, i)` | `names.py` | `twx = NAME-i`, `gts = PREFIX-NAME-i.gts` (STATE); `i` an integer ≥ 1 that only grows: `next()` gives `i + 1`, and there is no way down | `synthcase-1`, `ht-synthcase-1.gts` |
| `LocalSpace` | `local.py` | `$HOME/.cgs/htbs-<TS>/` with `.config/`, `.cgitsync/`, `env.toml`, `name.cgs`, mode 0700 | `~/.cgs/htbs-20261223101500/` |
| `CgsParts` | `local.py` | the three parts of `name.cgs`: `.pipeline`, `.local`, `.cgs` | `gitlab:htas1/ht-synthcase-pipeline`, (asys's), `gitlab:htas1/ht-synthcase` |
| `Whois` | `whois.py` | whether X has a ukey, and its public lines, as genkey prints them | `has_ukey`, `public_keys` |
| `Answer` | `connect.py` | the answer I2 of the GATE, checked | TW, TWX, `i`, branch, three parts, `/home/synthcase-1`, host TS, STATE, Merkle root, the `.gts` text |

**STATE** is `$PREFIX-$NAME-$i.gts` (`ht-synthcase-1.gts`): the GitTree State of the twin, identified
by its Merkle root (`[tree_integrity] merkle_root`). **`i`** counts every `.gts` emitted for the
twin, whatever the branch: each GitTree State devx builds is a change of state. as-orx keeps it on
the host, runs `cgitsync release freeze` of `i`, then `i++`. htbs only reads `i` from the answer.

**The record field `state`** is the release tag of a Merkle root, the tag `cgitsync release freeze`
writes; it leads straight to a GitTree State. HTBS has made no release yet, so it is `""`: empty
means no release. `flipoyo@github` (owner@provider) is kept, in its own field `owner`: it says on
which account and provider the pipeline's repositories live, and the owner retired it only as
`state`.

**The branch.** The GATE names it in the answer. It must be the record's `default_branch` (`HT-BETA`,
the devx line of the POC) or its `fallback_branch` (`main`), which `PipelineRecord.branch()` gives
when the default does not exist.

### 2.2 `htbs tw-connect NAME`

htbs is the local client. It runs genkey and ssh, and nothing else: never asys, never cgitsync.
asys, on the GATE, consumes NAME and serves TWX. ComplexGitSync is used on X only as a library, to
check the Merkle root of the STATE the answer carries.

1. **The local space.** Find `$HOME/.cgs/htbs-<TS>/`, or make `htbs-<UTC now>` with its four
   entries, mode 0700. Several `htbs-<TS>` folders: refuse and name them (D1 a).
2. **The GATE.** `--gate ALIAS`, else the `gate` of `env.toml`, kept after the first success (D2 a).
   The alias is a bare `Host` of X's `~/.ssh/config`, never an address.
3. **whois(X).** Run `genkey where`. `UniversalKeys: 0`, or genkey's "none yet" line, means no ukey.
   Otherwise run `genkey list --public --email EMAIL`, where X types the master password into
   genkey, and keep the public lines. htbs never opens `~/.cgs/.ukey/`, and stores no secret and no
   e-mail anywhere.
4. **No ukey.** Print the genkey command that makes one and exit 3.
5. **Ask the GATE.** Run `ssh -o ConnectTimeout=15 ALIAS tw-connect NAME`. as-usrx's forced command
   is `asys tw-connect` and reads `SSH_ORIGINAL_COMMAND`. htbs sends only `tw-connect NAME`.
   - A key the GATE does not know (ssh exits 255 with `Permission denied`): print the registration
     request (I1, §5) and exit 3. ORX registers X with `asys register`, and X runs `tw-connect`
     again.
   - Refused (asys exits non-zero), unreachable, or no answer in 300 s: exit 5.
6. **Check the answer.** I2 is one TOML document (D3 a, §5). htbs checks its keys against NAME and
   the record, then the STATE it carries: `GtsDocument` must recompute every stored hash
   (`integrity_mismatches()` empty) and its `gittree_root` must equal `merkle_root`. Any failure exits
   5 and writes nothing.
7. **Write the answer**, all or nothing:
   - `.cgitsync/<STATE>` gets the `.gts` text, read only (0400), and is never rewritten;
   - `name.cgs` gets its three parts and the branch;
   - `env.toml` gets the GATE alias, TW, TWX, `i`, the branch, STATE, the Merkle root, `/home/TWX`,
     the host TS and the pipeline record.

   Then print where `/home/TWX` is and how to open it.
8. **`--dry-run`** prints the plain bash of every step and runs nothing, writes nothing
   (AccessProfiles §0.4: every step can be done by hand).

Exit codes: **0** served; **2** a problem on X (a bad NAME or option, no GATE alias, the local space,
genkey); **3** registration needed (no ukey, or a key the GATE does not know); **5** the GATE refused,
timed out or answered badly (a bad I2 or a bad Merkle root). D7 a: as-usrx only, no `--dev`.

### 2.3 What the host does (adminSys's; written here so the fakes match)

- as-usrx's forced command runs `asys tw-connect NAME` for a registered key, and refuses any other
  command.
- asys asks as-orx `whereis NAME`. as-orx holds `/var/.cgs/htbs-TS/TW/`, made at the install of the
  pipeline on the host.
- as-orx counts the state: it writes STATE, `$PREFIX-$NAME-$i.gts`, in `.cgitsync/.memory`, records it
  with cgitsync, runs `cgitsync release freeze` of `i`, then `i++`, and pushes `.pipeline` with its
  write key.
- as-orx delivers `/var/.cgs/htbs-TS/TW/.cgs/TWX` to as-usrx, mounted on `/home/TWX`. as-devx and
  `/data/TWX` are a later wave (D7 a).
- The keys are adminSys's `tw-keys` lane, made with genkey 2.5.0 (§1). In the POC, ORX makes them by
  hand (§3).

### 2.4 What HTBS asks of adminSys

The lead wrote the request in wave 0, `DevTickets/dependencies/adminSys/htbs-tw-connect-gate.md`, for
`transfer ticket`. It asks for the forced command, `whereis NAME`, the place `/var/.cgs/htbs-TS/TW`,
STATE and its counter kept by as-orx, the delivery to `/home/TWX`, registration by public key, and the
answer I2, one TOML document on stdout with the keys `tw`, `twx`, `i`, `branch`, `pipeline`, `local`,
`cgs`, `home`, `host_ts`, `state`, `merkle_root` and `gts`, the STATE's text, so that one ssh call
carries it (§5, *The answer I2*). The request I1 htbs prints is frozen in §5 too.

HTBS codes against a fake of I2 until adminSys freezes it. When adminSys's I1 or I2 differs, a new
ticket changes `connect.py`, and the fake follows.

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
| 1 | `pixi run htbs --help` lists `tw-connect`, and `htbs tw-connect --help` gives the examples and the exit codes; `htbs` alone refuses and lists its commands; the parser keeps DevSpecs *CLI Grammar* rules 1, 3, 4 and 5 | `tests/unit/test_cli.py` (connect faked) | CLI |
| 2 | `PipelineRecord.load()` reads `.config/pipeline.toml` (D4 a) and refuses a missing or unknown key; `TwinName` gives `ht-synthcase` and refuses a bad NAME; `TwinState` gives `synthcase-1` and `ht-synthcase-1.gts`, refuses `i < 1` and a `bool`, and `next()` gives `i + 1`; `branch()` falls back to `main` | `tests/unit/test_names.py` | NAMES |
| 3 | `LocalSpace` makes `htbs-<TS>` once, with its four entries, 0700, and finds it again; several `htbs-<TS>` are refused and named (D1 a); `name.cgs` and `env.toml` render as §5 says and parse with `tomllib`; `write_served` writes the STATE 0400, never rewrites a different one, and writes nothing when a write fails | `tests/unit/test_local.py` (a temporary `HOME`) | LOCAL |
| 4 | `genkey where` with no UniversalKey means no ukey and runs nothing else; with one, the public lines of `genkey list --public --email EMAIL`; genkey failing or missing is a `WhoisError`; htbs never reads `~/.cgs/.ukey/` | `tests/unit/test_whois.py` (genkey faked through the runner) | WHOIS |
| 5 | No ukey prints the genkey command and exits 3; a key the GATE does not know prints the registration request I1 and exits 3; refused, unreachable or timed out exits 5 | `tests/unit/test_connect.py` (genkey and ssh faked) | CONNECT |
| 6 | Served, htbs sends only `ssh -o ConnectTimeout=15 ALIAS tw-connect NAME`, reads I2, checks the Merkle root of STATE with `GtsDocument`, writes `.cgitsync/ht-synthcase-1.gts` (0400), `name.cgs` with its three parts and branch, and `env.toml` with the GATE alias; a bad I2 or a bad Merkle root exits 5 and writes nothing | `tests/unit/test_connect.py`; the real check on a `.gts` made with `GtsDocument` (`pytest.importorskip("ComplexGitSync")`) | CONNECT |
| 7 | `--dry-run` prints the §5 bash, runs nothing and writes nothing; `bash -n` accepts it | `tests/unit/test_connect.py` | CONNECT |
| 8 | README: install, `pixi run htbs tw-connect NAME`, the three answers (refused, registration, served), at most 250 lines; `docs/tw-connect.md`: the places, I1, I2, STATE, the by-hand path; `TUTOS/Tw-connect.md` (owner, 2026-12-23): the tutorial a person X follows step by step, from the HTBS clone to the served twin, through the registration request, DOCSTYLE abstract and graph first | the files; every command named exists | DOC |
| 9 | AdditionalSpecs §4 names `htbs` and its modules as public interface; §5 the names, places and states; §6 says what htbs calls (genkey, ssh) and what it never runs (asys, cgitsync on the host); the digest follows | the diff | F0 |
| 10 | **POC on MOLO1, host level.** DEV1, no ukey, gets the genkey command; with a ukey, the request; DEV2 registers DEV1; DEV1's next `tw-connect synthcase` is served by as-usrx; `/var/.cgs/htbs-TS/ht-synthcase/.cgitsync/.memory/ht-synthcase-1.gts` exists with the Merkle root DEV1 received, and `/home/synthcase-1` is reachable by VS Code remote ssh | DEV1's and DEV2's runs, quoted | R1 |
| 11 | **POC, gitRepo level.** `htas1/ht-synthcase-pipeline` has the commit of `ht-synthcase-1.gts`, pushed by as-orx's key, and the release tag of its freeze; DEV1's `name.cgs` names the three parts and `HT-BETA` | `git log` and `git tag` of the pipeline repository, quoted | R1 |
| 12 | lint, test, `cgitsync status` `errors=0`, `agentic --check`, `tree_integrity.py` | the orchestrator's quote | orchestrator |

## 5. Lanes

**Nobody writes outside this tree**: lead, orchestrator and workers. L0 and the host side are ORX's,
by hand, outside the repository.

| Wave | Lane | Waits for | Owns | Delivers |
|---|---|---|---|---|
| 0 | the lead | — | `DevTickets/dependencies/adminSys/htbs-tw-connect-gate.md`; asked D1 to D7 | done |
| 0 | **L0** ORX (DEV2) | — | nothing in the repository | §3 done |
| F0 | the orchestrator | wave 0 | this ticket (§2, §4, §5, §6), `.agent/.local/.localSpec/AdditionalSpecs.md` (§4 to §7), `.agent/.local/.localSpec/digest.md` | row 9; the interfaces below, frozen |
| A1 | **NAMES** | F0 | new `src/HydrologicalTwinBetaSeries/names.py`, new `tests/unit/test_names.py`, new `.config/pipeline.toml` | row 2 |
| A1 | **LOCAL** | F0 | new `src/HydrologicalTwinBetaSeries/local.py`, new `tests/unit/test_local.py` | row 3 |
| A1 | **WHOIS** | F0 | new `src/HydrologicalTwinBetaSeries/whois.py`, new `tests/unit/test_whois.py` | row 4 |
| A1 | **CLI** | F0 | new `src/HydrologicalTwinBetaSeries/cli.py`, new `tests/unit/test_cli.py` | row 1 |
| A2 | **CONNECT** | A1 merged | new `src/HydrologicalTwinBetaSeries/connect.py`, new `tests/unit/test_connect.py` | rows 5 to 7 |
| Gate A | the orchestrator | A2 merged | `pixi.toml`, `pixi.lock`, `pyproject.toml`, `tests/unit/test_dependencies.py`, the version's four copies | the plan below |
| B | **DOC** | Gate A | `README.md`, new `docs/tw-connect.md`, new `TUTOS/Tw-connect.md` | row 8 |
| C | **R1** POC on MOLO1 | Gate B; L0; adminSys delivers §2.4 | nothing in the repository but the *Ran on* line of `docs/tw-connect.md` | rows 10, 11 |

**Why two waves A.** A lane's working copy starts from the last commit and holds no other lane's
module. NAMES, LOCAL and WHOIS import no HTBS module, and CLI imports `connect` only inside `main`, so
the four run in parallel. CONNECT imports the three leaves and runs once they are merged into its
starting commit. `.config/pipeline.toml` goes to NAMES, not F0, for the same reason: NAMES's tests
read it.

**Until Gate A** the default environment has no ComplexGitSync and no genkey. No test runs genkey or
ssh (both are faked through the runner), and every test that imports ComplexGitSync starts with
`pytest.importorskip("ComplexGitSync")`. CONNECT runs `pixi run test` and `pixi run -e dev test`; the
`dev` environment has ComplexGitSync 9.6.0, whose `GtsDocument` has the same API as `HT-BETA`'s.

### 5.1 Interfaces frozen by F0

Shared by every lane:
- Every module starts with a docstring, sets `_log = logging.getLogger(__name__)`, and lists every
  public name in `__all__` (DevSpecs *Object-Oriented Design*). Classes own their validation;
  `@dataclass(frozen=True)` for value objects.
- Operational events (space made or found, genkey or ssh run, STATE written, served, each refusal) are
  logged at `INFO` or above, never printed (DevSpecs *Logging*). Only the product goes to stdout: the
  dry-run script, the genkey command, the request I1, the served summary.
- A TOML string htbs writes is `json.dumps(value)`, a valid TOML basic string; an integer is
  `str(value)`; htbs writes no `bool` but the literal `true` of `name.cgs`. No `tomli_w`.
- `__init__.py` keeps `__version__` alone and imports no module, so `import HydrologicalTwinBetaSeries`
  needs neither ComplexGitSync nor genkey. No lane edits it.
- Tests live in `tests/unit/`, use `tmp_path` and `monkeypatch`, never the network, never the real
  `~/.cgs` or `~/.ssh`.

#### `names.py` (NAMES)

```python
__all__ = ["NAME_PATTERN", "PIPELINE_TOML", "PipelineRecord", "TwinName", "TwinNameError", "TwinState"]

NAME_PATTERN: Final = re.compile(r"[a-z][a-z0-9]*")          # used with fullmatch
PIPELINE_TOML: Final[Path] = Path(__file__).resolve().parents[2] / ".config" / "pipeline.toml"

class TwinNameError(ValueError):
    """A NAME, a record field or an index that breaks its rule; the message names the value and the rule."""

@dataclass(frozen=True)
class PipelineRecord:
    name: str             # fullmatch [A-Za-z][A-Za-z0-9]*        HydrologicalTwinBetaSeries
    alias: str            # NAME_PATTERN                         htbs
    prefix: str           # NAME_PATTERN                         ht
    owner: str            # fullmatch [A-Za-z0-9][A-Za-z0-9_-]*@[a-z]+   flipoyo@github
    state: str            # "" (no release yet) or fullmatch [A-Za-z][A-Za-z0-9._-]*, a release tag
    default_branch: str   # fullmatch [A-Za-z0-9][A-Za-z0-9._/-]*   HT-BETA
    fallback_branch: str  # the same rule                          main
    # __post_init__ checks each field (str, its rule) and raises TwinNameError.

    @classmethod
    def from_dict(cls, data: Mapping[str, object]) -> "PipelineRecord": ...
        # exactly the seven keys: a missing or an unknown key raises TwinNameError
    @classmethod
    def from_toml(cls, path: Path) -> "PipelineRecord": ...
        # tomllib; an unreadable file or bad TOML raises TwinNameError
    @classmethod
    def load(cls, path: Path | None = None) -> "PipelineRecord": ...   # from_toml(path or PIPELINE_TOML)
    def to_dict(self) -> dict[str, str]: ...
        # keys in this order: name, alias, prefix, owner, state, default_branch, fallback_branch
    @property
    def released(self) -> bool: ...                                   # state != ""
    def branch(self, existing: Collection[str]) -> str: ...
        # default_branch if in existing, else fallback_branch if in existing, else TwinNameError

@dataclass(frozen=True)
class TwinName:
    record: PipelineRecord
    name: str                                    # NAME_PATTERN, else TwinNameError
    @property
    def tw(self) -> str: ...                     # f"{record.prefix}-{name}"   ht-synthcase
    def state(self, i: int) -> "TwinState": ...  # TwinState(self, i)

@dataclass(frozen=True)
class TwinState:
    twin: TwinName
    i: int                                       # an int, not a bool, >= 1, else TwinNameError
    @property
    def twx(self) -> str: ...                    # f"{twin.name}-{i}"           synthcase-1
    @property
    def gts(self) -> str: ...                    # f"{twin.tw}-{i}.gts"         ht-synthcase-1.gts, STATE
    def next(self) -> "TwinState": ...           # TwinState(twin, i + 1); there is no way down
```

`.config/pipeline.toml`, exactly (D4 a):

```toml
# The pipeline record of HydrologicalTwinBetaSeries (TwConnect D4), read by htbs (names.PipelineRecord).
# state: the release tag of a Merkle root, written by cgitsync release freeze; empty until the first release.
name = "HydrologicalTwinBetaSeries"
alias = "htbs"
prefix = "ht"
owner = "flipoyo@github"
state = ""
default_branch = "HT-BETA"
fallback_branch = "main"
```

#### `local.py` (LOCAL)

```python
__all__ = ["CgsParts", "LOCAL_PATTERN", "LocalSpace", "LocalSpaceError", "REPO_ID_PATTERN", "STATE_PATTERN"]

LOCAL_PATTERN: Final = re.compile(r"htbs-\d{14}")                              # fullmatch, the folder name
REPO_ID_PATTERN: Final = re.compile(r"[A-Za-z][A-Za-z0-9_-]*:[^\s/:\\]+(/[^\s/:\\]+)+")   # provider:owner/repository, as cgitsync parse_repo_id
STATE_PATTERN: Final = re.compile(r"[a-z][a-z0-9]*-[a-z][a-z0-9]*-[1-9][0-9]*\.gts")    # PREFIX-NAME-i.gts

class LocalSpaceError(RuntimeError):
    """The local space cannot be found, made or written: several htbs-<TS> (each named, sorted), a mode
    not 0700, a STATE that would change, a bad part, a failed write."""

@dataclass(frozen=True)
class CgsParts:
    pipeline: str   # .pipeline, private/distant, read-only on X   gitlab:htas1/ht-synthcase-pipeline
    local: str      # .local, private/local, writable              (as asys names it)
    cgs: str        # the project, the root of the tree            gitlab:htas1/ht-synthcase
    # each must fullmatch REPO_ID_PATTERN, else LocalSpaceError

@dataclass(frozen=True)
class LocalSpace:
    root: Path                                   # $HOME/.cgs/htbs-<TS>
    @property
    def ts(self) -> str: ...                     # root.name, "htbs-20261223101500"
    @property
    def config_dir(self) -> Path: ...            # root / ".config"
    @property
    def cgitsync_dir(self) -> Path: ...          # root / ".cgitsync"
    @property
    def env_path(self) -> Path: ...              # root / "env.toml"
    @property
    def cgs_path(self) -> Path: ...              # root / "name.cgs"

    @classmethod
    def find(cls, home: Path) -> "LocalSpace | None": ...
        # the directories of home/.cgs whose name fullmatches LOCAL_PATTERN; none: None; one: it;
        # several: LocalSpaceError naming each, sorted. Makes nothing.
    @classmethod
    def find_or_make(cls, home: Path, now: datetime) -> "LocalSpace": ...
        # find(); none: make home/.cgs (0700 when made) and htbs-<now in UTC, %Y%m%d%H%M%S>.
        # Found or made, the folder must be 0700 (else LocalSpaceError), and each missing entry is
        # made: .config/ and .cgitsync/ 0700, env.toml and name.cgs empty, 0600. Never chmods what exists.
    def read_env(self) -> dict[str, object]: ...  # tomllib of env.toml; {} when empty; bad TOML: LocalSpaceError

    @staticmethod
    def render_cgs(parts: CgsParts, *, project: str, branch: str, fallback_branch: str) -> str: ...
    @staticmethod
    def render_env(values: Mapping[str, "str | int | Mapping[str, str | int]"]) -> str: ...
        # keys fullmatch [a-z][a-z0-9_]*; a bool or another type raises LocalSpaceError
    def write_served(self, *, state: str, gts: str, cgs: str, env: str) -> None: ...
        # all or nothing. state fullmatches STATE_PATTERN. If .cgitsync/<state> exists with the same
        # bytes it is kept; with other bytes, LocalSpaceError before anything is written. Each file is
        # written to "<target>.tmp" in its folder, given its mode (STATE 0400, name.cgs and env.toml
        # 0600), then os.replace'd: STATE, name.cgs, env.toml. Any failure removes the .tmp files and
        # raises LocalSpaceError.
```

`render_cgs(parts, project="ht-synthcase", branch="HT-BETA", fallback_branch="main")` returns exactly,
every repository string through `json.dumps`:

```toml
# name.cgs of ht-synthcase, written by htbs tw-connect from the answer of the GATE; do not edit.
# .cgs the project, .pipeline private/distant (read-only), .local private/local (writable).
project = { name = "ht-synthcase", default_branch = "HT-BETA" }

repos = [
    { repository = "gitlab:htas1/ht-synthcase", fallback_branch = "main" },
    { repository = "gitlab:htas1/ht-synthcase-pipeline", relative_path = ".pipeline", fallback_branch = "main", private = true },
    { repository = "molo1:htbs-20261223101500/ht-synthcase", relative_path = ".local", fallback_branch = "main", private = true, writable = true },
]
```

`render_env` writes the line `# env.toml of the htbs local space, written by htbs tw-connect; no
secret, no e-mail.`, then each scalar as `key = value` in the order given, then each table as a blank
line, `[key]` and its scalars. CONNECT gives, in this order: `gate`, `tw`, `twx`, `i`, `branch`,
`state`, `merkle_root`, `home`, `host_ts`, then the table `pipeline` = `PipelineRecord.to_dict()`.

#### `whois.py` (WHOIS)

```python
__all__ = ["GENKEY", "PUBLIC_KEY_PATTERN", "Runner", "WHERE_TIMEOUT", "Whois", "WhoisError", "run"]

Runner = Callable[[Sequence[str], "float | None"], "subprocess.CompletedProcess[str]"]
GENKEY: Final = "genkey"
WHERE_TIMEOUT: Final = 30.0
PUBLIC_KEY_PATTERN: Final = re.compile(
    r"(ssh-ed25519|ssh-rsa|ecdsa-sha2-nistp(256|384|521)|sk-ssh-ed25519@openssh\.com"
    r"|sk-ecdsa-sha2-nistp256@openssh\.com) [A-Za-z0-9+/]+={0,3}( \S.*)?")   # fullmatch, one public line

def run(argv: Sequence[str], timeout: float | None = None) -> subprocess.CompletedProcess[str]: ...
    # subprocess.run(list(argv), capture_output=True, text=True, timeout=timeout, check=False);
    # never a shell; stdin is inherited, so genkey and ssh ask their passwords on the terminal.
    # FileNotFoundError and subprocess.TimeoutExpired propagate.

class WhoisError(RuntimeError):
    """genkey is missing, failed (its stderr in the message), timed out, printed a bad public line,
    or a UniversalKey exists and no e-mail was given."""

@dataclass(frozen=True)
class Whois:
    has_ukey: bool
    public_keys: tuple[str, ...] = ()
    # __post_init__: each line fullmatches PUBLIC_KEY_PATTERN; has_ukey False with keys: WhoisError
    @property
    def public_key(self) -> str | None: ...      # the first public line, or None
    @classmethod
    def ask(cls, email: str | None, runner: Runner = run) -> "Whois": ...
```

`Whois.ask` runs, through `runner` and nothing else:
1. `runner(["genkey", "where"], WHERE_TIMEOUT)`. A non-zero exit is a `WhoisError`. The ukey count is
   the integer of the stdout line `UniversalKeys: N`; with no such line (genkey prints
   `none yet: no sealed file here. ...`) it is 0. Zero: return `Whois(False)`, and run nothing more.
2. A ukey and `email is None`: `WhoisError("a UniversalKey exists: give --email EMAIL ...")`.
3. `runner(["genkey", "list", "--public", "--email", email], None)`, no timeout: X types the master
   password. A non-zero exit is a `WhoisError`. Each non-blank stdout line, stripped, is a public line:
   return `Whois(True, tuple(lines))`, which may be empty.

#### `connect.py` (CONNECT)

```python
__all__ = ["Answer", "AnswerError", "CONNECT_TIMEOUT", "EXIT_GATE", "EXIT_REGISTER", "EXIT_SERVED",
           "EXIT_USAGE", "GATE_ALIAS_PATTERN", "GateSession", "Refused", "RegistrationRequest",
           "SSH_TIMEOUT", "TwConnect", "check_state"]

EXIT_SERVED: Final = 0     # served
EXIT_USAGE: Final = 2      # a problem on X: NAME, an option, no GATE alias, the local space, genkey
EXIT_REGISTER: Final = 3   # registration needed: no ukey, or a key the GATE does not know
EXIT_GATE: Final = 5       # the GATE refused, timed out, or answered badly (bad I2 or bad Merkle root)
SSH_TIMEOUT: Final = 300.0
CONNECT_TIMEOUT: Final = 15
GATE_ALIAS_PATTERN: Final = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*")   # fullmatch: a bare ssh Host, no dot, @ or colon

class AnswerError(ValueError):
    """I2 is not the frozen TOML document, disagrees with NAME or the record, or its STATE fails the Merkle check."""

def check_state(gts: str, merkle_root: str) -> None: ...
    # imports ComplexGitSync inside the function; GtsDocument.from_dict(tomllib.loads(gts)), the same
    # as GtsDocument.from_toml on that text without writing it first. AnswerError when ComplexGitSync is
    # missing, the TOML is bad, ComplexGitSyncError is raised, integrity_mismatches() is not empty, or
    # gittree_root != merkle_root.

@dataclass(frozen=True)
class Answer:
    tw: str; twx: str; i: int; branch: str; pipeline: str; local: str; cgs: str
    home: str; host_ts: str; state: str; merkle_root: str; gts: str
    twin_state: TwinState
    @classmethod
    def parse(cls, text: str, twin: TwinName) -> "Answer": ...   # AnswerError on any failure below
    @property
    def parts(self) -> CgsParts: ...                            # CgsParts(pipeline, local, cgs)
    def to_dict(self) -> dict[str, str | int]: ...              # the twelve keys of I2

@dataclass(frozen=True)
class Refused:
    reason: Literal["unknown-key", "refused", "timeout", "unreachable"]
    detail: str
    @property
    def exit_code(self) -> int: ...      # EXIT_REGISTER for "unknown-key", else EXIT_GATE

@dataclass(frozen=True)
class GateSession:
    alias: str                           # GATE_ALIAS_PATTERN, else ValueError
    runner: Runner = run
    timeout: float = SSH_TIMEOUT
    def argv(self, twin: TwinName) -> list[str]: ...
        # ["ssh", "-o", f"ConnectTimeout={CONNECT_TIMEOUT}", alias, "tw-connect", twin.name]
    def tw_connect(self, twin: TwinName) -> "Answer | Refused": ...
        # TimeoutExpired: Refused("timeout"); FileNotFoundError: Refused("unreachable", "ssh not found");
        # exit 255 with "Permission denied" in stderr: Refused("unknown-key"); other 255:
        # Refused("unreachable", stderr); other non-zero: Refused("refused", stderr);
        # 0: Answer.parse(stdout, twin), whose AnswerError propagates.

@dataclass(frozen=True)
class RegistrationRequest:
    twin: TwinName
    gate: str
    host: str                            # X's short host name
    email: str | None = None
    public_keys: tuple[str, ...] = ()
    def render(self) -> str: ...         # the genkey command when public_keys is empty, else I1

@dataclass(frozen=True)
class TwConnect:
    name: str
    gate: str | None = None
    email: str | None = None
    dry_run: bool = False
    home: Path | None = None                       # None: Path.home()
    record: PipelineRecord | None = None           # None: PipelineRecord.load()
    runner: Runner = run
    checker: Callable[[str, str], None] = check_state
    now: Callable[[], datetime] = _utc_now          # private: datetime.now(timezone.utc)
    host: str | None = None                        # None: socket.gethostname().split(".")[0]
    out: TextIO | None = None                      # None: sys.stdout, read at run time
    def run(self) -> int: ...                      # one of the four EXIT_ codes; never raises for the cases below
    def script(self, space: LocalSpace | None, gate: str | None) -> str: ...   # the dry-run text
```

`TwConnect.run`, in this order:
1. `TwinName(record, name)`; `TwinNameError`: 2.
2. `--dry-run`: `LocalSpace.find(home)` (several: 2), the gate from `self.gate` or `env.toml`, print
   `script(...)`, return 0. Nothing runs, nothing is written, not even the local space.
3. `LocalSpace.find_or_make(home, now())`; `LocalSpaceError`: 2.
4. The gate: `self.gate`, else `read_env()["gate"]`; none, or not `GATE_ALIAS_PATTERN`: 2.
5. `Whois.ask(email, runner)`; `WhoisError`: 2. `public_key is None`: print
   `RegistrationRequest(...)` (the genkey command), return 3.
6. `GateSession(gate, runner).tw_connect(twin)`. `AnswerError`: 5. `Refused("unknown-key")`: print
   `RegistrationRequest(..., public_keys=whois.public_keys)` (I1), return 3. Another `Refused`: 5.
7. `checker(answer.gts, answer.merkle_root)`; `AnswerError`: 5, and nothing is written.
8. `space.write_served(state=answer.state, gts=answer.gts, cgs=LocalSpace.render_cgs(answer.parts,
   project=answer.tw, branch=answer.branch, fallback_branch=record.fallback_branch),
   env=LocalSpace.render_env({...}))`; `LocalSpaceError`: 2. Print the served summary, return 0.

#### `cli.py` (CLI)

```python
__all__ = ["build_parser", "main"]

def build_parser() -> argparse.ArgumentParser: ...
    # prog "htbs"; --version prints "htbs <__version__>"; one subcommand today, "tw-connect":
    #   NAME (positional), --gate ALIAS, --email EMAIL, --dry-run
    # its epilog: the examples and the exit codes below, verbatim
def main(argv: Sequence[str] | None = None) -> int: ...
    # parse; no subcommand: print the help to stderr, return 2 (CLI Grammar rule 5);
    # logging.basicConfig(level=INFO, format="htbs: %(message)s", stream=sys.stderr) when the root logger
    # has no handler; then `from .connect import TwConnect` inside main, and
    # return TwConnect(name=..., gate=..., email=..., dry_run=...).run().
    # argparse's own --help, --version and usage errors raise SystemExit (0, 0, 2) as argparse does.
```

The `tw-connect` epilog, verbatim:

```text
examples:
  pixi run htbs tw-connect synthcase --gate molo1 --email me@example.org
  pixi run htbs tw-connect synthcase --dry-run

exit codes: 0 served; 2 a problem on this machine (NAME, an option, the local space, genkey);
3 registration needed; 5 the GATE refused, timed out or answered badly.
```

`tests/unit/test_cli.py` fakes `connect` with
`monkeypatch.setitem(sys.modules, "HydrologicalTwinBetaSeries.connect", fake)`, a module object whose
`TwConnect` records its keyword arguments and whose `run()` returns a code; and it checks CLI Grammar
rules 1, 3, 4 and 5 on `build_parser()`.

**Amended at the quote of wave A1 (2026-12-23).** What the four lanes do beyond the text above is
part of the interface, and CONNECT codes against it:
- A class that reads a document carries `from_dict`, `to_dict` and its TOML reader; what htbs writes
  is rendered by `LocalSpace`. `PipelineRecord` has no `to_toml`, and `CgsParts` and `LocalSpace` no
  serialisation pair (AdditionalSpecs §4.3).
- `LocalSpace.render_cgs` and `render_env` end with a newline. `render_cgs` refuses a `project`,
  `branch` or `fallback_branch` that is empty or holds white space or a control character
  (`LocalSpaceError`). `read_env` on a missing `env.toml` raises `LocalSpaceError`. `find_or_make`
  takes a naive `now` as UTC. `write_served` also puts back what it had replaced when a later write
  fails.
- `whois.run` refuses a `str` or `bytes` argv (`TypeError`) and an empty one (`ValueError`).
  `Whois.ask` turns `FileNotFoundError`, `TimeoutExpired` and any other `OSError` from the runner
  into `WhoisError`.
- The `tw-connect` epilog stays as frozen: "an option" covers a missing `--gate`.

**Amended at the quote of wave A2 (2026-12-23).** CONNECT, as passed:
- `Answer.parse` is `tomllib.loads` then `Answer.from_dict(data, twin)`, public. It names every
  missing key first, then checks in the order of §5.2, and `Answer.__post_init__` checks each field
  again. `to_dict` gives the keys in the order of §2.4. `Answer.parse` does not check the Merkle root:
  `TwConnect.run` step 7 does, through `checker`.
- `TwConnect.run` never raises for its cases. A failing `PipelineRecord.load`, an `OSError` at step 3,
  and a `LocalSpaceError` from `render_cgs` or `render_env` exit 2. Another `OSError` from ssh is
  `Refused("unreachable")`. `check_state` turns `AttributeError`, `KeyError`, `TypeError` and
  `ValueError` from ComplexGitSync into `AnswerError`.
- `--dry-run` exits 2 on a bad gate (option or `env.toml`) or a bad `env.toml`; a found space with no
  `env.toml` gives `GATE`.
- `RegistrationRequest` and `Refused` refuse bad fields with `ValueError`; `RegistrationRequest` does
  not check the public lines again (`Whois` did). The genkey command keeps its frozen first line even
  when a UniversalKey exists with no key yet.
- "Writes nothing" on a refusal means nothing of the answer: step 3 has made the empty local space.
  Exit 3 is logged at `INFO`, the other refusals at `ERROR`.

### 5.2 The answer I2 (D3 a; HTBS's fake until adminSys freezes it)

One TOML document on the stdout of `ssh ALIAS tw-connect NAME`, exit 0. Twelve keys, all required;
an unknown key is ignored, so adminSys may add one. `Answer.parse` checks, in this order:

| Key | Type | Check | POC |
|---|---|---|---|
| `tw` | str | `== twin.tw` | `"ht-synthcase"` |
| `i` | int, not bool | `TwinState(twin, i)` accepts it | `1` |
| `twx` | str | `== TwinState.twx` | `"synthcase-1"` |
| `state` | str | `== TwinState.gts` | `"ht-synthcase-1.gts"` |
| `branch` | str | the record's `default_branch` or `fallback_branch` | `"HT-BETA"` |
| `pipeline`, `local`, `cgs` | str | `CgsParts` accepts them | `"gitlab:htas1/ht-synthcase-pipeline"`, `"molo1:htbs-20261223101500/ht-synthcase"`, `"gitlab:htas1/ht-synthcase"` |
| `home` | str | `== f"/home/{twx}"` (D7 a) | `"/home/synthcase-1"` |
| `host_ts` | str | fullmatches `LOCAL_PATTERN` | `"htbs-20261223101500"` |
| `merkle_root` | str | fullmatches `[0-9a-f]{64}` | the STATE's `[tree_integrity] merkle_root` |
| `gts` | str | not empty; the Merkle check is `TwConnect.run` step 7, through its `checker` (`check_state`) | the STATE's text, as `'''...'''` |

The `.gts` text travels in `gts`, a multi-line literal string, so one ssh call carries the answer and
its STATE. A `.gts` holds no `'''`; asys may use a multi-line basic string instead, and htbs reads any
TOML string.

**The test fake of a STATE** is made, not copied: build a `GtsDocument` with `from_dict` from a
`[document]` (`CGS_VERSION`, `generated_at`, `command_origin`), a `[project]` (`name`,
`root_absolute_path`), a `[tree_state]` (`lifecycle_state = "READY"`, `is_ready`, `registry_complete`)
and one root `[[repo_state]]` (`name`, `node_type = "root"`, `absolute_path = "$CGSTREE"`,
`relative_path = "."`, `repo_lifecycle_state`, `sync_state`, `commit_sha`, `worktree_state`,
`project_owner_name`, `project_name`, `repo_name`, `gitprovider`, `access_protocol`, `ref`); call
`ensure_snapshot_hash()`, `to_toml(tmp_path / "ht-synthcase-1.gts")`, and read the text back. Checked
by F0 on ComplexGitSync 9.6.0: `integrity_mismatches()` is `[]`; a changed `commit_sha` makes
`from_dict` raise `ConfigValidationError`.

### 5.3 The request I1 and the genkey command (HTBS's, until adminSys freezes HostEntry I1)

`RegistrationRequest.render()` with public lines (exit 3, after the GATE refused the key):

```toml
# htbs tw-connect synthcase: registration request for the ORX of molo1.
# Send this block as it is; once ORX has run asys register, run htbs tw-connect synthcase again.
kind = "tw-connect"
name = "synthcase"
gate = "molo1"
public_keys = [
    "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAA... me@laptop",
]
```

One `public_keys` line per line of `genkey list --public`, each through `json.dumps`: a UniversalKey
may hold several keys, and genkey's public lines do not say which one ssh offers the GATE.

With no public line (exit 3, before any ssh), `EMAIL` replaced by `shlex.quote(email)` when given:

```bash
# htbs tw-connect synthcase: no UniversalKey on this machine (genkey where).
# Make one, then run htbs tw-connect synthcase again:
pixi run genkey create --universal --email EMAIL --server molo1 --host laptop
```

`--server GATE` and not `--git-provider`: the key is for an ssh server, and genkey refuses both
together. `--host` is X's short host name.

### 5.4 The dry-run script

`TwConnect.script` for `synthcase`, gate `molo1`, no e-mail, no local space yet, exactly:

```bash
#!/usr/bin/env bash
# htbs tw-connect synthcase --dry-run: each step as plain bash; htbs ran none of it.
# Run it from the HTBS clone, inside pixi shell.
set -euo pipefail
# 1. the local space
TS=$(date -u +%Y%m%d%H%M%S)
LOCAL="$HOME/.cgs/htbs-$TS"
install -d -m 0700 "$LOCAL" "$LOCAL/.config" "$LOCAL/.cgitsync"
install -m 0600 /dev/null "$LOCAL/env.toml"
install -m 0600 /dev/null "$LOCAL/name.cgs"
# 2. whois: no UniversalKey means no ukey
genkey where
genkey list --public --email EMAIL
# 3. no ukey, or a key the GATE refuses: send the registration request to ORX (exit 3)
# 4. served: the GATE answers I2, one TOML document on stdout
ssh -o ConnectTimeout=15 molo1 tw-connect synthcase
# 5. check the Merkle root of STATE, then write .cgitsync/STATE (0400), name.cgs and env.toml in "$LOCAL"
```

With a local space found, the five lines under `# 1.` become one, `LOCAL=` followed by
`shlex.quote(str(space.root))`. A given e-mail is `shlex.quote(email)`; with no gate, `GATE` stands for
it.

### 5.5 The served summary

On stdout, exit 0:

```text
served: synthcase-1 (ht-synthcase, i = 1, branch HT-BETA)
state: <space>/.cgitsync/ht-synthcase-1.gts, merkle root <64 hex>
local space: <space>
twin: molo1:/home/synthcase-1
open it: code --remote ssh-remote+molo1 /home/synthcase-1
```

### 5.6 Gate A: the manifests (the orchestrator's, with the bump)

D5: the tools are pinned by `branch = "HT-BETA"`, the state of the branch, and `pixi.lock` records the
commit; a tag is made only for a release, with cgitsync. HTAS stays pinned by `rev`; CaWaQS by its tag.

`pixi.toml`:

```toml
[tasks]
test = "pytest"
lint = "ruff check src tests"
agentic = "python .agent/.local/.dev/scripts/agentic.py"
htbs = "htbs"
cgitsync = "cgitsync"
genkey = "genkey"

[pypi-dependencies]
HydrologicalTwinBetaSeries = { path = ".", editable = true }
HydrologicalTwinAlphaSeries = { git = "https://github.com/flipoyo/HydrologicalTwinAlphaSeries.git", rev = "705888aa39560afe12b741810938e7ea83887284" }
complexgitsync = { git = "https://github.com/flipoyo/ComplexGitSync.git", branch = "HT-BETA" }
sshkeygen = { git = "https://github.com/flipoyo/sshKeyGen.git", branch = "HT-BETA" }

[feature.dev.dependencies]
git = "*"

[feature.dev.pypi-dependencies]
adminsys = { git = "ssh://git@github.com/flipoyo/adminSys.git", branch = "HT-BETA" }   # private

[feature.dev.tasks]
asys = "asys"
```

The `dev` feature loses its `complexgitsync` pin and its `cgitsync` task, now the default
environment's. The layer comment of `pixi.toml` follows. `pyproject.toml` gains
`[project.scripts] htbs = "HydrologicalTwinBetaSeries.cli:main"`. `tests/unit/test_dependencies.py`
holds the new rule: HTAS by `rev`, `complexgitsync`, `sshkeygen` and `adminsys` by `branch = "HT-BETA"`
with no `rev` or `tag`, CaWaQS by its tag, no `.cgs` mounting HTAS or a tool. Then `pixi install`,
`pixi install -e dev` (adminSys over ssh), and the bump (minor, 0.4.0) in the four copies. The lead
updates, after the merge: AdditionalSpecs §1 and §1.1 (ComplexGitSync, sshKeyGen and adminSys by
branch), `htbs-dev.md` *Commands*.

**Files two lanes would both edit.** `__init__.py`: no lane. `pyproject.toml`, `pixi.toml`,
`pixi.lock`, `tests/unit/test_dependencies.py`: the orchestrator, at Gate A. `README.md`: its title at
Gate A (the bump), its body in wave B (DOC).

**Gates.**
- *Gate A*: lint, the suite on fakes in both environments, rows 1 to 7 and 9. Release proposed:
  **minor** (0.4.0), a new public command.
- *Gate B*: row 8, links resolving. No second bump: nothing is committed between Gate A and Gate B,
  and wave B touches no `src/`, so A and B are one release, 0.4.0, with one record and one commit
  message, written after Gate B (orchestrator, Gate A, 2026-12-23).
- *Gate C*: rows 10 and 11 quoted, row 12. This plan is archived. Its row on TowardsHTBS turns `done`
  in the same change, through ORX.

## 6. Decisions for the owner

All answered with `AskUserQuestion` in wave 0, on 2026-12-23. None is open.

- **D1 — Several `htbs-*` folders in `$HOME/.cgs`.** Answered: **(a) refuse and name them.**
  `LocalSpace.find` raises `LocalSpaceError` naming each `htbs-<TS>`, sorted; exit 2.
- **D2 — How htbs names the GATE.** Answered: **(a) `--gate ALIAS`**, kept in `env.toml` after the
  first success. The alias is a bare `Host` of X's `~/.ssh/config`, never an address.
- **D3 — The answer I2.** Answered: **(a) one TOML document on stdout**, which also carries `state`
  (the STATE file name) and `merkle_root`. F0 adds `gts`, the STATE's text, so one ssh call suffices
  (§5.2). adminSys freezes it.
- **D4 — Where the pipeline record lives.** Answered: **(a) `.config/pipeline.toml`** of HTBS, with
  `name`, `alias`, `prefix`, `owner`, `state`, `default_branch`, `fallback_branch` (§5.1). `state` is
  the release tag of a Merkle root, `""` until the first release; `owner` keeps `flipoyo@github`.
- **D5 — ComplexGitSync's pin.** Answered: **pin by `branch = "HT-BETA"`**, the state of the branch;
  `pixi.lock` records the commit, and a tag is made only for a release, with cgitsync. It holds for
  ComplexGitSync, sshKeyGen and adminSys (§5.6), and reverses HtbsPixiRebalance's never-by-branch rule
  for the tools.
- **D6 — Which commands count as a state change.** Answered: **every GitTree State devx builds**:
  `i` counts every `.gts` emitted, whatever the branch, and only grows (`cgitsync release freeze` of
  `i`, then `i++`). as-orx keeps it; htbs only reads it.
- **D7 — as-devx.** Answered: **(a) as-usrx only**; `--dev` (as-devx, `/data/TWX`) is a later wave.

## 7. Out of scope

- **adminSys's host side.** The forced command, `whereis`, `asys register`, the profiles, the places
  and the keys' `tw-keys` lane are adminSys's. They are asked in §2.4.
- **genkey and cgitsync themselves.** A lack there is a request to sshKeyGen or ComplexGitSync.
- **HTAS's `htas` and `htas-dev`**, and what X does in `/home/TWX`.
- **TwinCli's four steps and `twin deploy manual`**, left in the archived TwinCli for a later plan.
- **The rename of `TWX` in the roadmap and other tickets** (`ht-$TW-$i` to `NAME-$i`). It is owed by
  ORX in TowardsHTBS and the adminSys plans.

### Later-ticket candidates (named at the quotes of waves A2 and B)

- **A STATE already in the local space with other bytes exits 2.** Two STATEs under one `i` break
  the GATE's append-only counter, so exit 5 may fit better. It changes an exit code: the owner's call.
- **`--email` and the master password on every run.** htbs never stores the e-mail, so each served
  run asks genkey again. A later plan may offer `genkey load` or an environment variable.
- **The served summary's `code --remote ssh-remote+ALIAS /home/TWX`** goes through the same alias as
  `tw-connect`, which as-usrx's forced command `asys tw-connect` would block. A second alias or
  account is adminSys's; check it in wave C (row 10).
- **Which key ORX registers** when the UniversalKey holds several: I1 carries every public line.
- **How `.local` is addressed**: cgitsync takes `provider:owner/repository` only, and the bare
  repository on MOLO1 has no such name yet (adminSys).
