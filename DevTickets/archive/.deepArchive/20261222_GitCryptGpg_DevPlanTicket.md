# GitCryptGpg — git-crypt in GPG mode, with the GPG key of each repository sealed in a file of its own

*Created: 2026-12-22*

*Branch: HT-BETA*

> **The request — 2026-12-14, completed 2026-12-16** (short ticket `git-crypt-gpg`, from another
> project's roadmap, received by transfer on 2026-12-20; closed as
> `archive/.closedUserTicket/20261220_git-crypt-gpg.md`, whose text is the request in full). Its
> point 1 is this plan: git-crypt in GPG mode, each person or account a GPG user of a repository,
> genkey managing the GPG keys (making them, keeping them sealed, `git-crypt add-gpg-user`,
> removal, the move of repositories from the symmetric key), so that a repository is unlocked on a
> host by GPG users only. Its point 2 (an `id` class carrying `pro` or `perso`) is **not** this
> plan's: see §6.

> **Owner answers.**
> - **2026-12-20, the pile regrouped around DEV4's tickets:** this plan comes after
>   `HT-BETA_1-1_DEV4_GenkeySecretHandling` (delivered: 2.1.0) and `HT-BETA_1-2_DEV4_HostKeys`
>   (delivered: 2.2.0 and 2.3.0).
> - **2026-12-22, the plan is rewritten, in English, with part A only.** sshKeyGen has nothing to do
>   with profiles or with another project's vocabulary: part B (the `pro` or `perso` flag and its
>   proof to a host) left sshKeyGen. No step rests on the owner doing something by hand: GPG and
>   git-crypt are tested with the real tools in temporary repositories, a scratch `GNUPGHOME` per
>   person, and a second temporary `HOME` standing for another host. The code and the documents say
>   **person or account** and **repository**, nothing else.
> - **2026-12-22, `implement GitCryptGpg` started, answers:**
>   **D1** a GPG secret key is **not** kept in the crypt store (`crypt` is git-crypt's symmetric keys): it
>   has **its own sealed file** `~/.cgs/.ukey/<uid>.gpg.ukey`, its own HKDF purpose `gk/gpg/v1`, sealed
>   with the blob seal like the index and the archive, a new store kind `gpg` (as `id` is a kind), **one
>   record per repository** (name `OWNER/NAME`), scoped to a repository and never to a git-provider
>   account, like an ssh signing key at repository scale; the archive, `where`, `identity list` and the
>   clean-up learn the kind as they learned `id`, and it travels in the archive and the wallet round trip
>   unchanged. **D2** removal is `crypt-remove-user REPO --gpg KEYID`: remove the user's file
>   `.git-crypt/keys/default/0/<fingerprint>.gpg` **and rotate** (a new repository key, every encrypted
>   file re-encrypted under it, the remaining users re-added, a commit); it prints that the removed user
>   keeps anything already read, that the old history stays readable with the old key and that the
>   secrets inside must be changed; `--no-rotate` removes the file only and says it revokes nothing already
>   granted. **D3** the release is a `MINOR` (2.4.0). **Vocabulary:** person or account, repository.
>   The previous version is `archive/20261222_GitCryptGpgFirstPlan_DevPlanTicket.md`.

## Abstract — read this first

**The one-line version.** genkey makes a GPG key for a repository, keeps its secret half sealed in
`<uid>.gpg.ukey`, runs git-crypt's GPG mode (`add-gpg-user`, removal with a rotation, migration from the
symmetric key), and unlocks a repository with that key, so a repository is unlocked by its GPG users and
no shared key file is needed on a host.

**What this document is.** The request (above), what exists today (§1), the design (§2), the lanes,
interfaces, waves and gates (§3), the decisions (§4), acceptance (§5) and what is out of scope (§6).

**Why it exists.** A symmetric key that passes through a host can be copied there. In GPG mode each person
or account keeps its own private key, and the repository key is only ever encrypted to them.

**Who it is for.** The lead and the orchestrator of `implement GitCryptGpg`, DEV4 in the roadmap
TowardsHTBS, and the owner.

