# HostKeys — the UniversalKey remembers each key's Host block and profile, genkey deploy rebuilds a host's keys and ~/.ssh/config from it, and one key per (server, level) with the tokens ORX, DEVX, USRX

*Created: 2026-12-20*

*Branch: HT-BETA*

> **Dropped — 2026-12-22, owner's decision.** Rewritten the same day as `HT-BETA_1-2_DEV4_HostKeys`, still rank 1-2: sshKeyGen has nothing to do with profiles or atCGS's vocabulary (a library-boundary problem), so this plan's `profile` field, `PROFILES`, `check_profile`, `MACHINE_LEVELS`, the tokens ORX, DEVX and USRX and its waits on atCGS (D2, D7, G7) are gone; the level becomes an opaque label, both waves are in scope, and the owner's answers D1 to D6, D10 and D11 are kept.

> **The requests.** This plan answers two of them, both closed:
> - **`ukey-ssh-config-deploy`** (2026-12-18, said in the session;
>   `archive/.closedUserTicket/20261218_ukey-ssh-config-deploy.md`): *.ukey must interact with config
>   when adopting or deploying new keys. So we must add commands to push pull for deployment on host.*
> - **`host-level-keys`** (2026-12-13, from atCGS's plan RolesClarification;
>   `archive/.closedUserTicket/20261213_host-level-keys.md`): *Name the server key per (host, level),
>   with the machine-level tokens ORX, DEVX, USRX that atCGS publishes as of 2.1.0. A machine key is
>   never the same key as a repository deploy key. Both stay in the UniversalKey, under separate
>   names. Nothing else changes: the UniversalKey bytes, IDSEED and the UID stay as they are. Why: a
>   leaked key must open one repository at one role, or one host at one level, never both.*

