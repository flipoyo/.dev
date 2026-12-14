# GitCryptKeys — genkey keeps the git-crypt keys, unlocks and locks a repository, and reads a host's address from adminSys's inventory

*Created: 2026-12-14*

*Branch: HT-BETA*

*Landed: 2026-12-15, release 1.1.0; the owner check G2 passed the same day (D7)*

> **The request — 2026-12-14** (short ticket `git-crypt-keys`, from adminSys's roadmap
> TowardsHTBS, step 0, the proof of concept of early January 2027; now closed as
> `archive/.closedUserTicket/20261214_git-crypt-keys.md`): *the management of the git-crypt keys
> for ComplexGitSync is delegated to sshKeyGen. genkey stores each repository's symmetric key under
> the master password, and `crypt-init`, `crypt-add` and `crypt-unlock` make, take and use it. The
> twin's account on a host unlocks its repositories the same way; say what remains on the host
> after a session, and how to remove it. `genkey --server htb1` takes the host's address from
> adminSys's `secrets/hosts.toml`, so that `ssh htb1` reaches the host; the address never goes into
> a tracked file. ComplexGitSync never handles a key.*

> **Owner answers — 2026-12-14**, asked while writing this plan:
> - **The keys live in a file of their own**, `~/.cgs/.ukey/<uid>.crypt.ukey`, sealed under the
>   same master password with its own purpose. atCGS's file of ssh keys is not touched.
> - **Rank 1-1**: implemented first, before HostLevelKeys (1-2), which still comes before
>   GitIdentities (1-3). Its tutorial is `TUTOS/05`; HostLevelKeys' becomes `TUTOS/06`, and
>   GitIdentities' `TUTOS/07`. Both plans were changed in the same run.
> - **A command `genkey crypt-lock`** ends a session: it locks every repository unlocked under a
>   folder, and says what remains on the machine.
> - **From the inventory, genkey takes address, port and login.** `HostName`, `Port` and `User`
>   come from the host's entry; `--user` wins over its login. The file is named with
>   `--hosts-file`, never guessed. `--address` and `--port` do the same without the file.

## Abstract — read this first

**The one-line version.** `genkey crypt-init`, `crypt-add` and `crypt-unlock` keep each git-crypt
repository's key in a sealed file beside the UniversalKey, and hand it to git-crypt without leaving
a copy. `genkey crypt-lock` takes the key back out of every repository at the end of a session.
`genkey create --server htb1 --hosts-file secrets/hosts.toml` writes a `Host htb1` block that
really reaches the host.

**What this document is.** The request and the owner's answers (above), what exists today (§1),
the design (§2), the lanes, their frozen interfaces, the wave and its gates (§3), the decisions
for the owner (§4), acceptance (§5), the release (§6) and what is out of scope (§7).

**Why it exists.** adminSys's proof of concept must show a git-crypt repository working on a host.
Without a keeper, each key sits in a password manager and is copied by hand, and a copy left on a
host is the leak the owner wants to avoid. adminSys's HostInventory moves the host addresses into a
git-crypt repository, `secrets/`. Then genkey must unlock that repository before it can read the
address it needs for the `Host` block.

**Who it is for.** The owner, and the agents who implement it.

**What you need to do with it.** `implement GitCryptKeys`, first in the pile (owner, 2026-12-14).
Ask §4 first. The format of `secrets/hosts.toml` is adminSys's: the orchestrator checks at G0
whether adminSys has frozen it (its AdditionalSpecs §8.15, *The host inventory*).

```mermaid
graph LR
    R["git-crypt repository<br/>secrets/, HTBS data"] -->|"crypt-init, crypt-add<br/>git-crypt export-key -"| C["~/.cgs/.ukey/&lt;uid&gt;.crypt.ukey<br/>sealed, master password"]
    C -->|"crypt-unlock<br/>key on git-crypt's stdin"| U["repository unlocked<br/>key in .git/git-crypt/"]
    U -->|"crypt-lock<br/>end of session"| L["repository locked<br/>no key left"]
    U -->|"secrets/hosts.toml"| H["genkey create --server htb1<br/>--hosts-file …"]
    H --> B["Host htb1<br/>HostName, Port, User<br/>in ~/.ssh/config"]
    K["~/.cgs/.ukey/&lt;uid&gt;.ukey<br/>atCGS's ssh keys"] -. "untouched" .- C

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class C here;
```

