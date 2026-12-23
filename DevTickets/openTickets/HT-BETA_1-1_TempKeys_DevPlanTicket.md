# TempKeys — genkey makes temporary ssh keys per name for chosen repositories, and an agent gives them to a session for a lifetime

*Created: 2026-12-22*

*Branch: HT-BETA*

> **The request.** The short ticket [genkey-temp-keys](../archive/.closedUserTicket/20261222_genkey-temp-keys.md),
> received by transfer on 2026-12-22 from the roadmap TowardsHTBS (its text is the request in full): temporary keys, one
> set per **name** (a short word the caller gives), for repositories the caller lists, by default on `github.com` under
> the owner or group `htas1`; they expire, they can be revoked before, and an agent serves them to a session for a
> lifetime, so that the session never holds a private key in its home. Every command also prints the plain bash it would run.

> **Owner answers.**
> - **2026-12-22, before writing:** **D5** genkey **prints** the public half and the repository it is for; the caller registers it at
>   the provider. genkey holds no provider token and makes no network call. **D6** wave 1 is **ssh keys only**; temporary GPG keys are
>   a second wave.
> - **2026-12-22, the vocabulary:** sshKeyGen knows no profile, no twin, no account rule and no login. The caller's word is one
>   **name** (`--name`, the shape of a label); what it stands for is never read by genkey.

## Abstract — read this first

**The one-line version.** `genkey temp create` makes an ssh key for a name and a repository, with an end date; `list`, `revoke` and `expire` manage
them; `genkey temp agent` starts an ssh agent that holds the keys of the names asked, for a lifetime, and prints the socket and the `ssh_config`
lines that pick the right key for each repository. All of it has `--dry-run`, which prints the plain bash.

**What this document is.** The request (above), what exists today (§1), the design (§2), the lanes, interfaces, waves and gates (§3), the
decisions (§4), acceptance (§5) and what is out of scope (§6).

**Why it exists.** A key a person holds can be copied and outlives its use. A key that is made for one name and one repository, served by an
agent, and gone at its end date, can be given to whoever runs a job and taken back by waiting.

**Who it is for.** The lead and the orchestrator of `implement TempKeys`, and the owner.

```mermaid
graph TD
    CR["genkey temp create<br/>--name N --repo R --lifetime T"] --> ST["DIR/N/R/<br/>key, key.pub, meta"]
    ST --> LS["list / revoke / expire"]
    ST --> AG["genkey temp agent --name N<br/>ssh-agent, ssh-add -t"]
    AG --> SO["socket + ssh_config lines<br/>one alias per repository"]
    CR -->|"prints the public half"| REG["the caller registers it<br/>at the provider (D5)"]
```

## 1. What exists today (sshKeyGen 2.4.0)

- `keygen.py`: `check_label` (1 to 16 lower case letters and digits, no meaning), `check_repo` (`OWNER/NAME`), `deploy_host(platform, repo)` (the alias
  `github-<name>`: one deploy key opens one repository, so each needs its own `Host`), `_write_private` (mode 0600 from the first byte),
  `inside_git_worktree`, and `KeyGen.add_to_agent(key, lifetime=...)`, which pipes a key to `ssh-add -t -` and writes nothing to disk.
- `sshconfig.py`: `write_part`, `read_part`, `outside_part`: genkey's marked part of `~/.ssh/config`.
- The UniversalKey and its sealed files hold **derived** keys of one person. A temporary key is **random**, belongs to no UniversalKey and
  is never in the archive or the wallet: it ends.

## 2. The design

**Layout (I2).** The caller gives `--dir PATH` (required; refused inside a git work tree). genkey makes, mode `0700`, `PATH/<name>/<repo-slug>/` with
`key` (ed25519, mode `0600`, no passphrase), `key.pub` and `meta.toml`: `name`, `repo` (`OWNER/NAME`), `provider`, `created` and `expires` (UTC, ISO 8601), `serial`.
genkey never changes an owner, a group or an ACL: the caller does, after `create`.

**Commands (I1).** `genkey temp create --name N --repo R [--repo R ...] [--provider github] [--owner htas1] --lifetime T --dir PATH [--dry-run]`:
one key **per repository** (a provider accepts one deploy key on one repository). A bare `R` means `OWNER/R`, with the defaults `github.com` and `htas1`.
`--lifetime` is `30m`, `12h` or `7d`, at most `30d`. It prints, per key, the repository, the public line and the end date.
`genkey temp list [--name N] [--dir PATH] [--json]`: name, repository, fingerprint, end date, and `expired` or `revoked`.
`genkey temp revoke --name N [--repo R]` removes the key files at once; `genkey temp expire` removes every key whose end date has passed and says what it removed.
`genkey temp agent --name N [--name M ...] --dir PATH [--lifetime T] [--dry-run]`: starts `ssh-agent -a PATH/<name>.sock`, adds every live key of the
names asked with `ssh-add -t <seconds to its end>`, prints `SSH_AUTH_SOCK=...` and the `ssh_config` lines (I3), and returns; a name not asked is not served.

