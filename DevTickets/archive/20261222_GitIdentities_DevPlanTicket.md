# GitIdentities — one declared identity per repository: keys, commit e-mail, signing and tokens

*Created: 2026-12-01*

*Revised: 2026-12-01 — the tutorial "Get your keys and accounts organised", `doctor` inside the UniversalKey, and the revision of every tutorial (owner); then the work in parallel lanes (§5), with D1–D10 decided on 2026-12-02*

*Revised: 2026-12-13 — HostLevelKeys is implemented first; its tutorial takes TUTOS/05, so this plan's becomes TUTOS/06; its level aliases move into `sshconfig.py` unchanged (owner)*

*Revised: 2026-12-14 — GitCryptKeys is implemented first (rank 1-1), then HostLevelKeys (1-2); this plan becomes rank 1-3 and its tutorial TUTOS/07. GitCryptKeys adds a second sealed file beside the UniversalKey (`<uid>.crypt.ukey`) and the helper that seals one under its own purpose: the index and token files of D7 follow it (owner)*

*Revised: 2026-12-15 — UkeyErgonomics (rank 1-2) is implemented before HostLevelKeys (now 1-3); this plan becomes rank 1-4. The tutorials become lifecycle cards: this plan's tutorial is the card `TUTOS/06_get_organised.md`, written in UkeyErgonomics' card template, its §4.1 sections becoming the card's steps (a step a milestone may extend past the card's budget only with the owner's word); §4.2 now revises cards 01, 02 (which took 03) and 04. HostLevelKeys refuses a key held twice from 1.3.0 (owner)*

*Revised: 2026-12-15 — UkeyErgonomics is archived (1.2.0); this plan is now rank 1-3. Its tutorial is the card `TUTOS/06_get_organised.md`, written in the card template, and it builds on `genkey use`, `where` and `list --public`, which exist since 1.2.0*

*Revised: 2026-12-16 — LocalMemoryCleanUp (rank 1-1) takes card 06 (`TUTOS/06_clean_a_machine.md`); this plan's card becomes `TUTOS/07_get_organised.md`, and HostLevelKeys ships 1.4.0 (owner)*

*Revised: 2026-12-17 — LocalMemoryCleanUpCheck is archived (release 1.3.1): this plan is now rank 1-2, after HostLevelKeys (now rank 1-1)*

*Revised: 2026-12-18 — WalletArchive (rank 1-1) and UkeyHostDeploy (rank 1-2) are implemented first (owner): HostLevelKeys is now rank 1-3 and this plan rank 1-4. UkeyHostDeploy creates the index file of D7 (`<uid>.id.ukey`, sealed under `gk/index/v1`, a `hosts` table, a reader keeping tables it does not know): this plan adds its `identities` and `fingerprints` tables to it rather than creating it. UkeyHostDeploy also writes the first marked part of `~/.ssh/config` (`# >>> genkey >>>`, D5) and a new `sshconfig.py` holding the marked-part reader and writer; D9 moves the rest of the config writer from `keygen.py` into it*

*Revised: 2026-12-20 — the pile is regrouped around DEV4's tickets (owner): WalletArchive is merged into `HT-BETA_1-1_DEV4_GenkeySecretHandling`, UkeyHostDeploy and HostLevelKeys into `HT-BETA_1-2_DEV4_HostKeys`; this plan is now rank 1-3, after both, and stays off the roadmap. It builds on what they freeze: the blob seal (1-1), which seals the token file under its own purpose; the index file `<uid>.id.ukey`, its `hosts` table, its `hosts` table (no profile field: HostKeys keeps none, so an identity's `kind` is this plan's own word), `sshconfig.py`, the marked part and the one-key-one-name refusal (1-2); and `genkey identity list` in `identity.py` (1-1), the first command of the identity family, to which this plan adds `add`, `show`, `bind` and `token`*

*Revised: 2026-12-22 — HostKeys is rewritten (owner): the index is sealed under `gk/index/v1` with the blob seal (not public data), it carries no `profile` field, and the server alias per machine is `Host <server>-<label>` with an opaque label genkey checks only for shape; one key one name is refused from HostKeys' first release. The design of this plan is unchanged; its own identity-profile concept is untouched*

*Branch: HT-BETA*

> **Dropped — 2026-12-22, owner's decision.** sshKeyGen is agnostic of git identities: it does not know git identities, accounts, signing keys or tokens, so this plan (its `identities` and `fingerprints` tables in the index, `genkey identity add`, `show`, `bind` and `token`, `doctor`, `push-key`, and the move of the config writer out of `keygen.py`) is not part of sshKeyGen.

