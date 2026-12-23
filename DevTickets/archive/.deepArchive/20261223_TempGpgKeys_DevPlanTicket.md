# TempGpgKeys — temporary GPG keys per name: a person or account holds a GPG key for one repository until an end date, unlocks it from the key without a file, and the repository's own rotation takes the user away

*Created: 2026-12-23*

*Branch: HT-BETA*

> **The request.** The short ticket [final-cleanup-and-temp-gpg](../archive/.closedUserTicket/20261223_final-cleanup-and-temp-gpg.md) (the owner's choice of
> 2026-12-23: *Temporary GPG keys*) and wave 2 of `archive/20261223_TempKeys_DevPlanTicket.md` (section 7): *temporary GPG keys per name, reusing `gpg.py`
> and S19's throwaway home*. It comes after `HT-BETA_1-1_FinalCleanup`.

## Abstract — read this first

**The one-line version.** `genkey temp create --kind gpg` makes a GPG key for a name and one repository, with an end date, as `--kind ssh` (the
default) makes an ssh key. A session unlocks a git-crypt repository with it through `genkey temp unlock` or `temp run`, the secret going from its file
into a throwaway home on a tmpfs and nowhere else. At the end date the secret is taken away, and **the repository's own rotation**
(`crypt-remove-user`) is what closes the repository to that key: expiry revokes nothing already read.

**What this document is.** The request (above), what exists today (§1), what must hold (§2), the design (§3), the lanes, interfaces, waves and gates (§4),
the decisions with a proposed answer each (§5), acceptance (§6), the release (§7) and what is out of scope (§8).

**Why it exists.** A temporary ssh key serves a repository over ssh. A repository kept by git-crypt in GPG mode is opened by a GPG key, and a person or
account that works on it for a few hours should hold a key that ends, without a master password and without a key file left in the home.

**Who it is for.** The lead and the orchestrator of `implement TempGpgKeys`, and the owner.

```mermaid
graph TD
    CR["temp create --kind gpg<br/>--name N --repo R"] --> ST["DIR/N/OWNER/REPO/gpg/<br/>secret.gpg, public.gpg, meta.toml"]
    CR -->|"prints the public key and<br/>the crypt-add-user line"| ADM["the repository's admin adds it"]
    ST --> UN["temp unlock / temp run<br/>throwaway home on a tmpfs"]
    ST --> EX["revoke / expire:<br/>secret removed, tombstone kept"]
    EX -.->|"says: still a user until<br/>crypt-remove-user rotates the key"| ADM
```

## 1. What exists today (sshKeyGen 2.5.0)

- **`genkey temp`** (`temp.py`, `tempagent.py`, `cli.py`): ssh keys that end, in `<dir>/<name>/<owner>/<repo>/{key,key.pub,meta.toml}`, 0600 in 0700 folders, lifetime 1 minute to 30
  days (12 hours by default), no built-in owner (`--owner` or `GENKEY_TEMP_OWNER`), one agent per name, `revoke` and `expire` that take a key out of its agent before its files go and say the public key stays registered; `--dry-run` prints plain bash;
  `list` has a header and `--json`. Rules S21 to S24.
