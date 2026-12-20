# UkeyHostDeploy — the UniversalKey remembers each key's Host block, and genkey deploy rebuilds a host's keys and ~/.ssh/config from it

*Created: 2026-12-18*

*Branch: HT-BETA*

> **Dropped — 2026-12-20, owner's decision.** Merged, never built, into `HT-BETA_1-2_DEV4_HostKeys` with HostLevelKeys, when the pile was regrouped around DEV4's tickets. The index file, `deploy`, `adopt` and the marked part of `~/.ssh/config` carry over as that plan's first wave; `wallet pull --deploy` becomes `bck-up load --deploy`.

> **The request — 2026-12-18** (said in the session while revising WalletArchive; closed as
> `archive/.closedUserTicket/20261218_ukey-ssh-config-deploy.md`): *.ukey must interact with
> config when adopting or deploying new keys. So we must add commands to push pull for
> deployment on host.*

> **Owner answers — 2026-12-18**, asked while writing this plan:
> - **The Host records go in the sealed index file `<uid>.id.ukey`**, which GitIdentities planned
>   (its D7, D8) and which this plan creates first, with a `hosts` table. GitIdentities later adds
>   its identities to the same file; it was revised in this run.
> - **Commands: `genkey deploy`, `genkey adopt`, and `wallet pull --deploy`.** Adopting a key
>   (`make-universal`, `create --universal`) records its Host block; `deploy` writes keys to
>   `~/.ssh` and their blocks into a part of `~/.ssh/config` marked as genkey's, after a backup.
> - **deploy writes the keys of this host only**, plus any named with `--name`: a laptop does not
>   receive a server's keys.
> - **Two plans.** WalletArchive (1-1) ships the wallet fix first; this plan is rank 1-2, before
>   HostLevelKeys (now 1-3) and GitIdentities (now 1-4).

## Abstract — read this first

**The one-line version.** When a key enters the UniversalKey, genkey also seals its `Host` block
(alias, address, port, login, which machine it belongs to) in the index file. On another machine,
`genkey deploy --email E` writes that machine's keys to `~/.ssh` and their blocks into genkey's
marked part of `~/.ssh/config`. `genkey wallet pull --deploy` does both steps in one command.

**What this document is.** The request and answers (above), what exists today (§1), what must
hold (§2), the design (§3), the lanes, interfaces, wave and gates (§4), the decisions for the owner
(§5), acceptance (§6) and what is out of scope (§7).

**Why it exists.** Today the UniversalKey holds the private keys and nothing else. On a new
machine `export` writes a key file, but the `Host` block that makes ssh use it must be rebuilt by
hand, and the address it needs lives only on the old machine. With the wallet (WalletArchive),
the sealed files travel; this plan makes them enough to set up a host.

**Who it is for.** The lead and the orchestrator of `implement UkeyHostDeploy`, and the owner.

**What you need to do with it.** Implement WalletArchive first. Then answer §5 when
`implement UkeyHostDeploy` starts.

```mermaid
graph LR
    A["create --universal<br/>make-universal · adopt"] -->|"key"| K["&lt;uid&gt;.ukey<br/>(atCGS, unchanged)"]
    A -->|"Host record"| I["&lt;uid&gt;.id.ukey<br/>index, hosts table"]
    K --> W["wallet push / pull<br/>(WalletArchive)"]
    I --> W
    W -->|"--deploy"| D["genkey deploy"]
    D -->|"this host's keys"| S["~/.ssh/id_*"]
    D -->|"marked block, backup"| C["~/.ssh/config"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class I here;
```

---

## 1. What exists today (1.4.0, then WalletArchive)

- **The keys file** `<uid>.ukey` holds `{repo, role, private}` per key. atCGS rewrites it from that
  list, so nothing else may live in it (GitIdentities D8).
- **The ssh config writer** is in `keygen.py`: `create` appends a `Host` block (`add_ssh_config`),
  `use` changes one `IdentityFile` after a backup `config.bak`, and an existing block is never
  changed silently. A config inside a git work tree is printed, never written, and the address
  comes from adminSys's inventory or `--address`, never repeated in a message.
- **`export`** writes a key encrypted with the derived passphrase (600, public half 644), and
  never overwrites. **`load`** puts keys in the agent and writes nothing (S4).
- **The machine a key belongs to** is only in its name (`id_ed25519_<server|provider>_<host>…`).
- **WalletArchive** (1-1) packs every sealed file of the store into one archive. The index file
  this plan adds is packed by the same rule, with no change to the wallet.

## 2. What must hold