## Abstract — read this first

**The one-line version.** genkey learns **identities**: a named profile that ties a commit
e-mail, a forge account, an ssh access key, a signing key and a token together, all kept in
the UniversalKey. Each repository (or Operating Space) is bound to one identity, and git
and ssh pick the right one by themselves. A read-only `genkey doctor` comes first, to see
the mess, and then guides the user, command by command, until everything sits where it
should. A new tutorial, *Get your keys and accounts organised*, walks through it.

**What this document is.** The request (§1), what exists today, with the audit of
2026-12-01 (§2), the design (§3), the tutorials (§4), the work in milestones (§5), the
decisions for the owner (§6), acceptance (§7) and what is out of scope (§8). §5 splits the
work into parallel lanes behind three frozen interfaces.

**Why it exists.** On 2026-12-01 a commit pushed by one forge account showed on the forge
as another account, because a repository-level `user.email` was an address verified on
that other account; and every push from the owner's workstation used a key labelled for
another context because the key the first `Host github.com` block named had gone. Identities
matter beyond comfort: who wrote what, for whom, is evidence of intellectual property
(employer, the owner, a future company). Today nothing declares them and nothing checks
them.

**Who it is for.** The owner, and the agent who implements it.

**What you need to do with it.** Pile 1, rank 3. All ten decisions (§6) are answered. The next step is `implement GitIdentities`, which starts at G0, once `HT-BETA_1-1_DEV4_GenkeySecretHandling` and the first wave (G1) of `HT-BETA_1-2_DEV4_HostKeys` have landed (owner, 2026-12-13 to 2026-12-20); HostKeys' level wave does not hold it up, its aliases moving into `sshconfig.py` whenever they land. Plain `doctor`, the forge client and the tutorial's first sections can start
before them. The M1–M5 labels below name pieces of work; §5.3 says which release ships each.

```mermaid
graph LR
    U["UniversalKey<br/>~/.cgs/.ukey/&lt;uid&gt;.ukey"] --> P["identity profile<br/>pro · perso · company"]
    P --> E["commit e-mail<br/>includeIf per repository"]
    P --> A["ssh alias per account<br/>github-<account> …"]
    P --> S["signing key<br/>Verified on the forge"]
    P --> T["token<br/>for push-key"]
    A -->|"POST /user/keys<br/>or /repos/R/keys"| F["forge account<br/>or one repository"]
    R["repository or<br/>Operating Space"] -->|bound to one| P
    D["genkey doctor<br/>YOU ARE HERE (M1)"] -.->|"reads, changes nothing,<br/>prints the fix"| R
    D -.->|"--universal: opens it read-only"| U
    TU["TUTOS/07 card<br/>Get your keys and<br/>accounts organised"] -.->|"follows doctor<br/>until it is clean"| D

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
| `~/.ssh/config` has **two** `Host github.com` blocks; the first names a key file that no longer exists | ssh silently falls back to the second, whose key carries another context's address, for **every** GitHub push |
| A repository's `.git/config` set a `user.email` that overrides the global one | the commit showed as a second account, the one where that address is verified (rewritten and force-pushed the same day) |
| The owner's main personal address is verified on **no** GitHub account | the owner's commits show unlinked, with no account |
| ComplexGitSync's history carries five different owner e-mails | one product, five identities: no rule ever applied |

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

**3.1 An identity profile** is a named record, kept in the UniversalKey's **index file**
(`<uid>.id.ukey`, created by HostKeys and sealed under `gk/index/v1`; the identity records are public data, D7, the file is not) with its token in the **token file** (`<uid>.tok.ukey`),
next to the keys file and never inside it (D8), with a public, secret-free view in
`~/.config/sshKeyGen/identities.toml`:

```toml
[identity.perso]
kind = "perso"                                  # "pro" or "perso": the category, kept apart (D1)
name = "<full name>"
emails = ["<perso-address-1>", "<perso-address-2>"]   # N addresses
default_email = "<perso-address-1>"              # what a commit uses unless a binding says otherwise
forge = { github = "<account>" }
access_key = "id_ed25519_github_<host>_perso"
signing_key = "id_ed25519_github_<host>_perso_sign"   # a separate key, signing only (D4)
token = "ukey:github/<account>"                    # a reference into the token file, never the value