**The `ssh_config` lines (I3).** One `Host` per repository: `Host github-<repo-slug>`, `HostName github.com`, `User git`, `IdentityFile <key.pub>`,
`IdentitiesOnly yes`, `IdentityAgent <socket>`. The agent picks the key by its public file, so two repositories never meet the wrong key. They are
printed, or written to `--ssh-config FILE`, never to `~/.ssh/config`.

**By hand.** `--dry-run` prints `ssh-keygen -t ed25519 -N '' -f ...`, `ssh-agent -a ...`, `ssh-add -t ...`. A key made by hand in the same layout, with its `meta.toml`, is read by
`list` and the agent. This is the path when the tool is out of service.

## 3. Lanes

### 3.1 The interfaces the orchestrator freezes at G0

- **I1** the module `sshKeyGen/temp.py`: `create(dir, name, repos, lifetime, provider, owner, now)`, `list_keys(dir, name)`, `revoke(...)`, `expire(dir, now)`, with
  an injected clock and an injected runner for `ssh-keygen`, so tests need no sleep.
- **I2** the layout and `meta.toml` of §2. **I3** the `ssh_config` lines of §2 and the agent's socket path `PATH/<name>.sock`.

### 3.2 The lanes

| Lane | Owns, alone | Waits for |
|---|---|---|
| L1 core | `src/sshKeyGen/temp.py`, `tests/test_temp.py` | G0 |
| L2 agent | `src/sshKeyGen/tempagent.py`, `tests/test_temp_agent.py` (a real `ssh-agent` and `ssh-keygen` in a temporary folder) | G0, I1 as a stub |
| L3 CLI | `src/sshKeyGen/cli.py` (the group `temp`), `__init__.py` exports, `tests/test_cli_temp.py` | G0 |
| L4 docs | `AdditionalSpecs.md` §2.7 and rules S21 to S24, `docs/temp-keys.md`, a card, the digest, `CHANGELOG.md` | G0 |

`cli.py` is one lane's: only L3 edits it.

### 3.3 Waves and gates

- **G0** the orchestrator freezes I1 to I3 in the spec, after one real run of `ssh-keygen`, `ssh-agent` and `ssh-add -t` in a temporary folder (not run when this plan was written).
- **Wave 1 (L1 to L4).** Gate G1: the acceptance of §5 passes with the real tools; the release is a `MINOR`, **2.5.0**.
- **Wave 2.** Temporary GPG keys per name, reusing `gpg.py` and S19's throwaway home; a plan of its own if wave 1's answers change.

## 4. Decisions

Settled above: D5, D6. For the owner, before `implement TempKeys`:

- **D1** the flag is `--name`, one word of the shape of a label; HostKeys's `--level` keeps its own meaning (a server's alias). *Proposed.*
- **D2** the default lifetime is `12h`, the longest `30d`. *Proposed.*
- **D3** the private key is **plain, mode `0600`, in a `0700` folder**, no passphrase: its protection is its place and its end date, and a folder on a tmpfs is advised (genkey says so, and does not refuse,
  unlike S19: a service keeps these folders across a session). The other choice, sealing each key with the blob seal, needs the master password at every `agent`. *Proposed: plain.*
- **D4** the agent runs as **the account that works**, so it is that account that reads the key folder: an ssh agent serves only its own user. genkey makes the folder and does not change who owns it.
  *Stated, not asked.*
- **D7** `revoke` removes local files only and prints that the public key stays registered at the provider until the caller removes it (D5). *Proposed.*

## 5. Acceptance

| # | Check |
|---|---|
| 1 | `create` makes one key per repository, files `0600`, folders `0700`, `meta.toml` as I2; a bare repository gets `github.com` and `htas1` |
| 2 | A `--dir` inside a git work tree is refused before anything is written |
| 3 | `--lifetime` over `30d`, zero or malformed is refused; the end date is `now + lifetime` with the injected clock |
| 4 | `list` shows each key, `expired` and `revoked` included; `--json` is stable |
| 5 | `expire` removes exactly the keys past their end date; `revoke` removes one name or one repository |
| 6 | `agent` holds the live keys of the names asked and none other, each with `ssh-add -t` to its end date (real `ssh-agent`) |
| 7 | The `ssh_config` lines of I3 make `ssh -F ... github-<repo> -G` pick that repository's key |
| 8 | `--dry-run` writes nothing and prints plain bash that, run by hand, gives the same layout |
| 9 | A key made by hand in the layout is listed and served |
| 10 | The new modules and docs hold no word of a profile, a twin, an account or a login (a test greps them) |

## 6. Out of scope

Registering a key at a provider (D5); changing an owner, a group or an ACL; which names exist and which repositories each name gets (the caller's);
temporary GPG keys (wave 2); anything in the UniversalKey, the archive or the wallet.
