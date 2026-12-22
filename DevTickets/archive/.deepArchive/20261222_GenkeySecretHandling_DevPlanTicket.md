# GenkeySecretHandling — one sealed archive of the whole store, to a file or to the wallet (a snap bw included); a git-crypt key and the master password from the wallet with no file and no clipboard; a repository relocked by default; and genkey identity list

*Created: 2026-12-20*

*Branch: HT-BETA*

> **The requests.** This plan answers two of them, both closed:
> - **`genkey-secret-handling`** (2026-12-16, from adminSys, roadmap TowardsHTBS step 1, received by
>   transfer on 2026-12-20; `archive/.closedUserTicket/20261220_genkey-secret-handling.md` holds it in
>   full). In the owner's words: the key file of a repository must not rest on a disk, and adopting it
>   must leave no trace (point 1); the master password must not go through the clipboard (point 2); a
>   repository is unlocked only when needed and relocked by default, `--remain` being the one way to
>   stay open, 5 minutes alone or `--remain <minutes>` (point 3); `genkey bck-up create` and `load`
>   make and restore one sealed archive of the whole `~/.cgs/.ukey` (point 5); a help to move between
>   identities (point 6). Point 4 was moved out and is delivered (`genkey local-memory-clean-up`,
>   1.3.0 and 1.3.1).
> - **`wallet-push-failed`** (2026-12-18, `archive/.closedUserTicket/20261218_wallet-push-failed.md`):
>   the first real `genkey wallet push` failed with `bw failed: Cannot find file at
>   /tmp/genkey-wallet-…/<uid>.crypt.ukey`. *It should tar.zip all ssh keys and git-crypt, and then
>   transfer to bw.*

> **Owner answers.**
> - **2026-12-18, for WalletArchive** (now merged here): the archive holds the sealed files only
>   (`<uid>.ukey`, `<uid>.crypt.ukey`, and any sealed kind added later), never a plain key from
>   `~/.ssh` nor `~/.ssh/config`; it is sealed again under the master password, so creating it asks
>   the password; a `bw` installed as a snap is supported, not refused; the wallet holds nothing from
>   genkey yet, since the failed push wrote nothing. Setting up a host after a load is
>   `HT-BETA_1-2_DEV4_HostKeys`'s (`--deploy`).
> - **2026-12-20, the pile regrouped around DEV4's tickets:** WalletArchive (was 1-1) is merged into
>   this plan as its first wave, and this plan, which was rank 1-5, takes rank 1-1. **One archive of
>   the whole store, in one format**: `wallet push` is `bck-up create --to-wallet` and `wallet pull` is
>   `bck-up load --from-wallet`. **The identity help is `genkey identity list`**, the first command of
>   the identity family that GitIdentities completes later. The superseded plans are
>   `archive/20261220_WalletArchive_DevPlanTicket.md` and
>   `archive/20261220_GenkeySecretHandling_DevPlanTicket.md`.

## Abstract — read this first

**The one-line version.** genkey seals the whole store into one archive, writes it to a file or hands
it to the wallet's tool (the official `bw` or the snap), and restores it on a new machine. A git-crypt
key and the master password come from the wallet through a pipe or a file descriptor, never through a
file or the clipboard. `crypt-unlock` relocks by itself, and `genkey crypt-run` opens, runs a command and
closes. `genkey identity list` says which e-mail holds which key and which crypt store.

**What this document is.** The requests and answers (above), what exists today and why the 1.4.0 push
failed (§1), what must hold (§2), the design (§3), the lanes, interfaces, waves and gates (§4), the
decisions for the owner (§5), acceptance (§6) and what is out of scope (§7).

**Why it exists.** `wallet push` is broken in 1.4.0 with the snap `bw`. The owner adopted the key of
`adminSys-secrets` by hand: the key file went to `~/safe`, the master password through the clipboard,
and the repository stayed open. adminSys's `asys hosts list` and `asys hosts env` need `secrets/` open
for a moment and want the wrapping command of point 3.

