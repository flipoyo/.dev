# GitCryptGpg — git-crypt in GPG mode so that no key is left on a host, and an id class flagging each key pro or perso

*Created: 2026-12-20*

*Branch: HT-BETA*

> **Dropped — 2026-12-22, owner's decision.** Rewritten the same day as `HT-BETA_2-1_DEV4_GitCryptGpg`, still rank 2-1, with part A only (git-crypt in GPG mode): part B (an `id` class flagging each key `pro` or `perso`, and its proof to a host) leaves sshKeyGen, which has nothing to do with profiles or with another project's vocabulary, and `HT-BETA_1-2_DEV4_HostKeys` no longer freezes a `profile` field, `PROFILES` or `check_profile`.

*Revised: 2026-12-20 — the pile is regrouped around DEV4's tickets (owner). What this plan needs first is now DEV4's own and comes before it: `HT-BETA_1-1_DEV4_GenkeySecretHandling` (the blob seal, `genkey identity list`) and `HT-BETA_1-2_DEV4_HostKeys` (the index file `<uid>.id.ukey`, and in it the `profile` field with `PROFILES` and `check_profile`, frozen there so that GitIdentities and this plan use one word). D4 is answered by that freeze; I1 becomes HostKeys' interface, which this plan extends to the crypt store; a new D8 asks the name of the option, since `create --profile` already names a part of a key name*

> **The request — 2026-12-14, completed 2026-12-16** (short ticket `git-crypt-gpg`, from adminSys,
> roadmap TowardsHTBS step 2, received by transfer on 2026-12-20; closed as
> `archive/.closedUserTicket/20261220_git-crypt-gpg.md`, whose text is the request in full).
> Point 1: git-crypt in GPG mode, each person and each twin account a GPG user of the repository,
> genkey managing the GPG keys (making them, keeping them in the UniversalKey, `git-crypt
> add-gpg-user`, removal by rotation, the move of the proof-of-concept repositories from the
> symmetric key), so that HTBS's sensitive-data repository and the secrets repository are unlocked
> on HTB1 by GPG users only. Point 2: an `id` class in genkey carrying `pro` or `perso`, checkable by
> a host or a gate without trusting the user's word, `genkey create --profile pro|perso`, shown by
> `list` and by the identity help.

## Abstract — read this first

**The one-line version.** Two parts. Part A: genkey makes and keeps GPG keys and runs git-crypt's
GPG mode, so no shared key file exists on a host. Part B: every key genkey makes or holds carries a
profile `pro` or `perso`, and a host or gate can verify it.

**What this document is.** The request (above), what exists today (§1), the design (§2), the lanes,
interfaces, waves and gates (§3), the decisions for the owner (§4), acceptance (§5) and what is out
of scope (§6).

**Why it exists.** A symmetric key that passes through a host can be copied there. GPG mode keeps
each person's private key in their own store. The profile separates pro and perso across the
infrastructure, and a key comment can be edited by anyone.

**Who it is for.** The lead and the orchestrator of `implement GitCryptGpg`, DEV4 in the roadmap
TowardsHTBS (step 2, priority 2, no deadline), and the owner.

**What you need to do with it.** Status in the roadmap: `waiting` for DEV4's own earlier tickets,
`HT-BETA_1-1_DEV4_GenkeySecretHandling` and the first wave of `HT-BETA_1-2_DEV4_HostKeys`; it
unblocks `identity-profiles` and `TowardsHtbsCheck`. Part A needs only them. Part B's check by a host
cannot be finished until atCGS's `htbs-on-atcgs` point 4 (DEV3, status `waiting`) decides how the
profile is proven (D2); the flag, its option (D8), `list` and the migration need only HostKeys.
Answer §4 when `implement GitCryptGpg` starts.