---

## 1. What exists today (1.0.0)

- **The UniversalKey** (`~/.cgs/.ukey/<uid>.ukey`) holds a JSON list of `{repo, role, private}`,
  each `private` an OpenSSH key (C4). atCGS reads it as ssh keys and, on `reseal`, rewrites it from
  its keys alone. So anything else put in that list would break atCGS, or be erased by it.
  atCGS's `adopt`, given a folder, tries every `*.ukey` in it and skips one that does not open.
- **A server block.** `genkey create --server htb1 [--user L]` writes `Host htb1` with
  `HostName htb1`, `User` only with `--user`, and no `Port`. An existing `Host htb1` entry is never
  changed (`add_ssh_config`).
- **git-crypt** appears nowhere in genkey. On the owner's machine it is 0.8.0: `export-key -`
  writes the key to stdout; `unlock KEY_FILE` takes a file; whether `unlock -` reads stdin is not
  checked yet (D2). An unlocked repository keeps the key in clear in `.git/git-crypt/keys/default`
  until `git-crypt lock`, which refuses a work tree with uncommitted changes. A file still encrypted
  starts with the bytes `\0GITCRYPT\0`.
- **ComplexGitSync** reports a repository `locked` or `unlocked` and refuses to push anything in
  clear. It never handles a key, and nothing is asked of it.
- **adminSys's HostInventory** (its 1-2) puts `secrets/hosts.toml` in the secrets repository: one
  table per host, the name upper case (`HTB1`), with `address`, `port`, `login` and `family`. It
  writes no `Host` block: those stay genkey's. The exact format is frozen in its AdditionalSpecs
  §8.15, which does not exist yet.

## 2. The design

**2.1 The crypt store.** A second sealed file beside the UniversalKey:
`~/.cgs/.ukey/<uid>.crypt.ukey`, or `$ATCGS_UKEYS/<uid>.crypt.ukey`.

- **Its bytes** follow the UniversalKey's layout (magic `CGSG`, version 1, a 12-byte nonce,
  ChaCha20-Poly1305, the same five levels, grows and never shrinks). It is sealed under its own
  key, `HKDF(IDSEED, "gk/crypt/v1")`, so it never opens as a UniversalKey. atCGS's `adopt` skips
  it, and a test proves that `universal_open` refuses it.
- **Its payload** is `[{"name": "<OWNER/NAME>", "key": "<base64 of git-crypt's exported key>"}]`.
- **It uses the same master password**, so no new secret is asked.
- **S5 holds**: a 0700 folder, a 0600 file, an atomic write, one `.bak`, never inside a git work
  tree. A name the store already holds is refused (D4).
- **`universal_seal` and `universal_open` become one helper that takes the purpose.** The
  UniversalKey's bytes do not change: `tests/fixtures/` and `tests/vectors.toml` still open and
  verify. GitIdentities' index and token files (its D7) use the same helper later.

**2.2 A repository's name.** A key is stored under the `OWNER/NAME` that the path of the `origin`
remote gives, whatever the URL's form: `git@github-adminsys:<account>/adminSys.git`, an `https://`
URL, or a forge alias. So every clone, on every machine and through any alias, finds the same key.
`--name OWNER/NAME` overrides it. With no `origin` and no `--name`, the command is refused (D1).

**2.3 The commands.** Each takes a work tree, `.` by default. Each one that reads or writes the
store asks for the master password as every level 2 command does (`getpass` or `--password-fd`,
S6).