**Who it is for.** The lead and the orchestrator of `implement GenkeySecretHandling`, DEV4 in the
roadmap TowardsHTBS (step 1, priority 1), and the owner.

**What you need to do with it.** Status: `ready`, nothing to wait for. It is first in sshKeyGen's
order: `HT-BETA_1-2_DEV4_HostKeys` builds on its seal and its archive. Answer §5 when
`implement GenkeySecretHandling` starts. The first wave repairs the wallet and can ship alone (D11).

```mermaid
graph LR
    S["~/.cgs/.ukey/<br/>every sealed file"] -->|"bck-up create:<br/>tar, seal"| A["one sealed archive<br/>pseudo.bck.ukey"]
    A -->|"--out PATH"| F["a 0600 file"]
    A -->|"--to-wallet, through a folder<br/>a snap bw can see"| W["wallet entry"]
    W -->|"git-crypt key, password:<br/>pipe or fd"| C["crypt-add --from-wallet"]
    A -->|"bck-up load: open, check, untar"| S
    S -->|"crypt-run: unlock, command, relock"| R["repository<br/>open for minutes"]
    S --> I["genkey identity list"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class A,C,R,I here;
```

---

## 1. What exists today (sshKeyGen 1.4.0), and why the push failed

- `wallet.py` (200 lines): `BitwardenAdapter`, `push_sealed`, `pull_sealed`, two loose attachments on
  the entry `genkey sealed files`; secrets read with `getpass` or `--password-fd`.
- `gitcrypt.py` (254 lines): `crypt-init`, `crypt-add`, `crypt-unlock`, `crypt-lock`. Unlock leaves the
  key in `.git/git-crypt/keys/default` until `crypt-lock`.
- `cli.py` (943 lines): every command, `--password-fd N`, `where`, `list`, `use`.
- `cleanup/`: `local-memory-clean-up`, which recognises a sealed-file copy.
- **Why the push failed.** The `bw` on this machine is the snap (`/snap/bin/bw`). A snap runs with its
  own private `/tmp`, so the copy genkey wrote to `/tmp/genkey-wallet-…/` does not exist inside the
  sandbox, and a snap cannot read hidden folders either. Only `~/snap/bw/common/` (`SNAP_USER_COMMON`)
  is visible to both sides. `pull` would have failed the same way and said `the wallet holds no
  <name>`. `push` also deletes the old attachment before it uploads the new one, so a failed upload
  loses what the wallet held.

## 2. What must hold

- **Plain keys never leave the machine.** The archive holds sealed files only and is sealed itself
  (§3.1). The master password is never in the wallet, the archive or a file.
- **Creating checks before it seals.** `bck-up create` opens the main UniversalKey with the e-mail and
  master password first, so a typo never seals an archive that cannot be opened (D4 for a file of
  another identity).
- **Loading touches nothing until everything checks.** It opens the archive. It refuses a member that is
  not a sealed file name, that has a path, a link or a second copy, or that was changed. Only then does
  it write each file atomically, mode 0600, outside any git work tree, keeping a differing file as
  `.bak` or stopping without `--force` (S5).
- **A failed push never loses what the wallet held**: upload first, delete the old attachment only
  after the upload succeeded. **A `bw` that wrote nothing is named as such**, never as an empty
  wallet.
- **genkey holds no secret of the wallet** (S12): `BW_SESSION` is inherited, never asked, stored,
  printed, set or put in an argument. Sealed bytes reach `bw` only through a 0600 file in a fresh 0700
  folder removed whatever happens; for a snap that folder is under `~/snap/bw/common/`.
- **A git-crypt key never rests on a filesystem.** It is read into a `bytearray` from the wallet tool's
  stdout, given to `git-crypt` on its stdin (S10), sealed, then overwritten. A path is accepted only on
  a `tmpfs`. `docs` says plainly what Python cannot guarantee (`str` copies, swap) and what the host
  must do (encrypted swap).
- **A repository is closed by default.** The rule of `crypt-lock` stays: a repository with uncommitted
  changes is named and not locked.