- **The keys file is untouched**: same bytes, same purpose, atCGS reads it as before (C1–C6).
- **The index file is sealed** under its own purpose `gk/index/v1`, with the variable-size helper
  WalletArchive adds. It never opens as a keys file, a crypt store or a wallet archive, and they
  never open as it. Its records hold addresses, so it is sealed even though GitIdentities calls
  its content public data.
- **The index is never needed to open a key.** A keys file with no index, or an index naming a key
  the keys file lacks, still works: `deploy` reports what it could not do.
- **`<uid>.id.ukey` is a kind of its own** for `store_files`, `where`, the wallet and the
  clean-up's sealed-copy check: it ends in `.ukey` but is never taken for a keys file.
- **`deploy` writes only inside genkey's marked part of `~/.ssh/config`** (`# >>> genkey >>>` …
  `# <<< genkey <<<`, GitIdentities D5), after a backup `config.bak`. A `Host` of the same alias
  outside the marks is never changed: it is reported, and the `genkey use` command printed.
- **The rules of today hold for deploy**: a config inside a git work tree is printed, not
  written; no message repeats an address; a key file is never overwritten; secrets only through
  `getpass` or `--password-fd` (S6). On a machine you do not own, use `load`: `deploy` writes keys
  to disk, and says so before it does.
- **`keygen.py` still imports none of the new modules**, so atCGS can vendor it whole.

## 3. The design

**3.1 The index file.** `~/.cgs/.ukey/<uid>.id.ukey`, sealed under `gk/index/v1`, holding JSON
with a format version and a `hosts` table, one record per key name:

```json
{"v": 1, "hosts": {"id_ed25519_htb1_laptop": {"machine": "laptop", "alias": "htb1",
  "hostname": "<address>", "port": 22, "user": "<login>", "kind": "server"}}}
```

`kind` is `provider`, `server` or `deploy`. `machine` is the `--host` the key was made for, stored
rather than parsed back from the name. GitIdentities adds its own tables (`identities`,
`fingerprints`) to the same file, under the same version rule: a reader keeps tables it does not
know.

**3.2 Recording (adopting).** `create --universal` and `make-universal` record the block they write
or find, in the same run, after the keys file is written. `genkey adopt --email E [--name NAME]`
records the blocks of keys already in the UniversalKey, from this machine's `~/.ssh/config`: the
block whose `IdentityFile` names the key. A key with no such block is listed, not guessed.

**3.3 Deploying.** `genkey deploy --email E [--password-fd N] [--host H] [--name NAME]…
[--dry-run]`: opens the keys file and the index, and picks the keys whose record's `machine` is
this host (D1), plus each `--name`. For each key it:

1. writes the key file as `export` does, skipping one already there with the same public key;
2. writes its `Host` block into the marked part, replacing genkey's own earlier block for the
   same alias.

It then prints one line per key (`written`, `already there`, `kept: Host X exists outside
genkey's part`, `no record: run genkey adopt on a machine that has it`) and the ssh test command
of each alias. `--dry-run` prints the plan and writes nothing.

**3.4 `wallet pull --deploy`** runs `deploy` right after a pull that succeeded, with the same
e-mail and password, so the master password is asked once.

**3.5 Modules.** `index.py` (class `UkeyIndex`, `HostRecord`) and `sshconfig.py` (the marked-part
reader and writer) are new, and both import `keygen`. `deploy.py` holds `deploy` and `adopt`.
GitIdentities' D9 later moves the rest of the config writer from `keygen.py` into `sshconfig.py`.

## 4. Lanes

### 4.1 The lanes

| Lane | Holds | Owns, alone |
|---|---|---|
| **Orchestrator** (not a lane) | G0: freezes UH1–UH4 in AdditionalSpecs (a new §2.5), adds `index` to C3's purposes and `gk/index/v1` to §5, writes rule S13 (the index and deploy), updates the digest. G1: quotes each lane, then the whole; one `bump-version`; CHANGELOG; records | `AdditionalSpecs.md`, `digest.md`, `audit.md`, this ticket, version files, `CHANGELOG.md` |
| **L1 index** | `INDEX_INFO`, the `id` kind in `store_files`, `UkeyIndex` (open, seal, add, remove, keep unknown tables), the clean-up recognising an `.id.ukey` copy | `src/sshKeyGen/keygen.py` (the constant and the kind only), new `src/sshKeyGen/index.py`, `src/sshKeyGen/cleanup/files.py`, new `tests/test_index.py` |
| **L2 sshconfig** | reading and rewriting the marked part, the backup, finding a same-alias `Host` outside it, printing instead of writing inside a work tree | new `src/sshKeyGen/sshconfig.py`, new `tests/test_sshconfig.py` |
| **L3 deploy and adopt** | `deploy`, `adopt`, recording in `create --universal` and `make-universal`, `wallet pull --deploy`, help text, exit codes | new `src/sshKeyGen/deploy.py`, `src/sshKeyGen/cli.py`, `src/sshKeyGen/__init__.py`, new `tests/test_deploy.py`, `tests/test_cli_deploy.py` |
| **L4 docs** | the setup of a new host from the wallet, adopt for keys made before, what `deploy` writes and what it never touches | `TUTOS/03_wallet.md` or a new card (D6), `README.md`, `docs/` |

