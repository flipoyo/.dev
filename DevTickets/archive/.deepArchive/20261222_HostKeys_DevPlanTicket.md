# HostKeys — the UniversalKey remembers each key's Host block, genkey deploy rebuilds a host's keys and its part of ~/.ssh/config, one key has one name, and a key can carry an opaque label per (server, label)

*Created: 2026-12-22*

*Branch: HT-BETA*

> **The requests.** This plan answers two of them, both closed:
> - **`ukey-ssh-config-deploy`** (2026-12-18, said in the session;
>   `archive/.closedUserTicket/20261218_ukey-ssh-config-deploy.md`): *.ukey must interact with config
>   when adopting or deploying new keys. So we must add commands to push pull for deployment on host.*
> - **`host-level-keys`** (2026-12-13, from another project's plan;
>   `archive/.closedUserTicket/20261213_host-level-keys.md`): name the server key per (host, level), a
>   machine key is never the same key as a repository deploy key, both stay in the UniversalKey under
>   separate names, nothing else changes: the UniversalKey bytes, IDSEED and the UID stay as they are.
>   Why: a leaked key must open one repository at one role, or one host at one level, never both.

> **Owner answers.**
> - **2026-12-13, for the level keys:** one ssh alias per label, `Host <server>-<label>`, each with its
>   own key and `IdentitiesOnly yes`; the option is optional, and without it `--server` writes what 1.0.0
>   writes, byte for byte.
> - **2026-12-18, for the deploy:** the Host records go in a sealed index file `<uid>.id.ukey`, created
>   here first with a `hosts` table; the commands are `genkey deploy`, `genkey adopt` and a `--deploy` on
>   the load from the wallet; adopting a key records its Host block; `deploy` writes keys to `~/.ssh` and
>   their blocks into a part of `~/.ssh/config` marked as genkey's, after a backup; it writes the keys of
>   this host only, plus any named with `--name`.
> - **2026-12-20, the pile regrouped around DEV4's tickets:** the deploy plan and the level plan are one
>   plan, rank 1-2, after `HT-BETA_1-1_DEV4_GenkeySecretHandling` (delivered: 2.1.0).
> - **2026-12-22, the plan is rewritten, in English from now on.** sshKeyGen has nothing to do with
>   profiles or with another project's vocabulary: it is a library-boundary (sealing) problem. So
>   (a) **genkey knows no level vocabulary**: `--level NAME` takes any short opaque label (lower case
>   letters and digits, 1 to 16 characters, case-folded to lower) and checks only that shape; no token
>   constant, no wait on any other project; (b) **the profile is removed from this plan completely**: no
>   `profile` field in the index, no `PROFILES`, no `check_profile`, nothing frozen for other tickets; the
>   profile slot in key names stays exactly as in 1.0.0 and is out of scope; (c) both waves are in scope
>   now; (d) a key's `role` in the UniversalKey is unchanged from today (the label lives only in the key
>   name and the index); the `User` of an alias comes from `--user` as today, genkey invents no login.
>   Answers to the earlier questions: **D1** *this host* is the machine's short host name, printed first,
>   `--host` overrides; **D2** a key with no record gets its key file written and the line `no record: run
>   genkey adopt on a machine that has it`; **D3** blocks that `create` appended outside the marks stay
>   where they are, `adopt` records only; **D4** a key removed from the UniversalKey is removed from the
>   index, and its block from genkey's marked part only; **D5** `create` writes new blocks into genkey's
>   marked part from now on, existing blocks untouched; **D6** the wave-1 tutorial is a step in card 03;
>   **D10** a host equal to the label is refused with `--server` (and a profile too); **D11**
>   `universal_add` always refuses a key held under another name (one key, one name). The old plan is
>   `archive/20261222_HostKeysFirstPlan_DevPlanTicket.md`.

## Abstract — read this first

**The one-line version.** When a key enters the UniversalKey, genkey also seals its `Host` block (alias,
address, port, login, machine, label) in an index file. On another machine, `genkey deploy` writes that
machine's keys to `~/.ssh` and their blocks into genkey's marked part of `~/.ssh/config`. `genkey create
--server htb1 --level a1` makes a key that opens one server through its own alias `Host htb1-a1`, and
genkey refuses to hold one key under two names.

