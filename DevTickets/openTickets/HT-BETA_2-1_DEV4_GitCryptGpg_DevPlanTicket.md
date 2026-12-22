# GitCryptGpg — git-crypt in GPG mode, so that no shared key file is left on a host

*Created: 2026-12-22*

*Branch: HT-BETA*

> **The request — 2026-12-14, completed 2026-12-16** (short ticket `git-crypt-gpg`, from another
> project's roadmap, received by transfer on 2026-12-20; closed as
> `archive/.closedUserTicket/20261220_git-crypt-gpg.md`, whose text is the request in full). Its
> point 1 is this plan: git-crypt in GPG mode, each person and each twin account a GPG user of the
> repository, genkey managing the GPG keys (making them, keeping them sealed, `git-crypt add-gpg-user`,
> removal by rotation, the move of the proof-of-concept repositories from the symmetric key), so that
> a sensitive-data repository and a secrets repository are unlocked on a host by GPG users only.
> Its point 2 (an `id` class carrying `pro` or `perso`, checkable by a host or a gate) is **not**
> this plan's: see §6.

> **Owner answers.**
> - **2026-12-20, the pile regrouped around DEV4's tickets:** this plan comes after
>   `HT-BETA_1-1_DEV4_GenkeySecretHandling` (delivered: 2.1.0) and `HT-BETA_1-2_DEV4_HostKeys`.
> - **2026-12-22, the plan is rewritten, in English from now on, with part A only.** sshKeyGen has
>   nothing to do with profiles or with another project's vocabulary: it is a library-boundary
>   (sealing) problem. Part B (the `pro` or `perso` flag and its proof to a host) **leaves
>   sshKeyGen**; `HT-BETA_1-2_DEV4_HostKeys` no longer freezes a `profile` field, `PROFILES` or
>   `check_profile`, so this plan depends on none of them. No step of this plan rests on the owner
>   doing something by hand: GPG and git-crypt are tested with the real tools in temporary
>   repositories and a scratch `GNUPGHOME`, and a second temporary `HOME` stands for another host.
>   The previous version is `archive/20261222_GitCryptGpg_DevPlanTicket.md`.

## Abstract — read this first

**The one-line version.** genkey makes and keeps GPG keys and runs git-crypt's GPG mode, so a
repository is unlocked by its GPG users and no shared key file exists on a host.

**What this document is.** The request (above), what exists today (§1), the design (§2), the lanes,
interfaces, waves and gates (§3), the decisions (§4), acceptance (§5) and what is out of scope (§6).

**Why it exists.** A symmetric key that passes through a host can be copied there. GPG mode keeps
each person's private key in their own sealed store.

**Who it is for.** The lead and the orchestrator of `implement GitCryptGpg`, DEV4 in the roadmap
TowardsHTBS (step 2, priority 2, no deadline), and the owner.