```mermaid
graph LR
    G["GPG key per person<br/>and twin account"] --> U["sealed store<br/>uid.crypt.ukey"]
    U -->|"add-gpg-user, rotation"| R["repository<br/>GPG mode"]
    R --> H["HTBS data and secrets<br/>unlocked on HTB1"]
    P["id class<br/>pro or perso"] --> K["every key flagged"]
    K -->|"proof by D2"| C["host or gate checks"]
    A["atCGS htbs-on-atcgs point 4"] -.->|"waits"| C

    classDef free fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    classDef wait fill:#E0E0E0,color:#222,stroke:#777,stroke-width:1px;
    class G,U,R,H,P,K free;
    class A,C wait;
```

---

## 1. What exists today (sshKeyGen 1.4.0)

- `gitcrypt.py`: symmetric mode only; the key sits in `.git/git-crypt/` until `crypt-lock`; sealed
  files stay in `~/.cgs/.ukey/` until removed by hand.
- `keygen.py`: ssh keys with a comment. `--profile` on `create` is a free part of the key name
  (`id_ed25519_github_<host>_perso`), not a flag (D8).
- After HostKeys (1-2): each key's index record has a `profile` field (`pro`, `perso`, absent for
  unset), with `PROFILES` and `check_profile`, and nothing sets it. GitIdentities (1-3) gives an
  identity a `kind` in the same words.
- After GenkeySecretHandling (1-1): `genkey identity list`, which shows each key of an identity.
- No GPG code.

## 2. The design

**Part A, GPG mode.**
1. `genkey gpg-create`, `gpg-list`: make a GPG key per person or twin account, seal its secret part
   in the crypt store `<uid>.crypt.ukey`, publish the public part. No GPG secret key is written
   outside the sealed store except in a throwaway `GNUPGHOME` on a `tmpfs`, wiped at the end.
2. `crypt-add-user REPO --gpg KEYID` wraps `git-crypt add-gpg-user`; `crypt-remove-user` rotates
   the repository key and re-encrypts, since git-crypt has no removal.
3. `crypt-migrate REPO` moves a repository from the symmetric key of the store to GPG users, then
   removes the symmetric key from the store and from any host.
4. `crypt-users` lists, per twin, who is a user of which repository (adminSys's GateLevels may
   read it).