**What this document is.** The requests and answers (above), what exists today (§1), what must hold
(§2), the design (§3), the lanes, interfaces, waves and gates (§4), the decisions (§5), acceptance (§6),
the releases (§7) and what is out of scope (§8).

**Why it exists.** Today the UniversalKey holds private keys and nothing else: on a new machine the
`Host` block that makes ssh use a key must be rebuilt by hand, and its address lives only on the old
machine. And one key per server carries no label, so two keys on one server share a `Host` block and ssh
offers the first key for both. What a label means on a machine is not genkey's business: genkey names
the key per (host, label) and nothing more.

**Who it is for.** The lead and the orchestrator of `implement HostKeys`, DEV4 in the roadmap
TowardsHTBS, and the owner.

**What you need to do with it.** Nothing waits: `HT-BETA_1-1_DEV4_GenkeySecretHandling` is delivered
(blob seal, archive, wallet, relock, `identity list`, the fake wallet). The orchestrator freezes H1 to H6
at G0 and both waves run one after the other. No step rests on the owner doing something by hand: the
end-to-end tests use our own fictitious wallet.

```mermaid
graph LR
    A["create --universal<br/>make-universal · adopt"] -->|"key"| K["&lt;uid&gt;.ukey<br/>(unchanged)"]
    A -->|"Host record"| I["&lt;uid&gt;.id.ukey<br/>index, hosts table"]
    K --> B["bck-up / wallet<br/>(delivered)"]
    I --> B
    B -->|"load --deploy"| D["genkey deploy"]
    D -->|"this host's keys"| S["~/.ssh/id_*"]
    D -->|"marked part, backup"| C["~/.ssh/config<br/>Host htb1-a1 …"]
    L["--level a1<br/>(an opaque label)"] -.-> A

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class I,D here;
```

---

## 1. What exists today (sshKeyGen 2.1.0)

- **The keys file** `<uid>.ukey` holds `{repo, role, private}` per key (C4). Another project rewrites it
  from that list, so nothing else may live in it.
- **Key names.** `key_name(platform, hostname, profile, server)` writes
  `id_ed25519[_<provider>|_<server>][_<host>][_<profile>]`; `--server htb1 --host laptop` gives
  `id_ed25519_htb1_laptop`. A deploy key puts the repository in the profile slot. The machine a key
  belongs to is only in its name.
- **The ssh config writer** is in `keygen.py`: `create` appends a `Host` block (`add_ssh_config`), one
  `Host <server>` per server; `use` changes one `IdentityFile` after a backup `config.bak`; an existing
  block is never changed silently. A config inside a git work tree is printed, never written; the address
  comes from the inventory or `--address`, never repeated in a message.
- **`export`** writes a key encrypted with the derived passphrase (600, public half 644) and never
  overwrites; **`load`** puts keys in the agent and writes nothing (S4).
- **`universal_add`** refuses a second key of the same name, not the same key under another name.
- **The blob seal and the archive** (2.0.0, 2.0.1): `KeyGen.blob_seal` and `blob_open`; `bck-up create`
  packs every sealed file of the store, `bck-up load` restores it; `genkey where`, `store_files` and the
  clean-up's sealed-copy check know the kinds `ukey`, `crypt` and `bak`. **A new `*.ukey` kind is not
  yet handled by the archive**: `archive.py` takes the part of a name before `.ukey` for the uid, so a
  `<uid>.id.ukey` would be taken for a file of another identity (§3.5).
- **Tests of the wallet** run against our own fake `tests/fakes/bw` (`tests/test_e2e_fake_bw.py`), and the
  relock scheduler is faked by a guard in `tests/conftest.py`: this plan's end-to-end gate uses them.

## 2. What must hold

- **The keys file is untouched**: same bytes, same purpose, same readers (C1–C6).
- **The index is sealed** under its own purpose `gk/index/v1`, with the blob seal. It never opens as a
  keys file, a crypt store or an archive, and they never open as it. Its records hold addresses, so it
  is sealed.
- **The index is never needed to open a key.** A keys file with no index, or an index naming a key the
  keys file lacks, still works: `deploy` reports what it could not do.
- **`<uid>.id.ukey` is a kind of its own** (`id`) for `store_files`, `where`, the archive, the wallet copy
  list, `identity list` and the clean-up's sealed-copy check: it ends in `.ukey` but is never taken for a
  keys file.