**What you need to do with it.** `HT-BETA_1-1_DEV4_GenkeySecretHandling` is delivered; wait for
`HT-BETA_1-2_DEV4_HostKeys` to be merged only because the two plans share `cli.py` and `__init__.py`
(HostKeys' lane owns them first). Nothing else waits. Answer §4 when `implement GitCryptGpg` starts.

```mermaid
graph LR
    G["GPG key per person<br/>and twin account"] --> U["sealed store<br/>uid.crypt.ukey"]
    U -->|"add-gpg-user, rotation"| R["repository<br/>GPG mode"]
    R --> H["data and secrets repositories<br/>unlocked on a host by GPG users only"]
    M["crypt-migrate"] -->|"removes the symmetric key"| R

    classDef free fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class G,U,R,H,M free;
```

---

## 1. What exists today (sshKeyGen 2.1.0)

- `gitcrypt.py`: symmetric mode only; the key travels on git-crypt's stdin, sits in `.git/git-crypt/`
  until the relock (`crypt-unlock --remain`, `crypt-run`, `crypt-lock`), and `crypt-add --from-wallet`
  takes it from the wallet with no file.
- The crypt store `<uid>.crypt.ukey` holds `[{name, key}]` sealed under `gk/crypt/v1`; atCGS never opens
  it. The sealed files stay in `~/.cgs/.ukey/` until removed.
- The fake wallet `tests/fakes/bw` and the guard of `tests/conftest.py` (no real timer) exist.
- No GPG code.

## 2. The design

1. `genkey gpg-create`, `gpg-list`: make a GPG key per person or twin account, seal its secret part
   in the crypt store `<uid>.crypt.ukey`, publish the public part. No GPG secret key is written
   outside the sealed store except in a throwaway `GNUPGHOME` on a `tmpfs`, wiped at the end.
2. `crypt-add-user REPO --gpg KEYID` wraps `git-crypt add-gpg-user`; `crypt-remove-user` rotates
   the repository key and re-encrypts, since git-crypt has no removal.
3. `crypt-migrate REPO` moves a repository from the symmetric key of the store to GPG users, then
   removes the symmetric key from the store and from any host.
4. `crypt-users` lists, per twin, who is a user of which repository.

## 3. Lanes

### 3.1 The interfaces the orchestrator freezes at G0

| Interface | Frozen | Who needs it |
|---|---|---|
| **I1 — the crypt store record of a GPG key** | a record kind in the crypt store payload for a GPG secret key (`name`, `keyid`, `fingerprint`, `user`, the sealed secret part), the existing `[{name, key}]` records read as before, `KeyGen.crypt_*` additions as signatures | L1, L2 |
| **I2 — gpg result** | `GpgKey(keyid, fingerprint, user)` and the functions of §2 1 to 3 as signatures with `GpgError` | L1, L2 |

### 3.2 The lanes

Each lane is one worker in its own worktree and alone owns its files. No lane touches the version
files, the CHANGELOG heading, this ticket or the specs. `cli.py` has one owner (L2).

| Lane | Holds | Owns, alone | Waits for |
|---|---|---|---|
| **Orchestrator** (not a lane) | G0: freezes I1 and I2 in AdditionalSpecs, writes the rule on the GPG secret key (numbered at G0), updates the digest; quotes each lane, then the whole; bumps; CHANGELOG; records; archives | specs, this ticket | §4 answered |
| **L1 gpg** | §2 1 to 4: making, listing, sealing a GPG key; `add-gpg-user`, removal by rotation, migration; the crypt store record of I1 | new `src/sshKeyGen/gpg.py`, `src/sshKeyGen/gitcrypt.py`, `src/sshKeyGen/keygen.py` (the crypt store record only), new `tests/test_gpg.py`, `tests/test_gitcrypt_gpg.py` | G0 |
| **L2 cli** | `gpg-create`, `gpg-list`, `crypt-add-user`, `crypt-remove-user`, `crypt-migrate`, `crypt-users`, help, refusals before any write | `src/sshKeyGen/cli.py`, `src/sshKeyGen/__init__.py`, new `tests/test_cli_gpg.py` | G0; stubs on I1 and I2 |
| **L3 docs** | a card on GPG mode; what is guaranteed | `TUTOS/`, `docs/`, `README.md`, CHANGELOG prose | G0 |

### 3.3 Waves and gates

| Step | What | Gate |
|---|---|---|
| **Before G0** | GenkeySecretHandling delivered; HostKeys merged (shared `cli.py`) | the blob seal and the relock are in `HT-BETA` |
| **G0** | Orchestrator, after §4 | I1 and I2 in AdditionalSpecs; `cgitsync status` errors=0 |
| **W1** | L1, L2, L3 at once | per lane: lint and its tests; GPG tests with the real `gpg` in a scratch `GNUPGHOME` |
| **G1** | The lead merges L1, L2, L3 into `HT-BETA` | whole suite, fixtures open unchanged; tutorials test; an end-to-end test with a real git-crypt and a real `gpg` in a temporary repository and a second temporary `HOME` for another host: the data and secrets repositories unlocked by GPG users only, no symmetric key left in the store or on the host; release (§4 D4) |

## 4. Decisions

All answered by the proposals below unless the owner says otherwise when `implement GitCryptGpg` starts.

| # | Question | Proposed |
|---|---|---|
| D1 | Where a GPG secret key lives | in the sealed crypt store, never in the UniversalKey bytes |
| D2 | Removing a GPG user | rotate the key and re-encrypt, with a printed warning that old clones still hold the old key |
| D3 | Release number | `MINOR`, numbered by the orchestrator at G1 |

## 5. Acceptance

- A GPG user is added to and removed from a test repository, and each unlocks only while a user.
- `crypt-migrate` leaves no symmetric key in the store or on the host (tests, with a real git-crypt in a temporary repository).
- No GPG secret key is written outside the sealed store, except in a throwaway `GNUPGHOME` on a `tmpfs`, removed whatever happens; no secret in an argument, an environment value, a log line, an exception text or a file left behind.
- No printed line pairs an e-mail with a uid (S15).
- Fixtures and `tests/vectors.toml` open unchanged; `pixi run lint`, `pixi run test`,
  `cgitsync status` errors=0.

## 6. Out of scope

- **Part B of the request, moved out of sshKeyGen (owner, 2026-12-22):** an `id` class carrying `pro`
  or `perso` on every key genkey makes or holds, `genkey create --profile pro|perso` (or an option
  of its own), `list` and the identity help showing it, `genkey profile set NAME pro|perso` for older
  keys, and the proof a host or gate can check without trusting the user's word (an ssh certificate
  carrying the profile in a principal or an extension, or the profile published with the public
  key in a register). sshKeyGen has nothing to do with profiles. The key name's profile slot stays as
  in 1.0.0. The project that owns the profile and its proof is not named in this tree for certain:
  the owner names it, and the text above is what to hand it.
- The secrets handling of `HT-BETA_1-1_DEV4_GenkeySecretHandling` (delivered) and the index file
  of `HT-BETA_1-2_DEV4_HostKeys`.
- What a level or account opens on a host and any gate vocabulary: other projects'.
- Moving a proof-of-concept repository off the symmetric key is the operators' act with
  `crypt-migrate`, not a step of this plan. Any change of the UniversalKey bytes.