[identity.pro]
kind = "pro"
name = "<full name>"
emails = ["<pro-address>"]
default_email = "<pro-address>"
forge = { github = "<account>", gitlab = "<login>" }
```

The index file is the source of truth (S1): the TOML view is rewritten from it, and a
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

`genkey identity bind <identity> <dir> [--email <address>]` adds a binding, with the
identity's default address unless `--email` names another of its list; `--remote <pattern>`
binds by remote instead. A repository-level `user.email` that contradicts its binding is reported
by `doctor`, never silently overwritten.

**3.3 One ssh alias per forge account**, replacing duplicate `Host github.com` blocks:
`Host github-<account-a>`, `Host github-<account-b>`, each with its own key and
`IdentitiesOnly yes`, plus the `insteadOf` line for the owners that account works on. This
generalises the deploy-key alias (`github-<repo>`) to accounts. `Host github.com` is kept for one
default identity (D3). Two identities on one forge account share that account's alias and
access key and differ by address and signing key: the alias belongs to the account.
The server aliases per label (`Host <server>-<label>`, an opaque label HostKeys checks only for shape; genkey knows no vocabulary of labels), which HostKeys adds first,
move with the rest of the ssh config writer into `sshconfig.py` (D9), unchanged.

**3.4 Propagation** (the owner's "propagate my keys to my identity or the repositories"):

- `genkey push-key --identity perso` registers the access key on the account
  (`/user/keys`) and, with `--signing`, as a signing key;
- `genkey push-key --deploy-key OWNER/REPO` registers a deploy key on one repository,
  read-only unless `--write`, so the manual deploy-key step of card 04 becomes one command.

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
| `genkey doctor [DIR…]` | nothing (no secret) | `~/.ssh`, `~/.ssh/config`, `~/.gitconfig`, every repository under `DIR`, the public `identities.toml` | duplicate `Host` blocks, `IdentityFile`s that do not exist, keys with no `IdentitiesOnly`; the key ssh **really** offers to each forge (`ssh -G`, then `ssh -v -T`) and the account it authenticates as; each repository's effective `user.email`, where it comes from (`--show-origin`), its binding, and the account that e-mail is verified on ("unknown" without a token); account keys on a machine marked as a server (card 04's mistake) |
| `genkey doctor --universal [DIR…]` | the master password, as every level 2 command (getpass or `--password-fd`, S6) | the above, and the **index** file only (D7): identities and public fingerprints. No private key and no token is decrypted; nothing is rewritten | what is **not yet in the UniversalKey** and should be, and what is in it but used nowhere — see below |

**What `--universal` checks inside the UniversalKey**, each with its fix:

| Finding | Fix printed |
|---|---|
| An account key in `~/.ssh` that no identity names and the UniversalKey does not hold | `genkey make-universal --name <key>` |
| A key in the UniversalKey with no file on this machine, named by an identity bound here | `genkey export --name <key>` (own machine) or `genkey load` (borrowed machine, S4) |
| An identity in `identities.toml` that the UniversalKey does not hold, or that differs | `genkey identity add …` (rewrites the view from the UniversalKey) |
| An identity whose `access_key` or `signing_key` the UniversalKey does not hold | `genkey make-universal --name <key>`, or `genkey create --universal --identity <name>` |
| An identity with no token, or a token missing a scope `push-key` needs | `genkey identity token <name>` (asks for it, seals it, S6) |
| An access or signing key not registered on its forge account (needs the token) | `genkey push-key --identity <name> [--signing]` |
| One key held under two names, e.g. a key with a label that is also a deploy key (HostKeys refuses it from its first release; older files may hold one) | `genkey create … --universal` for a new key under one of the names, then revoke the old one on its server or forge |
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

**4.1 A new card: `TUTOS/07_get_organised.md`**, *Get your keys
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
| 5. One alias per account | M3 | The `Host github-<account>` blocks and `insteadOf` lines; clone and push through the right account |
| 6. Put everything in your UniversalKey | M2, M4 | Run `genkey doctor --universal`; follow its fixes (`make-universal`, `identity token`) until nothing is missing; the UniversalKey then holds every key and token of every identity |
| 7. Register your keys on the forges | M4 | `genkey push-key --identity perso`; no more copy-paste into a settings page |
| 8. Sign your commits | M5 | `--signing`, then a commit shown *Verified* under the right account |
| 9. On a new machine | M4 | Copy the UniversalKey, `genkey export` or `genkey load`, `genkey identity bind`; `doctor --universal` confirms the machine matches |

It ends the way every pass of the loop ends: `doctor --universal` says *nothing to fix*.
It explains why the boundary is the repository and not the hour (§1), in two sentences.

**4.2 Revising the existing tutorials**, each in the milestone that changes what it says:

| Tutorial | Revision | Milestone |
|---|---|---|
| `TUTOS/README.md` | Card 07 on the map, after 02, 04, 05 and 06: *you have several accounts, or keys you no longer recognise* | M1 |
| `01_first_key.md` | Its *Next*: *several accounts on one forge? See card 07*; the ssh config it writes becomes the account alias | M1 (pointer), M3 (alias) |
| `02_universal_key.md` | The UniversalKey also holds your identities and tokens; `doctor --universal` checks a new machine | M2, M4 |
| `02_universal_key.md`, step *add a key* | `doctor --universal` tells you which keys to make universal | M1 or M2, with `--universal` |
| `04_servers.md` | The deploy-key step (paste the key on the repository's page) becomes `genkey push-key --deploy-key OWNER/REPO`; `doctor` finds account keys on a server | M1 (doctor), M4 (push-key) |
| `docs/ssh-git-guide.md` | `Host` per account, `insteadOf`, `includeIf`, ssh signing: the git side of card 07 | M3, M5 |
| `README.md` | One use-case line: *several accounts, keys everywhere: card 07* | M1 |

## 5. The work, in parallel lanes

### 5.1 What depends on what

The milestones are releases, not a work order. Most of the work behind them is independent
once three interfaces are frozen; only those three are on the critical path.

| Interface | Frozen at | Who needs it |
|---|---|---|
| **I1 — The UniversalKey payload v2**: where identities and tokens go inside the file, so that atCGS neither breaks on them nor erases them (atCGS reads a list of `{repo, role, private}` and, on `reseal`, rewrites the file from its keys alone). The index file and its reader exist since HostKeys, which this plan extends with its tables; the token file is sealed by GenkeySecretHandling's blob seal under its own purpose | G0 | every lane that reads or writes identities or tokens |
| **I2 — The `Finding` record**: severity, what, where, fix command; how `doctor` prints it and `--json` | G0 | doctor, and each lane that adds a check |
| **I3 — The identity model**: `Identity` fields (3.1) and the `identities.toml` view | G0 | identities, config, forge, doctor |

### 5.2 The lanes

Each lane is one worker subagent under `implement`, in its own git worktree (AgentConduct §4.3).
The orchestrator is not a lane: it freezes, quotes and releases. Lanes touch disjoint files once D9 splits the module.

| Lane | Holds | Files (after D9) | Starts | Waits for |
|---|---|---|---|---|
| **Orchestrator** (not a lane) | G0: freeze I1–I3 and write them in AdditionalSpecs; the gates; quotes each lane; versions; archives. The lead merges | specs, this ticket | first | nothing: D1–D10 are decided |
| **identities** | Identities and tokens in the UniversalKey (I1, I3), `genkey identity add/show/bind/token` beside the `list` GenkeySecretHandling ships, the `includeIf` files (3.1, 3.2) | `keygen.py` (UniversalKey payload), `identity.py` (extended), `index.py` (its tables) | G0 | — |
| **doctor** | `genkey doctor`, plain then `--universal` (3.5): the checks, the fix commands, fake trees in tests | `doctor.py`, `tests/test_doctor.py` | **now**: the plain depth needs no frozen interface but I2, which it proposes | G0 for I2; the identities API for `--universal` checks |
| **config** | ssh aliases per account, `insteadOf`, migration of duplicate `Host` blocks (3.3); `gpg.format = ssh` (M5) | `sshconfig.py`, `gitconfig.py` | G0 | — |
| **forge** | The forge client for `push-key` (3.4): GitHub first, scopes check, against a local fake HTTP server (no network in tests) | `forge.py`, `tests/test_forge.py` | **now**, on GitHub's documented API | the Codeberg check of D6, its first task; I1 for reading the token |
| **tutorials** | card 07, each step as its lane lands; the §4.2 revisions; CHANGELOG prose | `TUTOS/`, `docs/`, `README.md` | **now**: section 1–2 from 3.5's spec | each lane's CLI, before its release |

```mermaid
graph LR
    G0["G0 · orchestrator<br/>freeze I1 I2 I3<br/>D1–D10 decided"]
    DOC1["doctor<br/>plain depth"]
    FORGE["forge client<br/>fake server"]
    ED1["tutorials · card 07 §1-2"]
    ID["identities,<br/>tokens in ukey"]
    CFG["aliases,<br/>includeIf writer"]
    DOC2["doctor --universal"]
    PUSH["identities + forge · push-key"]
    SIGN["config · signing"]
    R1["M1 release"] 
    R2["M2-M3 release"]
    R3["M4-M5 release"]

    DOC1 --> R1
    ED1 --> R1
    G0 --> ID
    G0 --> CFG
    G0 --> DOC2
    ID --> DOC2
    ID --> PUSH
    FORGE --> PUSH
    CFG --> SIGN
    ID --> R2
    CFG --> R2
    DOC2 --> R2
    PUSH --> R3
    SIGN --> R3

    classDef ready fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    classDef waiting fill:#E0E0E0,color:#222,stroke:#777,stroke-width:1px;
    class DOC1,FORGE,ED1,G0 ready;
    class ID,CFG,DOC2,PUSH,SIGN,R1,R2,R3 waiting;