- **genkey writes only inside its marked part of `~/.ssh/config`** (`# >>> genkey >>>` …
  `# <<< genkey <<<`), after a backup `config.bak`. A `Host` of the same alias outside the marks is never
  changed: it is reported, and the `genkey use` command printed.
- **The rules of today hold**: a config inside a git work tree is printed, not written; no message
  repeats an address; a key file is never overwritten; secrets only through `getpass` or
  `--password-fd` (S6); **no printed line pairs an e-mail with a uid (S15)**. On a machine you do not own,
  use `load`: `deploy` writes keys to disk and says so before it does.
- **One key, one name.** A key whose fingerprint the UniversalKey already holds under another name is
  refused, naming that name. A file that already holds a key twice still opens (AdditionalSpecs §3).
- **Without `--level`, every name, block and message 1.0.0 writes is unchanged**, byte for byte (the one
  exception is D5: where a new block goes, which is the marked part). No `gk/…/v1` string, C1 salt or
  UniversalKey byte moves, and `keygen.py` imports none of the new modules.
- **No label vocabulary.** genkey never lists, orders or interprets a label; it checks its shape only.

## 3. The design

**3.1 The index file.** `~/.cgs/.ukey/<uid>.id.ukey`, sealed under `gk/index/v1`, holds JSON with a
format version and a `hosts` table, one record per key name:

```json
{"v": 1, "hosts": {"id_ed25519_htb1_laptop_a1": {"machine": "laptop", "alias": "htb1-a1",
  "hostname": "<address>", "port": 22, "user": "<login>", "kind": "server", "level": "a1"}}}
```

`kind` is `provider`, `server` or `deploy`. `machine` is the `--host` the key was made for, stored, not
parsed back from the name. `level` is the opaque label, empty for a key with none. A reader keeps the
tables and fields it does not know, so another plan can add its own later. There is **no profile field**.

**3.2 Recording (adopting).** `create --universal` and `make-universal` record the block they write or
find, in the same run, after the keys file is written. `genkey adopt --email E [--name NAME]` records the
blocks of keys already in the UniversalKey from this machine's `~/.ssh/config`: the block whose
`IdentityFile` names the key. A key with no such block is listed, not guessed. Blocks that `create`
appended outside the marks before this plan are left (D3). A key removed from the UniversalKey is removed
from the index and its block from the marked part (D4).

**3.3 Deploying.** `genkey deploy --email E [--password-fd N] [--host H] [--name NAME]… [--dry-run]`
opens the keys file and the index, and picks the keys whose record's `machine` is this host (D1: the
short host name, printed first), plus each `--name`. For each key it writes the key file as `export`
does, skipping one already there with the same public key, then writes its `Host` block into the marked
part, replacing genkey's own earlier block for the same alias. A key with no record gets its file and the
line `no record: run genkey adopt on a machine that has it` (D2). `--dry-run` prints the plan and writes
nothing. **`bck-up load --deploy`** (and `wallet pull --deploy`) runs `deploy` right after a load that
succeeded, with the same e-mail and password, so the master password is asked once.

**3.4 The label (wave 2).** `--level NAME` goes with `--server` only. `check_label` case-folds to lower
case and accepts 1 to 16 characters of `a-z` and `0-9`, nothing else. With it, the label is the last
required part before the profile slot: `id_ed25519_<server>_<host>_<label>[_<profile>]`, for example
`id_ed25519_htb1_laptop_a1`. A host or profile equal to the label is refused with `--server` (D10), so a
name has one reading. The key gets its own alias:

```
Host htb1-a1
    HostName htb1
    User <login>
    IdentityFile "~/.ssh/id_ed25519_htb1_laptop_a1"
    IdentitiesOnly yes
```

`config_host` returns `<server>-<label>`; the printed test is `ssh htb1-a1`; the registration message
names the label and the login whose `authorized_keys` takes the key. `User` is `--user` as today. **One
key per label isolates the labels only if each logs in as its own account**, or the server restricts
each key: card 04's step says so in one sentence; what an account is, is the server's. `--level` with
`--git-provider` or `--deploy-key`, a label of the wrong shape, or a host or profile equal to it, is
refused before any file is written.

