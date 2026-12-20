# WalletArchive — wallet push packs the sealed files into one archive sealed under the master password; pull unpacks it ready to use, and both work with a bw installed as a snap

*Created: 2026-12-18*

*Branch: HT-BETA*

> **Dropped — 2026-12-20, owner's decision.** Merged, never built, into `HT-BETA_1-1_DEV4_GenkeySecretHandling`, when the pile was regrouped around DEV4's tickets. Its archive becomes that plan's one archive of the whole store (owner): `wallet push` and `pull` are `bck-up create --to-wallet` and `bck-up load --from-wallet`. The snap fix, the variable-size seal, the checks before any write and upload-before-delete carry over, with D1 to D4 as that plan's decisions.

> **The request — 2026-12-18** (short ticket `wallet-push-failed`, now closed as
> `archive/.closedUserTicket/20261218_wallet-push-failed.md`): the first real `genkey wallet push`
> failed with `bw failed: Cannot find file at /tmp/genkey-wallet-…/<uid>.crypt.ukey`. *It should
> tar.zip all ssh keys and git-crypt, and then transfer to bw. I do not understand why it goes to
> tmp and finds nothing: everything lies in .cgs/.ukey.*

> **Owner answers — 2026-12-18**, asked while writing this plan:
> - **One archive, packed by push and unpacked by pull** for use on this machine straight away.
>   The wallet holds nothing from genkey yet: the failed push wrote nothing.
> - **The archive holds the sealed files only** (`<uid>.ukey`, `<uid>.crypt.ukey`), which
>   already carry every key genkey made and every git-crypt key. No plain key file from
>   `~/.ssh`, and no `~/.ssh/config`.
> - **The archive is sealed again under the master password**, with a new HKDF string
>   `gk/wallet/v1`: push asks the master password, pull asks it again.
> - **A bw installed as a snap is supported**, not refused.
> - **Rank 1-1**, before UkeyHostDeploy (1-2, written in the same run), HostLevelKeys (now 1-3)
>   and GitIdentities (now 1-4), renamed in the same change.
> - **Setting up a host after a pull is UkeyHostDeploy's** (`genkey deploy`, `wallet pull
>   --deploy`). This plan's pull writes the store, then prints the next command. The archive packs
>   every sealed file kind of the store, so the index file UkeyHostDeploy adds travels with no
>   change here.

## Abstract — read this first

**The one-line version.** `genkey wallet push --email E` packs the two sealed files into one
archive, seals it under the master password and stores it as one attachment through `bw`.
`genkey wallet pull --email E` fetches it, opens it, checks each file and writes it to
`~/.cgs/.ukey/`, ready to use. Both work whether `bw` is the official binary or the snap.

**What this document is.** The request and the owner's answers (above), why 1.4.0 failed (§1),
what must hold (§2), the design (§3), the lanes, interfaces, wave and gates (§4), the decisions
for the owner (§5), acceptance (§6) and what is out of scope (§7).

**Why it exists.** The wallet connector of 1.4.0 (WalletConnector, archived) was only tested
against a fake `bw`. Its first real run failed, and the owner wants one packed archive instead of
two loose attachments.

**Who it is for.** The lead and the orchestrator of `implement WalletArchive`, and the owner.

**What you need to do with it.** Answer §5 when `implement WalletArchive` starts. The G2 check
(§4.3) is the owner's: a real push and pull with the snap `bw` on this machine.

```mermaid
graph LR
    S["~/.cgs/.ukey/<br/>two sealed files"] -->|"push: tar, seal gk/wallet/v1"| A["one sealed archive"]
    A -->|"bw, through a folder<br/>the snap can see"| W["Bitwarden entry<br/>genkey sealed files"]
    W -->|"pull: bw, open, untar"| C["each file checked"]
    C -->|"0600, .bak kept"| S2["~/.cgs/.ukey/<br/>ready to use"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class A here;
```

---

## 1. Why 1.4.0 failed

- **The `bw` on this machine is the snap** (`/snap/bin/bw`). A snap runs with its own private
  `/tmp`, so the copy genkey wrote to `/tmp/genkey-wallet-…/` does not exist from inside the
  sandbox. A snap with the `home` interface can't read hidden folders either, so pointing `bw` at
  `~/.cgs/.ukey/` would fail too. Only the snap's own folder, `~/snap/bw/common/`
  (`SNAP_USER_COMMON`), is readable and writable by both sides.
- **The temporary copy is on purpose** (S12): sealed bytes reach `bw` only through a 0600 file in
  a fresh 0700 folder removed whatever happens. That rule stays; only the folder's place changes.
- **`pull` would have failed the same way**, and said `the wallet holds no <name>`: `bw` wrote
  the file into its own `/tmp`, so genkey found nothing and blamed the wallet.
- **`push` deletes the old attachment before uploading the new one** (`BitwardenAdapter.push`), so
  a failed upload leaves the wallet without that file. Here the wallet was empty, so nothing was
  lost.

## 2. What must hold

- **Plain keys never leave the machine.** The archive holds only the sealed files, and is itself
  sealed under `HKDF(IDSEED, gk/wallet/v1)`. The master password is never in the wallet.
- **push checks the master password before it seals.** It opens the local UniversalKey with the
  e-mail and master password first. A typo would otherwise seal an archive that never opens.
- **pull touches nothing until everything checks.** It opens the archive, refuses a member that
  is not a sealed file name of this user, has a path, a link or a second copy, and opens each
  sealed file. Only then does it write each one atomically, 0600, outside any git work tree,
  keeping the old file as `.bak` (S5).
- **genkey holds no secret of the wallet** (S12 unchanged on this point): `BW_SESSION` is
  inherited, never asked, stored, printed, set or put in an argument.
- **A failed push never loses what the wallet held.** The new attachment is uploaded first, and
  the old one deleted only after the upload succeeded.
- **A `bw` that wrote nothing is named as such**, never as an empty wallet.
- **No new dependency.** `tarfile` from the standard library; nothing is installed.
- **`keygen.py` still imports neither `wallet.py` nor `cli.py`**, so atCGS can vendor it whole.

## 3. The design

- **The seal.** A new `WALLET_INFO = b"gk/wallet/v1"` in `keygen.py`, beside `CRYPT_INFO`, and one
  variable-size helper pair `blob_seal(info: bytes, payload: bytes) -> bytes` and
  `blob_open(info: bytes, sealed: bytes) -> bytes`. UkeyHostDeploy's index file reuses it under
  its own purpose. The atCGS-sized layout of `_seal` pads to fixed levels and may not fit two
  sealed files, so the blob layout is length-prefixed with no padding to a level: magic `GKB1`, a
  random nonce, ChaCha20-Poly1305 under `HKDF(IDSEED, info)`, with the header as associated data.
  A blob never opens as a UniversalKey or a crypt store, and they never open as it. C3's list of
  purposes gains `wallet`; adding a purpose is no `MAJOR`, as `crypt` was not in 1.1.0.
- **The archive.** An uncompressed tar, since sealed bytes don't compress (D1), holding every
  sealed file of this user that `store_files` lists, of any kind, never a `.bak`, under its own
  name, with no folder, owner, mode or date to carry. A kind added later (UkeyHostDeploy's index)
  joins it with no change to the format. One attachment, named in D2, on the same entry
  `genkey sealed files`.
- **push.** `genkey wallet push [--wallet NAME] --email E [--password-fd N]`: open the local
  UniversalKey (the check of §2), pack, seal, hand the bytes to the adapter, then print the file
  names and the entry, with no secret.
- **pull.** `genkey wallet pull [--wallet NAME] --email E [--password-fd N]`: as 1.4.0, but on
  one archive. It then prints the next commands (`genkey load`, `genkey use`, `crypt-unlock`).
  Writing keys and `Host` blocks on this host is UkeyHostDeploy's `--deploy`.
- **The snap.** `BitwardenAdapter` detects a snap `bw` (the resolved `bw` path is under `/snap/`,
  or resolves to `snapd`). It then makes its fresh 0700 temporary folder under
  `~/snap/bw/common/` instead of `/tmp`, with the same `mkdtemp`, 0600 file and removal whatever
  happens. Detection goes through the adapter's injected `which` and a new injected resolver, so
  tests never need a snap.
- **The older layout** of 1.4.0 (two loose attachments) is D3.

## 4. Lanes

### 4.1 The lanes

| Lane | Holds | Owns, alone |
|---|---|---|
| **Orchestrator** (not a lane) | G0: freezes WA1–WA3 in AdditionalSpecs §2.4, rewrites S12, adds `gk/wallet/v1` to §5, updates the digest lines on the wallet. G1: quotes each lane, then the whole; one `bump-version`; CHANGELOG; records | `AdditionalSpecs.md`, `digest.md`, `audit.md`, this ticket, version files, `CHANGELOG.md` |
| **L1 seal and adapter** | `WALLET_INFO`, `wallet_seal`, `wallet_open`; pack and unpack with every refusal of §2; the snap folder; upload-before-delete; the honest `bw wrote nothing` message | `src/sshKeyGen/keygen.py` (the seal only), `src/sshKeyGen/wallet.py`, `tests/test_wallet.py`, a new `tests/test_wallet_seal.py` |
| **L2 cli** | `--email` and `--password-fd` on `push`; the password check before any `bw` call; help text; exit codes 0, 1, 2 as 1.4.0 | `src/sshKeyGen/cli.py`, `src/sshKeyGen/__init__.py`, `tests/test_cli_wallet.py` |
| **L3 docs** | card 03: push now asks the master password; the archive; the snap or the official binary, both working; `bw login` once (the owner's uncommitted line in card 03 is kept and built on) | `TUTOS/03_wallet.md`, `README.md`, `docs/` if a wallet page exists |

`keygen.py` is owned by L1 alone. No other lane of this plan touches it.

### 4.2 The frozen interfaces (G0)

| # | Interface | Stub for the waiting lane |
|---|---|---|
| WA1 | `KeyGen.blob_seal(info: bytes, payload: bytes) -> bytes`, `KeyGen.blob_open(info: bytes, sealed: bytes) -> bytes` (raises `UniversalKeyError`), `WALLET_INFO`; UkeyHostDeploy builds on it | — (L1 alone) |
| WA2 | `push_sealed(kg: KeyGen, adapter, directory=None) -> list[str]` (needs an opened `kg`, now an instance, never the class), `pull_sealed(kg, adapter, directory=None) -> list[tuple[str, bool]]`; `WalletAdapter` unchanged | L2 codes on a stub returning fixed names |
| WA3 | The command lines of §3, the archive attachment name (D2), the messages L3 quotes | L3 writes from the frozen text |

### 4.3 Waves and gates

- **G0**: the orchestrator freezes WA1–WA3 and the spec changes. The owner's answers to §5 are
  in.
- **Wave 1**: L1, L2 and L3 at once, each in its own worktree.
- **G1**: the orchestrator passes each lane, then the merged whole: `pixi run lint`,
  `pixi run test`, `cgitsync status` with `errors=0`, `agentic --check`, `tree_integrity.py`.
  One release: its level is D3's consequence.
- **G2 (the owner's)**: on this machine, with the snap `bw`, a real `wallet push`, then a
  `wallet pull` into a fresh `HOME`, then `genkey list --file` opens. Then the same with the
  official binary, if it is installed. The fake `bw` passed 1.4.0, so this gate is the one that
  counts.

## 5. Decisions for the owner (asked before the first edit)

| # | Question | Recommendation |
|---|---|---|
| D1 | The archive's format: plain tar, tar.gz or zip | Plain tar: sealed bytes don't compress, and it is the simplest to check member by member |
| D2 | The attachment's name: `genkey-sealed.tar.gkw`, `<uid>.wallet`, or another | `<uid>.wallet`: one per user, and the uid is not a secret (it already names the sealed files) |
| D3 | The 1.4.0 layout (two loose attachments): does pull still read it, and does push delete those attachments once the archive is up? | Since the wallet holds nothing from 1.4.0, drop the old layout. It is listed in AdditionalSpecs §5 as never-changing, so dropping it is a `MAJOR` (2.0.0). Keeping it readable makes this a `MINOR` (1.5.0) |
| D4 | Whether the master password is asked once, with push as the only command that asks it twice when typed by hand (once to check, once to confirm), or once only, since the check against the local UniversalKey already catches a typo | Once only: the check is the confirmation |

## 6. Acceptance

- With a fake snap `bw` (its own `/tmp` and no hidden folder visible), push then pull into a
  clean `HOME` gives the same sealed bytes, and `list --file` opens them. With a fake plain `bw`,
  the same.
- A wrong master password on push stops before any `bw` call. On pull it stops before any file
  is touched.
- An archive with an extra member, a path, a link, another user's file or a changed bit is
  refused, and nothing is written.
- A push whose upload fails leaves the wallet's previous attachment in place.
- A `bw` that wrote no file gives an error saying so, not `the wallet holds no …`.
- No secret in an argument, an environment value set by genkey, a log line, an exception text or
  a file left behind (S6, S12). No temporary folder is left under `/tmp` or `~/snap/bw/common/`.
- G2 passed by the owner.

## 7. Out of scope

- Plain key files from `~/.ssh` and `~/.ssh/config` in the archive (owner, 2026-12-18).
- Writing keys and `Host` blocks on the host after a pull: UkeyHostDeploy (`genkey deploy`,
  `wallet pull --deploy`).
- Another wallet than Bitwarden.
- Running push by itself after an addition.
- Refusing the snap `bw` (owner, 2026-12-18).