```

*Blue: can start now. Grey: waits for what points to it.*

### 5.3 Waves and releases

| Wave | In parallel | Gate at its end | Release |
|---|---|---|---|
| **W0** | the orchestrator freezes I1–I3; the doctor lane builds plain `doctor`; the forge lane builds the client on a fake server; tutorials write card 07 §1–2 and the M1 pointers | **G1**: plain `doctor` finds §2's four findings, lint, test | **M1** (minor) |
| **W1** | identities lane: identities and tokens; config lane: aliases and the `includeIf` writer; doctor lane: `doctor --universal` on the identities API (stubbed until it lands); tutorials §3–6 | **G2**: the §7 loop ends in *nothing to fix* on the §2 state, minus tokens | **M2 + M3** together (minor) |
| **W2** | identities + forge lanes: `push-key`; config lane: signing; tutorials §7–9 and the §4.2 revisions | **G3**: §7 in full | **M4 + M5** together (minor) |

Three releases instead of five, because lanes that finish together ship together. Each gate
is one orchestrator quote of every lane merged into `HT-BETA`, as AgentConduct §4 asks, with
one record per lane.

### 5.4 Running the lanes

`implement GitIdentities` follows `CLAUDE.md`'s orders for a ticket with lanes, and
AgentConduct §4.3: the orchestrator freezes I1–I3 at G0; the lead launches every ready
lane of the wave at once, each in its own worktree on the files of §5.2; a lane waiting for
another codes against the frozen interface with a stub; the orchestrator quotes each lane, then the
merged wave at its gate, writes one record per lane (`--ticket GitIdentities`), and bumps
once per release. `cli.py`'s subcommand table and `__init__.py`'s `__all__`, which several
lanes add to, are reconciled at each merge.

Each release is a minor merged from `HT-BETA` to `main`, with its CHANGELOG entry and its
tutorial sections. A release is not done while a tutorial it lists still says something
the release no longer does.

| Old milestone | Now in |
|---|---|
| M1 Doctor | W0 → M1 |
| M2 Profiles and bindings, M3 Aliases | W1 → one release |
| M4 Propagation, M5 Signing | W2 → one release |

## 6. Decisions for the owner

- **D1 — Identities, addresses and accounts.** *Decided 2026-12-02 (owner), for the
  model only.* An identity has a **category**, `pro` or `perso`, kept apart, and **N
  addresses**, one of them the default; a binding may pick another address of the list
  (`--email`). This prepares a separation of IP between an employer and a start-up, and
  several personal addresses. **The values are not in this ticket**: the addresses, the
  forge accounts each is verified on, and an account to abandon (whose keys and commits
  `doctor` then lists, deleting nothing) are asked of the owner at execution, with
  `AskUserQuestion`, by the identities lane (§5.2). No ticket holds a real address or
  account name.
- **D2 — The identity of the low-level tools.** *Decided 2026-12-02 (owner): which
  category each project is bound to is asked at execution, and is a declaration by the
  owner, not a ruling on ownership (§8).* `doctor` reports a repository bound otherwise. If
  the valorisation service's written position changes it, the binding changes, not the code.
- **D3 — `Host github.com`.** *Decided 2026-12-02 (owner): keep it.* It points at one default
  identity; the other accounts go through `Host github-<account>` and `insteadOf`. `doctor`
  reports a repository whose pushes leave as another account than its binding.
- **D4 — Signing.** *Decided 2026-12-02 (owner): sign every commit, with a separate signing
  key per identity.* The signing key is registered as a signing key on the forge account
  and never as an access key, so a leaked access key cannot forge *Verified* commits.
- **D5 — Where genkey may write.** *Decided 2026-12-02 (owner): its own files under
  `~/.config/sshKeyGen/`, plus marked blocks in `~/.gitconfig` and `~/.ssh/config`,
  after a backup copy.* Markers `# >>> genkey >>>` and `# <<< genkey <<<`; nothing outside
  them is touched; `--dry-run` prints the change first.
