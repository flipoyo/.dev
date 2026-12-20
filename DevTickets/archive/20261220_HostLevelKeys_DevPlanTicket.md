# HostLevelKeys — one ssh key per (server, level), named with the machine tokens ORX, DEVX, USRX

*Created: 2026-12-13*

*Branch: HT-BETA*

> **Dropped — 2026-12-20, owner's decision.** Merged, never built, into `HT-BETA_1-2_DEV4_HostKeys` with UkeyHostDeploy, when the pile was regrouped around DEV4's tickets. The keys per (server, level) and the one-key-one-name refusal carry over as that plan's second wave, which waits, as this plan did, for atCGS's spelling of the tokens; a level alias is now recorded in the index and written by `deploy`.

*Revised: 2026-12-14 — GitCryptKeys is implemented first (rank 1-1, owner): this plan's tutorial becomes TUTOS/06 and its release 1.2.0. It starts from 1.1.0, whose server block can take `HostName`, `Port` and `User` from adminSys's inventory (`--hosts-file`, `--address`, `--port`); a level alias takes them the same way, and its I2 adds `level` beside GitCryptKeys' `address` and `port`*

*Revised: 2026-12-15 — UkeyErgonomics (rank 1-2) is implemented first (owner): this plan becomes rank 1-3 and its release 1.3.0. The tutorials become lifecycle cards; this plan's tutorial is no longer a file of its own but a step *a key per level* in the card `TUTOS/04_servers.md`, written in UkeyErgonomics' card template and budget*

*Revised: 2026-12-15 — UkeyErgonomics is archived (release 1.2.0): this plan is now rank 1-2, still 1.3.0; its card is a step of `TUTOS/04_servers.md`, written in the card template*

*Revised: 2026-12-16 — LocalMemoryCleanUp (rank 1-1) is implemented first (owner): this plan stays rank 1-2 and its release becomes 1.4.0*

*Revised: 2026-12-17 — LocalMemoryCleanUpCheck is archived (release 1.3.1): this plan is now rank 1-1, its release still 1.4.0*

*Revised: 2026-12-18 — WalletConnector shipped 1.4.0, and WalletArchive (rank 1-1) then UkeyHostDeploy (rank 1-2) are implemented first (owner): this plan is now rank 1-3, and its release is the one after UkeyHostDeploy. A level alias made with `create --universal` is then recorded in the index file `<uid>.id.ukey` by UkeyHostDeploy's recording, with no extra work here, and `genkey deploy` writes it on the host it belongs to*

> **The request — 2026-12-13** (short ticket `host-level-keys`, from atCGS's plan
> RolesClarification, now closed as `archive/.closedUserTicket/20261213_host-level-keys.md`):
> *`genkey --server` already writes one key per host. Name it per (host, level), with the
> machine-level tokens ORX, DEVX, USRX that atCGS publishes as of 2.1.0. A machine key is never
> the same key as a repository deploy key (one per repository and role: OPX, DEV, USR). Both stay
> in the UniversalKey, under separate names. Nothing else changes: the UniversalKey bytes, IDSEED
> and the UID stay as they are. Why: a leaked key must open one repository at one role, or one
> host at one level, never both.*

> **Owner answers — 2026-12-13**, asked while writing this plan:
> - **Rank 1-2, implemented before GitIdentities.** It is small and lands on `keygen.py` before
>   GitIdentities splits it (its D9); GitIdentities then carries the level aliases into
>   `sshconfig.py` unchanged.
> - **One ssh alias per level**: `Host <server>-<level>`, each with its own key and
>   `IdentitiesOnly yes`, as a deploy key gets `<provider>-<repo>`.
> - **`--level` is optional.** Without it, `--server` writes what 1.0.0 writes, byte for byte.
> - **A tutorial of its own, `TUTOS/05`.** GitIdentities' tutorial becomes `TUTOS/06`; that plan
>   was renumbered in the same change.

## Abstract — read this first

**The one-line version.** `genkey create --server htb1 --level devx` makes a key that opens one
server at one machine level: `id_ed25519_htb1_<host>_devx`, reached through its own alias
`Host htb1-devx`. genkey also refuses to hold one key under two names, so a machine key can never
be a repository key as well.

**What this document is.** The request (above), what exists today (§1), the design (§2), the
lanes, their frozen interfaces, the wave and its gate (§3), the decisions for the owner (§4),
acceptance (§5), the release (§6) and what is out of scope (§7).