**3.5 Modules.** `index.py` (`UkeyIndex`, `HostRecord`) and `sshconfig.py` (the marked-part reader and
writer) are new and import `keygen`; `deploy.py` holds `deploy`, `adopt` and `record`. `archive.py` learns
the `id` kind: the member name rule (`<uid>.id.ukey` carries the uid before `.id`), opening it with
`blob_open(INDEX_INFO)` for the identity that owns it, and the D4 rule of the archive (another identity's
index is packed only if an `--email` opens it). `store_files`, `where`, the wallet-copy list and
`identity list`'s `others` count the `id` kind apart from `ukey`. Later work may move the rest of the
config writer from `keygen.py` into `sshconfig.py`.

## 4. Lanes

### 4.1 The frozen interfaces (G0)

| # | Interface | Stub for the waiting lane |
|---|---|---|
| H1 | `INDEX_INFO = b"gk/index/v1"`, `INDEX_SUFFIX = ".id.ukey"`, `KeyGen.index_path() -> Path`; `UkeyIndex.open(kg, path=None) -> UkeyIndex`, `.hosts() -> dict[str, HostRecord]`, `.record(name, HostRecord)`, `.forget(name)`, `.save(kg, path=None)`; `HostRecord(machine, alias, hostname, port, user, kind, level="")` | L4: an in-memory index |
| H2 | `sshconfig.read_part(path) -> dict[str, str]`, `sshconfig.write_part(path, blocks: dict[str, str]) -> Path \| None` (None: printed, inside a work tree), `sshconfig.outside_part(path, alias) -> bool`; the marks | L4: a dict in place of the file |
| H3 | `deploy(kg, index, *, host, names, ssh_dir=None, dry_run=False) -> list[DeployLine]`, `adopt(kg, index, *, names, ssh_dir=None) -> list[DeployLine]`, `record(kg, index, name, block) -> None`; `DeployLine(status, name, alias="")` with `status` in `written`, `already there`, `kept`, `no record`, `recorded`, `no block` | L5 |
| H4 | `universal_add` raising `KeyGenError` on a held fingerprint, naming the other key: `the UniversalKey already holds this key as <name>: one key, one name` | L4, L5 |
| H5 | `check_label(label) -> str` (the opaque label); `key_name(…, level="")`; `KeyGen.ssh_key(…, level="")`; `level_host(server, level) -> str` (`<server>-<label>`); `ssh_config`, `config_host`, `add_ssh_config`, `registration_message` each with `level=""` (keyword); the refusals of 3.4 and their messages | L5 |
| H6 | The command lines and printed lines of §3 and §4.4 | L6 writes from the frozen text |

### 4.2 The lanes

Each lane is one worker in its own worktree and alone owns its files. No lane touches the version
files, the CHANGELOG heading, this ticket or the specs. `keygen.py` has one owner (L1), `cli.py` and
`__init__.py` one (L5). The existing `tests/test_sshkeygen.py` is touched by no lane, so 1.0.0's tests
prove the names without `--level` unchanged. Work for another project is not a lane.