| Command | What it does |
|---|---|
| `genkey crypt-init [REPO]` | Refuses a repository git-crypt already set up. Runs `git-crypt init`, then `git-crypt export-key -` into memory, and stores the key. If the store refuses, it says so, says the key is only in `.git/git-crypt/` for now, and prints `genkey crypt-add` to retry |
| `genkey crypt-add [REPO]` | The repository must be unlocked. Exports its key into memory, as `crypt-init` does, and stores it |
| `genkey crypt-unlock [REPO]` | Takes the key from the store and runs `git-crypt unlock`, the key on its stdin (D2). A repository already unlocked is left as it is, and the command says so |
| `genkey crypt-lock [DIR]` | Asks no password. Finds every work tree under `DIR` that holds `.git/git-crypt/keys/`, and runs `git-crypt lock` in each. It skips one with uncommitted changes and names it (D8); it never passes `--force`. Then it prints what remains on this machine (2.4) |
| `genkey list` | Also lists the store's names, one per line, as `<name>\tgit-crypt` |

**The key is a secret** (S6). It goes into no argument, environment value, log line or exception
text, and into no file genkey leaves behind (S10, 2.5). `git-crypt`'s stderr is passed on
truncated, as `ssh-add`'s is today.

**2.4 On a host: what a session leaves.** adminSys makes the twin's `~/.cgs/.ukey`, empty and
0700. The owner copies both sealed files there, `<uid>.ukey` and `<uid>.crypt.ukey`. A session is
then `genkey load`, `genkey crypt-unlock` in each repository, the work, and `genkey crypt-lock ~`.

| What | During the session | After `crypt-lock` | To remove it |
|---|---|---|---|
| The two sealed files in `~/.cgs/.ukey/` | yes | yes: they hold if the master password is random (AdditionalSpecs §4) | `rm ~/.cgs/.ukey/<uid>.*`; the next session copies them again |
| The git-crypt key in `.git/git-crypt/keys/default` | yes, in clear | no | `genkey crypt-lock` |
| The decrypted files in each work tree | yes | no: encrypted again | `genkey crypt-lock` |
| A repository with uncommitted changes | yes | **yes**: named by `crypt-lock` | commit or discard, then `crypt-lock` again |
| The ssh keys in the agent | yes | until their lifetime ends | `ssh-add -D` |
| A temporary key file | never (D2) | never | — |

TUTOS/05 shows this table. The key in `.git/git-crypt/` for the length of a session is the cost of
git-crypt's symmetric mode; the GPG mode, asked for 2027 (`git-crypt-gpg`), removes it.

**2.5 A rule added: S10.** A git-crypt key leaves the crypt store only on `git-crypt`'s stdin, or,
if git-crypt cannot read stdin, in a 0600 file in a fresh 0700 directory, removed whatever happens
(D2). An unlocked repository holds the key until `genkey crypt-lock`, and a session on a host ends
with it. HTB1 is the owner's machine, so S4 is not at stake there. On a machine the owner does not
own, `crypt-unlock` warns, before it runs, that the key stays in `.git/git-crypt/` until
`crypt-lock`.

**2.6 A host's address.** `genkey create --server htb1 --hosts-file PATH` reads the entry named
`HTB1` (the name is matched in any case) and writes:

```
Host htb1
    HostName <address>
    Port <port>
    User <login>
    IdentityFile "~/.ssh/id_ed25519_htb1_<host>"
    IdentitiesOnly yes
```

- **The fields.** `Port` is written only when the entry, or `--port`, gives one. `User` comes from
  `--user` when it is given, otherwise from the entry's `login`. `family` is adminSys's, and genkey
  ignores it.
- **Without the file.** `--address A [--port P]` writes the same block. With `--hosts-file` as
  well, they are refused: one source only (D5).
- **What is refused, before any key is written:** a file that is missing; a file still encrypted
  (the message says `genkey crypt-unlock <its repository>` first); a name the file does not hold
  (the message lists the names, never an address); an address with a space, a quote or a leading
  `-`; a port outside 1–65535.
- **The address never goes into a tracked file.** If `~/.ssh/config` sits inside a git work tree
  (a dotfiles repository), genkey writes no block. It prints the block to paste by hand instead
  (D6).