- **No index from e-mail to `uid` in clear** beside the files: the hash is there to hide who the files
  belong to.
- **No new dependency** (`tarfile` from the standard library), and **`keygen.py` still imports none of
  the new modules**, so atCGS can vendor it whole. No `gk/…/v1` string, C1 salt or UniversalKey byte
  moves.

## 3. The design

**3.1 The seal.** One variable-size helper pair in `keygen.py`, `blob_seal(info, payload) -> bytes` and
`blob_open(info, sealed) -> bytes`, beside `CRYPT_INFO`. The fixed levels of `_seal` may not fit a whole
store, so a blob is length-prefixed, with no padding to a level: magic `GKB1`, a random nonce,
ChaCha20-Poly1305 under `HKDF(IDSEED, info)`, the header as associated data. The archive's purpose is a
new string (D1). A blob never opens as a UniversalKey or a crypt store, and they never open as it. C3's
purposes gain it; adding a purpose is no `MAJOR`, as `crypt` was not. HostKeys reuses the helper for
the index file under its own purpose.

**3.2 The archive.** An uncompressed tar (sealed bytes do not compress), holding every sealed file of
every identity that `store_files` lists, of any kind, never a `.bak`, under its own name, with no folder,
owner, mode or date to carry. It also holds its date of making and the pseudo (D3). A kind added later
(HostKeys' index) joins with no change to the format. It is sealed under the main identity, the e-mail
given with `--email`; each file inside stays sealed under its own identity. Its name is D2.

**3.3 `bck-up create [--email E] [--password-fd N] [--pseudo P] [--out PATH | --to-wallet [NAME]]`**
checks (§2), packs, seals, then writes a 0600 file (current folder or `--out`, never in a git work tree,
never in `~/.cgs/.ukey`) or hands the bytes to the wallet adapter. It prints the files it holds and the
SHA-256 of the archive. **`bck-up load [--email E] [--password-fd N] [PATH | --from-wallet [NAME]]
[--force]`** opens, checks, writes (§2), prints the date of making, and ends as `genkey where` does.
**`wallet push` and `wallet pull`** stay as the short forms of `--to-wallet` and `--from-wallet` (the
1.4.0 layout is D5). Neither runs by itself after an addition.

**3.4 The adapter.** `BitwardenAdapter` detects a snap `bw` (its resolved path is under `/snap/`, or
resolves to `snapd`) and then makes its temporary folder under `~/snap/bw/common/`. Detection goes
through the injected `which` and a new injected resolver, so tests never need a snap. It gains
`read_attachment(item, name) -> bytearray`, read through the tool's stdout with no file, for point 1.

**3.5 A git-crypt key from the wallet.** `genkey crypt-add REPO --from-wallet ITEM [--attachment NAME]`
reads the key with `read_attachment` (where the key sits in the wallet is D9), hands it to `git-crypt`,
seals it in the crypt store, then overwrites the buffer. The master password comes from `--password-fd`
or `getpass`; `docs` tells a person with no wallet connection to type it or use the wallet's auto-type,
never a clipboard manager. `getpass` already writes nothing.

**3.6 Relock by default.** `crypt-unlock` relocks after 5 minutes; `--remain` alone means 5 and
`--remain <minutes>` the duration. `crypt-run REPO -- COMMAND` unlocks, runs, and relocks as the command
ends, whatever its exit, and exits with the command's code. The relock mechanism is D7, a second
`--remain` D8. `crypt-unlock` still warns on stderr that the key sits in `.git/git-crypt/` until the
relock (S10).

**3.7 `genkey identity list [--email E]…`** lists, for each e-mail and password given (each password
by `getpass` or its own `--password-fd`): the e-mail, its `uid`, its keys (name, forge or host, date), its
crypt store and the repositories it holds; and for each `<uid>.ukey` that no given identity opens,
`belongs to another identity`. It is read-only. GitIdentities later adds `add`, `show`, `bind` and
`token` to the same `identity` family, in the same module.

## 4. Lanes

### 4.1 The frozen interfaces (G0)

| # | Interface | Stub for the waiting lane |
|---|---|---|
| A1 | `KeyGen.blob_seal(info: bytes, payload: bytes) -> bytes`, `KeyGen.blob_open(info: bytes, sealed: bytes) -> bytes` (raises `UniversalKeyError`), the archive purpose constant (D1), the `GKB1` layout | — (L1 alone) |
| A2 | `archive.pack_store(kg, directory=None, *, pseudo) -> tuple[bytes, list[str]]`, `archive.unpack_store(kg, sealed, directory=None, *, force=False) -> list[tuple[str, str]]` (name, `written` · `same` · `kept .bak`), `ArchiveError` | L5: fixed names and statuses |
| A3 | `WalletAdapter.push(name, data: bytes)`, `.pull(name) -> bytes` (unchanged), `.read_attachment(item, name) -> bytearray`; `BitwardenAdapter(which=…, resolve=…)`; `WalletError` | L3, L5: an in-memory adapter |
| A4 | `secret.read_secret(source) -> bytearray` (`source`: `fd N`, `getpass`, or a wallet attachment), `secret.wipe(buf)`; `adopt_from_wallet(kg, repo, adapter, item, name=None) -> str` | L5 |
| A5 | `GitCrypt.unlock(repo, remain_minutes=5) -> LockReport`, `GitCrypt.run(repo, argv, remain_minutes=None) -> int`, `LockReport(repo, locked_at, skipped)` | L5 |
| A6 | `identity.list_identities(pairs, directory=None) -> IdentityList` (`.known: list[IdentityView]`, `.others: list[str]`), `IdentityView(email, uid, keys, crypt_repos)` | L5, L6 |
| A7 | The command lines of §3, the archive name (D2), every printed line and refusal L6 quotes | L6 writes from the frozen text |

### 4.2 The lanes

Each lane is one worker in its own worktree and alone owns its files. No lane touches the version
files, the CHANGELOG heading, this ticket or the specs. `cli.py` and `__init__.py` have one owner (L5),
because every other lane would add to them.

| Lane | Holds | Owns, alone | Wave |
|---|---|---|---|
| **Orchestrator** (not a lane) | G0: freezes A1–A7 in AdditionalSpecs (§2.4 rewritten, the archive purpose in §5 and C3), rewrites S12, writes the rules of relock and of the wallet key (numbered at G0), updates the digest. G1, G2: quotes each lane, then the whole; one `bump-version` per release; CHANGELOG; one record per lane; archives | `AdditionalSpecs.md`, `digest.md`, `audit.md`, this ticket, version files, `CHANGELOG.md` | all |
| **L1 seal and archive** | A1, A2: the blob pair, pack and unpack with every refusal of §2, the pseudo and the date inside | `src/sshKeyGen/keygen.py` (the seal only), new `src/sshKeyGen/archive.py`, new `tests/test_blob_seal.py`, `tests/test_archive.py` | W1 |
| **L2 wallet adapter** | A3: the snap folder, upload-before-delete, `bw wrote nothing`, `read_attachment` through stdout | `src/sshKeyGen/wallet.py`, `tests/test_wallet.py` | W1 |
| **L3 key from the wallet** | A4: `read_secret`, `wipe`, `adopt_from_wallet`, the `tmpfs` check | new `src/sshKeyGen/secret.py`, new `tests/test_wallet_adopt.py` | W2 |
| **L4 relock** | A5: `--remain`, the timer or helper, `crypt-run` | `src/sshKeyGen/gitcrypt.py`, new `tests/test_crypt_relock.py` | W2 |
| **L5 cli** | `bck-up`, `wallet push`/`pull` on the archive, `crypt-add --from-wallet`, `--remain`, `crypt-run`, `identity list`; help text; every refusal before any write; exit codes 0, 1, 2 | `src/sshKeyGen/cli.py`, `src/sshKeyGen/__init__.py`, `tests/test_cli_wallet.py`, new `tests/test_cli_secrets.py` | W1 (archive, wallet), W2 (the rest) |
| **L6 identity list** | A6 | new `src/sshKeyGen/identity.py`, new `tests/test_identity_list.py` | W2 |
| **L7 docs** | card 03 (*Your wallet copy*, shortened to `bck-up`; the snap and the official `bw`; `bw login` once; the owner's uncommitted line in card 03 kept and built on); what is and is not guaranteed; relock and `crypt-run`; `identity list` | `TUTOS/`, `docs/`, `README.md`, CHANGELOG prose | W1 (card 03), W2 (the rest) |

`keygen.py` is touched by L1 alone. L5 and L7 keep the same worker across both waves (SendMessage).

### 4.3 Waves and gates

| Step | What | Gate |
|---|---|---|
| **G0** | Orchestrator, after §5 | A1–A7 in AdditionalSpecs; the digest; `cgitsync status` errors=0 |
| **W1** | L1, L2, L5 (archive and wallet), L7 (card 03) at once | per lane: lint and its tests, with a fake snap `bw` and a fake plain `bw` |
| **G1** | The lead merges L1, L2, L5, L7 | the whole suite, `tests/fixtures/` and `tests/vectors.toml` opening unchanged; tutorials test; `agentic --check`; `tree_integrity.py`; a release if D11 says so |
| **G1-owner** | The owner, on this machine | with the snap `bw`: `bck-up create --to-wallet`, then `bck-up load --from-wallet` into a fresh `HOME`, then `genkey list --file` opens; the same with the official binary, if installed. The fake `bw` passed 1.4.0: this check is the one that counts |
| **W2** | L3, L4, L6, then L5 and L7 for their commands | the same per lane; relock tests with a fake `systemd-run` and a fake clock |
| **G2** | The lead merges L3, L4, L6, L5, L7 | as G1; the release |
| **G2-owner** | The owner | a real `crypt-add --from-wallet` for `adminSys-secrets`, with no file in the home or temp folders; `crypt-run secrets -- asys hosts list` leaves it locked |

## 5. Decisions for the owner (asked before the first edit)

| # | Question | Proposed |
|---|---|---|
| D1 | The archive's HKDF purpose, frozen forever once shipped: `gk/backup/v1` or `gk/wallet/v1` | `gk/backup/v1`: the archive serves a file and the wallet alike |
| D2 | The archive's name, on disk and as the wallet attachment: `<pseudo>.ukey` as the request says, or `<pseudo>.bck.ukey` | `<pseudo>.bck.ukey`, so `genkey where` can never take it for a UniversalKey |
| D3 | Where the pseudo is kept, and whether `load` needs it | inside the archive; `load` needs none; without `--pseudo`, what comes before the `@` of the e-mail |
| D4 | A file of the store that the main password does not open (the owner has two identities): refuse, or pack it as it is, sealed under its own identity | pack it if another `--email` given to `create` opens it, refuse otherwise, so a copy never holds files nobody can open |
| D5 | The 1.4.0 layout (two loose attachments): does load still read it? | drop it, since the wallet holds nothing from 1.4.0; it is listed in AdditionalSpecs §5, so dropping it is a `MAJOR` (2.0.0); keeping it readable makes this a `MINOR` |
| D6 | The master password on `create`: asked once, or twice when typed by hand | once: opening the main UniversalKey is the confirmation |
| D7 | The relock mechanism | a `systemd-run --user` timer, a detached helper where it is absent |
| D8 | A second `--remain` while a timer runs | it replaces the timer and prints the new end time |
| D9 | Where a git-crypt key sits in the wallet for `--from-wallet` | the one attachment of the item named `ITEM`, `--attachment` to choose when it has several |
| D10 | Whether `local-memory-clean-up` removes a leftover archive file once the user says it is in the wallet | yes, as a flag, a patch after this plan |
| D11 | Releases: G1 alone (the wallet repaired, `bck-up` in), then G2; or one release at G2 | two `MINOR`s, numbered by the orchestrator (or a `MAJOR` at G1 by D5): `wallet push` is broken in 1.4.0 |

## 6. Acceptance

- With a fake snap `bw` (its own `/tmp`, no hidden folder visible) and with a fake plain `bw`:
  `bck-up create --to-wallet`, then `load --from-wallet` into a clean `HOME`, give the same sealed
  bytes, and `list --file` opens them. The same through a file with `--out`, then `load PATH`.
- A wrong master password on `create` stops before any `bw` call or file. On `load`, it stops before any
  file is touched.
- An archive with an extra member, a path, a link or a changed bit is refused, and nothing is written.
- A push whose upload fails leaves the wallet's previous attachment in place. A `bw` that wrote no file
  gives an error that says so.
- A repository key goes from the wallet into the crypt store with no file made: a test proves no file
  appears in the home or temp folders.
- The master password is read from an fd or `getpass` in every new command, never from the clipboard.
- `crypt-unlock` relocks after 5 minutes by default; `--remain` is the one way to stay open; `crypt-run`
  relocks whatever the command's exit.
- `genkey identity list` answers in one command which identity holds which key and which crypt store,
  and writes nothing.
- No secret in an argument, an environment value genkey sets, a log line, an exception text or a file
  left behind (S6, S10, S12). No temporary folder is left under `/tmp` or `~/snap/bw/common/`.
- `docs` states what is guaranteed and what is not. `pixi run lint`, `pixi run test`, `cgitsync status`
  errors=0. Both owner checks passed.

## 7. Out of scope

- Plain key files from `~/.ssh` and `~/.ssh/config` in the archive (owner, 2026-12-18).
- Writing keys and `Host` blocks on a host after a load: `HT-BETA_1-2_DEV4_HostKeys`
  (`bck-up load --deploy`).
- Another wallet than Bitwarden; refusing the snap `bw` (owner, 2026-12-18).
- `identity add`, `show`, `bind`, `token`, and `doctor`: GitIdentities.
- git-crypt in GPG mode and the `pro`/`perso` flag: `HT-BETA_2-1_DEV4_GitCryptGpg`.
- adminSys's `asys hosts` commands (they call `crypt-run`). Any change of the UniversalKey bytes.

## 8. Delivered, and what is still pending (written when the ticket was archived, 2026-12-22)

- **Delivered.** G1 shipped as 2.0.0 and 2.0.1: `bck-up create` and `load`, `wallet push` and `pull` as
  their short forms, the snap `bw` repaired, one wallet item per backup titled `<TS>-<label>.bck.ukey`
  with the archive `<TS>-<uid>.bck.ukey` attached. G2 shipped as 2.1.0: `crypt-add --from-wallet`,
  `crypt-unlock --remain` and the default relock, `crypt-run`, `identity list`, rules S13 to S15 and
  `docs/secrets.md`. The decisions D1 to D11 were answered as proposed, with these changes made after
  the first real use: the item title and the attachment name differ, and the e-mail appears only in the
  title (owner, 2026-12-22); no printed line pairs an e-mail with a uid (S15).
- **Checks.** No step rests on the owner by hand. The wallet and the second wave are covered by
  `tests/test_e2e_fake_bw.py` against our own fictitious `bw` (`tests/fakes/bw`, plain and snap modes,
  `--raw` on stdout, a locked state), with a real git-crypt in a temporary repository and a second
  temporary `HOME` standing for another host; the relock scheduler is faked by a guard fixture. The
  fake encodes two assumptions about the real `bw` (`get attachment --raw` on stdout, `--output` under
  `~/snap/bw/common/` for a snap): they are documented in AdditionalSpecs 2.4 as validated against a
  fake, not against the real tool.
- **Follow-ups, none started.** D10: `local-memory-clean-up` removing a leftover archive file, as a
  flag, in a later patch. A typed flag on `GitCryptError` in place of the string match that picks the
  tmpfs fallback, and a direct import of the wallet names in `__init__.py`. A command that recalls the
  other e-mails an owner uses, protected by the master password: it belongs to `GitIdentities` and needs
  the owner's design, since S15 forbids printing an e-mail beside a uid.