**Why it exists.** atCGS's plan RolesClarification splits roles in two axes: a **repository
role** (OPX, DEV, USR, PUB), enforced by deploy keys, and a **machine level** (ORX, DEVX, USRX)
on a GATE, enforced by Unix accounts and groups. atCGS owns the vocabulary, adminSys what each
level opens on a machine, and **sshKeyGen the key naming per (host, level)**. Today one key per
server carries no level, so two levels on one server would share a `Host` block and ssh would
offer the first key for both.

**Who it is for.** The owner, and the agents who implement it.

**What you need to do with it.** `implement HostLevelKeys`, after GitCryptKeys and UkeyErgonomics, and **before** `implement GitIdentities`
(owner, 2026-12-13). Ask §4 first. The tokens' spelling is atCGS's (RolesClarification D2): the
orchestrator checks at G0 that it is answered and that this plan uses it.

```mermaid
graph LR
    L["your laptop<br/>genkey create --server htb1<br/>--level devx"] --> K["id_ed25519_htb1_&lt;host&gt;_devx<br/>Host htb1-devx"]
    K -->|"ssh htb1-devx"| G["GATE htb1<br/>DEVX: one twin's area"]
    L --> O["id_ed25519_htb1_&lt;host&gt;_orx<br/>Host htb1-orx"]
    O -->|"ssh htb1-orx"| GR["GATE htb1<br/>ORX: /var, services"]
    D["deploy key<br/>&lt;provider&gt;-&lt;repo&gt;<br/>OPX · DEV · USR"] -->|"one repository"| F["forge"]
    U["UniversalKey<br/>one key, one name"] -.-> K
    U -.-> O
    U -.-> D
    K -. "never the same key" .- D

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class K,O here;
```

---

## 1. What exists today (1.0.0)

- **Key names.** `key_name(platform, hostname, profile, server)` writes
  `id_ed25519[_<provider>|_<server>][_<host>][_<profile>]`. `--server htb1 --host laptop` gives
  `id_ed25519_htb1_laptop`. A deploy key puts the repository in the profile slot:
  `id_ed25519_github_htb1_<repo>`.
- **ssh config.** `ssh_config` and `add_ssh_config` write one `Host <server>` block per server,
  with `HostName`, `User` (from `--user`) and `IdentityFile`; an existing `Host` entry is never
  changed. A deploy key alone gets an alias (`deploy_host`: `<provider>-<repo>`).
- **The UniversalKey.** `universal_add` refuses a second key **of the same name**, not the same
  key under another name: `make-universal --name` of a copied key file would hold one key twice.
  Each entry is `{repo, role, private}` (C4): `repo` is the key name, `role` the profile.
- **atCGS** is at 1.14.1. Its `spec/contracts.toml` has no `[roles]` table yet, and
  RolesClarification's D2 (the spelling ORX, DEVX, USRX) is proposed, not answered. When it
  reads UniversalKey entries it lists their `role` as given; whether every path that grants
  from them tolerates a role outside OPX, DEV, USR, PUB is not checked yet (§4, D1).

## 2. The design

**2.1 The levels.** `MACHINE_LEVELS = ("ORX", "DEVX", "USRX")`, a constant in `keygen.py`:
sshKeyGen imports nothing from atCGS (C5). `--level` takes one of them, in any case; a key name
spells it lower case, as every name part genkey writes. Anything else is refused before any key,
file or UniversalKey is written.

**2.2 The key name.** With `--level`, the level is the last required part, before the profile:

```
id_ed25519_<server>_<host>_<level>[_<profile>]     id_ed25519_htb1_laptop_devx
```

Without `--level`, the name is 1.0.0's, unchanged. So that a name reads one way, a host or a
profile spelled as a level token (`--profile devx`) is refused with `--server` (D4).

**2.3 One alias per level.** A level key gets its own block, named like a deploy alias:

```
Host htb1-devx
    HostName htb1
    User <login>
    IdentityFile "~/.ssh/id_ed25519_htb1_laptop_devx"
    IdentitiesOnly yes
```

`config_host` returns `<server>-<level>`; the printed test command is `ssh htb1-devx`; the
registration message names the level and the login whose `authorized_keys` takes the key. An
existing `Host htb1` block is left as it is (§1). `User` comes from `--user` (D2).