**What you need to do with it.** Nothing waits: `GenkeySecretHandling` and `HostKeys` are delivered. The
orchestrator freezes I1 and I2 at G0 and the lanes run. The rotation sequence of §2 was run with the real
tools (git-crypt 0.6.0, gpg 2.2.27) before this plan was frozen.

```mermaid
graph LR
    G["gpg-create REPO"] --> U["&lt;uid&gt;.gpg.ukey<br/>one record per repository"]
    U -->|"crypt-unlock: throwaway GNUPGHOME<br/>on a tmpfs"| R["repository<br/>GPG mode"]
    P["crypt-add-user"] --> R
    X["crypt-remove-user<br/>file removed, key rotated"] --> R
    M["crypt-migrate"] -->|"new key, symmetric key dropped"| R

    classDef free fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class G,U,R,P,X,M free;
```

---

## 1. What exists today (sshKeyGen 2.3.0)

- `gitcrypt.py`: symmetric mode only; the key travels on git-crypt's stdin, sits in `.git/git-crypt/`
  until the relock, and `crypt-add --from-wallet` takes it from the wallet with no file.
- The crypt store `<uid>.crypt.ukey` holds `[{name, key}]` (the symmetric keys) under `gk/crypt/v1`.
  `<uid>.id.ukey` (kind `id`, `gk/index/v1`) is the model for a new kind: `archive.py`, `identity.py`,
  `cleanup/files.py`, `where` and the wallet-copy list were taught it in 2.2.0.
- `secret.py` already holds `is_tmpfs` and a tmpfs fallback; the fake wallet `tests/fakes/bw` and the guards
  of `tests/conftest.py` exist.
- No GPG code.

## 2. The design

**The GPG file.** `~/.cgs/.ukey/<uid>.gpg.ukey` (or `$ATCGS_UKEYS`), a blob sealed under `gk/gpg/v1`. One
record per repository, by name `OWNER/NAME`: the key id, the fingerprint, the secret half and the public half
of the key genkey made for that repository, and the public halves of the other users it was given. It never
holds a key of a git-provider account. The UniversalKey and the crypt store never change.

**No passphrase of its own.** The GPG key is made with an empty passphrase because it is sealed under the
master password and never leaves genkey except into a throwaway home (below): a second passphrase would be
typed by a person (S9) with nothing it protects that the master password does not.

**The throwaway home.** Every call of `gpg` or `git-crypt` that needs a key runs with `GNUPGHOME` set to a
fresh 0700 folder on a `tmpfs` (the `is_tmpfs` check of the git-crypt fallback; none available: refuse and do
nothing). The secret key is imported there from stdin, never from a file or an argument; a `gpg.conf` holding
`trust-model always` lets git-crypt encrypt to a public key that was imported; at the end, **whatever happens**,
`gpgconf --kill gpg-agent` stops the agent that gpg started for that home (it outlives the call otherwise: I
saw it), the folder is overwritten and removed. A `GNUPGHOME` path is no secret, so S6 holds.

**The commands.**
1. `genkey gpg-create [REPO]`: make a GPG key for the repository, seal it in the `gpg` file, print its
   fingerprint and its public key (to give to whoever adds it). One key per repository: a second is refused.
2. `genkey gpg-list`: the repositories that hold a key, with fingerprint and date; no secret.
3. `genkey crypt-add-user REPO (--gpg KEYID | --public-key FILE)`: `git-crypt add-gpg-user` for the key of
   this store (`--gpg`) or for a public key given as a file; the public half is kept in the record.
4. `genkey crypt-remove-user REPO --gpg KEYID [--no-rotate]`: D2, with the **verified rotation**:
   1. refuse before any change: not a work tree, uncommitted or staged changes, locked repository (unlock
      first), `KEYID` not a user, no user would remain, a remaining user whose public key genkey does not hold;
   2. `git rm -r .git-crypt/keys/default/0` (every user file: `git-crypt add-gpg-user` **skips** a user whose
      file exists, so a user file must be removed to be rewritten under the new key);
   3. move `.git/git-crypt` aside (the old key), `git-crypt init` (a new key, the filter reset);
   4. `git-crypt add-gpg-user <fingerprint>` for each remaining user (it commits its own file);
   5. `git add --renormalize .` and one commit `rotate the key and remove a user`; on any failure the old
      `.git/git-crypt` is put back and the index and tree restored to the commit they were at.
   Verified: after it a fresh clone unlocks for each remaining user and **not** for the removed one; the removed
   user, with their own key, still reads **old commits**. `--no-rotate` does steps 2's file removal for that
   user alone and one commit, and says it revokes nothing already granted.
