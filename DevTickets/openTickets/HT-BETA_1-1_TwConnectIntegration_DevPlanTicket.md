# TwConnectIntegration — an integration test that runs the real `pixi run htbs tw-connect synthcase`, `ht-synthcase` private, for the owner, a user with no ukey and a user with a ukey

*Created: 2026-12-23*

*Branch: HT-BETA*

> **Status — 2026-12-23: open.** Written by `write DevPlanTicket` from the owner's request
> (`archive/.closedUserTicket/20261223_twconnect-integration.md`). Ranked 1-1 by the owner, before
> TwConnect, which became 1-2 in the same change. Its live tier is the harness of TwConnect's wave C
> (rows 10 and 11).

## Abstract — read this first

**The one-line version.** A test suite, `tests/integration/`, runs the real command
`pixi run htbs tw-connect synthcase` as three personas: the owner, who holds every key; a random
user with no ukey; a random user with a ukey. The twin's repository `gitlab:htas1/ht-synthcase` is
private. It runs at two tiers: a **hermetic** tier, always, on the machine alone, and a **live**
tier, opt-in, against gitlab.com and MOLO1.

**What this document is.** The plan: what exists (§1), the design (§2), the cases (§3), the
acceptance (§4), the lanes (§5), the decisions still open (§6), what it does not cover (§7).

**Why it exists.** The 490-odd unit tests fake genkey, ssh, git and cgitsync through the runner.
The runs of 2026-12-23 found what fakes cannot: a `Host MOLO1` block with no `HostName`, a
`Host molo1` block in lower case that `ssh MOLO1` never uses, a uid shown in a genkey error. Only
the real chain, end to end, finds those.

**What you will find.** The sandbox that makes a random user (a temporary `HOME` and `ssh -F`), the
fake GATE of the hermetic tier, the case matrix with the exit code and the output each case must
give, and three lanes in two waves.

**Who it is for.** The lead and the orchestrator of `implement TwConnectIntegration`, and the owner,
who answers §6 and runs the live tier with the keys.

**What you need to do with it.** Ask §6 before the first edit; the orchestrator freezes §5.1;
SANDBOX goes first, then HERMETIC and LIVE in parallel.

```mermaid
graph TD
    T["TwConnectIntegration<br/>YOU ARE HERE"] --> S["SANDBOX<br/>temporary HOME, ssh -F,<br/>personas, shims"]
    S --> H["HERMETIC tier, always<br/>real genkey and GtsDocument;<br/>fake GATE, git remote, bootstrap"]
    S --> L["LIVE tier, opt-in<br/>gitlab.com/htas1, MOLO1"]
    P0["random user, no ukey"] --> H
    P1["random user, a ukey"] --> H
    PO["the owner, every key"] --> H
    P0 --> L
    P1 --> L
    PO --> L
    L -.->|"served case waits for"| A["adminSys: htbs-tw-connect-gate"]
    L -.->|"harness of"| W["TwConnect wave C, rows 10 and 11"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class T here;
```

---

## 1. What exists today

- HTBS 0.6.6: `htbs tw-connect NAME` with the KYC (`genkey where`), the private-twin branch
  (`Private twin only, you must present a ukey.`, then `ukey create` or `ukey passwd`), the GATE
  seed (`gate_address` of `.config/pipeline.toml`), `ssh-copy-id` on a terminal, the clone of a
  public twin, `cgitsync bootstrap`, the `pixi.toml` of the GATE, and `whois.redact`.
- `tests/unit/`, 493 tests, every program faked through the `Runner`. `pyproject.toml` sets
  `testpaths = ["tests"]`; there is no marker and no `tests/integration/`.
- genkey (sshKeyGen 2.7.0) accepts `--password-fd N` on `create` and `list`, `--ssh-dir DIR`, and
  reads its store from `$ATCGS_UKEYS`, else `~/.cgs/.ukey` under `$HOME`. ssh reads `~/.ssh` from
  the account's home in the password database, never from `$HOME`.
