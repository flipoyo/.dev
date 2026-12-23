# TempKeys — genkey makes temporary ssh keys per name for chosen repositories, and an agent gives them to a session for a lifetime

*Created: 2026-12-22*

*Branch: HT-BETA*

> **The request.** The short ticket [genkey-temp-keys](../archive/.closedUserTicket/20261222_genkey-temp-keys.md),
> received by transfer on 2026-12-22 from the roadmap TowardsHTBS (its text is the request in full): temporary keys, one
> set per **name** (a short word the caller gives), for repositories the caller lists, by default on `github.com`; they expire,
> they can be revoked before, and an agent serves them to a session for a lifetime, so that the session never holds a private
> key in its home. Every command also prints the plain bash it would run.

> **Owner answers.**
> - **2026-12-22, before writing:** **D5** genkey **prints** the public half and the repository it is for; the caller registers it at
>   the provider. genkey holds no provider token and makes no network call. **D6** wave 1 is **ssh keys only**; temporary GPG keys are
>   a second wave.
> - **2026-12-22, the vocabulary:** sshKeyGen knows no profile, no twin, no account rule and no login. The caller's word is one
>   **name** (`--name`, the shape of a label); what it stands for is never read by genkey.
> - **2026-12-23, `implement TempKeys` started, answers:** **D1** the flag is `--name`, one short word of the shape of a label
>   (1 to 16 lower case letters and digits, no meaning to genkey; HostKeys's `--level` keeps its own meaning). **D2** the default
>   lifetime is `12h`, the longest `30d` (`30m`, `12h`, `7d` forms; zero, malformed or over `30d` refused). **D3** the private key is
>   **plain**, mode `0600` in a `0700` folder, no passphrase; genkey advises a tmpfs folder and does not refuse. **D7** `revoke`
>   removes local files only and prints that the public key stays registered at the provider until the caller removes it.
>   **The default owner is not in the code:** there is no built-in owner. A bare repository name needs `--owner` or the environment
>   value `GENKEY_TEMP_OWNER`; without either, a bare name is refused (`OWNER/NAME` always works). The provider default stays
>   `github` (github.com). Every test uses `org1`.
> - **2026-12-23, found by the orchestrator, decided here:** (a) `revoke` and `expire` also take the key **out of the agents genkey
>   started** (§2.3): removing files alone would leave a revoked key served from memory. (b) The alias and the folder of a key are
>   unique per name, owner and repository (§2). (c) The one real run of `ssh-keygen`, `ssh-agent`, `ssh-add` and `ssh` with a real
>   `sshd` on the loopback was made before the interfaces were frozen (§3.3).

## Abstract — read this first

**The one-line version.** `genkey temp create` makes an ssh key for a name and a repository, with an end date; `list`, `revoke` and `expire` manage
them; `genkey temp agent` starts an ssh agent per name that holds the live keys of that name, for a lifetime, and prints the socket and the `ssh_config`
lines that pick the right key for each repository. All of it has `--dry-run`, which prints the plain bash.

**What this document is.** The request (above), what exists today (§1), the design (§2), the lanes, interfaces, waves and gates (§3), the
decisions (§4), acceptance (§5) and what is out of scope (§6).

**Why it exists.** A key a person holds can be copied and outlives its use. A key that is made for one name and one repository, served by an
agent, and gone at its end date, can be given to whoever runs a job and taken back by waiting.

**Who it is for.** The lead and the orchestrator of `implement TempKeys`, and the owner.

```mermaid
graph TD
    CR["genkey temp create<br/>--name N --repo R --lifetime T"] --> ST["DIR/N/OWNER/REPO/<br/>key, key.pub, meta.toml"]
    ST --> LS["list / revoke / expire"]
    ST --> AG["genkey temp agent --name N<br/>ssh-agent, ssh-add -t"]
    AG --> SO["socket + ssh_config lines<br/>one alias per repository"]
    LS -->|"revoke, expire: out of the agent,<br/>then the files"| AG
    CR -->|"prints the public half"| REG["the caller registers it<br/>at the provider (D5)"]
```

## 1. What exists today (sshKeyGen 2.4.0)

- `keygen.py`: `check_label` (1 to 16 lower case letters and digits, no meaning), `check_repo` (`OWNER/NAME`), `fingerprint(public_line)`, `PLATFORMS`
  and `DEPLOY_URLS`, `_write_private` (mode 0600 from the first byte), `inside_git_worktree`, and `KeyGen.add_to_agent(key, lifetime=...)`, which pipes a key
  to `ssh-add -t -` and writes nothing to disk. `secret.is_tmpfs` says whether a folder is on a tmpfs.
- `sshconfig.py` is genkey's marked part of `~/.ssh/config`: this plan never writes there.
- The UniversalKey and its sealed files hold **derived** keys of one person. A temporary key is **random**, belongs to no UniversalKey and
  is never in the archive or the wallet: it ends.

## 2. The design

**2.1 Layout (I2).** The caller gives `--dir PATH` (required; its parent must exist; refused inside a git work tree; an existing folder must not be
readable by group or others). genkey makes, mode `0700`, `PATH/<name>/<owner>/<repo>/` with `key` (ed25519, mode `0600`, no passphrase), `key.pub`
(mode `0644`) and `meta.toml` (mode `0600`): `name`, `repo` (`OWNER/NAME`), `provider`, `created` and `expires` (UTC, `YYYY-MM-DDTHH:MM:SSZ`), `serial`
(8 random hex digits, so a key made again for the same repository is another key); `revoked` or `expired` (a UTC date) is added when the key is
taken back, and **`meta.toml` then stays** (it holds no secret), so `list` can still remind the caller that the public key may be registered.
genkey never changes an owner, a group or an ACL.

**2.2 Commands (I1).** `genkey temp create --name N --repo R [--repo R ...] [--owner OWNER] [--provider github] [--lifetime T] --dir PATH [--dry-run]`:
one key **per repository** (a provider accepts one deploy key on one repository). A bare `R` means `OWNER/R` with `--owner` or the environment value
`GENKEY_TEMP_OWNER`, and is refused when neither is given. `--lifetime` is `30m`, `12h` or `7d`, from `1m` to `30d`, default `12h`. A repository that
already has a live key under the name is refused (revoke it first). It prints, per key, the repository, the public line and the end date.
`genkey temp list [--name N] --dir PATH [--json]`: name, repository, fingerprint, end date, state (`live`, `expired` or `revoked`) and agent (`serving`,
`idle` or `no agent`). `genkey temp revoke --name N [--repo R ...] [--owner OWNER] --dir PATH` takes the keys back at once; `genkey temp expire --dir PATH`
takes back every key whose end date has passed and says what it took back; both print that **the public key stays registered at the provider until the
caller removes it** (D7).

**2.3 The agent, and how a key leaves it.** `genkey temp agent --name N [--name M ...] --dir PATH [--lifetime T] [--ssh-config FILE] [--dry-run]` starts
**one `ssh-agent` per name**, at `PATH/<name>.sock` with its process number in `PATH/<name>.pid` (mode `0600`). The real run showed what follows.
- A socket path over 107 bytes cannot be bound: genkey refuses a path over 100 bytes before it writes anything.
- A socket file left by a dead agent blocks `ssh-agent -a` (`Address already in use`): genkey probes first (`ssh-add -l`: status 0 or 1 an agent
  answers, status 2 it does not) and removes a stale socket and process file before it starts a new agent. A live agent is **reused**: no second agent,
  only the live keys it does not hold are added.
- Each live key is added with `ssh-add -t <seconds>`: the seconds to its end date, or `--lifetime` when that is shorter (then the agent drops the key at
  the lifetime and the files stay until the end date; `temp agent` again serves it). An expired key is not added and is said.
- **Revoke and expire take the key out of the agent first, then delete the files:** `ssh-add -d <key>.pub` against the name's socket (status 1,
  `agent refused operation`, means it was not held and is no error); if the agent is alive and the removal fails, genkey **stops that agent** (a revoked key is
  never left served); when the agent then holds no key, genkey stops it (the process number is checked against `/proc/<pid>/cmdline`, which must name
  `ssh-agent` and the socket, before any signal) and removes the socket and process file. Only after that are `key` and `key.pub` removed.

