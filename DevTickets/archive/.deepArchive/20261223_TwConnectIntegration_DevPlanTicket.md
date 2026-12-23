# TwConnectIntegration — an integration test that runs the real `pixi run htbs tw-connect synthcase`, `ht-synthcase` private, for a user with no ukey, a user with a ukey, and an owner-like profile

*Created: 2026-12-23*

*Branch: HT-BETA*

> **Status — 2026-12-23: implemented, htbs 0.7.0.** Written by `write DevPlanTicket` from the owner's
> request (`archive/.closedUserTicket/20261223_twconnect-integration.md`), ranked 1-1 before TwConnect.
> Lanes SANDBOX, HERMETIC and LIVE merged and quoted. The suite found one defect in htbs, fixed in this plan
> (D6 a): the command printed to a user with no ukey could not work. With no terminal htbs now prints two
> comment lines and no genkey command; in a terminal it runs genkey itself with the seed address (owner,
> 2026-12-23). Ran: `pixi run test` 493 passed, `pixi run test-integration` 42 passed (3 live deselected), the
> live tier skipped without `HTBS_LIVE`. The live tier has not been run: the owner runs it.

## Abstract — read this first

**The one-line version.** A test suite, `tests/integration/`, runs the real command
`pixi run htbs tw-connect synthcase` as three personas: a random user with no ukey, a random user
with a ukey, and an **owner-like** profile (a fake ukey and a fake crypt key, standing for the
owner's ORX profile). The twin's repository `gitlab:htas1/ht-synthcase` is private. It runs at two
tiers: a **hermetic** tier on the machine alone (`pixi run test-integration`), and a **live** tier,
opt-in, against gitlab.com and MOLO1 (`pixi run test-live`).

**What this document is.** The plan: what exists (§1), the design (§2), the cases (§3), the
acceptance (§4), the lanes and the frozen interfaces (§5, §5.1), the owner's decisions (§6), what it
does not cover (§7).

**Why it exists.** The unit tests fake genkey, ssh, git and cgitsync through the runner. The runs of
2026-12-23 found what fakes cannot: a `Host MOLO1` block with no `HostName`, a `Host molo1` block in
lower case that `ssh MOLO1` never uses, a uid shown in a genkey error. Only the real chain, end to
end, finds those.

**What you will find.** The sandbox that makes a random user (a temporary root with its own `HOME`,
`ssh -F`, and shims first on the `PATH`), the fake GATE, the fake keys generated once and ignored by
git, the case matrix with the exit code and the stdout each case must give (read from the current
code), and three lanes in two waves.

**Who it is for.** The lead and the orchestrator of `implement TwConnectIntegration`, and the owner,
who runs the live tier.

**What you need to do with it.** SANDBOX codes §5.1 as written, then HERMETIC and LIVE in parallel
import it and change nothing in it. A fixture they lack is a defect sent to SANDBOX.

```mermaid
graph TD
    T["TwConnectIntegration<br/>YOU ARE HERE"] --> S["SANDBOX<br/>temporary root, HOME, ssh -F,<br/>shims, personas, teardown"]
    S --> F["make_fakes.py<br/>FAKE ukey + crypt key +<br/>encrypted registry, .fakes/ ignored"]
    S --> H["HERMETIC tier<br/>pixi run test-integration<br/>real htbs, genkey, GtsDocument;<br/>fake GATE, git, cgitsync"]
    S --> L["LIVE tier, opt-in<br/>pixi run test-live<br/>gitlab.com, MOLO1"]
    F --> H
    P0["random user, no ukey"] --> H
    P1["random user, a ukey"] --> H
    PO["owner-like, FAKE ukey + crypt"] --> H
    P0 --> L
    P1 --> L
    H --> G["Gate I<br/>defects fixed, docs"]
    L --> G

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class T here;
```

---

## 1. What exists today

- HTBS 0.6.6: `htbs tw-connect NAME` with the KYC (`genkey where`), the private-twin branch
  (`Private twin only, you must present a ukey.`, then `ukey create` or `ukey passwd`), the GATE
  seed (`gate_address` of `.config/pipeline.toml`), `ssh-copy-id` on a terminal only, the clone of a
  public twin, `cgitsync bootstrap`, the `pixi.toml` of the GATE, and `whois.redact`.
- `tests/unit/`, every program faked through the `Runner`. `pyproject.toml` sets
  `testpaths = ["tests"]`; there is no marker and no `tests/integration/`. `pixi run test` is
  `pytest`.
- genkey (sshKeyGen 2.7.0) accepts `--password-fd N` on `create` and `list`, `--ssh-dir DIR`, reads
  its store from `$ATCGS_UKEYS`, else `~/.cgs/.ukey` under `$HOME`. ssh reads `~/.ssh` from the
  account's home in the password database, never from `$HOME`.
- `gitlab:htas1/ht-synthcase` is private; MOLO1 does not serve `tw-connect` yet (adminSys,
  `dependencies/adminSys/htbs-tw-connect-gate.md`).

## 2. The design

### 2.1 Two tiers

| Tier | Runs | Real | Faked |
|---|---|---|---|
| **hermetic** | `pixi run test-integration` (D5), never in `pixi run test` | htbs, genkey (a real UniversalKey in the sandbox), git-crypt, ComplexGitSync's `GtsDocument`, the ssh client's config parsing (`ssh -G`) | the GATE (an `ssh` shim that plays asys), the remote of the twin (a `git` shim), `cgitsync bootstrap` (a shim), `ssh-copy-id` (a tripwire: it must never run) |
| **live** | opt-in: `pixi run test-live`, marker `live`, `HTBS_LIVE=1`; the cases that open an ssh session to MOLO1 also need `HTBS_LIVE_GATE=1` (marker `live_gate`) | everything: gitlab.com, MOLO1 through the seed address, cgitsync | nothing |

A shim is a small Python script in `tests/integration/shims/`, put first on the `PATH` of the command
under test. htbs runs programs by name through its `Runner`, so a shim stands in with no change to
`src/`.

### 2.2 The sandbox: a random user, then nothing

A sandbox is a temporary root `<tmp>/htbs-it-XXXX/` that plays a user's machine:

- `<root>/home` is `HOME`: htbs's local space (`$HOME/.cgs/htbs-<TS>/`), genkey's store
  (`$HOME/.cgs/.ukey/`), genkey's `--ssh-dir` default (`Path.home() / ".ssh"`), git's global config
  all land there. `XDG_CACHE_HOME`, `TMPDIR` and `GNUPGHOME` are other folders of the root, **not**
  of `HOME`, so that `HOME` holds only what htbs and genkey wrote (pixi writes its cache to
  `XDG_CACHE_HOME`; a dry-run leaves `HOME` empty).
- **`ssh -F`** (owner): the live tier puts an `ssh` wrapper first on the `PATH` that runs the real
  ssh with `-F <home>/.ssh/config -o UserKnownHostsFile=<home>/.ssh/known_hosts -o
  StrictHostKeyChecking=accept-new`. `SSH_AUTH_SOCK` is not passed: nothing touches the account's
  own `~/.ssh`, its agent or its known hosts. Every sandbox key is made with `--no-agent`.
- **The login** of the random user is `htbs-it-<random>`, put in `LOGNAME` and `USER`; htbs reads it
  through `getpass.getuser()` and proposes it to ORX (`login = ...` of the request I1), and genkey is
  given the same `--user`. The real account name never appears.
- **The environment** of every command is built from nothing, never copied from the test process:
  `HOME`, `LOGNAME`, `USER`, `PATH`, `XDG_CACHE_HOME`, `TMPDIR`, `GNUPGHOME`, `GIT_CONFIG_GLOBAL`
  (a file of the root), `GIT_CONFIG_NOSYSTEM=1`, `LANG=C.UTF-8`, `HTBS_IT_CTL`, nothing else. No
  `ATCGS_UKEYS`, no `SSH_AUTH_SOCK`, no `GIT_ASKPASS`.

### 2.3 No terminal; the master password

The owner chose no pty. A command runs with `start_new_session=True` (the `setsid(2)` of D1: no
controlling terminal) and its standard input is a pipe, so `is_interactive()` is false, htbs asks
nothing, and its interactive paths (`Enter your email`, the key made by htbs itself, `ssh-copy-id`)
stay covered by the unit tests. The master password reaches genkey, which htbs runs with the
inherited standard input, because Python's `getpass` falls back to the standard input when it has no
terminal (§2.6, finding 3): `Sandbox.run(..., secrets=[master])` writes it, one line per secret, on
the standard input. `Sandbox.make_ukey` uses genkey's own `--password-fd 0`.

### 2.4 The fake GATE (hermetic)

The `ssh` shim is called as htbs calls it, `ssh -o ConnectTimeout=15 ALIAS tw-connect NAME`, and
behaves as the real chain would, from a control folder `<root>/ctl/` the test writes:

1. it asks the real ssh what the sandbox config says of `ALIAS`: `ssh -F <home>/.ssh/config -G ALIAS`
   (the real `Host` matching, case sensitive). A `HostName` that is still the alias, because the
   `Host` block is missing or is written `Host molo1`, prints `ssh: Could not resolve hostname ALIAS:
   Name or service not known` and exits 255: this reproduces the two defects of 2026-12-23;
2. `FakeGate.unreachable()` forces `ssh: connect to host ... Connection timed out`, exit 255;
   `FakeGate.refuse(text)` prints `text` on stderr and exits 1 (asys refused);
3. otherwise it reads the public key of the `IdentityFile` the config names, and serves only a key
   that `FakeGate.register` accepted: I2, one TOML document (the twelve keys, `role`, `pixi`), whose
   STATE is a real `.gts` made with `GtsDocument` (the recipe of `tests/unit/test_connect.py`,
   `real_state`); any other key prints `<login>@ALIAS: Permission denied (publickey).` and exits 255.

The `git` shim answers `clone URL DIR` after checking that `GIT_TERMINAL_PROMPT=0` is set: private
(the default): GitLab's own text, `fatal: could not read Username for 'https://gitlab.com': terminal
prompts disabled`, exit 128 (checked against the real gitlab.com on 2026-12-23); public: a real
`git clone` of a local repository the sandbox made. Every other git command runs the real git. The
`cgitsync` shim makes `$HOME/.cgs/<PROJECT>-<UTC timestamp>/` with a `.cgitsync/` folder, or exits 1
when told. The `ssh-copy-id` shim records its call and exits 99. **Every shim appends its call to
`<root>/ctl/calls.jsonl`**, which the tests read.

### 2.5 The faked, encrypted, kept and ignored keys (D3, D4)

The owner-like persona needs what the owner's ORX profile has: a UniversalKey **and** a crypt key
(`<uid>.crypt.ukey`, the access key to adminSys-secrets), and an adminSys-secrets registry that is
encrypted. All are fake, generated once by `tests/integration/make_fakes.py` into
`tests/integration/.fakes/`, which `.gitignore` names (nothing encrypted enters the repository):

- `.fakes/FAKE.txt`: says what the folder is; every name in it says FAKE (e-mail
  `fake-orx@fake.invalid`, master password `FAKE-master-password-of-orx-0001` (genkey refuses a master password that holds the e-mail's local part, so the first draft's `FAKE-orx-...` could not be used), passphrase `FAKE-key-passphrase-of-orx-0001`, host `FAKE-ORX-HOST`,
  repository `FAKE/adminSys-secrets`);
- `.fakes/store/`: the three sealed files of that UniversalKey (`<uid>.ukey`, `<uid>.id.ukey`,
  `<uid>.crypt.ukey`), made by the real `genkey create --universal` and `genkey crypt-init`;
- `.fakes/registry/`: a real git-crypt work tree, **locked**, with `hosts.toml` (a fake `[MOLO1]` table:
  address `192.0.2.10`, port, login `fakeorx`) and `hosts/MOLO1.toml`; the files start with git-crypt's magic
  bytes;
- `.fakes/manifest.json`: the genkey and git-crypt versions and the sha256 of every file, so that a
  stale or half-made store is detected and remade.

`make_fakes.py` builds in a temporary root, writes to `.fakes.tmp-<pid>` and renames it, so a failure
leaves nothing. A sandbox **copies** from `.fakes/` and never writes to it. The store is the only
thing kept between tests, and it holds nothing real.

### 2.6 What F0 verified by experiment (2026-12-23, throwaway folders, all removed)

1. **`pixi run htbs` honours a `PATH` with shims first only through `env`.** `pixi run` puts the
   environment's `bin/` before the caller's `PATH`: a `git` or `ssh` shim wins (neither is in the
   default environment), but `cgitsync` and `genkey` are the environment's own and win over any
   shim. `pixi run /usr/bin/env PATH=<shims>:<env bin>:/usr/bin:/bin htbs tw-connect ...` (the `env`
   by its absolute path) puts the shims first; `genkey` stays the real one, `cgitsync` is the shim.
   `pixi run env ...` (no path) is refused as an unknown task. The harness runs
   `pixi run --as-is /usr/bin/env PATH=... htbs ARGS`: `--as-is` skips the solve and any network,
   and a run is 0.1 s of pixi plus htbs.
2. **A new `HOME` is enough for pixi, genkey, git and htbs**: the first run works with an empty
   `HOME`; pixi writes only a cache, which `XDG_CACHE_HOME` moves out.
3. **genkey reads the master password from the standard input with no terminal.** Under
   `start_new_session=True` and a pipe, `genkey list --public --email E` reads one line (a
   `GetPassWarning` goes to stderr), and a wrong password exits 1 with `no UniversalKey for this
   e-mail and master password: .../<uid>.ukey does not exist`, which htbs shows as `<uid>.ukey`.
   `genkey create --universal --password-fd 0` reads **two** lines, the master password (16
   characters or more) and the key passphrase (not empty), and needs `--new-store`; `--no-agent`
   keeps the agent out.
4. **`LOGNAME` sets the login** htbs proposes: `login = "htbs-it-q1"` in the request I1.
   `socket.gethostname()` cannot be set from the environment: the real short host name shows in the
   printed genkey command (the test computes it the same way).
5. **`ssh -F cfg -G MOLO1` gives the sandbox's `hostname`, `user` and `identityfile`**; `-G molo1`
   gives `hostname molo1`: ssh matches `Host` case sensitively, as the unit tests assume.
6. **The command htbs printed could not work (found by this suite, fixed in htbs 0.7.0).** `genkey create --server MOLO1 --address A --user U --host H` writes `Host MOLO1` with `HostName A`; without `--address` genkey writes `HostName MOLO1`, the alias itself, and `ssh -G MOLO1` gives `hostname molo1`, which does not resolve. The command htbs printed had no `--address` (htbs never reveals an address), so it could not work alone. Run by hand genkey reads four standard-input lines (master twice, passphrase twice). htbs 0.7.0 prints no command.
7. **A faked registry works with git-crypt 0.8, not with the system's 0.6.0.** `genkey crypt-init`
   fails with `git-crypt export-key failed` on 0.6.0 (it cannot export to `-`); with 0.8.0 it makes
   `<uid>.crypt.ukey`, `git-crypt lock` leaves `hosts.toml` as `\0GITCRYPT\0...`, and `genkey where`
   then lists a `crypt` row. HTBS's environment does **not** hold git-crypt: SANDBOX adds
   `git-crypt = ">=0.7"` to `pixi.toml` (and relocks). Until it is there, `make_fakes.py` stops with
   the message that says so and the owner-like cases error: they are never silently skipped.
8. **`genkey deploy --email E --host H --password-fd 0 --ssh-dir D`** writes the key file and the
   `Host MOLO1` block of a copied store; the store must be made with the default `genkey create`
   (a `--no-export` key has no id record and deploys nothing).
9. **The real gitlab.com answers a private clone with `fatal: could not read Username for
   'https://gitlab.com': terminal prompts disabled`** (exit 128) under `GIT_TERMINAL_PROMPT=0`: htbs
   takes the twin as private. A worktree does not carry `.pixi/`: the lanes run with
   `HTBS_IT_ROOT=<the main tree>`.
10. **Not run, and not claimed**: a real `ssh` to MOLO1 (that is the live tier, and a failed login
    there may be counted by a ban list: see §7), a real `cgitsync bootstrap`, an end-to-end run of
    the harness (it does not exist yet; the served I2 of `tests/unit` was replayed by hand through
    the same `PATH` trick, with a throwaway `ssh` and `cgitsync` shim, and reached exit 0 with the
    STATE written 0400).

## 3. The cases

Every case asserts the exit code, the stdout exactly, what is written under `HOME`, and that no
output holds `141.95.64.239`, the sandbox's uid (`Sandbox.uid()`) or the account's real login. (The
Merkle root of a served summary is 64 hexadecimal digits too: it is not a uid.) `LOGIN` is the
sandbox's `htbs-it-<random>`, `HOST` the short host name, `HOME` the sandbox's. `PRIV` is the two
lines `Private twin only, you must present a ukey.` and `ukey: present, so ukey passwd: genkey asks
your master password.`. Tier: H hermetic, L live.

| # | Persona, setup | Tier | Exit | What must be seen |
|---|---|---|---|---|
| C1 | no ukey, twin private, no `--email` | H, L | 3 | stdout exactly: `Private twin only, you must present a ukey.`, `ukey: none on this machine, so ukey create:`, `# htbs tw-connect synthcase: no UniversalKey on this machine (genkey where).`, `# Run htbs tw-connect synthcase again in a terminal: it makes your key for you.`; no genkey command and no `--address`; the local space holds only its four empty entries and `.cgs/ht-synthcase` does not exist; no ssh call |
| C2 | no ukey, twin public (`twin_public(True)`) | H | 4 | stdout: `# htbs tw-connect synthcase: KYC: no UniversalKey on this machine, so no GATE is asked.`, `# The twin is sent to its public repository:`, `twin: gitlab:htas1/ht-synthcase`, `cloned into: HOME/.cgs/ht-synthcase`; the folder is a git work tree; a second run prints the same, exits 4, and makes no git call |
| C3 | C1, then the test makes the key the way the interactive htbs does (`genkey create --universal --server MOLO1 --address SEED --user LOGIN --host HOST`, four stdin lines), then `htbs` again | H | 3, 0, 3 | the block has `User LOGIN` and `HostName SEED`; the next run is C5 (exit 3, `PRIV` then the request I1), never `Could not resolve` |
| C4 | a ukey (no crypt key), no `--email` | H | 2 | stdout is `PRIV` (the clone was refused, then `ukey passwd`); stderr says to give `--email`; `genkey list` never ran |
| C5 | a ukey, not registered, no `--gate`, no crypt key | H, L | 3 | stdout exactly: `PRIV`, then the request I1: `# htbs tw-connect synthcase: registration request for the ORX of MOLO1.`, the `# Send this block ...` line, `kind = "tw-connect"`, `name = "synthcase"`, `gate = "MOLO1"`, `login = "LOGIN"`, `public_keys = [` the public line `]`; one git call (the refused clone), one ssh call `-o ConnectTimeout=15 MOLO1 tw-connect synthcase`; at L the login is new each run, ssh **reaches** MOLO1 (stderr says `unknown-key`, never `unreachable` or `Could not resolve`) |
| C6 | C5, then `gate.register(line)` and `gate.answer()` (plays ORX and asys) | H | 0 | stdout: `PRIV`, `served: synthcase-1 (ht-synthcase, i = 1, branch HT-BETA)`, `state: HOME/.cgs/htbs-TS/.cgitsync/ht-synthcase-1.gts, merkle root ROOT`, `local space: ...`, `twin: MOLO1:/home/synthcase-1`, `open it: code --remote ssh-remote+MOLO1 /home/synthcase-1`, `operating space: HOME/.cgs/ht-synthcase-TS2`, `go there: cd ... && pixi run htas`; STATE mode 0400 and `Sandbox`-recomputed Merkle root equal; `.config/synthcase.cgs`, `name.cgs`, `env.toml` written; one `cgitsync bootstrap .../synthcase.cgs ht-synthcase`; the GATE's `pixi.toml` placed in the Operating Space |
| C7 | C6 with `gate.answer(role="devx")` | H | 0 | `.config/synthcase-dev-beta.cgs`, branch `HT-BETA`, `pixi run htas-dev`, and the extra line `choose a state: cgitsync release load RELEASE, from the Operating Space` |
| C8 | `orx_like` (FAKE ukey and crypt key), no `--gate`, unregistered | H | 3 | the GATE is MOLO1 at once: **no git call**, stdout is the request I1 alone (no `PRIV`); registered, `gate.answer()`: exit 0 and the C6 summary without `PRIV`; the fake registry is byte for byte what `.fakes/` holds, still locked (magic bytes), and htbs never opened it |
| C9 | a ukey, no crypt key, `--gate MOLO1` | H | 3 | no git call (`--gate` skips the clone); stdout is the request I1 alone |
| C10 | a wrong master password | H | 2 | stdout is `PRIV` only; stderr holds `genkey list failed (exit 1)` and `<uid>.ukey`, never the uid |
| C11 | a ukey, the sandbox config says `Host molo1` | H | 5 | stdout: `PRIV`, `# Your ~/.ssh/config names the GATE molo1: GATE names are in capitals.`, `# Write its block as  Host MOLO1  and run htbs tw-connect synthcase again.`; stderr says `unreachable` and `Could not resolve hostname MOLO1` |
| C12 | `gate.answer(merkle_ok=False)`, then `gate.answer(pixi=<another task>)` | H | 5 | stdout is `PRIV` only; stderr says `bad STATE, nothing written`, then `bad answer`; the local space holds its four empty entries, no STATE, no Operating Space; no `cgitsync` call |
| C13 | `--dry-run` | H, L | 0 | stdout is the script of `htbs tw-connect synthcase --dry-run` (the text of `TwConnect.script`, `ssh -o ConnectTimeout=15 GATE tw-connect synthcase`); no shim called; `HOME` is empty afterwards |
| C14 | C6 with the `cgitsync` shim told to fail | H | 2 | the served summary is printed; then `bootstrap it by hand: cgitsync bootstrap HOME/.cgs/htbs-TS/.config/synthcase.cgs ht-synthcase`; the local space is written, no Operating Space |
| C15 | `gate.unreachable()`; `gate.refuse("asys: no such twin")` | H | 5, 5 | stdout is `PRIV` only; stderr says `unreachable`, then `refused: asys: no such twin`; nothing written beyond the empty entries |
| C16 | teardown | H | — | every test leaves no relic (§5.1 *Teardown*), including a test that fails on purpose, by `test_sandbox.py` |

The live tier runs C1 and C13 with real gitlab.com (marker `live`), and C5 with the real chain
(marker `live_gate`): a **new random user each run**, a ukey made with the seed address of
`.config/pipeline.toml` (read through `PipelineRecord`), never registered, so MOLO1 answers
`Permission denied (publickey)` and the run ends at the request I1 (D2). There is **no served case
at the live tier** and no owner persona: the owner's own run is out of this plan (D3), and MOLO1
does not serve yet.

## 4. Acceptance

| # | Row | Evidence | Lane |
|---|---|---|---|
| 1 | A sandbox makes a random user, and **everything it made is destroyed after each test, passed, failed or errored**: root, keys, ukeys, registry copies, local spaces, shims, processes. Nothing is left under the real `$HOME`, `~/.ssh`, `~/.cgs` or the ssh agent, and no `htbs-it-*` folder or process is left in the temporary folder. A test checks it | `tests/integration/test_sandbox.py`, the session check of `conftest.py` | SANDBOX |
| 2 | `make_fakes.py` makes `.fakes/` once, reuses it, labels everything FAKE, leaves nothing on failure; `.fakes/` is ignored by git and nothing in it is tracked | `test_sandbox.py`, `git check-ignore` | SANDBOX |
| 3 | C2 to C12 and C14, C15 pass at the hermetic tier with `pixi run test-integration` | `tests/integration/test_tw_connect_hermetic.py`; C1 and C13 too, as H cases | HERMETIC |
| 4 | C1, C13 pass at the live tier (`HTBS_LIVE=1`), C5 with `HTBS_LIVE_GATE=1`; without the variables they are skipped with their reason (done: 3 skipped, 42 deselected); **the owner's live run is still to do** | `tests/integration/test_tw_connect_live.py`, the owner's run quoted | LIVE |
| 5 | `pixi run test` runs `tests/unit` alone and never reaches the network; `pixi run test-integration` runs `-m "integration and not live"`; `pixi run test-live` runs `-m live` with `HTBS_LIVE=1`; the markers are registered | `pixi.toml`, `pyproject.toml` | SANDBOX |
| 6 | A defect the suite finds in htbs is fixed in this plan, with a bump and a unit test (D6): done, the printed no-ukey text, htbs 0.7.0 | the diff, `tests/unit/test_connect.py` | orchestrator |
| 7 | `htbs-dev.md` *Commands* and *Testing* name the three tasks and say which tier reaches the network; `AdditionalSpecs.md` changes only in the text of the printed no-ukey output (no responsibility moves) | the diff | Gate I |
| 8 | lint, test, `test-integration`, `cgitsync status` `errors=0`, `agentic --check`, `tree_integrity.py` | the orchestrator's quote | orchestrator |

## 5. Lanes

**Nobody writes outside this tree.** No lane edits `src/`: a defect the suite finds in htbs goes to
the orchestrator, who has it fixed after Gate I (D6), by a worker with a unit test and a bump.

A lane owns only files of the root repository. **No file is in two lanes.**

| Wave | Lane | Waits for | Owns (alone) | Delivers |
|---|---|---|---|---|
| 0 | the lead | none | asked §6 | the answers (done, 2026-12-23) |
| F0 | the orchestrator | wave 0 | this ticket (§2, §3, §5.1), `HT-BETA_1-2_DEV1_TwConnect_DevPlanTicket.md` line 13 | §5.1 frozen (done) |
| 1 | **SANDBOX** | F0 | new `tests/integration/conftest.py`, `tests/integration/htbs_sandbox.py`, `tests/integration/htbs_gate.py`, `tests/integration/make_fakes.py`, `tests/integration/test_sandbox.py`, `tests/integration/shims/ssh`, `.../ssh-copy-id`, `.../git`, `.../cgitsync`, `.../_shim.py`; and `pyproject.toml` (markers, `addopts` untouched, `testpaths`), `pixi.toml` (tasks `test`, `test-integration`, `test-live`; dependency `git-crypt`), `pixi.lock` (relocked), `.gitignore` (`tests/integration/.fakes/`, `tests/integration/.fakes.tmp-*`) | rows 1, 2, 5 |
| 2 | **HERMETIC** | wave 1 merged | new `tests/integration/test_tw_connect_hermetic.py` | row 3 |
| 2 | **LIVE** | wave 1 merged | new `tests/integration/test_tw_connect_live.py` | row 4 |
| Gate I | the orchestrator | wave 2 merged | `.agent/.local/.dev/htbs-dev.md`, `.agent/.local/.dev/DevTickets/` (archiving), and the version's four copies **only if** a defect is fixed in `src/` (a change that touches no `src/` is not bumped) | rows 7, 8 |
| After I | a worker per defect | Gate I | the `src/` file and `tests/unit/` file the defect names; one lane per file | row 6 |

**Why two waves.** A lane's working copy starts from the last commit: HERMETIC and LIVE both import
what SANDBOX alone writes. They run in parallel once it is merged, and never edit it. SANDBOX owns
`pixi.toml`, `pyproject.toml` and `.gitignore` because it is the only lane of its wave and the
others need the tasks, the markers and the ignored store; the orchestrator's bump at Gate I, if any,
is a later, sequential edit of `pixi.toml`.

**Working copies.** A worktree does not copy `.pixi/`, the mounts or `.fakes/`: the lanes run the
suite with `HTBS_IT_ROOT=<the main tree>` (§5.1), and `make_fakes.py` writes into the root it is
run from. `git-crypt` must be in that environment before `make_fakes.py` can make `.fakes/`: if
`pixi.lock` cannot be solved in the lane (no network), SANDBOX says so and the lead relocks in the
main tree. **No lane sets `HTBS_LIVE=1` or `HTBS_LIVE_GATE=1`**: the live tier is run by the owner.

### 5.1 Interfaces frozen by F0

Everything below is what HERMETIC and LIVE may use, and nothing else. SANDBOX codes it as written
(signatures, names, behaviours); a change to it is a change to this ticket first. The modules sit
in `tests/integration/` with **no `__init__.py`**, imported by their bare names (pytest's rootdir
import mode puts the folder on `sys.path`).

#### `htbs_sandbox.py`

```python
"""A sandbox: a temporary root that plays a user's machine, and is destroyed after the test."""
from __future__ import annotations

import dataclasses
import subprocess
from collections.abc import Iterator, Sequence
from contextlib import contextmanager
from pathlib import Path

HTBS_ROOT: Path
"""The tree under test: ``$HTBS_IT_ROOT`` when set, else the root of this repository."""

SEED_ADDRESS_TEST: str  # "192.0.2.10", a documentation address: never contacted at the hermetic tier
SEED_ADDRESS_LIVE: str  # PipelineRecord.load().gate_address, read from .config/pipeline.toml
TWIN: str               # "synthcase"
CLONE_URL: str          # "https://gitlab.com/htas1/ht-synthcase.git"
FAKE_MASTER: str        # "FAKE-user-master-password-0001": the master password of every random user
FAKE_PASSPHRASE: str    # "FAKE-user-key-passphrase-0001"


@dataclasses.dataclass(frozen=True)
class Run:
    """What one command printed and returned."""

    code: int      # the exit code of the command
    stdout: str    # exactly what the command wrote on its standard output
    stderr: str    # exactly what it wrote on its standard error (htbs's log, genkey's warnings)
    argv: tuple[str, ...]  # what was run, for the failure message


@dataclasses.dataclass(frozen=True)
class Call:
    """One call a shim recorded in ``<root>/ctl/calls.jsonl``."""

    prog: str                     # "ssh", "ssh-copy-id", "git" or "cgitsync"
    argv: tuple[str, ...]         # without the program
    env: dict[str, str]           # the variables the test cares about: GIT_TERMINAL_PROMPT, HOME
    cwd: str


class Sandbox:
    """One random user. Make it with :func:`new_sandbox` or the fixtures of ``conftest.py``,
    never with the constructor.

    A sandbox is a root ``<tmp>/htbs-it-XXXX/`` holding ``home/`` (``HOME``), ``bin/`` (the shims, or
    the ssh wrapper), ``ctl/`` (what the shims read and the calls they record), ``cache/``, ``tmp/``,
    ``gnupg/``, ``gitconfig`` and, at the hermetic tier, ``twin.git`` (the public twin). Nothing of it
    is outside the root, and :meth:`destroy` removes the root.
    """

    root: Path
    home: Path                 # root / "home": HOME
    ssh_config: Path           # home / ".ssh" / "config": what ssh -F reads, what genkey writes
    login: str                 # "htbs-it-<random>": LOGNAME and USER, the --user of genkey
    email: str                 # "htbs-it-<random>@fake.invalid": the e-mail of its UniversalKey
    tier: str                  # "hermetic" or "live"
    env: dict[str, str]        # the exact environment of every command (§2.2), PATH included
    gate: FakeGate | None      # the fake GATE at the hermetic tier, None at the live tier

    def run(self, *args: str, secrets: Sequence[str] = (), timeout: float = 120.0) -> Run:
        """Run ``pixi run --as-is /usr/bin/env PATH=<root>/bin:<env bin>:/usr/bin:/bin htbs *args``
        from ``HTBS_ROOT``, with ``env``, in a new session (no controlling terminal), the standard
        input a pipe that holds ``secrets``, one per line, and nothing when there are none (an
        empty, closed pipe). Return its :class:`Run`; an exit code is never an exception.

        ``secrets`` is for the master password genkey reads through ``getpass``, which htbs runs
        with the inherited standard input.

        Raises:
            subprocess.TimeoutExpired: the command ran longer than ``timeout`` seconds; its whole
                process group has been killed first.
        """

    def genkey(self, *args: str, secrets: Sequence[str] = (), timeout: float = 120.0) -> Run:
        """Run the real ``genkey ARGS`` with ``env`` and the same rules as :meth:`run`; ``HOME`` is
        the sandbox's, so its store and ``~/.ssh`` are the sandbox's."""

    def make_ukey(
        self, *, address: str | None = None, email: str | None = None,
        password: str = FAKE_MASTER, passphrase: str = FAKE_PASSPHRASE,
    ) -> str:
        """Make this user's UniversalKey with the real ``genkey create --universal --email E
        --server MOLO1 --address ADDRESS --user LOGIN --host HOST --password-fd 0 --no-agent
        --new-store`` (two secrets on the standard input). ``address`` defaults to
        :data:`SEED_ADDRESS_TEST` at the hermetic tier and :data:`SEED_ADDRESS_LIVE` at the live
        tier. The key file and the ``Host MOLO1`` block land in ``home/.ssh``. Return the public
        line (``ssh-ed25519 AAAA... E``).

        Raises:
            AssertionError: genkey failed; the message holds its exit code and stderr.
        """

    def public_line(self, *, email: str | None = None, password: str = FAKE_MASTER) -> str:
        """``genkey list --public --email E`` with the password on the standard input: the one
        public line of this user's key."""

    def uid(self) -> str | None:
        """The 64-digit uid of this user's UniversalKey (the stem of ``home/.cgs/.ukey/<uid>.ukey``),
        or None when it has no key. Tests assert it never appears in an output."""

    def rewrite_host_block(self, alias: str = "MOLO1", *, as_: str = "molo1") -> None:
        """Rename ``Host ALIAS`` to ``Host AS_`` in ``ssh_config``: the lower-case defect of C11."""

    def tree(self) -> dict[str, str]:
        """What is under ``home`` now: ``{relative path: sha256 hex of the bytes, or "dir"}``, every
        file and folder, never following a link. For "nothing written" and "not changed"."""

    def local_spaces(self) -> list[Path]:
        """The ``home/.cgs/htbs-<TS>`` folders, oldest first."""

    def operating_spaces(self, tw: str = "ht-synthcase") -> list[Path]:
        """The ``home/.cgs/<tw>-<TS>`` folders (a served Operating Space), oldest first; the
        ``home/.cgs/<tw>`` folder of a public clone is not one."""

    def calls(self, prog: str | None = None) -> list[Call]:
        """The calls the shims recorded, in order, all or those of ``prog``. Empty at the live tier."""

    def twin_public(self, public: bool) -> None:
        """Hermetic: what the ``git`` shim answers to ``clone``: a private twin (False, the
        default: exit 128 with GitLab's own text) or a clone of ``twin.git`` (True)."""

    def cgitsync_fails(self, fails: bool = True) -> None:
        """Hermetic: the ``cgitsync`` shim exits 1 on ``bootstrap`` (C14)."""

    def destroy(self) -> None:
        """Remove everything this sandbox made, and stop what it started. Idempotent, and it does
        not raise: it makes every folder of the root writable (the STATE is 0400, a local space
        0700), kills every process of its sessions, then removes the root. See *Teardown*."""


@contextmanager
def new_sandbox(*, tier: str = "hermetic") -> Iterator[Sandbox]:
    """Make a sandbox, yield it, and destroy it in a ``finally``, whatever the body did.
    ``tier="live"`` puts only the ``ssh`` wrapper first on the ``PATH`` (the real git, ssh,
    cgitsync), has no ``gate`` and no shims; ``"hermetic"`` puts the four shims first."""
```

#### `htbs_gate.py`

```python
"""The fake GATE of the hermetic tier: what the ``ssh`` shim reads from ``<root>/ctl/gate.json``."""
from __future__ import annotations


class FakeGate:
    """Plays asys, and ORX's ``asys register``. Reached as ``sandbox.gate``; its default is a GATE
    that knows no key and serves nothing (``Permission denied (publickey)``)."""

    def register(self, public_line: str) -> None:
        """Accept this public key (the first two fields of the line): the registration ORX does."""

    def answer(
        self, *, role: str = "usrx", pixi: str | None = None, merkle_ok: bool = True, i: int = 1,
    ) -> None:
        """Serve I2 to a registered key: the twelve keys of the answer (``tw = "ht-synthcase"``,
        ``twx = "synthcase-<i>"``, ``branch = "HT-BETA"``, ``home = "/home/synthcase-<i>"``, ...),
        ``role`` (omitted for ``usrx``), and ``pixi``: None is the one task of the role
        (``[tasks]`` with ``htas = ...``, or ``htas-dev``), a string is sent as it is (a
        ``pixi.toml`` with another task makes the answer bad), ``""`` sends none. The STATE is a
        real ``.gts`` made with ``ComplexGitSync.GtsDocument``; ``merkle_ok=False`` names another
        Merkle root than the one it recomputes."""

    def unreachable(self) -> None:
        """Every ssh fails with ``ssh: connect to host ... Connection timed out``, exit 255."""

    def refuse(self, text: str) -> None:
        """Every ssh prints ``text`` on stderr and exits 1: asys refused."""

    def merkle_root(self) -> str:
        """The Merkle root of the STATE ``answer`` last wrote (the one a good I2 names)."""
```

#### `conftest.py`

```python
import pytest
from htbs_sandbox import Sandbox
from make_fakes import Fakes

# Markers (registered in pyproject.toml by SANDBOX):
#   integration   every test of this folder (added by conftest.py to each item, no decorator needed)
#   live          needs the network (gitlab.com); skipped, with the reason "set HTBS_LIVE=1", unless HTBS_LIVE=1
#   live_gate     also opens an ssh session to MOLO1; skipped unless HTBS_LIVE=1 and HTBS_LIVE_GATE=1
#
# `pixi run test`             pytest tests/unit
# `pixi run test-integration` pytest tests/integration -m "integration and not live"
# `pixi run test-live`        HTBS_LIVE=1 pytest tests/integration -m live

@pytest.fixture(scope="session")
def fakes() -> Fakes:
    """``make_fakes.ensure()``: the FAKE ukey, crypt key and encrypted registry, made once. Errors
    (never skips) when git-crypt 0.7+ or genkey is missing."""

@pytest.fixture
def usr_noukey() -> Sandbox:            # hermetic: a random user, no key, a fake GATE, twin private
    """Yield a hermetic sandbox with no ukey; destroyed in a ``finally``."""

@pytest.fixture
def usr_ukey(usr_noukey: Sandbox) -> Sandbox:   # hermetic: the same user, after make_ukey()
    """The same sandbox, ``make_ukey()`` done; ``gate`` does not know its key yet."""

@pytest.fixture
def orx_like(fakes: Fakes) -> Sandbox:  # hermetic: the owner's ORX profile, all FAKE
    """A sandbox whose ``home/.cgs/.ukey`` holds a copy of ``fakes.store`` (a ukey and a
    ``<uid>.crypt.ukey``), whose ``home/.cgs/FAKE-adminSys-secrets`` is a copy of ``fakes.registry``
    (locked), whose ``email`` is ``fakes.email``, and whose ``~/.ssh`` was written by ``genkey
    deploy``. ``public_line(email=fakes.email, password=fakes.master)`` is its key."""

@pytest.fixture
def live_noukey() -> Sandbox:           # live: a random user, no key, the real git, ssh wrapper
    """Yield a live sandbox with no ukey (skipped unless HTBS_LIVE=1)."""

@pytest.fixture
def live_ukey(live_noukey: Sandbox) -> Sandbox:   # live: a new htbs-it-<random> login, never registered
    """``make_ukey()`` with the seed address of the pipeline record (skipped unless HTBS_LIVE=1 and
    HTBS_LIVE_GATE=1)."""
```

`usr_noukey` and `orx_like` are the three personas; a test names the persona it needs and takes
nothing else from `conftest.py`. HERMETIC and LIVE import `Sandbox`, `Run`, `Call`, `FakeGate`,
`Fakes`, the constants of `htbs_sandbox` and nothing private (no name with a leading underscore).

#### `make_fakes.py`

```python
"""FAKE keys and a FAKE encrypted registry, made once into tests/integration/.fakes/ (ignored by git)."""
from __future__ import annotations

import dataclasses
from pathlib import Path

FAKES_DIR: Path     # tests/integration/.fakes of HTBS_ROOT's checkout of this file
FAKE_EMAIL: str     # "fake-orx@fake.invalid"
FAKE_MASTER: str    # "FAKE-master-password-of-orx-0001" (genkey refuses a password holding the e-mail local part "fake-orx")
FAKE_PASSPHRASE: str  # "FAKE-key-passphrase-of-orx-0001"
FAKE_HOST: str      # "FAKE-ORX-HOST"
FAKE_REGISTRY: str  # "FAKE/adminSys-secrets"


@dataclasses.dataclass(frozen=True)
class Fakes:
    """Where the fakes are, read-only for every test."""

    store: Path       # .fakes/store: <uid>.ukey, <uid>.id.ukey, <uid>.crypt.ukey
    registry: Path    # .fakes/registry: a git-crypt work tree, locked
    uid: str
    email: str
    master: str
    sha256: dict[str, str]   # relative path under .fakes/ -> sha256, from manifest.json


def ensure(*, force: bool = False) -> Fakes:
    """Return the fakes, making them first when ``.fakes/`` is missing, stale (its manifest does not
    match the files, genkey or git-crypt) or ``force``. Everything is made in a temporary root
    (own ``HOME``, own ``GNUPGHOME``) destroyed in a ``finally``, written to ``.fakes.tmp-<pid>`` and
    renamed: a failure leaves no ``.fakes`` and no ``.fakes.tmp-*``.

    Raises:
        RuntimeError: genkey or git-crypt >= 0.7 is missing, with the command that adds it.
    """


def main(argv: list[str] | None = None) -> int:
    """``python tests/integration/make_fakes.py [--force] [--check]``; ``--check`` makes nothing and
    exits 1 when ``.fakes/`` is missing or stale."""
```

#### Teardown contract and the no-relic check

- **Every fake lives under one sandbox root, in the temporary folder, and nowhere else**: accounts
  (the login and the key files), keys, ukeys, the registry copy, local spaces, Operating Spaces, the
  shims, `ctl/`. Processes are started only with `start_new_session=True` and their group ids are
  recorded on the sandbox.
- **`destroy()` runs in a `finally`** (the fixtures `yield` inside `try/finally`; `new_sandbox` is a
  context manager): a failed assertion, an exception, a timeout and a `KeyboardInterrupt` all end in
  `destroy()`. A registry of live roots is also destroyed by an `atexit` hook and by the session
  finalizer, and a **stale root** (a `htbs-it-*` folder holding a marker file and the pid of a dead
  run, left by a `kill -9`) is removed at the start of the next session.
- **The session check** (an autouse, session-scoped fixture of `conftest.py`) takes, before the first
  test and after the last: for the **real** `~/.ssh` and `~/.cgs/.ukey`, the recursive list of
  names, sizes and mtimes; for the real `~/.cgs`, the names that start with `htbs-` or `ht-synthcase`
  and `.ukey` (the folder also holds the tree's own mounts, which are not compared); the real
  `~/.gitconfig`; the output of `ssh-add -l` when `SSH_AUTH_SOCK` is set; the `htbs-it-*` folders of
  the temporary folder; and the processes whose command line holds a sandbox root. Any difference
  fails the session with the paths named. The plan makes no change to a real `~/.ssh`, `~/.cgs` or
  agent, so the lists are equal.
- **`test_sandbox.py`** proves it: a sandbox that makes a ukey, a local space and a process, and is
  then left by an exception, is gone (root, files, process); `make_fakes.ensure` interrupted by an
  exception leaves no `.fakes.tmp-*`; the session check detects a file added to a stand-in for the
  real `~/.ssh` (a temporary folder named by an argument of the check, never the real one).

#### Shims

All four are Python scripts without an extension, in `tests/integration/shims/`, copied by the
sandbox into `<root>/bin/` with the shebang `#!<sys.executable>` (the interpreter of the test run,
which has ComplexGitSync) and mode 0755. Each imports `_shim.py` (same folder), which reads
`$HTBS_IT_CTL` (the folder `<root>/ctl/`) and appends the call to `calls.jsonl`. **At the live tier
only `ssh`, a different wrapper, is put in `<root>/bin/`.**

| Shim | Reads | Behaves as |
|---|---|---|
| `ssh` (hermetic) | `ctl/gate.json` (written by `FakeGate`), `<home>/.ssh/config` through `/usr/bin/ssh -F ... -G ALIAS` | §2.4: unresolved alias exit 255; `unreachable`; `refuse`; the key of the `IdentityFile` registered: I2, exit 0; otherwise `Permission denied (publickey)`, exit 255. It checks that argv is exactly `-o ConnectTimeout=15 ALIAS tw-connect NAME` and exits 98 with a message if not |
| `ssh` (live wrapper) | `$HTBS_IT_HOME` | `exec /usr/bin/ssh -F $HOME/.ssh/config -o UserKnownHostsFile=$HOME/.ssh/known_hosts -o StrictHostKeyChecking=accept-new "$@"` |
| `ssh-copy-id` | nothing | records the call, prints `ssh-copy-id must not run without a terminal`, exits 99. A test asserts `calls("ssh-copy-id") == []` |
| `git` | `ctl/twin.json` (`{"public": bool, "repo": path}`) | `clone URL DIR`: requires `GIT_TERMINAL_PROMPT=0`, records, private: `Cloning into 'DIR'...` and `fatal: could not read Username for 'https://gitlab.com': terminal prompts disabled` on stderr, exit 128; public: the real git clones `repo` into `DIR`. Any other command: `exec` the real git |
| `cgitsync` | `ctl/cgitsync.json` (`{"fail": bool}`) | `bootstrap SRC PROJECT`: `SRC` must be a file ending `.cgs`; makes `<home>/.cgs/PROJECT-<UTC %Y%m%d%H%M%S>/.cgitsync/` (waits for a free second when the name exists), exit 0; with `fail`, prints `boom` on stderr and exits 1 |

The path of the real `ssh` and `git` is written into `ctl/` by the sandbox before the `PATH` is
changed, and every shim execs it by that absolute path, never by name.

## 6. Decisions for the owner

All answered with `AskUserQuestion` on 2026-12-23. The answers win over every earlier text.

- **D1 — How the master password reaches genkey with no terminal.** Answered: **(a) `setsid` and
  standard input**, which `getpass` reads when there is no terminal; no change to `src/`. Verified
  (§2.6, finding 3).
- **D2 — The login of the random user at the live tier.** Answered: **(a) a new login each run,
  `htbs-it-<random>`, never registered**, so C5 ends at `Permission denied` and the request I1.
- **D3 — The owner's real run (C9 of the first draft).** Answered: **out of the plan**; the owner's
  master password never enters the suite, and nothing is created in the owner's `~/.cgs`. Instead the
  plan builds an **ORX-like profile**: a fake account with a ukey and a crypt key able to stand for
  the owner's ORX profile. **All fakes are made in a temporary folder and destroyed at the end of every
  test, even a failed one; no relic is ever left**, and a test checks it (§5.1, row 1).
- **D4 — The owner-like persona's key to adminSys-secrets.** Answered: a faked `<uid>.crypt.ukey` and
  a faked, encrypted adminSys-secrets registry; kept in a generated store (see *Where the fakes
  live*).
- **Where the fakes live.** Answered: **generated once, ignored by git**: `make_fakes.py` makes them
  into `tests/integration/.fakes/`, reuses them, and `.gitignore` names the folder. Nothing encrypted
  enters the repository. Everything per test is still destroyed.
- **D5 — Where the hermetic tier runs.** Answered: **(b) its own task, `pixi run test-integration`**;
  `pixi run test` stays the unit tests.
- **D6 — A defect the suite finds in htbs.** Answered: **(a) fixed in this plan** after Gate I, with a
  bump and a unit test.
- **Rank.** Answered: the plan stays **HT-BETA_1-1**, before TwConnect. Interactive paths stay out
  (no pty).

## 7. Out of scope, and the risks

- **The interactive paths.** No pty: `Enter your email`, the key made by htbs itself and
  `ssh-copy-id` stay covered by the unit tests only.
- **The owner's own run, and a served case at the live tier.** Out (D3, D2). The served flow is
  proved at the hermetic tier against a fake GATE; against MOLO1 it is TwConnect's wave C
  (`HT-BETA_1-2`), which needs adminSys's `htbs-tw-connect-gate`.
- **adminSys's host side.** asys, `asys register`, the profiles and the forced command. This plan
  writes no new dependency ticket.
- **CI.** There is none (htbs-dev.md); the owner runs the live tier by hand.
- **Risk: a ban list on MOLO1.** Each `test-live` run with `HTBS_LIVE_GATE=1` makes one failed ssh
  login by a user MOLO1 does not know, from the owner's address. If MOLO1 counts failed logins
  (fail2ban), repeated runs can lock the owner out: this is why the case has its own switch, and
  why no lane sets it.
- **The defect the suite found, fixed here (D6 a).** See §2.6 finding 6: htbs 0.7.0 prints no genkey command without a terminal.
- **Risk: git-crypt.** The system's git-crypt (0.6.0) cannot make the fakes; `git-crypt >= 0.7` must
  come with the environment (§2.6, finding 7). A solve that fails offline is the lead's to redo.
- **Risk: a shim that drifts from the real ssh or git.** The `ssh` shim takes the config parsing from
  the real ssh and the clone refusal from a real answer; what remains faked is asys, which only the
  live tier and wave C can check.