- `gitlab:htas1/ht-synthcase` is private; MOLO1 does not serve `tw-connect` yet (adminSys,
  `dependencies/adminSys/htbs-tw-connect-gate.md`).

## 2. The design

### 2.1 Two tiers

| Tier | Runs | Real | Faked |
|---|---|---|---|
| **hermetic** | always, in `pixi run test` (D5) | htbs, genkey (a real UniversalKey in the sandbox), ComplexGitSync's `GtsDocument` | the GATE (an `ssh` shim that plays asys), the remote of the twin (a `git` shim), `cgitsync bootstrap` (a shim), `ssh-copy-id` never runs (no terminal) |
| **live** | opt-in: `pixi run test-live`, marker `live`, `HTBS_LIVE=1` | everything: gitlab.com, MOLO1 through the seed address, cgitsync | nothing |

A shim is a small Python script in `tests/integration/shims/`, put first on the `PATH` of the
command under test. htbs runs programs by name through its `Runner`, so a shim stands in with no
change to `src/`.

### 2.2 The sandbox: a random user

A random user is a temporary folder that plays its home:

- `HOME=<tmp>`: htbs's local space (`$HOME/.cgs/htbs-<TS>/`), genkey's store
  (`$HOME/.cgs/.ukey/`), genkey's `--ssh-dir` default (`Path.home() / ".ssh"`) and git's global
  config all land there.