**2.4 The `ssh_config` lines (I3).** One `Host` per repository, the alias `<provider>-<name>-<owner>-<repo>` in lower case (two repositories of one
name that would give one alias are refused at `create`):
```
Host github-ci-org1-repo1
    HostName github.com
    User git
    IdentityFile "<key.pub>"
    IdentitiesOnly yes
    IdentityAgent "<socket>"
```
**Verified with a real `sshd` on the loopback:** with this form ssh offers only the key whose `.pub` the `IdentityFile` names, taken from that agent,
even when the agent holds other keys. The lines are printed, or written to `--ssh-config FILE` (never to `~/.ssh/config`, never inside a git work tree).

**2.5 By hand.** `--dry-run` writes nothing and prints plain bash: `mkdir -p -m 700 ...`, `ssh-keygen -q -t ed25519 -N '' -C ... -f ...`, `ssh-agent -a ...`,
`ssh-add -t ... <key>`, `ssh-add -d <key>.pub`. A key made by hand in the same layout, with its `meta.toml`, is read by `list` and served by the agent.

## 3. Lanes

### 3.1 The interfaces the orchestrator freezes at G0

- **I1** `sshKeyGen/temp.py`: `parse_lifetime`, `check_dir`, `resolve_repos`, `alias`, `create`, `list_keys`, `revoke`, `expire`, `TempKey`, `TempError`, with an
  injected clock and an injected runner, so tests need no sleep. **I1b** `sshKeyGen/tempagent.py`: `socket_path`, `pid_path`, `probe`, `held`, `serve`,
  `take_out`, `stop_if_empty`, `config_lines`.