- **D6 — Forges for `push-key`.** *Decided 2026-12-02 (owner), conditional:* GitHub and
  GitLab, **and Codeberg if its interface also manages a private git of the Forgejo type**.
  Codeberg runs Forgejo, whose API follows Gitea's (`/user/keys`, `/repos/{owner}/{repo}/keys`);
  the forge lane confirms this against Codeberg's published API and Forgejo's own, as its
  first task, and writes the answer here. If it holds, all three; if not, GitHub and
  GitLab only.
- **D7 — May `doctor` ask for the master password?** *Decided 2026-12-02 (owner): yes, only
  with `--universal`, and without opening any private key or token.* The UniversalKey is
  split into three files, each sealed with its own key derived from the master password
  (`HKDF` with a different purpose each, so one cannot open another):
  the **keys** (atCGS's file, unchanged), the **index** (`<uid>.id.ukey`, created by HostKeys with its `hosts` table and sealed under `gk/index/v1`: this plan adds the identities and the
  fingerprints of the keys to it, public data only) and the **tokens** (`<uid>.tok.ukey`).
  `doctor --universal` opens the index only. A hash of the master password is never stored:
  it would let anyone test passwords offline, which S2 forbids. The password still sits in
  memory for the length of the command, as in every level 2 command.
- **D8 — Where identities and tokens live.** *Decided 2026-12-02 (owner): a second file,
  not the keys' list.* atCGS rewrites its file from its list of keys alone, so anything put
  in or beside that list would break or be erased; the index and token files of D7 sit
  next to it and atCGS never opens them.
