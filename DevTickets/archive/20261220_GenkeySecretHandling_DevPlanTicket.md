# GenkeySecretHandling — adopt a git-crypt key from the wallet with no file, no clipboard, relock by default, one sealed backup archive, and a help to find one's way between identities

*Created: 2026-12-20*

*Branch: HT-BETA*

> **Dropped — 2026-12-20, owner's decision.** Rewritten the same day as `HT-BETA_1-1_DEV4_GenkeySecretHandling`, rank 1-1, when the pile was regrouped around DEV4's tickets. WalletArchive, which this version waited for, is now its first wave; the backup archive is the wallet archive, of the whole store (owner); the identity help is `genkey identity list`, the first command of GitIdentities' family (owner).

> **The request — 2026-12-16** (short ticket `genkey-secret-handling`, from adminSys, roadmap
> TowardsHTBS step 1, received by transfer on 2026-12-20; closed as
> `archive/.closedUserTicket/20261220_genkey-secret-handling.md`, whose text is the request in full).
> In short, in the owner's words: the key file of a repository must not rest on a disk and adopting
> it must leave no trace (point 1); the master password must not go through the clipboard (point 2);
> a repository is unlocked only when needed and relocked by default, `--remain` being the one way to
> stay open, 5 minutes alone or `--remain <minutes>` (point 3); `genkey bck-up create` and `load`
> make and restore one sealed archive `<pseudo>.ukey` of the whole `~/.cgs/.ukey` (point 5); a help
> to move between identities (point 6). Point 4 was moved out and is delivered
> (`genkey local-memory-clean-up`, 1.3.0 and 1.3.1).

## Abstract — read this first

**The one-line version.** Four changes to how genkey handles secrets: the git-crypt key and the
master password come from the wallet through a pipe and never touch a disk or the clipboard;
`crypt-unlock` closes itself, and `genkey crypt-run` opens, runs a command and closes; `genkey
bck-up create` and `load` seal and restore the whole store as one archive; `genkey identities`
says which e-mail holds which key and which crypt store.

**What this document is.** The request (above), what exists today (§1), the design (§2), the
lanes, interfaces, waves and gates (§3), the decisions for the owner (§4), acceptance (§5) and
what is out of scope (§6).

**Why it exists.** The owner adopted the key of `adminSys-secrets` by hand: the key file went to
`~/safe`, the master password through the clipboard, the repository stayed open. Nothing here
blocks adminSys's `Molo1Takeover`, but `asys hosts list` and `asys hosts env` need `secrets/`
open for a moment and want the wrapping command of point 3.

**Who it is for.** The lead and the orchestrator of `implement GenkeySecretHandling`, DEV4 in the
roadmap TowardsHTBS (step 1, priority 1), and the owner.

**What you need to do with it.** Status in the roadmap: `ready`, nothing to wait for. In
sshKeyGen's own order it comes after WalletArchive (1-1) and UkeyHostDeploy (1-2), because points 1
and 5 extend `wallet.py`, which WalletArchive rewrites (D1). What is free to start now: points 3
and 6, which touch no wallet file. Answer §4 when `implement GenkeySecretHandling` starts.

```mermaid
graph LR
    W["wallet tool bw<br/>key, password, archive"] -->|"pipe or fd, never a file"| A["adopt: crypt-add<br/>--from-wallet"]
    A --> S["crypt store<br/>uid.crypt.ukey"]
    S -->|"crypt-run: unlock, command, relock"| R["repository<br/>open for minutes"]
    S --> B["bck-up create<br/>one sealed archive"]
    B -->|"load, on a new machine"| S
    S --> I["identities<br/>which e-mail holds what"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class A,R,B,I here;
```

---

## 1. What exists today (sshKeyGen 1.4.0)

- `gitcrypt.py` (254 lines): `crypt-init`, `crypt-add`, `crypt-unlock`, `crypt-lock`. Unlock leaves
  the key in `.git/git-crypt/keys/default` until `crypt-lock`.
- `wallet.py` (200 lines): `BitwardenAdapter`, `push_sealed`, `pull_sealed`; secrets read with
  getpass or `--password-fd`. WalletArchive (1-1) rewrites it into one archive.
- `cli.py` (943 lines): every command, `--password-fd N`, `where`, `list`, `use`.
- `cleanup/`: `local-memory-clean-up`, which points 3 and 5 call.

## 2. The design

1. **Key from the wallet, no file.** `genkey crypt-add --from-wallet NAME` reads the key through
   the wallet tool's pipe into a `bytearray`, hands it to `git-crypt` through a pipe or a file
   descriptor, seals it in the crypt store, then overwrites the buffer. A path is accepted only on
   a `tmpfs`, and the command refuses a path on another filesystem. `docs` says plainly what Python
   cannot guarantee (`str` copies, swap) and what the host must do (encrypted swap).
2. **Master password, no clipboard.** `--from-wallet` also reads the password through
   `--password-fd`. `docs` tells a person who has no wallet class yet to type it or use the
   wallet's auto-type, never a clipboard manager. Getpass already writes nothing.
3. **Relock by default.** `crypt-unlock` relocks after 5 minutes; `--remain` alone means the
   default and `--remain <minutes>` the duration; `crypt-run REPO -- COMMAND` unlocks, runs,
   relocks as the command ends, whatever its exit. The relock is a `systemd-run --user` timer when
   present, else a detached helper; a repository with uncommitted changes is named and not locked
   (the rule of `crypt-lock` stays).