| Lane | Holds | Owns, alone | Wave |
|---|---|---|---|
| **Orchestrator** (not a lane) | G0: freezes H1–H6 in AdditionalSpecs (a new §2.5), adds `index` to C3's purposes and `gk/index/v1` to §5, writes the rule on the index and deploy (numbered at G0, S15 applies to every printed line), updates the digest. G1, G2: quotes each lane, then the whole; one `bump-version` per release; CHANGELOG; records; archives | `AdditionalSpecs.md`, `digest.md`, `audit.md`, this ticket, version files, `CHANGELOG.md` | all |
| **L1 core** | W1: `INDEX_INFO`, `INDEX_SUFFIX`, `index_path`, the `id` kind in `store_files`, H4. W2: H5 in the logic: `check_label`, the name, the alias block, the message | `src/sshKeyGen/keygen.py`, new `tests/test_one_key_one_name.py`, new `tests/test_labels.py` | W1, W2 |
| **L2 index** | H1: open, seal, record, forget, keep unknown tables and fields; the archive and the clean-up learning the `id` kind (3.5) | new `src/sshKeyGen/index.py`, `src/sshKeyGen/archive.py`, `src/sshKeyGen/cleanup/files.py`, new `tests/test_index.py`, `tests/test_archive.py` | W1 |
| **L3 sshconfig** | H2: reading and rewriting the marked part, the backup, a same-alias `Host` outside it, printing inside a work tree | new `src/sshKeyGen/sshconfig.py`, new `tests/test_sshconfig.py` | W1 |
| **L4 deploy and adopt** | H3: `deploy`, `adopt`, `record` | new `src/sshKeyGen/deploy.py`, new `tests/test_deploy.py` | W1 |
| **L5 cli** | W1: `deploy`, `adopt`, recording in `create --universal` and `make-universal`, `--deploy` on the load, `where` and the wallet-copy list showing the `id` kind, help, exit codes. W2: `--level` on `create` (refusals before any write, the label passed through `_create` and `_config`) | `src/sshKeyGen/cli.py`, `src/sshKeyGen/__init__.py`, new `tests/test_cli_deploy.py`, new `tests/test_cli_levels.py`, new `tests/test_e2e_hostkeys.py` | W1, W2 |
| **L6 docs** | W1: setting up a new host from the wallet, `adopt` for older keys, what `deploy` writes and never touches (D6: a step in card 03). W2: a step *a key per label* in `TUTOS/04_servers.md` within the card's budget, `docs/ssh-git-guide.md` §SSH config, one use-case line in `README.md`; CHANGELOG prose | `TUTOS/`, `docs/`, `README.md` | W1, W2 |

L1, L5 and L6 keep the same worker across both waves (SendMessage).

### 4.3 Waves and gates

| Step | What | Gate |
|---|---|---|
| **G0** | Orchestrator | H1–H6 in AdditionalSpecs; the digest; `cgitsync status` errors=0 |
| **W1** | L1 (W1 part), L2, L3, L4, L5 (W1 part), L6 (W1 part) at once; L4 codes on the H1 and H2 stubs | per lane: lint and its tests |
| **G1** | The lead merges L1, L2, L3, L4, L5, L6 | lint, test, fixtures and `tests/vectors.toml` opening unchanged, `agentic --check`, `tree_integrity.py`; the end-to-end test of W1 (below); release 1 (§7) |
| **W2** | L1, L5, L6 (W2 parts) at once; L5 codes on H5 with its tests monkeypatching until L1 merges | per lane: lint, its tests |
| **G2** | The lead merges L1, L5, L6 | the whole suite; every command of card 04 parsed by `tests/test_tutorials.py`; README under 150 lines; the end-to-end test of W2 (below); release 2 (§7) |

**The end-to-end tests** are code, run by `pixi run test`: `tests/test_e2e_hostkeys.py` uses our own
fictitious wallet (`tests/fakes/bw`, plain and snap modes), temporary homes and a fake ssh folder, never a
real vault, a real timer or another server. W1: `adopt`, `bck-up create --to-wallet`, then in a second
temporary `HOME` standing for another host `bck-up load --from-wallet --deploy --host <host>`, then the
deployed `Host` blocks read back by `sshconfig.read_part` and, where `ssh` is installed, `ssh -G <alias>`
naming the key. W2: the same with a labelled key, two labels on one server.

### 4.4 The printed lines (H6)

`deploy`, to stdout, one line per key, then the aliases (a name, an alias and a status, never an
address, an e-mail or a uid):

```
deploy for host <host>: <n> key(s)
written <name>
already there <name>
kept <name>: Host <alias> exists outside genkey's part
no record <name>: run genkey adopt on a machine that has it
config: <n> block(s) in genkey's part of ~/.ssh/config (the old one is config.bak)
test: ssh <alias>
```

Before it writes, `deploy` prints on stderr `warning: deploy writes keys to this machine's disk; to keep
nothing on disk use genkey load`. `--dry-run` prefixes each status with `would` and writes nothing.
`adopt`: `recorded <name> (Host <alias>)` or `no block <name>`, then `adopt: <n> recorded`. `create
--server htb1 --host laptop --level a1` ends with the registration message and `test: ssh htb1-a1`.
Refusals (exit 1, before any write): `--level goes with --server only`; `the level must be 1 to 16 lower
case letters and digits`; `the host or profile <word> is the same word as the level: choose another`;
`the UniversalKey already holds this key as <name>: one key, one name`.