5. `genkey crypt-migrate REPO [--public-key FILE ...]`: from the symmetric key of the crypt store to GPG
   users: unlock with the stored key, rotate as in 4 (a new key; users = this store's key for the repository
   plus each public key given), commit, then **remove the repository's symmetric key from the crypt store**
   (a new `KeyGen.crypt_remove`) and say that clones elsewhere and old history keep the old key. Verified: the
   old symmetric key no longer unlocks the new head and the new user does.
6. `genkey crypt-users REPO`: the fingerprints that are users of the repository, the one of this store marked.
7. **`crypt-unlock` and `crypt-run`** use the GPG key when the crypt store holds no symmetric key for the
   repository but the `gpg` file holds a record: the key goes into the throwaway home, `git-crypt unlock`
   runs with no argument, the relock timer and the S13 rules are those of the symmetric mode.

## 3. Lanes

### 3.1 The interfaces the orchestrator freezes at G0

| Interface | Frozen | Who needs it |
|---|---|---|
| **I1 — the gpg file** | `GPG_INFO = b"gk/gpg/v1"`, `GPG_SUFFIX = ".gpg.ukey"`, `KeyGen.gpg_path()`, the kind `gpg` of `store_files`, `KeyGen.gpg_get/gpg_names/gpg_put`, `KeyGen.crypt_remove(name)`, the record shape | L1, L2, L3 |
| **I2 — the engine** | `gpg.py`: `GpgError`, `throwaway_home`, `make_key`, `add_user`, `remove_user`, `migrate`, `users`, and the unlock path | L2, L3 |

### 3.2 The lanes

Each lane is one worker in its own worktree and alone owns its files. No lane touches the version
files, the CHANGELOG heading, this ticket or the specs. `cli.py` and `__init__.py` have one owner (L3).

| Lane | Holds | Owns, alone | Wave |
|---|---|---|---|
| **Orchestrator** (not a lane) | G0: freezes I1 and I2 in AdditionalSpecs, writes the rules S18 on, updates the digest; quotes each lane, then the whole; bumps; CHANGELOG; records; archives | specs, this ticket | all |
| **L1 file and kind** | I1: the sealed file, the kind `gpg` in `store_files`, `crypt_remove`; teaching the archive, `identity list` and the clean-up the kind (as for `id`) | `src/sshKeyGen/keygen.py`, `src/sshKeyGen/archive.py`, `src/sshKeyGen/identity.py`, `src/sshKeyGen/cleanup/files.py`, new `tests/test_gpg_store.py`, `tests/test_archive.py`, `tests/test_identity_list.py`, `tests/test_cleanup_files.py` | W1 |
| **L2 engine** | I2: the throwaway home, making a key, `add-gpg-user`, removal with the rotation, migration, `users`, the GPG unlock | new `src/sshKeyGen/gpg.py`, `src/sshKeyGen/gitcrypt.py`, new `tests/test_gpg.py`, `tests/test_gitcrypt_gpg.py` | W1 |
| **L3 cli** | `gpg-create`, `gpg-list`, `crypt-add-user`, `crypt-remove-user`, `crypt-migrate`, `crypt-users`, `crypt-unlock` and `crypt-run` with a GPG key, help, every refusal before any change; the end-to-end test | `src/sshKeyGen/cli.py`, `src/sshKeyGen/__init__.py`, new `tests/test_cli_gpg.py`, new `tests/test_e2e_gpg.py` | W1 (stubs on I1, I2) |
| **L4 docs** | a card on GPG mode (`TUTOS/07_gpg_mode.md`), the map, what is guaranteed and what removal does not revoke | `TUTOS/`, `docs/`, `README.md`, CHANGELOG prose | W1 |

### 3.3 Waves and gates