4. **Backup archive.** `genkey bck-up create [--pseudo P] [--out PATH]` packs every `<uid>.ukey` and
   `<uid>.crypt.ukey` of `~/.cgs/.ukey` (never a `.bak`) into one archive sealed as the store is
   (Argon2id, ChaCha20-Poly1305, its own HKDF purpose). It writes mode `0600`, never in a git folder,
   prints the files and the archive SHA-256. `bck-up load` opens it, refuses a changed archive
   before writing, writes each file `0600` by temporary file and rename, keeps a differing file as
   `.bak` or stops without `--force`. `--to-wallet` and `--from-wallet` use a pipe and write no file.
5. **Identity help.** `genkey identities` lists, for each identity the given e-mails and passwords
   open: e-mail, `uid`, keys (name, forge or host, date), crypt store and repositories; and for a
   `<uid>.ukey` nobody given opens, "belongs to another identity". It stores no index e-mail to
   `uid` in clear.

## 3. Lanes

### 3.1 The interfaces the orchestrator freezes at G0

| Interface | Frozen | Who needs it |
|---|---|---|
| **I1 — secret source** | `read_secret(source) -> bytearray`: `source` is `fd N`, `getpass` or a wallet name; the caller wipes the buffer | L1, L3, L4 |
| **I2 — seal helper** | the existing sealing helper of GitCryptKeys with a new `purpose` string for the archive; no existing `gk/...` string, salt or UniversalKey byte moves | L3 |
| **I3 — relock result** | `unlock(repo, remain_minutes) -> LockReport` and `run(repo, argv) -> int` | L2, L5 |

### 3.2 The lanes

Each lane is one worker in its own worktree and alone owns its files. No lane touches the version
files, the CHANGELOG heading, this ticket or the specs. `cli.py` has one owner (L5), because L1 to
L4 would each add commands to it.

| Lane | Holds | Owns | Waits for |
|---|---|---|---|
| **Orchestrator** (not a lane) | G0: freezes I1 to I3 in AdditionalSpecs and the digest; quotes each lane, then the whole; bumps; CHANGELOG; one record per lane; archives | specs, this ticket | §4 answered; WalletArchive archived (L1, L3 wallet part) |
| **L1 adopt** | points 1 and 2: `read_secret`, adopt from the wallet with no file | `src/sshKeyGen/wallet.py`, new `src/sshKeyGen/secret.py`, new `tests/test_wallet_adopt.py` | G0, WalletArchive |
| **L2 relock** | point 3: `--remain`, the timer, `crypt-run` | `src/sshKeyGen/gitcrypt.py`, new `tests/test_crypt_relock.py` | G0 |
| **L3 backup** | point 5: `bck-up create` and `load` | new `src/sshKeyGen/backup.py`, new `tests/test_backup.py` | G0, WalletArchive (pipe use) |
| **L4 identities** | point 6: `identities` | new `src/sshKeyGen/identities.py`, new `tests/test_identities.py` | G0 |
| **L5 cli** | the commands and options of L1 to L4, help text, refusals before any write | `src/sshKeyGen/cli.py`, new `tests/test_cli_secrets.py` | G0; stubs on I1 to I3 until the lanes merge |
| **L6 docs** | what is and is not guaranteed; the wallet card step; the card *Your wallet copy* shortened by `bck-up` | `TUTOS/`, `docs/`, `README.md`, CHANGELOG prose | G0; every command run at G1 |

### 3.3 Waves and gates

| Step | What | Gate |
|---|---|---|
| **G0** | Orchestrator, after §4 | I1 to I3 in AdditionalSpecs; `cgitsync status` errors=0 |
| **W1** | L2, L4, L5, L6 at once (no wallet file touched) | per lane: lint and its tests |
| **W2** | L1, L3 after WalletArchive is archived | the same, plus a real `bw` check by the owner |
| **G1** | The lead merges L2, L4, L1, L3, L5, L6 into `HT-BETA` | whole suite, fixtures and `tests/vectors.toml` open unchanged; tutorials test; release |

## 4. Decisions for the owner (asked before the first edit)

| # | Question | Proposed |
|---|---|---|
| D1 | Order against WalletArchive and UkeyHostDeploy | after both: they rewrite `wallet.py`; W1 can start earlier |
| D2 | Archive name outside `~/.cgs/.ukey`: `<pseudo>.ukey` as the owner said, or `<pseudo>.bck.ukey` everywhere | `<pseudo>.bck.ukey`, so `genkey where` can never take it for a UniversalKey |
| D3 | Where the pseudo is kept | in the archive; `load` needs none |
| D4 | `bck-up create` when the master password does not open a file it would hold | refuse, so a copy never holds files nobody can open |
| D5 | The relock mechanism | `systemd-run --user` timer, detached helper where absent |
| D6 | A second `--remain` on a timer already running | replaces the timer, prints the new end time |
| D7 | Name of the identity help | `genkey identities` |
| D8 | Whether `host-memory-clean-up` removes a leftover archive once the user says it is in the wallet | yes, as a flag of `local-memory-clean-up`, a patch after this plan |
| D9 | Release number | MINOR, the next after UkeyHostDeploy and HostLevelKeys; the orchestrator numbers it at G1 |

## 5. Acceptance

- A repository key goes from the wallet into the crypt store with no file made by the owner; a test
  proves no file appears in the home or temp folders.
- The master password is read from an fd or getpass in every new command; none from the clipboard.
- `crypt-unlock` relocks after 5 minutes by default; `--remain` is the one way to stay open.
- `bck-up create` then `load` on an empty home restores every sealed file, byte for byte.
- `genkey identities` answers in one command which identity holds which key and which crypt store.
- `docs` states what is guaranteed and what is not; `pixi run lint`, `pixi run test`, `cgitsync status`
  errors=0.

## 6. Out of scope

- git-crypt in GPG mode and the `id` class (`git-crypt-gpg`, priority 2, same OSp).
- adminSys's `asys hosts` commands (they call `crypt-run`).
- Any change of the UniversalKey bytes, which are atCGS's.