- **I2** the layout and `meta.toml` of §2.1. **I3** the `ssh_config` lines of §2.4 and the agent's socket and process file of §2.3.

### 3.2 The lanes

Each lane is one worker in its own worktree and alone owns its files. No lane touches the version files, the CHANGELOG, the specs, the digest or this ticket.

| Lane | Owns, alone | Waits for |
|---|---|---|
| **Orchestrator** (not a lane) | G0: AdditionalSpecs §2.7 (I1, I1b, I2, I3, the commands, the printed lines, the refusals) and the rules S21 to S24, the digest; at release the CHANGELOG, the version, the records, the archive | §4 answered |
| L1 core | `src/sshKeyGen/temp.py`, `tests/test_temp.py` (a fake runner and a fixed clock) | G0 |
| L2 agent | `src/sshKeyGen/tempagent.py`, `tests/test_temp_agent.py` (a real `ssh-agent`, `ssh-keygen`, `ssh-add` and `ssh -G` in a temporary folder, with `SSH_AUTH_SOCK` unset, every agent killed by its pid at the end) | G0, I1 as a stub |
| L3 CLI | `src/sshKeyGen/cli.py` (the group `temp`), `src/sshKeyGen/__init__.py` exports, `tests/test_cli_temp.py` | G0 |
| L4 docs | `docs/temp-keys.md`, a card `TUTOS/08_temp_keys.md` (with its name added to `CARDS` in `tests/test_tutorials.py` in the same lane), `TUTOS/README.md`, a line of `README.md` | G0 |

`cli.py` is one lane's: only L3 edits it.

### 3.3 Waves and gates

- **G0** the orchestrator freezes I1 to I3 in the spec, **after one real run** (done 2026-12-23, in a temporary folder with its own agent, `SSH_AUTH_SOCK` unset, and a
  real `sshd` on `127.0.0.1`, every process of it killed): `ssh-keygen -t ed25519 -N ''`; `ssh-agent -a`; `ssh-add -t N -` (a key from stdin works, its comment is `(stdin)`);
  `ssh-add -d <key>.pub`; `ssh -F cfg -G <alias>`; and a real login that proves ssh offers only the `.pub` named.