- **An existing `Host htb1` block**, such as one 1.0.0 wrote with `HostName htb1`, is still never
  changed. genkey says so and prints the `HostName` and `Port` lines to set. The address goes to
  the terminal, never into a file.
- **Without the new options**, every block, name and message is 1.0.0's, byte for byte.

**2.7 The modules.** `keygen.py` keeps the store and the ssh config, so that atCGS can still
vendor it whole. Two new modules import it, never the reverse, as GitIdentities' D9 plans for
its own:

- `gitcrypt.py`, the class `GitCrypt`, runs git-crypt. It takes and returns bytes, and knows
  nothing of the store.
- `hosts.py` reads the inventory.

## 3. Lanes

### 3.1 The interfaces the orchestrator freezes at G0

The orchestrator writes these into AdditionalSpecs, then the digest's new lines:

- §1: the two modules;
- §2: the five commands and the three options, and the crypt store as a file written;
- §3: the crypt store's bytes, which atCGS never opens, and C3's purposes (D3);
- §4: S10;
- §5: `gk/crypt/v1` frozen.

| Interface | Frozen | Who needs it |
|---|---|---|
| **I1 — the store** | `CRYPT_INFO = b"gk/crypt/v1"`; `KeyGen.crypt_path()`, `crypt_names() -> list[str]`, `crypt_get(name) -> bytes` (`KeyGenError` if absent), `crypt_add(name, key: bytes) -> Path` (refuses a held name; S5); the payload of 2.1 | L1 writes it; L4 |
| **I2 — git-crypt** | `GitCryptError(KeyGenError)`; static methods of `GitCrypt`: `repo_name(work_tree) -> str`, `is_unlocked(work_tree) -> bool`, `is_encrypted(path) -> bool`, `init(work_tree) -> bytes`, `export(work_tree) -> bytes`, `unlock(work_tree, key: bytes) -> None`, `lock_all(directory) -> LockReport` (`locked`, `skipped` with the reason, `remaining` of 2.4) | L2 writes it; L3 (`is_encrypted`), L4 |
| **I3 — the inventory** | `HostEntry(name, address, port: int \| None, login: str)`; `read_host(path, server) -> HostEntry` and its refusals (2.6); the TOML format, from adminSys's §8.15 or, until it exists, the format proposed in §1 | L3 writes it; L4 |
| **I4 — the server block** | `ssh_config(…, address="", port=None)` and `add_ssh_config(…, address="", port=None)`, keyword arguments; the refusal of a config inside a work tree when an address is given (2.6) | L1 writes it; L4 |

### 3.2 The lanes

Each lane is one worker in its own worktree (AgentConduct §4.3) and alone owns its files. No lane
touches the version files, the CHANGELOG's version heading, this ticket or the specs.

| Lane | Holds | Owns | Waits for |
|---|---|---|---|
| **Orchestrator** (not a lane) | At G0: freezes I1–I4, adds S10 and the digest lines, checks adminSys's §8.15, makes git-crypt available to the tests and to CI (a pixi dependency if conda-forge has it, otherwise an install step in CI). Then: quotes each lane, then the whole; bumps; CHANGELOG; one record per lane; archives | specs, `pixi.toml` (dependencies only), `.github/workflows/ci.yml`, this ticket | §4 answered |
| **L1 store** | 2.1: the helper that seals under a purpose, the crypt store. 2.6: `address` and `port` in the server block, and the refusal of a tracked config | `src/sshKeyGen/keygen.py`, new `tests/test_crypt_store.py`, new `tests/test_server_address.py` | G0 |
| **L2 git-crypt** | First task: does git-crypt 0.8.0's `unlock -` read stdin? It writes the answer into D2. Then 2.2, 2.3's git-crypt side, `lock_all` and its report (2.4); tests on real temporary repositories | new `src/sshKeyGen/gitcrypt.py`, new `tests/test_gitcrypt.py` | G0 |
| **L3 inventory** | 2.6's reading side: parse, match the name, refuse; a fake inventory using documentation addresses (`192.0.2.x`), never a real one | new `src/sshKeyGen/hosts.py`, new `tests/test_hosts.py`, new `tests/fixtures/hosts.toml` | G0; codes on I2's `is_encrypted` with a stub until L2 merges |
| **L4 cli** | The commands of 2.3; `--name`; `--hosts-file`, `--address` and `--port` on `create`, with their refusals in `_parse` before any write; the warning of 2.5; `list`; `__all__` for every new name | `src/sshKeyGen/cli.py`, `src/sshKeyGen/__init__.py`, new `tests/test_cli_crypt.py` | G0; codes on I1–I4, its tests patching them until L1–L3 merge, then running for real |
| **L5 docs** | New `TUTOS/05_unlock_a_git_crypt_repository.md`: on your machine, then on a host, the table of 2.4, the end of a session. `TUTOS/README.md` (row and graph); `docs/ssh-git-guide.md` (a server block from an inventory, `Port`); one use-case line in `README.md`; CHANGELOG prose | `TUTOS/`, `docs/`, `README.md` | G0 (the command names); every command it shows is run at G1 |