- **`ssh -F`** (the owner's choice): an `ssh` wrapper on the `PATH` runs the real ssh with
  `-F <tmp>/.ssh/config -o UserKnownHostsFile=<tmp>/.ssh/known_hosts`, and the same for
  `ssh-copy-id`. Nothing touches the user's own `~/.ssh` or agent (`SSH_AUTH_SOCK` unset).
- The owner persona runs in the owner's real `HOME`, with the owner's keys, at the live tier only.
  At the hermetic tier an **owner-like** persona has a UniversalKey and a crypt store (D4).

### 2.3 No terminal

The owner chose no pty. Every run has no controlling terminal, so htbs asks nothing (its
interactive paths, `Enter your email` and `ssh-copy-id`, stay covered by the unit tests). Secrets
reach genkey without a terminal (D1): the test gives `--email`, and the master password on the
standard input of a process with no controlling terminal (`setsid`), which Python's `getpass` then
reads.

### 2.4 The fake GATE (hermetic)

The `ssh` shim reads `tw-connect NAME` as asys would, and answers from a folder the test controls,
`<tmp>/gate/`:

- the public lines it accepts (`authorized`), which the test writes to play ORX's `asys register`;
- for an accepted key: I2, one TOML document, whose STATE is a real `.gts` made with
  `GtsDocument`, with its `role` and `pixi` keys as the case sets them;
- for any other key: exit 255 and `Permission denied (publickey)`;
- on demand: `Could not resolve hostname molo1` (exit 255), a refusal (exit 1), a bad Merkle root.

The `git` shim answers `clone https://gitlab.com/htas1/ht-synthcase.git` with GitLab's message for a
private repository (`could not read Username ... terminal prompts disabled`, exit 128), or clones a
local repository when the case makes the twin public. The `cgitsync` shim makes
`$HOME/.cgs/ht-synthcase-<TS>/`, and may hold a `pixi.toml` of its own.

## 3. The cases

Every case asserts the exit code, stdout exactly, what is written under `$HOME`, and that no output
holds `141.95.64.239` or a 64-digit uid.

| # | Persona, setup | Tier | Exit | What must be seen |
|---|---|---|---|---|
| C1 | no ukey, twin private | H, L | 3 | `Private twin only, you must present a ukey.`, then `ukey create` and the genkey command with `--server MOLO1 --user LOGIN`, never `--address`; nothing in the local space |
| C2 | no ukey, twin public (shim) | H | 4 | `cloned into: $HOME/.cgs/ht-synthcase`; a second run clones nothing and overwrites nothing |
| C3 | C1, then the user runs the printed genkey command | H | 0 then 3 | genkey makes the key (`--password-fd`); the next run takes C5 |
| C4 | a ukey, no `--email` | H | 2 | the message asks `--email`; genkey list never runs |
| C5 | a ukey, not registered, no `--gate` | H, L | 3 | the clone is refused as private, `ukey passwd`, MOLO1 asked, `Permission denied`, the request I1 with `gate = "MOLO1"` and `login`; at L, ssh **reaches** MOLO1: never `Could not resolve` |
| C6 | C5, then the test registers the key (plays ORX) | H | 0 | served: STATE 0400, `name.cgs`, `.config/synthcase.cgs`, `cgitsync bootstrap` run, the GATE's `pixi.toml` placed, last line `cd ... && pixi run htas` |
| C7 | C6 with `role = "devx"` | H | 0 | `.config/synthcase-dev-beta.cgs` on `HT-BETA`, `pixi run htas-dev`, the `cgitsync release load` line |
| C8 | owner-like: a ukey and a crypt store | H | 0 | no clone tried: MOLO1 at once |
| C9 | the owner, real `HOME`, every key | L | 0 | served by MOLO1: the C6 checks on the real STATE, `name.cgs` and Operating Space; waits for adminSys |
| C10 | a wrong master password | H | 2 | genkey's refusal shown with `<uid>.ukey`, never the uid |
| C11 | a `Host molo1` block in the sandbox config, the GATE unreachable | H | 5 | the hint to write `Host MOLO1` |
| C12 | a bad Merkle root, a `pixi.toml` with another task | H | 5 | nothing written in the local space |
| C13 | `--dry-run` | H | 0 | the script; no program run, nothing written |

## 4. Acceptance

| # | Row | Evidence | Lane |
|---|---|---|---|
| 1 | The sandbox makes a random user that never touches the real `~/.ssh`, `~/.cgs` or agent; a test checks it by the mtimes of the real ones | `tests/integration/conftest.py`, its own test | SANDBOX |
| 2 | C1 to C8 and C10 to C13 pass at the hermetic tier, in `pixi run test`, in under a minute | `tests/integration/test_tw_connect_hermetic.py` | HERMETIC |
| 3 | C1 and C5 pass at the live tier; C9 passes once MOLO1 serves, and is skipped with its reason until then | `tests/integration/test_tw_connect_live.py`, the owner's run quoted | LIVE |
| 4 | `pixi run test` never reaches the network; `pixi run test-live` runs the live tier only | the tasks and markers | Gate I |
| 5 | `htbs-dev.md` *Commands* names `test-live`; `AdditionalSpecs.md` is unchanged (no responsibility moves) | the diff | Gate I |
| 6 | lint, test, `cgitsync status` `errors=0`, `agentic --check`, `tree_integrity.py` | the orchestrator's quote | orchestrator |

## 5. Lanes

**Nobody writes outside this tree.** No lane edits `src/`: a defect the suite finds in htbs is a
finding for the orchestrator, fixed after Gate I or in a later plan.

| Wave | Lane | Waits for | Owns | Delivers |
|---|---|---|---|---|
| 0 | the lead | — | asks §6 | the answers |
| F0 | the orchestrator | wave 0 | this ticket (§2, §3, §5.1) | §5.1 frozen |
| 1 | **SANDBOX** | F0 | new `tests/integration/conftest.py`, new `tests/integration/shims/` (`ssh`, `ssh-copy-id`, `git`, `cgitsync`, each a Python script), new `tests/integration/gate.py` | row 1 |
| 2 | **HERMETIC** | wave 1 merged | new `tests/integration/test_tw_connect_hermetic.py` | row 2 |
| 2 | **LIVE** | wave 1 merged | new `tests/integration/test_tw_connect_live.py` | row 3 (C1, C5) |
| Gate I | the orchestrator | wave 2 merged | `pyproject.toml` (markers, `addopts`), `pixi.toml` (task `test-live`), `.agent/.local/.dev/htbs-dev.md`, the version's four copies | rows 4 to 6 |
| — | C9 | adminSys delivers `htbs-tw-connect-gate`; the owner | nothing | row 3 (C9), run by the owner |

**Why two waves.** A lane's working copy starts from the last commit: HERMETIC and LIVE both import
the fixtures of `conftest.py`, which SANDBOX alone writes. They run in parallel once it is merged,
and never edit it: a fixture they lack is a defect sent to SANDBOX.

### 5.1 Interfaces frozen by F0

`tests/integration/conftest.py` gives, and HERMETIC and LIVE use nothing else:

- `sandbox` (function scope) → `Sandbox`, with `home: Path`, `env: dict[str, str]` (the `PATH` with
  the shims or the ssh wrapper first, `HOME`, no `SSH_AUTH_SOCK`), `ssh_config: Path`, and:
  - `run(*args, secrets: Sequence[str] = (), timeout: float = 120) -> Run`, which runs
    `pixi run htbs *args` from the HTBS root, with no controlling terminal, the secrets one per line
    on stdin; `Run` has `code: int`, `stdout: str`, `stderr: str`;
  - `make_ukey(email, password, *, address=None, user=None) -> str`, the real `genkey create
    --universal --server MOLO1 --password-fd`, returning the public line;
  - `gate: FakeGate | None` (hermetic): `register(line)`, `answer(role="usrx", pixi=None,
    merkle_ok=True)`, `unreachable(host="molo1")`, `refuse()`;
  - `twin_public(flag: bool)` (hermetic): what the `git` shim answers.
- Personas: `usr_noukey`, `usr_ukey` (a `Sandbox` after `make_ukey`), `owner_like` (D4), and at the
  live tier `owner` (the real `HOME`, D3).
- Markers: `integration` for the whole folder, `live` for the live tier, skipped unless `HTBS_LIVE=1`.
- The stub each waiting lane codes against: the signatures above, with `NotImplementedError`
  bodies, committed by F0 in this ticket's §5.1 only, never as a file.

## 6. Decisions for the owner

Ask each with `AskUserQuestion` before the first edit. A recommendation is never the answer.

- **D1 — How the master password reaches genkey with no terminal.** (a) `setsid` and stdin, which
  `getpass` reads when there is no terminal: no change to `src/`; (b) htbs passes `--password-fd`
  to genkey when the environment names a descriptor: a change to `src/`, so a bump.
- **D2 — The login of the random user at the live tier.** (a) a new login each run
  (`htbs-it-<random>`), never registered, so C5 ends at `Permission denied`; (b) a test login ORX
  registers once on MOLO1, so a random user can also be served at the live tier (adminSys).
- **D3 — The owner's live run (C9).** Where the master password comes from (asked by the test before
  it starts, never stored), and whether the Operating Space and the local-space entries it makes in
  the owner's `~/.cgs` are kept or removed after the run.
- **D4 — The owner-like persona at the hermetic tier.** (a) a real crypt store made with
  `genkey crypt-init` on a temporary repository (needs `git-crypt`; skipped without it); (b) only a
  file named `<uid>.crypt.ukey`, which `genkey where` lists, enough for the KYC.
- **D5 — Where the hermetic tier runs.** (a) in `pixi run test`, with the unit tests; (b) in its own
  task, `pixi run test-integration`.
- **D6 — A defect the suite finds in htbs.** (a) fixed in this plan after Gate I, with a bump; (b)
  only recorded in `audit.md`, for a later plan.

## 7. Out of scope

- **The interactive paths.** No pty (owner, 2026-12-23): `Enter your email`, the key made by htbs
  itself and `ssh-copy-id` stay covered by the unit tests only.
- **adminSys's host side.** asys, `asys register`, the profiles and the forced command. C9 waits for
  `dependencies/adminSys/htbs-tw-connect-gate.md`; this plan writes no new dependency ticket.
- **TwConnect's wave C itself.** Rows 10 and 11 stay TwConnect's; this suite is the tool its R1 lane
  runs.
- **CI.** There is none (htbs-dev.md); the owner runs the live tier by hand.