- **Wave 1 (L1 to L4).** Gate G1: the acceptance of §5 passes with the real tools; the release is a `MINOR`, **2.5.0**.
- **Wave 2.** Temporary GPG keys per name, reusing `gpg.py` and S19's throwaway home; a plan of its own if wave 1's answers change.

## 4. Decisions

None is open: D1, D2, D3, D5, D6, D7 and the default owner are answered above. **D4** (stated, not asked): the agent runs as **the account that works**,
so it is that account that reads the key folder; an ssh agent serves only its own user. genkey makes the folder and does not change who owns it.

## 5. Acceptance

| # | Check |
|---|---|
| 1 | `create` makes one key per repository, files `0600`, folders `0700`, `meta.toml` as I2; a bare repository with no `--owner` and no `GENKEY_TEMP_OWNER` is refused, and with one it gets that owner and `github.com` |
| 2 | A `--dir` inside a git work tree, or readable by others, is refused before anything is written |
| 3 | `--lifetime` over `30d`, zero or malformed is refused; the end date is `now + lifetime` with the injected clock; a live key for the same name and repository is refused |
| 4 | `list` shows each key with `live`, `expired` or `revoked` and the agent column; `--json` is stable |
| 5 | `expire` takes back exactly the keys past their end date; `revoke` one name or one repository; both leave `meta.toml` and say the public key stays registered |
| 6 | `agent` holds the live keys of the names asked and none other, each with `ssh-add -t` to its end date or `--lifetime`, one agent per name, a second run reuses it (real `ssh-agent`) |
| 7 | The `ssh_config` lines of I3 make `ssh -F ... -G <alias>` pick that repository's key |
| 8 | After `revoke` or `expire`, `ssh-add -l` against the name's socket no longer shows the key, and an agent left with no key is stopped and its socket and process file removed |
| 9 | `--dry-run` writes nothing and prints plain bash that, run by hand, gives the same layout |
| 10 | A key made by hand in the layout is listed and served |
| 11 | A socket path over 100 bytes is refused before anything is written; a stale socket is replaced |
| 12 | The new modules and docs hold no word of a profile, a twin, an account rule or a login (a test greps them); no real e-mail or account name anywhere (`org1`, `repo1`) |
| 13 | No ssh-agent, sshd or folder is left by the tests, and the owner's `SSH_AUTH_SOCK` is never read or used by them |

## 6. Out of scope

Registering a key at a provider (D5); changing an owner, a group or an ACL; which names exist and which repositories each name gets (the caller's);
temporary GPG keys (wave 2); anything in the UniversalKey, the archive or the wallet.

## 7. Delivered (written when the ticket was archived, 2026-12-23)

- **Delivered in release 2.5.0:** `genkey temp create`, `list`, `revoke`, `expire` and `agent`; the layout `<dir>/<name>/<owner>/<repo>/{key,key.pub,meta.toml}`; one `ssh-agent` per name at `<dir>/<name>.sock`; `revoke` and `expire` that take a key out of its agent before its files go and say the public key stays registered at the provider; no built-in owner (`--owner` or `GENKEY_TEMP_OWNER`); `--dry-run` with plain bash; `docs/temp-keys.md` and card 08. Frozen in AdditionalSpecs §2.7 with the rules S21 to S24, after one real run of `ssh-keygen`, `ssh-agent`, `ssh-add` and `ssh` with a real `sshd` on the loopback.
- **Checks:** no step rested on the owner by hand; the tests start real `ssh-agent` processes in short folders, never the caller's agent, and kill each by its pid.
- **Follow-ups, none started:** wave 2, temporary GPG keys per name (reusing `gpg.py` and S19's throwaway home), is **not** part of this release and needs a plan of its own if the owner asks.