- **D9 — Split `keygen.py`.** *Decided 2026-12-02 (owner): split.* `keygen.py` keeps what
  atCGS needs (derivation, `SshKey`, the UniversalKey file); `doctor.py`, `identity.py`,
  `forge.py`, `sshconfig.py` and `gitconfig.py` hold one class each and import `keygen.py`,
  never the reverse. AdditionalSpecs §1 is rewritten at G0.
- **D10 — Roadmap or not.** *Decided 2026-12-02 (owner): no roadmap.* A roadmap
  (TICKETLIFECYCLE §8) coordinates people across tickets; the lanes here are temporary
  workers of one `implement`, coordinated by AgentConduct §4.3. This ticket stays whole.

## 7. Acceptance

- `genkey doctor` on the owner's workstation reports the four findings of §2, each with
  the command that fixes it, and changes no file (tests compare the trees before and
  after).
- `genkey doctor --universal` changes no file either, the UniversalKey included (same
  bytes before and after), and the master password appears in no argv, environment or log
  (S6, tested).
- After W2, starting from the §2 state and following only the commands `doctor` prints,
  `doctor --universal` ends with *nothing to fix*, and the UniversalKey holds every key and
  token every identity names.
- After W1, in a repository bound to `perso`, `git commit` uses that identity's default
  address, `git push` authenticates as its account with its access key, and `doctor` reports nothing; the
  same holds for `pro` in a repository bound to it, with no command typed in between.
- After W2, `genkey push-key --deploy-key <owner>/<repo>` on a server replaces card 04's deploy-key
  step, and the token never appears in a process list, an environment, a log or a file
  outside the UniversalKey (S6, tested).
- After W2, a commit from each identity shows *Verified* under the right account.
- Card 07 exists from the M1 release; at each release, every command it shows runs as written, and
  each tutorial of §4.2 says nothing the release no longer does.
- No hour-based rule exists anywhere in the code or the docs, except to say why not (§1).

## 8. Out of scope

- Rewriting existing histories to unify e-mails (it would look like concealment and break
  every clone); `doctor` reports, the owner decides.
- The ComplexGitSync / atCGS side of 3.6 (their own tickets, later).
- Deciding who owns the code: that is the valorisation service's and the consortium
  agreement's, not genkey's. genkey only makes the declared answer apply consistently.