**A key per level isolates the levels only if each level logs in as its own account**, or if the
server restricts each key. On one Unix account, group membership gives any key every level that
account holds. What each level's account is, is adminSys's (§7); card 04's step says so in one
sentence.

**2.4 One key, one name.** `universal_add` also refuses a key whose fingerprint the UniversalKey
already holds under another name, and says which name. This is what keeps a machine key from
being a deploy key, or any key from serving two axes (D5). Opening is unchanged: a file that
already holds a key twice still opens (AdditionalSpecs §3), and GitIdentities' `doctor` reports
it.

**2.5 What does not change.** The UniversalKey's bytes, IDSEED, the UID, every `gk/…/v1` and
`atCGS/glyph/v1` string, C1–C6, and every key name 1.0.0 writes. `--level` goes with `--server`
only: with `--git-provider` or `--deploy-key` it is refused, since a repository role is atCGS's
deploy key, not a machine level.

## 3. Lanes

### 3.1 The interfaces the orchestrator freezes at G0

Written in AdditionalSpecs (§2 *the files written*: the level name and alias; §3: the `role` of a
level key, as D1 decides), with the digest line *a machine key is never the same key as a
repository key; one key, one name in the UniversalKey*.

| Interface | Frozen | Who needs it |
|---|---|---|
| **I1 — names** | `MACHINE_LEVELS`; the key name of 2.2; the alias `<server>-<level>` of 2.3; the refusals of 2.1, 2.2, 2.5 and their messages | every lane |
| **I2 — signatures** | `check_level(level) -> str`; `key_name(…, level="")`; `KeyGen.ssh_key(…, level="")`; `level_host(server, level) -> str`; `ssh_config`, `config_host`, `add_ssh_config`, `registration_message` each with `level=""` (keyword); `universal_add` raising `KeyGenError` on a held fingerprint | L2, L3 |

### 3.2 The lanes

Each lane is one worker in its own worktree (AgentConduct §4.3) and alone owns its files. No lane
touches the version files, the CHANGELOG's version heading, this ticket or the specs.

| Lane | Holds | Owns | Waits for |
|---|---|---|---|
| **Orchestrator** (not a lane) | G0: checks atCGS's D2 and D1's atCGS reading paths, freezes I1–I2 in AdditionalSpecs and the digest; quotes each lane, then the whole; bumps; CHANGELOG; one record per lane; archives | specs, this ticket | §4 answered |
| **L1 core** | 2.1–2.5 in the logic: the constant, the checks, the name, the alias block, the message, the fingerprint refusal; `__all__` | `src/sshKeyGen/keygen.py`, `src/sshKeyGen/__init__.py`, new `tests/test_host_levels.py` | G0 |
| **L2 cli** | `--level` on `create` (help, `_parse` refusals before any write, passing `level` through `_create` and `_config`); `list` shows a level key's level | `src/sshKeyGen/cli.py`, new `tests/test_cli_levels.py` | G0; codes on I2 with its tests monkeypatching the I2 functions until L1 merges, then runs for real |
| **L3 docs** | A step *a key per level* in `TUTOS/04_servers.md`, within the card's template and budget (UkeyErgonomics 2.3); a level key on the map of `TUTOS/README.md`; `docs/ssh-git-guide.md` §SSH config (one alias per level); one use-case line in `README.md`; CHANGELOG prose | `TUTOS/`, `docs/`, `README.md` | G0 (I1's names); every command it shows is run at G1 |

**Why the tests are new files.** `tests/test_sshkeygen.py` would be edited by L1 and L2 both; each
lane writes its own test file instead, and the existing file is not touched, so 1.0.0's tests
prove 2.5 unchanged.

### 3.3 The wave and its gate

| Step | What | Gate |
|---|---|---|
| **G0** | The orchestrator, after §4 is answered | atCGS's D2 answered and matching I1; I1–I2 in AdditionalSpecs; the digest line; `cgitsync status` `errors=0` |
| **W1** | L1, L2, L3 at once, each in its worktree | per lane: lint, its tests; the orchestrator quotes each |
| **G1** | The lead merges L1, then L2 (stubs out), then L3, into `HT-BETA` | the whole suite with `tests/fixtures/` opening unchanged; every command of card 04 run as written; `tests/test_tutorials.py` passes in a temporary `$HOME`; README under 150 lines; the orchestrator's quote of the whole; release (§6) |

