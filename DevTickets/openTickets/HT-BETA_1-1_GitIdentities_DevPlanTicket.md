# GitIdentities — one declared identity per repository: keys, commit e-mail, signing and tokens

*Created: 2026-12-01*

*Revised: 2026-12-01 — the tutorial "Get your keys and accounts organised", `doctor` inside the UniversalKey, and the revision of every tutorial (owner)*

*Branch: HT-BETA*

## Abstract — read this first

**The one-line version.** genkey learns **identities**: a named profile that ties a commit
e-mail, a forge account, an ssh access key, a signing key and a token together, all kept in
the UniversalKey. Each repository (or Operating Space) is bound to one identity, and git
and ssh pick the right one by themselves. A read-only `genkey doctor` comes first, to see
the mess, and then guides the user, command by command, until everything sits where it
should. A new tutorial, *Get your keys and accounts organised*, walks through it.

**What this document is.** The request (§1), what exists today, with the audit of
2026-12-01 (§2), the design (§3), the tutorials (§4), the work in milestones (§5), the
decisions for the owner (§6), acceptance (§7) and what is out of scope (§8).

**Why it exists.** On 2026-12-01 a commit pushed by the account `flipoyo` showed on
GitHub as `quantic-btc`, because a repository-level `user.email` was an address verified
on that other account; and every push from the owner's workstation used a key labelled
`minesparis` because the key the first `Host github.com` block named had gone. Identities
matter beyond comfort: who wrote what, for whom, is evidence of intellectual property
(employer, the owner, a future company). Today nothing declares them and nothing checks
them.

**Who it is for.** The owner, and the agent who implements it.

**What you need to do with it.** Pile 1, rank 1. Answer §6 before M2; M1 needs only D7.

```mermaid
graph LR
    U["UniversalKey<br/>~/.cgs/.ukey/&lt;uid&gt;.ukey"] --> P["identity profile<br/>pro · perso · company"]
    P --> E["commit e-mail<br/>includeIf per repository"]
    P --> A["ssh alias per account<br/>github-flipoyo …"]
    P --> S["signing key<br/>Verified on the forge"]
    P --> T["token<br/>for push-key"]
    A -->|"POST /user/keys<br/>or /repos/R/keys"| F["forge account<br/>or one repository"]
    R["repository or<br/>Operating Space"] -->|bound to one| P
    D["genkey doctor<br/>YOU ARE HERE (M1)"] -.->|"reads, changes nothing,<br/>prints the fix"| R
    D -.->|"--universal: opens it read-only"| U
    TU["TUTOS/05<br/>Get your keys and<br/>accounts organised"] -.->|"follows doctor<br/>until it is clean"| D

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class D here;
```

---

## 1. The request

The owner, 2026-12-01 (filed closed as
`archive/.closedUserTicket/20261201_git_identities.md`): a project to configure the keys
and tokens used by git and by the Operating Spaces, as sshKeyGen's role inside adminSys;
genkey should **propagate keys to an identity or directly to repositories**, so that it
can later be coupled with ComplexGitSync inside atCGS.

The same day, revising this ticket: *revise the TUTOS too, with an explicit one, "Get your
keys and accounts organised", and explain how `doctor` helps properly configure those
within the UniversalKey.*

The owner also asked whether the **hour of a commit** (day → employer identity, evening →
own identity) could be the boundary. **Decided against, same day:**

- the law (CPI L.113-9) asks whether the software was made in the course of the duties,
  not when; a researcher's hours are free, so the hour proves nothing;
- an identity that switches with the clock writes metadata that claims something
  ("this commit is personal") the facts may contradict, which weakens an honest record;
- one repository would end up with two interleaved identities: today's mess, automated.

**The boundary is the repository.** The hour stays in every commit as a fact, never as a
rule.

## 2. What exists today