- **GPG mode** (`gpg.py`, 2.4.0): `throwaway_home` (a fresh 0700 folder on a tmpfs with `trust-model always`, the agent stopped and the folder overwritten and removed whatever happens, S19), `make_key(name)`, `add_user`,
  `remove_user` (the user's file removed **and the repository key rotated**, S20), `unlock(work_tree, record)` (the secret from stdin into a throwaway home, `git-crypt unlock` with no argument), `users`. The persistent
  GPG key of a repository is sealed in `<uid>.gpg.ukey` under the master password; **a temporary key is not**: it belongs to a session that has no master password.
- **Facts read with the real tools** (gpg 2.2.27, git-crypt 0.6.0 and 0.8.0, which agreed; G0, 2026-12-23): `--quick-generate-key ... seconds=<n>` gives the primary key an end date (the subkey has none); `git-crypt add-gpg-user` **refuses an ended key** (`Unusable public key`); a secret imported from stdin into a throwaway home unlocks; **an ended secret key still unlocks a repository it was added to before its end**, so **genkey's own check of `expires` is the only refusal of `temp unlock`**; after `crypt-remove-user` a fresh clone is closed to the ended key, an older commit is not (AdditionalSpecs 2.9).

## 2. What must hold

- **Same rules as the ssh temporary keys**: `--dir` required, never in a git work tree, not readable by others; lifetime 1 minute to 30 days (12 hours by default); no built-in owner; `--name` an opaque label; no network call and
  no token; `--dry-run` prints plain bash; **a key is taken out before its files go**; genkey never uses the caller's own agent.
- **The GPG secret rests only in `secret.gpg`, mode 0600 in a 0700 folder, with no passphrase** (it ends; a tmpfs folder is advised and not required, as for S21). It is never in `<uid>.gpg.ukey`, never in the UniversalKey,
  the archive or the wallet. It enters a throwaway home from **stdin** only (S19) and no other file, argument, environment value, log line or exception text holds it.
- **Expiry revokes nothing already read, and does not close the repository by itself.** The end date makes `expire` remove the secret and makes the key's own expiry refuse a **new** `add-gpg-user`; an ended secret key **still unlocks** a repository it was added to (verified), so `temp unlock` refuses an ended key by genkey's own check. It does **not** remove the user's file from a repository: that stays until
  `crypt-remove-user` removes it **and rotates the key** (S20). Every `revoke` and `expire` of a GPG key says so, with the exact command, and says that what the person already read and the old history stay readable.
- **genkey does not know the repository's folder**: a temporary key is for a repository by name. The admin adds and removes the user with the commands of 2.4.0 on their own clone; this plan adds no network and no automation across them.
- Vocabulary: person or account, repository, name; no profile, twin, account rule, login or git-identity word. No printed line pairs an e-mail with a uid (S15). The four existing rules S21 to S24 stay and are extended, not weakened.

## 3. The design

**3.1 One more kind.** `temp create --kind gpg|ssh` (default `ssh`, so every existing command line keeps its meaning). A GPG key lives in `PATH/<name>/<owner>/<repo>/gpg/`: `secret.gpg` (the exported secret key, 0600), `public.gpg` (the exported public key,
0644) and `meta.toml` (0600) with the fields of the ssh key plus `kind = "gpg"` and `fingerprint` (40 hex digits). The ssh files of the same repository stay in the folder above, so a name may hold both kinds for one repository. `revoked` or `expired` is added to
`meta.toml` and **`meta.toml` stays**, as for ssh keys.

**3.2 Making it.** `create --kind gpg` runs `make_key`-like generation in a throwaway home with the user-id `temp-<name>-<owner>-<repo>` (no e-mail), `default default` and **`seconds=<lifetime>`** as expiry (the key's own end), exports both halves,
writes the folder 0700 and the files, and prints: the repository and provider, the fingerprint, the armored public key, the end date, and the line to hand to the repository's admin
(`genkey crypt-add-user REPO --public-key FILE`, with `FILE` the saved `public.gpg`). A repository that already has a live GPG key under the name is refused. `--provider` is accepted and recorded, no host is involved.

**3.3 Using it.** `genkey temp unlock [REPO] --name N [--owner OWNER] [--repo R] --dir PATH [--remain MINUTES]`: the work tree `REPO` (`.` by default), the key found by name and repository (`OWNER/NAME` from `origin` or `--repo`), the secret read from `secret.gpg` into the throwaway
home, `git-crypt unlock`, then the **relock of S13** (a timer or the helper, never `--force`) at `--remain` minutes, **never later than the key's end date**. `genkey temp run [REPO] --name N --dir PATH -- COMMAND`: unlock, run with the caller's environment and folder, relock whatever the exit, exit with the
command's status (126, 127 and `128+s` as `crypt-run`). A key past its end date is refused (`<repo> key of <name> ended <date>: nothing unlocked`). No master password, no e-mail, no crypt store.

**3.4 Taking it back.** `revoke` and `expire` handle both kinds. For a GPG key: no agent to leave, so the secret `secret.gpg` and `public.gpg` are removed, the tombstone is written, and the lines end with
`warning: <fingerprint> is still a user of <owner>/<repo> until the repository's admin runs genkey crypt-remove-user REPO --gpg <fingerprint>: it keeps what it already read and the old history stays readable`. `list` shows both kinds: a **KIND** column appended at the end (`ssh`, `gpg`), `kind` in `--json`, the
AGENT column `-` for a GPG key.

## 4. Lanes

### 4.1 The interfaces the orchestrator freezes at G0

| # | Interface |
|---|---|
| T1 | `temp.py`: `TempKey.kind: str = "ssh"`, `create(..., kind="ssh")`, the GPG folder layout and `meta.toml` fields of 3.1, `list_keys`, `revoke`, `expire` handling both kinds, the warning text, the plan (dry-run bash) for a GPG key |
| T2 | `tempgpg.py`: `make_temp_key(name, owner, repo, lifetime, *, runner, base=None) -> tuple[bytes, bytes, str]` (secret, public, fingerprint), `unlock(work_tree, key: TempKey)`, `run(work_tree, key, argv, *, runner) -> int`, built on `gpg.throwaway_home` |
| T3 | The command lines `temp create --kind`, `temp unlock`, `temp run`, the printed lines, the refusals, the relock cap at the end date |

### 4.2 The lanes

Each lane is one worker in its own worktree and alone owns its files. **No lane touches the specs, the digest, the version files, the CHANGELOG or this ticket**: the orchestrator writes AdditionalSpecs (a subsection after 2.7, the rules S25 on, the digest, the CHANGELOG at release).
`cli.py` and `__init__.py` have one owner (L3).

| Lane | Owns, alone | Wave |
|---|---|---|
| **Orchestrator** (not a lane) | G0: the real run below, T1 to T3, the rules on the temporary GPG key and on expiry versus rotation | all |
| **L1 core** | `src/sshKeyGen/temp.py`, new `tests/test_temp_gpg.py` (fake runner and fixed clock) | W1 |
| **L2 gpg** | new `src/sshKeyGen/tempgpg.py`, new `tests/test_tempgpg.py` (the real `gpg` and `git-crypt` in temporary repositories, one scratch `GNUPGHOME` per person, no `gpg-agent` left) | W1 |
| **L3 cli** | `src/sshKeyGen/cli.py` (the group `temp`: `--kind`, `unlock`, `run`), `src/sshKeyGen/__init__.py`, `tests/test_cli_temp_gpg.py`, new `tests/test_e2e_temp_gpg.py` | W1 (stubs on T1, T2) |
| **L4 docs** | `docs/temp-keys.md`, a card `TUTOS/09_temp_gpg.md` (its name added to `CARDS` in `tests/test_tutorials.py` in the same lane; the card keeps the six parts and 100 lines), `TUTOS/README.md`, `README.md` | W1 |

### 4.3 Waves and gates

| Step | What | Gate |
|---|---|---|
| **G0** | The orchestrator runs, with the real `gpg` and `git-crypt` in temporary folders and scratch homes: a key with `seconds=<n>` and its end read back; `add-gpg-user` refusing it once ended; `git-crypt unlock` from a secret imported from **stdin** into a throwaway home; whether an **expired** secret key still unlocks a repository it was added to before (decryption with an expired key), and the same with a fresh clone after `crypt-remove-user`; then freezes T1 to T3 | the spec; `cgitsync status` errors=0 |
| **W1** | L1, L2, L3, L4 at once; L3 codes on stubs until L1 and L2 merge | per lane: lint and its tests |
| **G1** | The lead merges the four lanes | the full suite three times (`env -u SSH_AUTH_SOCK`), fixtures and `tests/vectors.toml` unchanged, `agentic --check`, `tree_integrity.py`, no `gpg-agent`, `ssh-agent` of ours or timer left; the end-to-end test below; release (§7) |

**The end-to-end test** is code (`tests/test_e2e_temp_gpg.py`, real `gpg`, `git-crypt` and `genkey temp` through `cli.main`, an injected clock, temporary homes, a second temporary `HOME` as another host): two temporary keys are made, the admin adds both with `crypt-add-user --public-key`, one session unlocks with `temp unlock`
and the other with `temp run`, then the clock passes one key's end: `expire` removes its secret and prints the warning with the command; the key is refused by `temp unlock`; the repository still lists the user until the admin runs `crypt-remove-user`, after which a fresh clone cannot be unlocked by that
key (kept in the test only as the copy it had made before) and the other key still unlocks; no `gpg-agent` and no throwaway folder are left.

## 5. Decisions for the owner (asked before the first edit; each with a proposed answer)

| # | Question | Proposed |
|---|---|---|
| D1 | How the kind is chosen: `temp create --kind gpg` on the existing group, or a new verb `temp gpg-create` | `--kind gpg|ssh` (default `ssh`): one set of verbs, every existing line unchanged |
| D2 | Where the temporary GPG secret rests: a 0600 file in the temp layout (as the ssh key, D3 of TempKeys), or sealed in `<uid>.gpg.ukey` | a 0600 file in the layout: a session has no master password, and the persistent file is the person's, not the session's |
| D3 | A passphrase on the temporary GPG key, and its own expiry date | no passphrase (it ends, S21's reasoning); **yes** an expiry equal to the lifetime, so a new `add-gpg-user` is refused after the end |
| D4 | The verbs that use it: `temp unlock` and `temp run`, or only `temp unlock` | both: `run` leaves no unlocked repository behind, as `crypt-run` |
| D5 | What `expire` does about the repository: remove the secret and print the exact `crypt-remove-user` command, or record the work tree and offer to rotate | remove and print: genkey does not know the folder and makes no change to a repository it was not pointed at |
| D6 | `list`: a KIND column appended at the end and a `kind` key in `--json`, or a separate listing | the column appended and the key: existing scripts that read the first columns keep working |
| D7 | The relock after `temp unlock`: the S13 default (5 minutes) capped at the end date, or none | S13's rules, capped at the end date |
| D8 | The release level | `MINOR` (2.7.0): new option values and two new verbs |

## 6. Acceptance

- `create --kind gpg` makes the folder 0700, `secret.gpg` 0600, `public.gpg`, `meta.toml` with `kind = "gpg"` and the fingerprint; the key's own expiry is the lifetime; a bare repository with no owner is refused; a live key for the same name and repository is refused; `--dir` rules as for ssh keys; the default kind is `ssh` and every ssh test passes unchanged.
- The secret is read from `secret.gpg` into the throwaway home from stdin only; no other file holds it; the throwaway folder and its `gpg-agent` are gone after every call, including a failing one.
- `temp unlock` and `temp run` unlock a repository the key was added to, relock it (never later than the end date), and refuse an ended key; `run` exits with the command's status.
- `expire` and `revoke` remove the secret and public files, write the tombstone, say that the key is still a user of the repository until `crypt-remove-user` rotates it, and give the command; `list` shows both kinds with the KIND column and the `kind` key.
- After `crypt-remove-user`, a fresh clone cannot be unlocked by a copy of the ended key; before it, it still can (said, not hidden).
- S15 to S24 hold; no printed line pairs an e-mail with a uid; no profile, twin, account, login or git-identity word is in the new code or documents (the grep test of S24 is extended to the new files).
- Fixtures and `tests/vectors.toml` open unchanged; `pixi run lint`, `pixi run test`, `cgitsync status` errors=0; only the owner's own agent runs afterwards.

## 7. Release

One release after `FinalCleanup`'s, **`MINOR` 2.7.0**: a new value of an option and two new verbs; no option, command or file of 2.6.0 changes, the `list` column is appended.

## 8. Out of scope

Registering a key anywhere; adding or removing a user of a repository on the caller's behalf or across machines; a network call; the persistent GPG key of a repository (2.4.0, `<uid>.gpg.ukey`); a passphrase on the temporary key; signing; a recorded work tree path;
any other project's vocabulary; any step that waits for the owner by hand.

## 9. Delivered (written when the ticket was archived, 2026-12-23)

- **Delivered in release 2.7.0:** `temp create --kind gpg|ssh`, `temp unlock`, `temp run`, `revoke --kind`, the KIND column and `kind` json key; `tempgpg.py`; card 09, docs, AdditionalSpecs 2.9 with S26 to S28 and the digest.
- **Review:** one blocking defect (the fallback timer of `temp run` was cancelled even when the relock was skipped) was fixed and tested; an ended key on an open repository now says ended. The dry-run heredoc keeps a literal fingerprint placeholder, frozen in 2.9.
- **Said plainly:** an ended GPG key still unlocks a repository it was added to; the end date is genkey's own; only `crypt-remove-user` rotation closes it.
- **Follow-ups, none started:** make `fmt` and `utc` public instead of the private `temp._fmt` and `temp._utc` imports; `cli._temp_cap` should call `tempgpg.relock_minutes`; from FinalCleanup, a plain import of `ARCHIVE_KIND` in `cli.py` and the unused `CleanOptions` twin in `cleanup/report.py`.