### 4.2 The frozen interfaces (G0)

| # | Interface | Stub for the waiting lane |
|---|---|---|
| UH1 | `UkeyIndex.open(kg, path=None) -> UkeyIndex`, `.hosts() -> dict[str, HostRecord]`, `.record(name, HostRecord)`, `.forget(name)`, `.save(kg, path=None)`; `HostRecord(machine, alias, hostname, port, user, kind)`; `INDEX_INFO = b"gk/index/v1"` | L3: an in-memory index |
| UH2 | `sshconfig.read_part(path) -> dict[str, str]`, `sshconfig.write_part(path, blocks: dict[str, str]) -> Path \| None` (None: printed, inside a work tree), `sshconfig.outside_part(path, alias) -> bool` | L3: a dict in place of the file |
| UH3 | `deploy(kg, index, *, host, names, ssh_dir=None, dry_run=False) -> list[DeployLine]`, `adopt(kg, index, *, names, ssh_dir=None) -> list[DeployLine]` | L4 writes from the frozen text |
| UH4 | The command lines of §3, the marks, the printed line words | — |

### 4.3 Waves and gates

- **Before G0**: WalletArchive has landed, since it provides the variable-size seal and packs any
  sealed kind.
- **G0**: UH1–UH4 frozen, the spec changes in place, and the owner's answers to §5 in.
- **Wave 1**: L1, L2, L3 and L4 at once. L3 codes on the UH1 and UH2 stubs.
- **G1**: the orchestrator passes each lane, then the whole: lint, test, `cgitsync status` with
  `errors=0`, `agentic --check`, `tree_integrity.py`. One release.
- **G2 (the owner's)**: on this machine, `genkey adopt`, then `wallet push`. In a fresh `HOME`,
  `wallet pull --deploy --host <host>`, then `ssh -T` through each deployed alias.

## 5. Decisions for the owner (asked before the first edit)

| # | Question | Recommendation |
|---|---|---|
| D1 | What *this host* is for `deploy`: `--host` required, or the machine's short host name by default | The short host name by default, printed first, `--host` to override |
| D2 | A key with no record (made before this plan, never adopted): write the key file only, or skip it | Write the key file and say `no record: run genkey adopt on a machine that has it` |
| D3 | Blocks that `create` already appended outside the marks on this machine: leave them, or have `adopt` move them into genkey's part (after the backup) | Leave them: `adopt` records only, and a later `doctor` (GitIdentities) reports duplicates |
| D4 | Whether a key removed from the UniversalKey is removed from the index too, and whether `deploy` then removes its block from the marked part | Yes to both, inside the marks only |
| D5 | The name of the recording command: `adopt` or `record` | `adopt`, your word |
| D6 | The tutorial: a new step in card 03 (wallet), or a card of its own for setting up a new host | A step in card 03: pull, then deploy, is one story |

## 6. Acceptance

- In a temporary `HOME`: `create --universal` for a provider key and a server key records both.
  `wallet push`, then `pull --deploy` into a second `HOME` with another host name, writes only
  that host's keys, and the marked part holds their blocks. `ssh -G <alias>` names the key.
- A `Host` of the same alias outside the marks is left byte for byte, and reported.
- `deploy` run twice changes nothing the second time.
- A keys file with no index opens, `list` works, and `deploy` reports `no record`.
- The index never opens as a keys file, crypt store or wallet archive, and the reverse holds.
  atCGS's fixtures in `tests/fixtures/` still open.
- No address in any printed line; no secret in an argument, an environment value, a log line,
  an exception text or a file left behind.
- G2 passed by the owner.

## 7. Out of scope

- Identities, signing keys, tokens and `doctor`: GitIdentities, which adds its tables to this
  index.
- Machine-level aliases (`Host <server>-<level>`): HostLevelKeys, whose `create --universal`
  records its blocks through this plan's recording.
- Moving the rest of the config writer out of `keygen.py`: GitIdentities D9.
- Registering a public key on a forge or a server (`push-key`): GitIdentities.