**What genkey does (1.0.0).** `create` (account key, server key, deploy key with its own
`Host <provider>-<repo>` alias), `make-universal`, `load`, `export`, `passphrase`, `list`.
Level 2 keeps keys in the **UniversalKey** (`~/.cgs/.ukey/<uid>.ukey`), sealed under the
master password, of any size from 8 KB to 2 MiB. `--profile` already tells two accounts on
one provider apart **in the key name**, but nothing ties a profile to an e-mail, a
repository or a token. The security rules S1–S9 hold (AdditionalSpecs §4): no secret as an
argument or environment value (S6), nothing on disk on a machine you do not own (S4).

**The audit of the owner's workstation, 2026-12-01** (by hand; what `doctor` must find):

| Finding | Effect |
|---|---|
| `~/.ssh/config` has **two** `Host github.com` blocks; the first names `~/.ssh/flpdev`, which no longer exists | ssh silently falls back to the second, `id_ed25519_github_io_pro` (comment `nicolas.flipo@minesparis.psl.eu`), for **every** GitHub push |
| `sshKeyGen/.git/config` set `user.email = flipoyo@proton.me`, overriding the global `flipoyo@pm.me` | the commit showed as `quantic-btc`, the account where `proton.me` is verified (rewritten and force-pushed the same day: `286f6a5`) |
| `flipoyo@pm.me` is verified on **no** GitHub account | the owner's commits show unlinked, with no account |
| ComplexGitSync's history carries five owner e-mails (`pm.me`, `minesparis`, `gmail`, `users.noreply`, and `proton.me` via `quantic-btc`) | one product, five identities: no rule ever applied |

**What git and ssh already offer, without a daemon.**

- `[includeIf "gitdir:<dir>/"]` and `[includeIf "hasconfig:remote.*.url:<pattern>"]` in
  `~/.gitconfig`: an included file sets `user.name`, `user.email`, `user.signingkey` by
  directory or by remote.
- `Host <alias>` blocks with `IdentitiesOnly yes`, and `url."git@<alias>:<owner>/".insteadOf
  "git@github.com:<owner>/"`: the URL decides the key.
- `gpg.format = ssh` with `user.signingkey`: ssh-signed commits, shown *Verified* by
  GitHub, GitLab and Codeberg when the key is registered as a signing key of the account.
- Forge APIs: GitHub `POST /user/keys` (auth), `POST /user/ssh_signing_keys` (signing),
  `POST /repos/{owner}/{repo}/keys` (deploy); GitLab and Codeberg have equivalents.

## 3. The design

**3.1 An identity profile** is a named record, kept **in the UniversalKey** with the keys
(it holds a token), with a public, secret-free view in
`~/.config/sshKeyGen/identities.toml`:

```toml
[identity.perso]
name = "Flipoyo"
email = "flipoyo@pm.me"
forge = { github = "flipoyo" }
access_key = "id_ed25519_github_<host>_perso"
signing_key = "id_ed25519_github_<host>_perso"   # may be the access key (D4)
token = "ukey:github/flipoyo"                     # a reference into the UniversalKey, never the value

[identity.pro]
name = "Nicolas Flipo"
email = "nicolas.flipo@minesparis.psl.eu"
forge = { github = "flipoyo", gitlab = "<login>" }
```

The UniversalKey is the source of truth (S1): the TOML view is rewritten from it, and a
difference between the two is a `doctor` finding.

**3.2 Binding a repository to an identity.** genkey writes one included file per identity
(`~/.config/sshKeyGen/git/<identity>.gitconfig`) and the `includeIf` lines in `~/.gitconfig`,
between markers it owns, so it can rewrite them and never touches the rest:

```
# >>> genkey identities >>>
[includeIf "gitdir:~/Programmes/DEV/cawaqs/"]
    path = ~/.config/sshKeyGen/git/pro.gitconfig
# <<< genkey identities <<<
```

`genkey identity bind <identity> <dir>` adds a binding; `--remote <pattern>` binds by
remote instead. A repository-level `user.email` that contradicts its binding is reported
by `doctor`, never silently overwritten.

