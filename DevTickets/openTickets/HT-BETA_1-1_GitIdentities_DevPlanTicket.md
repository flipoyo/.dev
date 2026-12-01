# GitIdentities — one declared identity per repository: keys, commit e-mail, signing and tokens

*Created: 2026-12-01*

*Branch: HT-BETA*

## Abstract — read this first

**The one-line version.** genkey learns **identities**: a named profile that ties a commit
e-mail, a forge account, an ssh access key, a signing key and a token together. Each
repository (or Operating Space) is bound to one identity, and git and ssh pick the right
one by themselves. A read-only `genkey doctor` comes first, to see the mess before
changing anything.

**What this document is.** The request (§1), what exists today, with the audit of
2026-12-01 (§2), the design (§3), the work in milestones (§4), the decisions for the
owner (§5), acceptance (§6) and what is out of scope (§7).

**Why it exists.** On 2026-12-01 a commit pushed by the account `flipoyo` showed on
GitHub as `quantic-btc`, because a repository-level `user.email` was an address verified
on that other account; and every push from the owner's workstation used a key labelled
`minesparis` because the key the first `Host github.com` block named had gone. Identities
matter beyond comfort: who wrote what, for whom, is evidence of intellectual property
(employer, the owner, a future company). Today nothing declares them and nothing checks
them.

**Who it is for.** The owner, and the agent who implements it.

**What you need to do with it.** Pile 1, rank 1. Answer §5 before M2; M1 needs no answer.

```mermaid
graph LR
    P["identity profile<br/>pro · perso · company"] --> E["commit e-mail<br/>includeIf per repository"]
    P --> A["ssh alias per account<br/>github-flipoyo …"]
    P --> S["signing key<br/>Verified on the forge"]
    P --> T["token<br/>in UniversalKey"]
    A -->|"POST /user/keys<br/>or /repos/R/keys"| F["forge account<br/>or one repository"]
    R["repository or<br/>Operating Space"] -->|bound to one| P
    D["genkey doctor<br/>YOU ARE HERE (M1)"] -.->|reads, changes nothing| R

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

**What genkey does (0.4.3).** `create` (account key, server key, deploy key with its own
`Host <provider>-<repo>` alias since 0.4.2), `make-universal`, `load`, `export`,
`passphrase`, `list`; keys derived from one login and one master password into a GLYPH;
`--profile` already tells two accounts on one provider apart **in the key name**, but
nothing ties a profile to an e-mail, a repository or a token. The security rules S1–S9
(KeyGenPackage) hold: no secret as an argument or environment value (S6), nothing on disk
on a machine you do not own (S4).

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

**3.1 An identity profile** is a named record, kept in UniversalKey (it holds a token; see the UniversalKey ticket) with
a public, secret-free view in `~/.config/sshKeyGen/identities.toml`:

```toml
[identity.perso]
name = "Flipoyo"
email = "flipoyo@pm.me"
forge = { github = "flipoyo" }
access_key = "id_ed25519_github_<host>_perso"
signing_key = "id_ed25519_github_<host>_perso"   # may be the access key (D4)
token = "glyph:github/flipoyo"                    # a reference, never the value