**Why four code lanes.** The store and the server block are both in `keygen.py`, so L1 holds both.
git-crypt and the inventory are new modules, and `cli.py` and `__init__.py` are edited by one lane
only. Each lane writes its own test file, and `tests/test_sshkeygen.py` is not touched, so 1.0.0's
tests prove that nothing else changed.

### 3.3 The wave and its gates

| Step | What | Gate |
|---|---|---|
| **G0** | The orchestrator, after §4 is answered | I1–I4 and S10 in AdditionalSpecs; the digest lines; git-crypt runs in the test environment; adminSys's §8.15 read, or its absence noted; `cgitsync status` `errors=0` |
| **W1** | L1, L2, L3, L4 and L5 at once, each in its own worktree | per lane: lint, its tests; the orchestrator quotes each |
| **G1** | The lead merges L1, L2, L3, then L4 with its stubs taken out, then L5, into `HT-BETA` | the whole suite, with `tests/fixtures/` opening unchanged; every TUTOS/05 command run as written in a temporary `$HOME`, on temporary repositories; README under 150 lines; the orchestrator's quote of the whole; release (§6) |
| **G2** | The owner's check on the real machines (D7) | the *Done when* of §5 |

```mermaid
graph LR
    D["§4 decisions"] --> G0["G0 · orchestrator<br/>freeze I1–I4, S10"]
    G0 --> L1["L1 store<br/>keygen.py"]
    G0 --> L2["L2 git-crypt<br/>gitcrypt.py"]
    G0 --> L3["L3 inventory<br/>hosts.py"]
    G0 --> L4["L4 cli<br/>cli.py, stubs"]
    G0 --> L5["L5 docs<br/>TUTOS/05"]
    L1 --> G1["G1 · merge, quote<br/>release 1.1.0"]
    L2 --> G1
    L3 --> G1
    L4 --> G1
    L5 --> G1
    G1 --> G2["G2 · owner<br/>secrets/, HTBS, HTB1"]
    G2 --> N["then: implement HostLevelKeys"]

    classDef ready fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    classDef waiting fill:#E0E0E0,color:#222,stroke:#777,stroke-width:1px;
    class D ready;
    class G0,L1,L2,L3,L4,L5,G1,G2,N waiting;
```

*Blue: can start now. Grey: waits for what points to it. 2026-12-14.*

## 4. Decisions for the owner (asked before the first edit)