**3.3 One ssh alias per forge account**, replacing duplicate `Host github.com` blocks:
`Host github-flipoyo`, `Host github-quanticbtc`, each with its own key and
`IdentitiesOnly yes`, plus the `insteadOf` line for the owners that account works on. This
generalises the deploy-key alias (`github-<repo>`) to accounts. `Host github.com` is left
to the default identity, or removed when the owner says so (D3).

**3.4 Propagation** (the owner's "propagate my keys to my identity or the repositories"):

- `genkey push-key --identity perso` registers the access key on the account
  (`/user/keys`) and, with `--signing`, as a signing key;
- `genkey push-key --deploy-key OWNER/REPO` registers a deploy key on one repository,
  read-only unless `--write`, so the manual step 2 of TUTOS/04 becomes one command.

The token is read from the UniversalKey, used for the call, and never printed or written
(S6). It needs `admin:public_key` (and `admin:ssh_signing_key`) for the account, or
repository administration for a deploy key: genkey says which scope is missing.

**3.5 `genkey doctor`: see, then fix, until it is clean.** `doctor` never changes a file.
Each finding is one line: a severity, what is wrong, and **the one genkey or git command
that fixes it**. The user runs that command, runs `doctor` again, and repeats until
`doctor` says *nothing to fix*. That loop is how keys and accounts get organised, and the
tutorial of §4 follows it.

It works at two depths:

| Depth | Asks | Reads | Finds |
|---|---|---|---|
| `genkey doctor [DIR…]` | nothing (no secret) | `~/.ssh`, `~/.ssh/config`, `~/.gitconfig`, every repository under `DIR`, the public `identities.toml` | duplicate `Host` blocks, `IdentityFile`s that do not exist, keys with no `IdentitiesOnly`; the key ssh **really** offers to each forge (`ssh -G`, then `ssh -v -T`) and the account it authenticates as; each repository's effective `user.email`, where it comes from (`--show-origin`), its binding, and the account that e-mail is verified on ("unknown" without a token); account keys on a machine marked as a server (TUTOS/04's mistake) |
| `genkey doctor --universal [DIR…]` | the master password, as every level 2 command (getpass or `--password-fd`, S6) | the above, and the UniversalKey, opened in memory, read-only, never rewritten | what is **not yet in the UniversalKey** and should be, and what is in it but used nowhere — see below |

**What `--universal` checks inside the UniversalKey**, each with its fix:

| Finding | Fix printed |
|---|---|
| An account key in `~/.ssh` that no identity names and the UniversalKey does not hold | `genkey make-universal --name <key>` |
| A key in the UniversalKey with no file on this machine, named by an identity bound here | `genkey export --name <key>` (own machine) or `genkey load` (borrowed machine, S4) |
| An identity in `identities.toml` that the UniversalKey does not hold, or that differs | `genkey identity add …` (rewrites the view from the UniversalKey) |
| An identity whose `access_key` or `signing_key` the UniversalKey does not hold | `genkey make-universal --name <key>`, or `genkey create --universal --identity <name>` |
| An identity with no token, or a token missing a scope `push-key` needs | `genkey identity token <name>` (asks for it, seals it, S6) |
| An access or signing key not registered on its forge account (needs the token) | `genkey push-key --identity <name> [--signing]` |
| A key in the UniversalKey that no identity names and no repository uses | none: reported as *unused*, for the owner to decide |

Without `--universal`, `doctor` says once that it did not look inside the UniversalKey,
and how to.

**3.6 Coupling with ComplexGitSync and atCGS (later, not here).** A `.cgs` declares
`identity = "pro"` for the project, or per repository; `cgitsync bootstrap` writes the
binding (3.2) for the CGSHOME and clones through the identity's alias (3.3). That is a
ComplexGitSync ticket, opened when M2 and M3 have landed; here, genkey only exposes
`genkey identity bind` and a machine-readable `genkey identity show --json` it can call.
atCGS opens the same UniversalKey once it is renamed (`DevTickets/Dependency/atCGS/rename-uKey.md`).