**Part B, the id class.**
1. A profile `pro` or `perso` stored with each key: for an ssh key in HostKeys' index field, for a
   git-crypt or GPG key in a new field of its crypt store record; never in the UniversalKey bytes
   (atCGS's format).
2. `genkey create` takes the flag (its option is D8); `list` and `genkey identity list` show it;
   `genkey profile set NAME pro|perso` gives it once to each older key.
3. The proof a host can check: an ssh certificate carrying the profile in a principal or an
   extension, or the profile published with the public key in atCGS's register (D2).

## 3. Lanes

### 3.1 The interfaces the orchestrator freezes at G0

| Interface | Frozen | Who needs it |
|---|---|---|
| **I1 — profile** | frozen by HostKeys: `PROFILES = ("pro", "perso")`, `check_profile(p) -> str`, the index field `profile`; frozen here: the crypt store record's `profile` field, `set_profile(kg, name, profile)` | L2, L3, L4 |
| **I2 — gpg result** | `GpgKey(keyid, fingerprint, user)` and the functions of Part A 1 to 3 as signatures with `GpgError` | L1, L3 |

### 3.2 The lanes

Each lane is one worker in its own worktree and alone owns its files. No lane touches the version
files, the CHANGELOG heading, this ticket or the specs. `cli.py` has one owner (L3).

| Lane | Holds | Owns | Waits for |
|---|---|---|---|
| **Orchestrator** (not a lane) | Before G0: checks that GenkeySecretHandling and HostKeys' first wave have landed. G0: freezes I1's crypt store part and I2; quotes each lane, then the whole; bumps; CHANGELOG; records; archives | specs, this ticket | §4 answered; D2 for the proof (L2 only) |
| **L1 gpg** | Part A 1 to 4 | new `src/sshKeyGen/gpg.py`, `src/sshKeyGen/gitcrypt.py`, new `tests/test_gpg.py`, `tests/test_gitcrypt_gpg.py` | G0 |
| **L2 profile** | Part B 1 and 2: setting the field in the index and the crypt store, `profile set`, the column of `identity list` | `src/sshKeyGen/keygen.py` (the crypt store record), `src/sshKeyGen/index.py` (setting only), `src/sshKeyGen/identity.py` (the column), new `tests/test_profile.py` | G0 |
| **L3 cli** | the flag of D8, `gpg-*`, `crypt-add-user`, `crypt-remove-user`, `crypt-migrate`, `crypt-users`, `profile set`, help, refusals before any write | `src/sshKeyGen/cli.py`, `src/sshKeyGen/__init__.py`, new `tests/test_cli_gpg.py` | G0; stubs on I1 and I2 |
| **L4 proof** | Part B 3, the host-checkable proof | new `src/sshKeyGen/proof.py`, new `tests/test_proof.py` | D2, and atCGS's decision in `htbs-on-atcgs` point 4 |
| **L5 docs** | a card on GPG mode and a step on profiles; what is guaranteed | `TUTOS/`, `docs/`, `README.md`, CHANGELOG prose | G0 |

### 3.3 Waves and gates

| Step | What | Gate |
|---|---|---|
| **Before G0** | GenkeySecretHandling archived; HostKeys past its G1 | the blob seal, `identity list` and the index field in `HT-BETA` |
| **G0** | Orchestrator, after §4 | I1 and I2 in AdditionalSpecs; `cgitsync status` errors=0 |
| **W1** | L1, L2, L3, L5 at once | per lane: lint and its tests; GPG tests in a scratch `GNUPGHOME` |
| **W2** | L4, after atCGS decides | its tests; the proof read by a stub gate |
| **G1** | The lead merges L1, L2, L4, L3, L5 into `HT-BETA` | whole suite, fixtures open unchanged; tutorials test; an end-to-end test with a real git-crypt in a temporary repository and a fake host (a second temporary `HOME`): data and secrets unlocked by GPG users only, no symmetric key left; release |

## 4. Decisions for the owner (asked before the first edit)

| # | Question | Proposed |
|---|---|---|
| D1 | Where a GPG secret key lives | in the sealed crypt store, never in the UniversalKey bytes (atCGS's format) |
| D2 | The host-checkable proof of a profile | an ssh certificate with the profile as an extension; the register as fallback; decided with atCGS in `htbs-on-atcgs` point 4 |
| D3 | The `id` flag on keys made before this class | `genkey profile set` once; unflagged keys listed as `unset`, refused by a gate that asks a profile |
| D4 | The same word as GitIdentities' profile | answered by the regrouping (owner, 2026-12-20): one field `profile`, frozen by HostKeys |
| D5 | Removing a GPG user | rotate the key and re-encrypt, with a printed warning that old clones still hold the old key |
| D6 | When to move the repositories of the proof of concept | after HTBS runs on HTB1 with the symmetric key, never before the owner says |
| D7 | Release number | MINOR, numbered by the orchestrator at G1 |
| D8 | The option that sets the flag, since `create --profile` already names a part of the key name: a new option (`--id pro\|perso`, the request's word for the class), or `--profile` setting the flag too when its value is `pro` or `perso` | a new option `--id`: no key name or existing command changes |

## 5. Acceptance

- A GPG user is added to and removed from a test repository, and each unlocks only while a user.
- `crypt-migrate` leaves no symmetric key in the store or on the host (tests, with a real git-crypt in a temporary repository).
- Every key genkey makes carries a profile; `list` shows it; older keys get one by `profile set`.
- A host or gate checks a profile without the user's word (once D2 is decided).
- Fixtures and `tests/vectors.toml` open unchanged; `pixi run lint`, `pixi run test`, `cgitsync status`
  errors=0.

## 6. Out of scope

- The secrets handling of `HT-BETA_1-1_DEV4_GenkeySecretHandling` (no file, no clipboard, relock,
  backup), and the index file itself (`HT-BETA_1-2_DEV4_HostKeys`).
- What a level opens on a host (adminSys's GateLevels) and atCGS's gate (`htbs-on-atcgs`).
- Any change of the UniversalKey bytes.