## 5. Decisions

None is open. D1 to D6, D10 and D11 are answered (above); D7, D8 and D9 of the earlier plan are void with
the opaque label (the `role` of a key is unchanged, `User` is `--user`, there is no token constant).

## 6. Acceptance

- In a temporary `HOME`: `create --universal` for a provider key and a server key records both.
  `bck-up create`, then `load --deploy` into a second `HOME` with another host name, writes only that
  host's keys, and the marked part holds their blocks; `ssh -G <alias>` names the key.
- A `Host` of the same alias outside the marks is left byte for byte, and reported. `deploy` run twice
  changes nothing the second time. A keys file with no index opens, `list` works, `deploy` reports
  `no record`. A key removed from the UniversalKey leaves the index and the marked part (D4).
- The index never opens as a keys file, crypt store or archive, and the reverse holds; it keeps a table
  and a field it does not know. The archive packs and restores `<uid>.id.ukey`, the wallet round trip
  keeps it, `identity list` does not list it as another identity's file.
- Adding a key whose fingerprint the UniversalKey holds under another name is refused, names the other
  key, and leaves the file's bytes unchanged.
- Wave 2: `genkey create --server htb1 --host laptop --level a1` writes `id_ed25519_htb1_laptop_a1`, the
  `Host htb1-a1` block in the marked part, and prints `ssh htb1-a1`; a second label gives a second key
  and alias, and `ssh -G htb1-<label>` names its own key only. Without `--level`, the name, the block
  and the message are 1.0.0's, byte for byte. Each refusal of 3.4 happens before any file or
  UniversalKey is written. A labelled key is recorded and deployed like any other.
- `tests/fixtures/` and `tests/vectors.toml` open unchanged. No address in any printed line; no e-mail
  beside a uid (S15); no secret in an argument, an environment value, a log line, an exception text or a
  file left behind.
- `pixi run lint`, `pixi run test` (with the end-to-end tests of §4.3), `cgitsync status` errors=0.

## 7. Releases

Two `MINOR`s, numbered by the orchestrator: G1 (the index, `deploy`, `adopt`, one key one name, `create`
writing into the marked part), G2 (the label). **Judgement:** D5 changes where a new block is appended,
not any option, command or file an older release wrote, and ssh reads the result the same; D11 refuses a
state (one key under two names) that the specs already call a defect and that older files may still
hold and open. Neither removes or renames a command, option or exported name, and no file written by an
older release becomes unreadable, so neither is a `MAJOR`; the CHANGELOG entry of G1 says both plainly. The
orchestrator quotes `MAJOR` instead, and says why, if the merged code turns out to break a file or a
command line that 2.1.0 accepted.

## 8. Out of scope

- Identities, signing keys, tokens, `doctor`, `push-key`: GitIdentities, which adds its tables to this
  index.
- Profiles, their setting and showing, their proof to a host: not sshKeyGen's here; the profile slot of a
  key name is unchanged.
- What a label means on a machine (accounts, groups, access rights, sudo) and any vocabulary of labels,
  roles or levels: other projects'. genkey checks the shape of a label and nothing else.
- Repository keys per role: another project makes them; genkey's deploy keys are unchanged.
- Any step that waits for a person to act by hand, any test on another server, any real vault or timer.

## 9. Progress

- **Wave 1 delivered, 2026-12-22, release 2.2.0:** the index `<uid>.id.ukey`, `deploy`, `adopt`, `--deploy` on the
  load, one key one name, new blocks in genkey's marked part; frozen in AdditionalSpecs §2.5 (H1 to H4, H6) with the
  rules S16 and S17. The judgements of the G1 review (frozen there): `deploy` refuses before its first write when the
  ssh folder sits in a git work tree; `adopt` keeps an existing record's machine; `deploy` and `adopt` change the index
  in memory and the caller saves it once; every command that writes a block goes through the marked part.
- **Wave 2 delivered, 2026-12-22, release 2.3.0:** the opaque label, `--level NAME` with its own key, alias and record per
  (server, label), the registration message and card 04 (H5). Frozen in AdditionalSpecs §2.5. Both waves are delivered:
  the ticket is archived as `archive/20261222_HostKeys_DevPlanTicket.md`.