> **Owner answers.**
> - **2026-12-13, for HostLevelKeys:** one ssh alias per level, `Host <server>-<level>`, each with its
>   own key and `IdentitiesOnly yes`; `--level` is optional, and without it `--server` writes what 1.0.0
>   writes, byte for byte; implemented before GitIdentities, which then carries the level aliases into
>   `sshconfig.py` unchanged.
> - **2026-12-18, for UkeyHostDeploy:** the Host records go in a sealed index file `<uid>.id.ukey`, the
>   one GitIdentities planned (its D7, D8), created here first with a `hosts` table; the commands are
>   `genkey deploy`, `genkey adopt` and a `--deploy` on the load from the wallet; adopting a key records
>   its Host block; `deploy` writes keys to `~/.ssh` and their blocks into a part of `~/.ssh/config`
>   marked as genkey's, after a backup; `deploy` writes the keys of this host only, plus any named with
>   `--name`.
> - **2026-12-20, the pile regrouped around DEV4's tickets:** UkeyHostDeploy (was 1-2) and HostLevelKeys
>   (was 1-3, on the roadmap TowardsHTBS as DEV4's) are merged into this plan, rank 1-2, after
>   `HT-BETA_1-1_DEV4_GenkeySecretHandling`. Because `HT-BETA_2-1_DEV4_GitCryptGpg` and GitIdentities both
>   need the `pro`/`perso` word, **this plan freezes the `profile` field in the index** first. The
>   superseded plans are `archive/20261220_UkeyHostDeploy_DevPlanTicket.md` and
>   `archive/20261220_HostLevelKeys_DevPlanTicket.md`.

## Abstract — read this first

**The one-line version.** When a key enters the UniversalKey, genkey also seals its `Host` block (alias,
address, port, login, machine, level) and a place for its profile in the index file. On another
machine, `genkey deploy` writes that machine's keys to `~/.ssh` and their blocks into genkey's marked
part of `~/.ssh/config`. `genkey create --server htb1 --level devx` makes a key that opens one server at
one level, through its own alias `Host htb1-devx`, and genkey refuses to hold one key under two names.

**What this document is.** The requests and answers (above), what exists today (§1), what must hold
(§2), the design (§3), the lanes, interfaces, waves and gates (§4), the decisions for the owner (§5),
acceptance (§6), the releases (§7) and what is out of scope (§8).

**Why it exists.** Today the UniversalKey holds private keys and nothing else: on a new machine the
`Host` block that makes ssh use a key must be rebuilt by hand, and its address lives only on the old
machine. And one key per server carries no level, so two levels on one server share a `Host` block and
ssh offers the first key for both. atCGS owns the level vocabulary, adminSys what each level opens on a
machine, and **sshKeyGen the key naming per (host, level)**.

**Who it is for.** The lead and the orchestrator of `implement HostKeys`, DEV4 in the roadmap
TowardsHTBS, and the owner.

**What you need to do with it.** Implement `HT-BETA_1-1_DEV4_GenkeySecretHandling` first: this plan
seals its index with that plan's blob seal, and its `--deploy` runs after that plan's `bck-up load`. Then
answer §5 when `implement HostKeys` starts. Wave 1 (index, deploy, profile field) is ready then; wave 2
(levels) waits for atCGS's spelling of the tokens and for the roadmap's gate G7 (§4.3).

```mermaid
graph LR
    A["create --universal<br/>make-universal · adopt"] -->|"key"| K["&lt;uid&gt;.ukey<br/>(atCGS, unchanged)"]
    A -->|"Host record, level,<br/>profile field"| I["&lt;uid&gt;.id.ukey<br/>index, hosts table"]
    K --> B["bck-up / wallet<br/>(1-1)"]
    I --> B
    B -->|"load --deploy"| D["genkey deploy"]
    D -->|"this host's keys"| S["~/.ssh/id_*"]
    D -->|"marked part, backup"| C["~/.ssh/config<br/>Host htb1-devx …"]
    L["--level orx · devx · usrx<br/>(wave 2)"] -.-> A

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    classDef wait fill:#E0E0E0,color:#222,stroke:#777,stroke-width:1px;
    class I,D here;
    class L wait;
```

---

## 1. What exists today (1.4.0, then GenkeySecretHandling)

- **The keys file** `<uid>.ukey` holds `{repo, role, private}` per key (C4). atCGS rewrites it from that
  list, so nothing else may live in it (GitIdentities D8).
- **Key names.** `key_name(platform, hostname, profile, server)` writes
  `id_ed25519[_<provider>|_<server>][_<host>][_<profile>]`; `--server htb1 --host laptop` gives
  `id_ed25519_htb1_laptop`. A deploy key puts the repository in the profile slot. The machine a key
  belongs to is only in its name.
- **The ssh config writer** is in `keygen.py`: `create` appends a `Host` block (`add_ssh_config`), one
  `Host <server>` per server; `use` changes one `IdentityFile` after a backup `config.bak`; an existing
  block is never changed silently. A config inside a git work tree is printed, never written, and the
  address comes from adminSys's inventory or `--address`, never repeated in a message.
- **`export`** writes a key encrypted with the derived passphrase (600, public half 644) and never
  overwrites; **`load`** puts keys in the agent and writes nothing (S4).
- **`universal_add`** refuses a second key of the same name, not the same key under another name.
- **GenkeySecretHandling** (1-1) adds `blob_seal` and `blob_open`, and one archive packing every sealed
  file kind of the store: the index travels with no change there.
- **atCGS** has no `[roles]` table yet; RolesClarification's D2 (the spelling ORX, DEVX, USRX) is
  proposed, not answered. Whether every atCGS path that grants from a UniversalKey entry tolerates a
  `role` outside OPX, DEV, USR, PUB is not checked yet (D7).

## 2. What must hold

- **The keys file is untouched**: same bytes, same purpose, read by atCGS as before (C1–C6).
- **The index is sealed** under its own purpose `gk/index/v1`, with the blob seal. It never opens as a
  keys file, a crypt store or an archive, and they never open as it. Its records hold addresses, so it
  is sealed even though GitIdentities calls its content public data.
- **The index is never needed to open a key.** A keys file with no index, or an index naming a key the
  keys file lacks, still works: `deploy` reports what it could not do.
- **`<uid>.id.ukey` is a kind of its own** for `store_files`, `where`, the archive and the clean-up's
  sealed-copy check: it ends in `.ukey` but is never taken for a keys file.
- **genkey writes only inside its marked part of `~/.ssh/config`** (`# >>> genkey >>>` …
  `# <<< genkey <<<`, GitIdentities D5), after a backup `config.bak`. A `Host` of the same alias outside
  the marks is never changed: it is reported, and the `genkey use` command printed.
- **The rules of today hold**: a config inside a git work tree is printed, not written; no message
  repeats an address; a key file is never overwritten; secrets only through `getpass` or
  `--password-fd` (S6). On a machine you do not own, use `load`: `deploy` writes keys to disk and says
  so before it does.
- **One key, one name.** A key whose fingerprint the UniversalKey already holds under another name is
  refused, naming that name, so a machine key can never be a deploy key too. A file that already holds
  a key twice still opens (AdditionalSpecs §3); GitIdentities' `doctor` reports it.
- **Without `--level`, every name, block and message 1.0.0 writes is unchanged**, byte for byte.
  sshKeyGen imports nothing from atCGS (C5). No `gk/…/v1` string, C1 salt or UniversalKey byte moves,
  and `keygen.py` imports none of the new modules.

## 3. The design

**3.1 The index file.** `~/.cgs/.ukey/<uid>.id.ukey`, sealed under `gk/index/v1`, holds JSON with a
format version and a `hosts` table, one record per key name:

```json
{"v": 1, "hosts": {"id_ed25519_htb1_laptop_devx": {"machine": "laptop", "alias": "htb1-devx",
  "hostname": "<address>", "port": 22, "user": "<login>", "kind": "server", "level": "devx",
  "profile": "pro"}}}
```

`kind` is `provider`, `server` or `deploy`. `machine` is the `--host` the key was made for, stored, not
parsed back from the name. `level` is empty for a key with no level. **`profile`** is `pro` or `perso`,
or absent for unset. This plan freezes the field, `PROFILES = ("pro", "perso")` and
`check_profile(p) -> str`, and writes no value. `HT-BETA_2-1_DEV4_GitCryptGpg` sets it and shows it.
GitIdentities adds its `identities` and `fingerprints` tables, and an identity's `kind` uses the same
words. A reader keeps the tables and fields it does not know.

**3.2 Recording (adopting).** `create --universal` and `make-universal` record the block they write or
find, in the same run, after the keys file is written. `genkey adopt --email E [--name NAME]` records the
blocks of keys already in the UniversalKey from this machine's `~/.ssh/config`: the block whose
`IdentityFile` names the key. A key with no such block is listed, not guessed.

**3.3 Deploying.** `genkey deploy --email E [--password-fd N] [--host H] [--name NAME]… [--dry-run]`
opens the keys file and the index, and picks the keys whose record's `machine` is this host (D1), plus
each `--name`. For each key it writes the key file as `export` does, skipping one already there with
the same public key, then writes its `Host` block into the marked part, replacing genkey's own earlier
block for the same alias. It prints one line per key (`written`, `already there`, `kept: Host X exists
outside genkey's part`, `no record: run genkey adopt on a machine that has it`) and the ssh test
command of each alias. `--dry-run` prints the plan and writes nothing. **`bck-up load --deploy`** (and
`wallet pull --deploy`) runs `deploy` right after a load that succeeded, with the same e-mail and
password, so the master password is asked once.

**3.4 The levels (wave 2).** `MACHINE_LEVELS = ("ORX", "DEVX", "USRX")`, a constant in `keygen.py`.
`--level` goes with `--server` only, takes one of them in any case, and is spelled lower case in a
name. With it, the level is the last required part before the profile:
`id_ed25519_<server>_<host>_<level>[_<profile>]`, for example `id_ed25519_htb1_laptop_devx`. A host or
profile spelled as a level token is refused with `--server` (D10). The key gets its own alias:

```
Host htb1-devx
    HostName htb1
    User <login>
    IdentityFile "~/.ssh/id_ed25519_htb1_laptop_devx"
    IdentitiesOnly yes
```

`config_host` returns `<server>-<level>`; the printed test is `ssh htb1-devx`; the registration message
names the level and the login whose `authorized_keys` takes the key. `User` is D8. **A key per level
isolates the levels only if each level logs in as its own account**, or the server restricts each key:
card 04's step says so in one sentence; what each level's account is, is adminSys's. `--level` with
`--git-provider` or `--deploy-key`, or an unknown level, is refused before any file is written.

**3.5 Modules.** `index.py` (`UkeyIndex`, `HostRecord`, `PROFILES`, `check_profile`) and `sshconfig.py`
(the marked-part reader and writer) are new and import `keygen`; `deploy.py` holds `deploy`, `adopt` and
`record`. GitIdentities' D9 later moves the rest of the config writer from `keygen.py` into
`sshconfig.py`.

## 4. Lanes

### 4.1 The frozen interfaces (G0, and G0b for wave 2)

| # | Interface | Stub for the waiting lane |
|---|---|---|
| H1 | `UkeyIndex.open(kg, path=None) -> UkeyIndex`, `.hosts() -> dict[str, HostRecord]`, `.record(name, HostRecord)`, `.forget(name)`, `.save(kg, path=None)`; `HostRecord(machine, alias, hostname, port, user, kind, level="", profile=None)`; `INDEX_INFO = b"gk/index/v1"`; `PROFILES`, `check_profile` | L4: an in-memory index |
| H2 | `sshconfig.read_part(path) -> dict[str, str]`, `sshconfig.write_part(path, blocks: dict[str, str]) -> Path \| None` (None: printed, inside a work tree), `sshconfig.outside_part(path, alias) -> bool`; the marks | L4: a dict in place of the file |
| H3 | `deploy(kg, index, *, host, names, ssh_dir=None, dry_run=False) -> list[DeployLine]`, `adopt(kg, index, *, names, ssh_dir=None) -> list[DeployLine]`, `record(kg, index, name, block) -> None` | L5 |
| H4 | `universal_add` raising `KeyGenError` on a held fingerprint, naming the other key | L4, L5 |
| H5 (G0b) | `MACHINE_LEVELS`; `check_level(level) -> str`; `key_name(…, level="")`; `KeyGen.ssh_key(…, level="")`; `level_host(server, level) -> str`; `ssh_config`, `config_host`, `add_ssh_config`, `registration_message` each with `level=""` (keyword); the refusals of 3.4 and their messages | L5, L6 |
| H6 | The command lines of §3, the printed line words | L6 writes from the frozen text |

### 4.2 The lanes

Each lane is one worker in its own worktree and alone owns its files. No lane touches the version
files, the CHANGELOG heading, this ticket or the specs. `keygen.py` has one owner (L1), `cli.py` and
`__init__.py` one (L5). The existing `tests/test_sshkeygen.py` is touched by no lane, so 1.0.0's tests
prove the names without `--level` unchanged.

| Lane | Holds | Owns, alone | Wave |
|---|---|---|---|
| **Orchestrator** (not a lane) | G0: freezes H1–H4 and H6 in AdditionalSpecs (a new §2.5), adds `index` to C3's purposes and `gk/index/v1` to §5, writes the rule on the index and deploy (numbered at G0), updates the digest. G0b: checks atCGS's D2 and D7's reading paths, freezes H5 (§2 *the files written*, §3 the `role` of a level key), the digest line *one key, one name*. G1, G2: quotes each lane, then the whole; one `bump-version` per release; CHANGELOG; records; archives | `AdditionalSpecs.md`, `digest.md`, `audit.md`, this ticket, version files, `CHANGELOG.md` | all |
| **L1 core** | W1: `INDEX_INFO`, the `id` kind in `store_files`, H4. W2: H5 in the logic: the constant, the checks, the name, the alias block, the message | `src/sshKeyGen/keygen.py`, new `tests/test_one_key_one_name.py`, new `tests/test_host_levels.py` | W1, W2 |
| **L2 index** | H1: open, seal, record, forget, keep unknown tables and fields; the clean-up recognising an `.id.ukey` copy | new `src/sshKeyGen/index.py`, `src/sshKeyGen/cleanup/files.py`, new `tests/test_index.py` | W1 |
| **L3 sshconfig** | H2: reading and rewriting the marked part, the backup, a same-alias `Host` outside it, printing inside a work tree | new `src/sshKeyGen/sshconfig.py`, new `tests/test_sshconfig.py` | W1 |
| **L4 deploy and adopt** | H3: `deploy`, `adopt`, `record` | new `src/sshKeyGen/deploy.py`, new `tests/test_deploy.py` | W1 |
| **L5 cli** | W1: `deploy`, `adopt`, recording in `create --universal` and `make-universal`, `--deploy` on the load, help, exit codes. W2: `--level` on `create` (refusals before any write, `level` passed through `_create` and `_config`), `list` showing a key's level | `src/sshKeyGen/cli.py`, `src/sshKeyGen/__init__.py`, new `tests/test_cli_deploy.py`, new `tests/test_cli_levels.py` | W1, W2 |
| **L6 docs** | W1: setting up a new host from the wallet, `adopt` for older keys, what `deploy` writes and never touches (D6). W2: a step *a key per level* in `TUTOS/04_servers.md` within the card's budget, the level key on the map of `TUTOS/README.md`, `docs/ssh-git-guide.md` §SSH config, one use-case line in `README.md`; CHANGELOG prose | `TUTOS/`, `docs/`, `README.md` | W1, W2 |

L1, L5 and L6 keep the same worker across both waves (SendMessage).

### 4.3 Waves and gates

| Step | What | Gate |
|---|---|---|
| **Before G0** | `HT-BETA_1-1_DEV4_GenkeySecretHandling` has passed its G1 | the blob seal and the archive are in `HT-BETA` |
| **G0** | Orchestrator, after §5 | H1–H4, H6 in AdditionalSpecs; `cgitsync status` errors=0 |
| **W1** | L1 (W1 part), L2, L3, L4, L5 (W1 part), L6 (W1 part) at once; L4 codes on the H1 and H2 stubs | per lane: lint and its tests |
| **G1** | The lead merges L1, L2, L3, L4, L5, L6 | lint, test, fixtures opening unchanged, `agentic --check`, `tree_integrity.py`; a release (§7) |
| **G1-e2e** | The lead | `tests/test_e2e_fake_bw.py` and `tests/fakes/bw` (our own fictitious wallet: a real executable, plain and snap modes): `genkey adopt`, `bck-up create --to-wallet`, then in a fresh `HOME` `bck-up load --from-wallet --deploy --host <host>`, then the deployed `Host` blocks checked by `ssh -G` (no ssh to another server) |
| **G0b** | Orchestrator, once atCGS has answered RolesClarification's D2 and the roadmap's ORX has passed G7, or says sshKeyGen may start earlier | H5 in AdditionalSpecs, matching atCGS's spelling |
| **W2** | L1, L5, L6 (W2 parts) at once; L5 codes on H5 with its tests monkeypatching until L1 merges | per lane: lint, its tests |
| **G2** | The lead merges L1, L5, L6 | the whole suite; every command of card 04 run as written; `tests/test_tutorials.py` in a temporary `$HOME`; README under 150 lines; a release (§7) |

## 5. Decisions for the owner (asked before the first edit; D7 to D10 at G0b)

| # | Question | Proposed |
|---|---|---|
| D1 | What *this host* is for `deploy`: `--host` required, or the machine's short host name by default | the short host name by default, printed first, `--host` to override |
| D2 | A key with no record (made before this plan, never adopted): write the key file only, or skip it | write the key file and say `no record: run genkey adopt on a machine that has it` |
| D3 | Blocks that `create` appended outside the marks before this plan: leave them, or have `adopt` move them into genkey's part after the backup | leave them: `adopt` records only, and GitIdentities' `doctor` reports duplicates |
| D4 | A key removed from the UniversalKey: removed from the index too, and its block removed from the marked part by `deploy` | yes to both, inside the marks only |
| D5 | Where `create` writes a new block from now on (level aliases included): appended as today, or into genkey's marked part | into the marked part, so `deploy` and `create` write one place; existing blocks untouched |
| D6 | The tutorial of wave 1: a step in card 03 (wallet), or a card of its own for setting up a new host | a step in card 03: load, then deploy, is one story |
| D7 | The `role` of a level key in the UniversalKey: the level token (`DEVX`), or the profile as today | the level token, if the orchestrator finds at G0b that atCGS's readers (`ukey.py`, `ukeygen.py`, the grant path of `commands.py`) list it and never grant from it; otherwise the profile, and a dependency ticket for atCGS |
| D8 | The `User` of a level alias: `--user` as today, or a login per level genkey derives | `--user` as today: the login is the GATE's (adminSys), genkey invents none |
| D9 | Where the tokens come from: the constant alone, or the constant checked against a copy of atCGS's `[roles]` once 2.1.0 publishes it | the constant, citing RolesClarification; the fixture and its test once atCGS publishes, as a patch |
| D10 | A host or profile spelled as a level token, with `--server`: refused or allowed | refused: `id_ed25519_htb1_laptop_devx` must have one reading |
| D11 | `universal_add` refuses a key held under another name: always, or only across axes | always: one key, one name covers both axes and needs no guess of a key's axis |

## 6. Acceptance

- In a temporary `HOME`: `create --universal` for a provider key and a server key records both.
  `bck-up create`, then `load --deploy` into a second `HOME` with another host name, writes only that
  host's keys, and the marked part holds their blocks; `ssh -G <alias>` names the key.
- A `Host` of the same alias outside the marks is left byte for byte, and reported. `deploy` run twice
  changes nothing the second time. A keys file with no index opens, `list` works, `deploy` reports
  `no record`.
- The index never opens as a keys file, crypt store or archive, and the reverse holds; it keeps a table
  and a field it does not know. `check_profile` accepts `pro` and `perso` only.
- Adding a key whose fingerprint the UniversalKey holds under another name is refused, names the other
  key, and leaves the file's bytes unchanged.
- Wave 2: `genkey create --server htb1 --host laptop --level devx` writes `id_ed25519_htb1_laptop_devx`,
  the `Host htb1-devx` block in the marked part, and prints `ssh htb1-devx`; `--level orx` and `usrx`
  give two more keys and aliases, and `ssh -G htb1-orx` names the ORX key only. Without `--level`, the
  name, the block and the message are 1.0.0's, byte for byte. Each refusal of 3.4 happens before any
  file or UniversalKey is written. A level key is recorded and deployed like any other.
- `tests/fixtures/` and `tests/vectors.toml` open unchanged. No address in any printed line; no secret
  in an argument, an environment value, a log line, an exception text or a file left behind.
- `pixi run lint`, `pixi run test`, `cgitsync status` errors=0; the fake-wallet end-to-end test of G1 passed.

## 7. Releases

Two `MINOR`s, numbered by the orchestrator: G1 (the index, `deploy`, `adopt`, one key one name), G2 (the
levels). The orchestrator quotes `MAJOR` instead, and says why, if D5, D7 or D11 changes what an existing
file or command does.

## 8. Out of scope

- Identities, signing keys, tokens, `doctor`, `push-key`: GitIdentities, which adds its tables to this
  index, and moves the rest of the config writer out of `keygen.py` (its D9).
- Setting and showing a key's profile, and its proof to a host: `HT-BETA_2-1_DEV4_GitCryptGpg`.
- What a level opens on a machine (accounts, groups, ACLs, sudo), and which login each level uses:
  adminSys's, through atCGS's dependency ticket `machine-levels`. The vocabulary and `[roles]`: atCGS's
  RolesClarification.
- Repository keys per role (OPX, DEV, USR): atCGS makes them; genkey's deploy keys are unchanged. A key
  per twin within one level.