## 4. The tutorials

**4.1 A new tutorial: `TUTOS/05_get_your_keys_and_accounts_organised.md`**, *Get your keys
and accounts organised*. It is written for someone who already has keys and accounts, too
many of them, and wants each repository to commit and push as the right person. It is built
on the `doctor` loop (3.5), and it grows with the milestones: each milestone writes its own
section, so the tutorial is true at every release.

| Section | Written in | What the reader does |
|---|---|---|
| 1. See where you are | M1 | Run `genkey doctor ~/Programmes`, read the findings, understand each line; nothing changes yet |
| 2. Fix what needs no identity | M1 | Follow `doctor`'s fixes for dead `IdentityFile`s, duplicate `Host` blocks and keys left on a server; run `doctor` again |
| 3. Declare your identities | M2 | `genkey identity add perso`, `pro`: e-mail, forge accounts; they go into the UniversalKey, and `identities.toml` shows them |
| 4. Bind each repository | M2 | `genkey identity bind pro ~/Programmes/DEV/cawaqs`; `git config user.email` now answers by itself |
| 5. One alias per account | M3 | The `Host github-flipoyo` blocks and `insteadOf` lines; clone and push through the right account |
| 6. Put everything in your UniversalKey | M2, M4 | Run `genkey doctor --universal`; follow its fixes (`make-universal`, `identity token`) until nothing is missing; the UniversalKey then holds every key and token of every identity |
| 7. Register your keys on the forges | M4 | `genkey push-key --identity perso`; no more copy-paste into a settings page |
| 8. Sign your commits | M5 | `--signing`, then a commit shown *Verified* under the right account |
| 9. On a new machine | M4 | Copy the UniversalKey, `genkey export` or `genkey load`, `genkey identity bind`; `doctor --universal` confirms the machine matches |

It ends the way every pass of the loop ends: `doctor --universal` says *nothing to fix*.
It explains why the boundary is the repository and not the hour (§1), in two sentences.

**4.2 Revising the existing tutorials**, each in the milestone that changes what it says:

| Tutorial | Revision | Milestone |
|---|---|---|
| `TUTOS/README.md` | Tutorial 5 in the table and the graph, after 2 and 4: *you have several accounts, or keys you no longer recognise* | M1 |
| `01_key_for_this_machine.md` | A last section: *several accounts on one forge? See Tutorial 5*; the ssh config it writes becomes the account alias | M1 (pointer), M3 (alias) |
| `02_key_for_every_machine.md` | The UniversalKey also holds your identities and tokens; `doctor --universal` checks a new machine | M2, M4 |
| `03_make_a_key_universal.md` | `doctor --universal` tells you which keys to make universal | M1 or M2, with `--universal` |
| `04_deploy_key_on_a_server.md` | Step 2 (paste the key on the repository's page) becomes `genkey push-key --deploy-key OWNER/REPO`; `doctor` finds account keys on a server | M1 (doctor), M4 (push-key) |
| `docs/ssh-git-guide.md` | `Host` per account, `insteadOf`, `includeIf`, ssh signing: the git side of Tutorial 5 | M3, M5 |
| `README.md` | One use-case line: *several accounts, keys everywhere: Tutorial 5* | M1 |

## 5. The work

| Milestone | Delivers | Tutorials | Needs §6 |
|---|---|---|---|
| **M1 Doctor** | `genkey doctor` without a secret (3.5, first depth), tests on fake `~/.ssh`/`~/.gitconfig` trees | TUTOS/05 §1–2; README, TUTOS/README, 01 and 04 pointers | D7 |
| **M2 Profiles and bindings** | Identities in the UniversalKey and `identities.toml`, `genkey identity add/list/show/bind`, `doctor --universal` (3.1, 3.2, 3.5) | TUTOS/05 §3, §4, §6 (keys); 02, 03 | D1, D2, D5 |
| **M3 Aliases** | One `Host` per account, `insteadOf`, migration of duplicate `Host github.com` (3.3) | TUTOS/05 §5; 01; ssh-git-guide | D3 |
| **M4 Propagation** | `genkey identity token`, `genkey push-key` for account, signing and deploy keys (3.4) | TUTOS/05 §6 (tokens), §7, §9; 02, 04 | D4, D6 |
| **M5 Signing** | `gpg.format = ssh` per identity; `doctor` checks *Verified* | TUTOS/05 §8; ssh-git-guide | D4 |

Each milestone is a minor release merged from `HT-BETA` to `main`, with its CHANGELOG
entry and its tutorial sections. A milestone is not done while a tutorial it lists still
says something the release no longer does.

## 6. Decisions for the owner

- **D1 — Which e-mail on which forge account.** An e-mail is verified on one account only,
  and that is what a forge displays. Proposed: `pm.me` (or the `users.noreply` address) on
  `flipoyo`; `minesparis` on `flipoyo` too if the pro identity uses the same account;
  `proton.me` stays on `quantic-btc` and is used only for its work.
- **D2 — The identity of the low-level tools** (ComplexGitSync, sshKeyGen, adminSys).
  Waits for the valorisation service's written position; until then, `doctor` reports
  them as "binding pending" instead of guessing.
- **D3 — `Host github.com`**: keep it for one default identity, or remove it so that every
  clone must say which account it uses (safer, one more step on a new clone).
- **D4 — Signing**: sign every commit, and with the access key or a separate signing key.
- **D5 — Where genkey may write**: only its own files under `~/.config/sshKeyGen/` plus
  marked blocks in `~/.gitconfig` and `~/.ssh/config` (proposed), or nothing outside
  `~/.config/sshKeyGen/`, the owner adding the include lines by hand.
- **D6 — Forges in scope for M4**: GitHub first; GitLab (cawaqs is on gitlab) and Codeberg
  (GX4G) in the same milestone or after.
- **D7 — May `doctor` ask for the master password?** Proposed: only with `--universal`,
  which opens the UniversalKey in memory, read-only, and never rewrites it; plain `doctor`
  asks for nothing. The alternative, no secret ever, leaves §3.5's second table to the user
  reading `genkey list` by hand, and section 6 of the tutorial without its guide.

## 7. Acceptance

- `genkey doctor` on the owner's workstation reports the four findings of §2, each with
  the command that fixes it, and changes no file (tests compare the trees before and
  after).
- `genkey doctor --universal` changes no file either, the UniversalKey included (same
  bytes before and after), and the master password appears in no argv, environment or log
  (S6, tested).
- After M2–M4, starting from the §2 state and following only the commands `doctor` prints,
  `doctor --universal` ends with *nothing to fix*, and the UniversalKey holds every key and
  token every identity names.
- After M2–M3, in a repository bound to `perso`, `git commit` uses `flipoyo@pm.me`, `git
  push` authenticates as `flipoyo` with the perso key, and `doctor` reports nothing; the
  same holds for `pro` in a repository bound to it, with no command typed in between.
- After M4, `genkey push-key --deploy-key flipoyo/adminSys` on a server replaces TUTOS/04
  step 2, and the token never appears in a process list, an environment, a log or a file
  outside the UniversalKey (S6, tested).
- After M5, a commit from each identity shows *Verified* under the right account.
- TUTOS/05 exists from M1; at each release, every command it shows runs as written, and
  each tutorial of §4.2 says nothing the release no longer does.
- No hour-based rule exists anywhere in the code or the docs, except to say why not (§1).

## 8. Out of scope

- Rewriting existing histories to unify e-mails (it would look like concealment and break
  every clone); `doctor` reports, the owner decides.
- The ComplexGitSync / atCGS side of 3.6 (their own tickets, later).
- Deciding who owns the code: that is the valorisation service's and the consortium
  agreement's, not genkey's. genkey only makes the declared answer apply consistently.