```mermaid
graph LR
    D["§4 decisions<br/>atCGS D2 answered"] --> G0["G0 · orchestrator<br/>freeze I1 I2"]
    G0 --> L1["L1 core<br/>keygen.py"]
    G0 --> L2["L2 cli<br/>cli.py, stub on I2"]
    G0 --> L3["L3 docs<br/>card 04 step"]
    L1 --> G1["G1 · merge, quote<br/>release 1.4.0"]
    L2 --> G1
    L3 --> G1
    G1 --> GI["then: implement GitIdentities"]

    classDef ready fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    classDef waiting fill:#E0E0E0,color:#222,stroke:#777,stroke-width:1px;
    class D ready;
    class G0,L1,L2,L3,G1,GI waiting;
```

*Blue: can start now (the owner's answers). Grey: waits for what points to it. 2026-12-13.*

## 4. Decisions for the owner (asked before the first edit)

| # | Question | Proposed |
|---|---|---|
| D1 | The `role` field of a level key in the UniversalKey: the level token (`DEVX`), or the profile as today | the level token, if the orchestrator finds at G0 that atCGS's readers (`ukey.py`, `ukeygen.py`, the grant path of `commands.py`) list it and never grant from it; otherwise the profile, and a dependency ticket for atCGS |
| D2 | The `User` of a level alias: `--user` as today, or a login per level that genkey derives (`<login>` for USRX and DEVX, another for ORX) | `--user` as today: the login is the GATE's (adminSys), genkey invents none |
| D3 | Where the tokens come from: the constant alone, or the constant checked by a test against `tests/fixtures/atcgs_roles.toml`, a copy of atCGS's `[roles]` once 2.1.0 publishes it | the constant, citing RolesClarification; the fixture and its test once atCGS publishes, as a patch |
| D4 | A host or profile spelled as a level token, with `--server`: refused, or allowed | refused: `id_ed25519_htb1_laptop_devx` must have one reading |
| D5 | `universal_add` refuses a key held under another name: always, or only across axes (machine level against repository key) | always: one key, one name, which covers both axes and needs no guess of a key's axis |

## 5. Acceptance

- `genkey create --server htb1 --host laptop --level devx` writes `id_ed25519_htb1_laptop_devx`,
  adds the `Host htb1-devx` block of 2.3, and prints `ssh htb1-devx` and where the public key goes.
- `--level orx` and `--level usrx` on the same server give two more keys and two more aliases;
  `ssh -G htb1-orx` names the ORX key and no other (`IdentitiesOnly yes`).
- Without `--level`, the key name, the config block and the printed message are 1.0.0's, byte for
  byte (tested).
- `--level` without `--server`, with `--git-provider` or `--deploy-key`, an unknown level, and a
  host or profile spelled as a level are each refused before any file or UniversalKey is written.
- Adding a key whose fingerprint the UniversalKey holds under another name is refused, names the
  other key, and leaves the file's bytes unchanged.
- `tests/fixtures/` and `tests/vectors.toml` open and verify unchanged; no `gk/…/v1` string, C1
  salt or UniversalKey byte moved (AdditionalSpecs §5).
- Card 04 has the step *a key per level*, every command in it runs as written, and `tests/test_tutorials.py` passes.
- `pixi run lint`, `pixi run test`, `cgitsync status` with `errors=0`.

## 6. Release

`MINOR`: 1.3.0 → **1.4.0** (GitCryptKeys ships 1.1.0, UkeyErgonomics 1.2.0, LocalMemoryCleanUp 1.3.0). An option, a name form and an alias form are added, and a refusal
(2.4) that a key held twice never needed; nothing removed, no name 1.0.0 writes changes. The
orchestrator quotes `MAJOR` instead, and says why, if D1 or D5 changes what an existing file or
command does.

## 7. Out of scope

- What a level opens on a machine (accounts, groups, ACLs, sudo): adminSys's, through atCGS's
  dependency ticket `machine-levels`. Which login each level uses is its answer, not genkey's.
- The vocabulary itself and `[roles]` in `contracts.toml`: atCGS's RolesClarification.
- Repository keys per role (OPX, DEV, USR): atCGS makes them; genkey's deploy keys are unchanged.
- A key per twin within one level: the short ticket asks for (host, level); a twin's area is a
  group on the level's account, not a login.
- Finding keys already held twice: GitIdentities' `doctor --universal` (its §3.5).