| # | Question | Proposed |
|---|---|---|
| D1 | A repository's name in the store: `OWNER/NAME` from the `origin` remote's path, `--name` overriding; or the folder's name | the remote's path: the same on every clone and machine; a folder's name is not |
| D2 | How the key reaches git-crypt: on stdin (`unlock -`), or in a temporary file as the short ticket says | stdin, if L2 finds that git-crypt 0.8.0 reads it. Otherwise a 0600 file in a fresh 0700 directory under `$XDG_RUNTIME_DIR` (memory, not disk) or the system temp folder, removed in a `finally` |
| D3 | C3 lists the HKDF purposes `passphrase` and `ssh`; `crypt` is added. A `MAJOR` of both projects, or a `MINOR` | `MINOR`: atCGS never derives or opens it. C3 is reworded to *the purposes include*, and atCGS is told by a dependency ticket, for its record only |
| D4 | A name the store already holds: refused, or replaced | refused. Changing a repository's key (a rotation) is a ticket of its own, later |
| D5 | `--address` or `--port` together with `--hosts-file`: refused, or the option wins | refused: one source per block |
| D6 | `~/.ssh/config` inside a git work tree, with an address to write: refuse the block and print it, or write it anyway | refuse and print it: the address never goes into a tracked file |
| D7 | When the ticket is archived: after the owner's check on the real machines (G2), or at G1 | after G2: the request is done only when HTB1 is reached and the repositories open there. The orchestrator's records are written at G1, and archiving waits for the owner's word |
| D8 | `crypt-lock` and a work tree with uncommitted changes: skip it and name it, or force the lock | skip and name: `--force` would throw away the changes |

## 5. Acceptance

- `genkey crypt-init` in a new repository makes a git-crypt key, and the store holds it under the
  repository's `OWNER/NAME`. A fresh clone of it, in another temporary `$HOME` that holds a copy of
  both sealed files, opens with `genkey crypt-unlock`: the files read in clear.
- `genkey crypt-add` stores the key of a repository unlocked by hand. A second `crypt-add` of the
  same name is refused, and the store's bytes do not change.
- `genkey crypt-lock DIR` locks every unlocked repository under `DIR`: no `.git/git-crypt/keys/`
  remains, and the files are encrypted again. A repository with uncommitted changes is named and
  left as it is. The report lists what remains (2.4).
- The key appears in no argv, environment, log, exception text or file left behind. The S6 test
  reads `/proc` on Linux while `crypt-unlock` runs.
- `universal_open` refuses the crypt store. `tests/fixtures/` and `tests/vectors.toml` open and
  verify unchanged, and no `gk/…/v1` string, C1 salt or UniversalKey byte moved (AdditionalSpecs
  §5).
- `genkey create --server htb1 --hosts-file tests/fixtures/hosts.toml` writes the block of 2.6.
  Each refusal of 2.6 happens before any key, file or store is written. Without the new options,
  the key name, the block and the message are 1.0.0's, byte for byte (tested).
- TUTOS/05 exists, every command in it runs as written, and TUTOS/README points to it.
- `pixi run lint`, `pixi run test`, `cgitsync status` with `errors=0`.

**Done when** (G2, the owner, from the short ticket):

- the secrets repository and HTBS's sensitive-data repository are each unlocked by
  `genkey crypt-unlock` on the owner's machine, and HTBS's repository also on HTB1, as the twin's
  account;
- `ssh htb1` reaches HTB1 from a block genkey wrote with the address from `secrets/hosts.toml`;
- `genkey crypt-lock` on HTB1 leaves only what 2.4 says.

## 6. Release

`MINOR`: 1.0.0 → **1.1.0**. Five commands, three options, a file and a security rule are added.
Nothing is removed, and no file or block that 1.0.0 writes changes. The orchestrator quotes
`MAJOR` instead, and says why, if D3 is answered `MAJOR` or if the helper of 2.1 changes a byte of
the UniversalKey.

## 7. Out of scope

- The GPG mode, which leaves no key on a host: `git-crypt-gpg`, asked for 2027.
- Several keys per repository (`git-crypt -k KEYNAME`): only the default key is kept.
- Changing a repository's key (rotation), and removing a key from the store.
- The inventory's content and format, the twin's account and its `~/.cgs/.ukey`: adminSys's
  (HostInventory, HostTakeover).
- `locked` and `unlocked` in ComplexGitSync: it has them already, and never handles a key.
- Writing a `Host` block on `genkey export` of a server key: unchanged from 1.0.0.
