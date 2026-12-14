> **Done — 2026-12-14, adminSys 0.5.0.** Implemented as planned, with the owner answers D1 (b) hosts.env 0600, D2 (a) adminSys-secrets, D3 (a) the secrets/** rule kept one release, D4 (a) an unlocked clone on the admin own machine only. Tested on fakes only: the repository does not exist yet, so rows 1 and 3 are proven by the owner at the first unlock and by HostTakeover.

# HostInventory — a secrets repository, encrypted by git-crypt and mounted at secrets/, holds HTB1 and MOLO1, reached as $HTB1 and $MOLO1

*Created: 2026-12-14*

*Branch: HT-BETA*

> **Roadmap:** [TowardsHTBS](../Roadmap/TowardsHTBS_Roadmap.md), step 1, role DEV2. It waits for
> nothing and runs alongside HostLevels. HostTakeover waits for it. sshKeyGen's `git-crypt-keys`
> later replaces its manual unlock.

> **Owner answers — 2026-12-14:**
> - **The encrypted register is a repository of its own**, a secrets Operating Space encrypted by
>   git-crypt, mounted by default at `secrets/` in adminSys. HTB1 and MOLO1 are the addresses it
>   hides. *"It would be elegant to be able to use them in the infrastructure with the commands
>   `$HTB1` and `$MOLO1`."*
> - **The git-crypt keys are sshKeyGen's.** For the proof of concept, a symmetric key kept in the
>   UniversalKey; at term (step 2), git-crypt's GPG mode, so no key is left on a host.
> - **A git-crypt repository must work for the proof of concept.** This one is the first.
> - The laptops are not administered by adminSys.

## Abstract — read this first

**The one-line version.** HTB1 (AlmaLinux) and MOLO1 (Debian) are reached today by addresses typed
by hand, and adminSys keeps its secrets in a `secrets/` folder of its own repository. This plan
moves them to a private repository of their own, encrypted by git-crypt and mounted at `secrets/` by
`asys-dev-beta.cgs`. That repository holds the inventory of hosts and their declarations. `asys
hosts env` turns the inventory into `$HTB1` and `$MOLO1` in a shell. The SSH blocks stay
sshKeyGen's: genkey reads the address from the same inventory. No address appears in clear in any
tracked file, commit message or CHANGELOG.

**What this document is.** What it makes (§1), the acceptance (§2), the lanes (§3), the decisions
for the owner (§4), what stays out (§5).

**Why it exists.**
- HostTakeover, PocCheck and HostAdminCheck all name the two hosts, in commands that end up in
  documents. A name that stands for an address keeps those documents public.
- A secrets repository of its own can be mounted by any Operating Space that needs it, and gives
  the proof of concept its first working git-crypt repository.

**Who it is for.** The owner, who answers §4, and the agents of the `implement HostInventory` run.

**What you need to do with it.** Pile 1, rank 2. Answer D1 to D3 before the run. Until sshKeyGen's
`git-crypt-keys` lands, the repository is unlocked by hand with `git-crypt unlock <keyfile>`
(`docs/04-secrets-git-crypt.md`).

```mermaid
graph LR
    REPO["secrets repository<br/>private, git-crypt"] -->|"mounted at secrets/<br/>by asys-dev-beta.cgs"| INV["secrets/hosts.toml<br/>secrets/hosts/NAME.toml"]
    UK["UniversalKey<br/>(sshKeyGen, git-crypt-keys)"] -.->|"genkey crypt-unlock"| REPO
    INV --> R["IV reader<br/>asys hosts list, env"]
    R --> ENV["$HTB1, $MOLO1"]
    INV -.->|"read by genkey"| SSH["Host htb1, Host molo1<br/>(genkey writes them)"]
    ENV --> HT["HostTakeover (1-3)"]

    classDef gate fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class REPO gate;
```

---

## 1. What it makes

- **The secrets repository.** A new private repository, initialised with git-crypt
  (`git-crypt init`, every file encrypted except its `README.md` and `.gitattributes`). It is
  mounted at `secrets/` by `.config/asys-dev-beta.cgs` as `private/local`. cgitsync already
  reports it `locked` or `unlocked` and refuses to push anything in clear under it. adminSys's own
  `secrets/` folder is retired:
  - its `README.md` moves into the new repository;
  - `.gitignore` takes `secrets/` so the mount is never committed by adminSys;
  - the `secrets/**` git-crypt rule of `.gitattributes` stays one release, as a guard, and then
    goes (D3).
- **The inventory.** `secrets/hosts.toml`: one table per host, holding its name (`HTB1`, `MOLO1`),
  address, SSH port, the login used to reach it, and its family (`rhel`, `debian`). Names are upper
  case and are the only thing a public file ever cites. sshKeyGen's genkey reads the same file to
  write its `Host` blocks (request `git-crypt-keys`, point 3): **adminSys writes no `Host` block**.
- **The host declarations.** `secrets/hosts/<NAME>.toml`, one per host, as HostTakeover D1 decides.
- **The reader.** `asys hosts list` prints names and families, never an address. `asys hosts env`
  prints `export HTB1=<address>` lines, as D1 decides. Each refuses, with a message naming
  `docs/04-secrets-git-crypt.md`, when `secrets/` is missing or locked.
- **The use.** `ssh $HTB1`, `scp file $MOLO1:`, or `ssh htb1` through genkey's block. A document
  writes `$HTB1`, never the address.

## 2. Acceptance

| # | Line | Evidence |
|---|---|---|
| 1 | The secrets repository is encrypted on its remote | `git-crypt status -e` in `secrets/` lists `hosts.toml` and `hosts/`; a fresh clone without the key shows `\0GITCRYPT` blobs; `pixi run cgitsync status` shows it `locked` before the unlock and `unlocked` after |
| 2 | It is mounted, never committed by adminSys | `asys-dev-beta.cgs` declares it; `git status` of adminSys ignores `secrets/`; `git ls-files secrets` in adminSys is empty |
| 3 | `$HTB1` and `$MOLO1` reach their hosts | `eval "$(asys hosts env)"; ssh $HTB1 true; ssh $MOLO1 true`, quoted without the addresses |
| 4 | A missing or locked mount gives a clear refusal | `tests/test_hosts.py` with a fixture: the message names `docs/04` |
| 5 | No address in clear | `bin/sys check-public` clean on the committed tree; `tests/guards/` unchanged and passing |
| 6 | The docs say how | `docs/04-secrets-git-crypt.md` rewritten for the secrets repository: create, unlock by hand, then by `genkey crypt-unlock` once sshKeyGen has it |

## 3. The lanes

**Nobody writes outside this tree.** The new repository is created by the owner (D2). The lane
writes its first content through the mount, as cgitsync does for any `private/local` repository.

| Wave | Lane | Owns | Delivers |
|---|---|---|---|
| A | **IV** reader | new `src/adminsys/hosts.py`, the `hosts` subcommand in `src/adminsys/cli.py`, `tests/test_hosts.py` (fake inventory, never a real address) | `list`, `env`, the refusals |
| A | **SC** secrets repository and docs | `.config/asys-dev-beta.cgs` (the mount and its header), `.gitignore`, `.gitattributes`, adminSys's `secrets/README.md` (moved out), the content of the secrets repository, `docs/04-secrets-git-crypt.md` | rows 1, 2, 6 |

**Interface shared.** The TOML format of `secrets/hosts.toml`, frozen by the orchestrator in
AdditionalSpecs §8.15 *The host inventory* before both lanes start. IV codes against a fixture in
that format, and SC writes the real file in it. The same section is what sshKeyGen's request cites.

**Gate.** Rows 1 to 6 quoted, the whole suite, ruff, `check-public`. Proposed release: minor (a new
subcommand, a new mount). This plan is archived and the roadmap updated in the same change.

## 4. Decisions for the owner

- **D1 — How the names reach a shell.** Options: (a) `eval "$(asys hosts env)"` from `~/.bashrc`
  of the admin's own machine; (b) a file `~/.config/adminsys/hosts.env`, written by
  `asys hosts env --write`, mode `0600`, sourced by `~/.bashrc`, so a shell starts without running
  `asys`. *Recommendation: (b).* **Blocks:** IV.
- **D2 — The secrets repository's name and forge.** Options: (a) `adminSys-secrets` on the same
  forge and account as adminSys's private repositories; (b) a name that says nothing (`infra-s`),
  same forge. *Recommendation: (a). The name is not secret, the content is.* **Blocks:** SC.
- **D3 — adminSys's own `secrets/**` rule.** Options: (a) kept one release as a guard, then
  removed; (b) removed now. *Recommendation: (a).* **Blocks:** SC.
- **D4 — Where an unlocked clone may live.** Options: (a) only on the admin's own machine, never on
  a host; (b) also on each host, for `asys` there. *Recommendation: (a). A host needs its own
  declaration, handed over by the run, not the addresses of the others.* **Blocks:** SC.

## 5. Out of scope

- Keeping the git-crypt key: sshKeyGen (`git-crypt-keys` now, `git-crypt-gpg` in 2027).
- SSH `Host` blocks: genkey writes them.
- The laptops: not administered by adminSys, and not in the inventory.
- A Host object registered in `.omniscience` (atCGS's note): step 2 or later.