[identity.pro]
name = "Nicolas Flipo"
email = "nicolas.flipo@minesparis.psl.eu"
forge = { github = "flipoyo", gitlab = "<login>" }
```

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
generalises 0.4.2's deploy-key alias (`github-<repo>`) to accounts. `Host github.com` is
left to the default identity, or removed when the owner says so (D3).

**3.4 Propagation** (the owner's "propagate my keys to my identity or the repositories"):

- `genkey push-key --identity perso` registers the access key on the account
  (`/user/keys`) and, with `--signing`, as a signing key;
- `genkey push-key --deploy-key OWNER/REPO` registers a deploy key on one repository,
  read-only unless `--write`, so the manual step 2 of TUTOS/04 becomes one command.

The token is read from UniversalKey, used for the call, and never printed or written (S6).
It needs `admin:public_key` (and `admin:ssh_signing_key`) for the account, or repository
administration for a deploy key: genkey says which scope is missing.

**3.5 `genkey doctor`** (read-only, no secret asked) lists, for the machine and for every
repository under the given directories:

- duplicate `Host` blocks, `IdentityFile`s that do not exist, keys with no `IdentitiesOnly`;
- the key ssh **really** offers to each forge (`ssh -G` then `ssh -v -T`), and the account
  it authenticates as;
- each repository's effective `user.email`, where it comes from (`--show-origin`), the
  identity it is bound to, and the forge account that e-mail is verified on (API, when a
  token is available; otherwise "unknown");
- account keys found on a machine marked as a server (TUTOS/04's mistake).

Output: one line per finding with a severity and the command that fixes it. No change is
ever made by `doctor`.

**3.6 Coupling with ComplexGitSync and atCGS (later, not here).** A `.cgs` declares
`identity = "pro"` for the project, or per repository; `cgitsync bootstrap` writes the
binding (3.2) for the CGSHOME and clones through the identity's alias (3.3). That is a
ComplexGitSync ticket, opened when M2 and M3 have landed; here, genkey only exposes
`genkey identity bind` and a machine-readable `genkey identity show --json` it can call.

## 4. The work

| Milestone | Delivers | Needs §5 |
|---|---|---|
| **M1 Doctor** | `genkey doctor` (3.5), tests on fake `~/.ssh`/`~/.gitconfig` trees, TUTOS/05 *Untangling your identities* | no |
| **M2 Profiles and bindings** | `identities.toml`, `genkey identity add/list/show/bind` (3.1, 3.2) | D1, D2, D5 |
| **M3 Aliases** | one `Host` per account, `insteadOf`, migration of duplicate `Host github.com` (3.3) | D3 |
| **M4 Propagation** | `genkey push-key` for account, signing and deploy keys; tokens in UniversalKey (3.4) | D4, D6 |
| **M5 Signing** | `gpg.format = ssh` per identity; `doctor` checks *Verified* | D4 |

Each milestone is a minor release merged from `HT-BETA` to `main`, with
its CHANGELOG entry and its tutorial. M2 and M4 keep their token in UniversalKey,
the name the GLYPH took on 2026-12-01 (owner).

## 5. Decisions for the owner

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
- **D5 — Where genkey may write**: only its own files under `~/.config/sshKeyGen/` plus marked
  blocks in `~/.gitconfig` and `~/.ssh/config` (proposed), or nothing outside
  `~/.config/sshKeyGen/`, the owner adding the include lines by hand.
- **D6 — Forges in scope for M4**: GitHub first; GitLab (cawaqs is on gitlab) and Codeberg
  (GX4G) in the same milestone or after.

## 6. Acceptance

- `genkey doctor` on the owner's workstation reports the four findings of §2, each with
  its fix, and changes no file (tests compare the trees before and after).
- After M2–M3, in a repository bound to `perso`, `git commit` uses `flipoyo@pm.me`, `git
  push` authenticates as `flipoyo` with the perso key, and `doctor` reports nothing; the
  same holds for `pro` in a repository bound to it, with no command typed in between.
- After M4, `genkey push-key --deploy-key flipoyo/adminSys` on a server replaces TUTOS/04
  step 2, and the token never appears in a process list, an environment, a log or a file
  outside UniversalKey (S6, tested).
- After M5, a commit from each identity shows *Verified* under the right account.
- No hour-based rule exists anywhere in the code or the docs, except to say why not (§1).

## 7. Out of scope

- Rewriting existing histories to unify e-mails (it would look like concealment and break
  every clone); `doctor` reports, the owner decides.
- The ComplexGitSync / atCGS side of 3.6 (its own ticket, later).
- Deciding who owns the code: that is the valorisation service's and the consortium
  agreement's, not genkey's. genkey only makes the declared answer apply consistently.