| Step | What | Gate |
|---|---|---|
| **G0** | Orchestrator, after §4 | I1, I2 and the rules in AdditionalSpecs; the digest; `cgitsync status` errors=0 |
| **W1** | L1, L2, L3, L4 at once | per lane: lint and its tests; the GPG tests use the real `gpg` and `git-crypt`, one scratch `GNUPGHOME` per person |
| **G1** | The lead merges L1, L2, L3, L4 | whole suite three times, fixtures and `vectors.toml` unchanged, `agentic --check`, `tree_integrity.py`, no `gpg-agent` or `genkey-relock` left; the end-to-end test: a repository made, two persons added, one removed with a rotation, a second temporary `HOME` as another host unlocks for the remaining person only, the removed person cannot unlock a fresh clone, no symmetric key left after `crypt-migrate`; release 2.4.0 |

## 4. Decisions

None is open: D1, D2 and D3 are answered above; the earlier D2 (a proof to a host) and the profile questions left with part B.

## 5. Acceptance

- A GPG key is made for a repository, sealed in `<uid>.gpg.ukey` and in no other file, and a second one for the same repository is refused.
- A person is added and removed on a test repository with the real git-crypt; each unlocks a fresh clone only while a user; after the rotation the removed person cannot unlock a fresh clone and still reads old commits (said so in the output).
- `crypt-migrate` leaves no symmetric key in the crypt store and the old key does not unlock the new head.
- `crypt-unlock` and `crypt-run` unlock by the GPG key with no symmetric key anywhere; the second temporary `HOME` does it from the wallet round trip alone.
- A refusal (locked repository, uncommitted changes, a remaining user without a public key, no tmpfs) happens before any change; a failure in the middle of a rotation restores the old state.
- No GPG secret key outside the sealed file except in the throwaway home on a `tmpfs`, removed whatever happens with its `gpg-agent` stopped; no secret in an argument, an environment value, a log line, an exception text or a file left behind; no e-mail beside a uid (S15).
- The archive, `where`, `identity list` and the clean-up know the kind; the wallet round trip keeps the file. Fixtures and `tests/vectors.toml` open unchanged; `pixi run lint`, `pixi run test`, `cgitsync status` errors=0.

## 6. Out of scope

- **Part B of the request, moved out of sshKeyGen (owner, 2026-12-22):** an `id` class carrying `pro`
  or `perso` on every key genkey makes or holds, an option to set it, its display in `list`, a command to
  give it to older keys, and the proof a host or gate can check without trusting the user's word. sshKeyGen
  has nothing to do with profiles; the key name's profile slot stays as in 1.0.0. The project that owns the
  profile and its proof is not named in this tree for certain: the owner names it, and the text above is what
  to hand it.
- Any key of a git-provider account, signing of commits, and what a repository holds.
- What an account may do on a host and any other project's vocabulary.
- Moving a repository off the symmetric key is the person's act with `crypt-migrate`, not a step of this plan.
  Any change of the UniversalKey or crypt store bytes.

## 7. Delivered (written when the ticket was archived, 2026-12-22)

- **Delivered in release 2.4.0:** `gpg-create`, `gpg-list`, `crypt-add-user`, `crypt-remove-user` (the user's file removed and the repository key rotated, with what it cannot revoke said in every output, and `--no-rotate`), `crypt-migrate`, `crypt-users`, and the unlock of `crypt-unlock` and `crypt-run` by the GPG key; the own sealed file `<uid>.gpg.ukey` (kind `gpg`, `gk/gpg/v1`) carried by the archive and the wallet round trip; card 07 and `docs/secrets.md`. Frozen in AdditionalSpecs §2.6 with the rules S18 to S20; the rotation sequence was verified with the real tools (git-crypt 0.6.0, gpg 2.2.27) before it was frozen and is tested end to end in temporary repositories, with a second temporary `HOME` for another host.
- **Checks:** no step rested on the owner by hand; the tests use the real `gpg` and `git-crypt` in temporary repositories and a scratch `GNUPGHOME` per person.
- **Follow-ups, none started:** a typed flag on `GitCryptError` in place of the string match that chooses the tmpfs fallback; a direct import of the wallet names in `__init__.py`; `local-memory-clean-up` removing a leftover archive file (a flag). Part B of the request (the profile flag and its proof) stays outside sshKeyGen.
