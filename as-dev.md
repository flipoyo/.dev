# as-dev — building, testing and finishing a change in adminSys

*Created: 2026-12-01*

*Fills in: ../../.distant/dev-sync/AgentConduct.md*

## Abstract — read this first

**What this document is.** This project's own fill-in for the
before-committing checklist, the pair rule and the testing section that
`DevSpecs.md` and `AgentConduct.md` state in general: which commands, which
repository, which paths, which choices. It restates none of their rules.

**Why it exists.** The shape of "finish a change" is the same for every
project, so it is written once in `AgentConduct.md`. The commands are this
project's, and this is the only place that holds them; `CLAUDE.md` keeps
the step titles. It was seeded from ComplexGitSync's `cgitsync-dev.md`
through HTAS's `htas-dev.md`, and cut down to what adminSys has: bash
scripts, no Python yet, no build.

**What you will find.** The Pixi commands, how to bootstrap a working
checkout, the eight checklist steps with this project's commands, the
doc-impact map that step 7 reads, the pair rule's fill-in, the attribution
fill-ins, and the testing layout.

**Who it is for.** Anyone — human or agent — changing scripts or docs in this
repository. Server admins only need [README.md](../../../README.md).

**What you need to do with it.** Follow it before every commit.

```mermaid
graph TD
    AC["AgentConduct.md<br/>the shape (shared)"] -->|"filled in by"| ME["as-dev.md<br/>YOU ARE HERE"]
    ME --> V["Versioning.md<br/>steps 4, 8"]
    ME --> T["DevTickets/<br/>the pair rule"]
    CLAUDE["CLAUDE.md<br/>the eight step titles"] -->|"points here"| ME

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class ME here;
```

---

## Commands

```bash
pixi install                         # the admin shell: git, git-crypt, gnupg, openssh, shellcheck
pixi run lint                        # bash -n on every script, then shellcheck
pixi run test                        # pytest of the adminsys package (py environment)
pixi run lint-py                     # ruff check src tests (rules E, F, I, UP, B)
pixi run fmt-check                   # ruff format --check src tests
pixi run asys --help                 # the asys command line (py environment)
pixi run sys detect                  # smoke test: which os/ layer applies to this machine
pixi run check-public                # nothing private would be published (scans the files git TRACKS)
pixi run genkey ...                  # sshKeyGen's genkey, mounted at .genkey (crypt-add, crypt-unlock, crypt-lock, create)
pixi run cgitsync status             # the tree (cgs environment, ComplexGitSync on HT-BETA)
cgitsync version diagnose            # how the tree is versioned; reads only
cgitsync version bump <level>        # orchestrator: runs pixi run bump-version
pixi run bump-version <level>        # writes pixi.toml, pyproject.toml, lib/common.sh, the README title
python3 .agent/.distant/dev-sync/scripts/tree_integrity.py --repo <repo>   # integrity guard, AgentConduct §4.5
```

`pixi run cgitsync` resolves to the `cgs` environment by itself; the default
environment keeps no Python. Commands that change a machine (`base`,
`update`, `ssh-harden`) need root and are **never** run on the development
workstation to test a change: see *Testing*.

**There is no CI**: the agent runs the gate on its own machine before every
commit. The gate is `pixi run lint`, `pixi run sys detect`,
`pixi run check-public`, and the integrity guard
([AgentConduct.md](../../.distant/dev-sync/AgentConduct.md) §4.5), run with
the system `python3` (the default environment keeps no Python) from the
root of every repository the change touched. A refusal is a blocking
defect: no commit message is delivered while it stands.

### Bootstrapping a working checkout

A plain `git clone` gets the scripts but no agentic mount. Bootstrap the
developer spec, `.config/asys-dev-beta.cgs`; its header lists the install
commands in order (bootstrap, `branch create HT-BETA`, `checkout HT-BETA`,
`self-history adopt`, `push`, `push --private`).

```bash
pixi run cgitsync bootstrap .config/asys-dev-beta.cgs adminSys
cd ~/.cgs/adminSys-<timestamp>      # the CGSHOME bootstrap prints
pixi install
for r in . .agent/.local/.claude .agent/.local/.localSpec .agent/.local/.dev; do
  python3 .agent/.distant/dev-sync/scripts/tree_integrity.py --repo "$r" --install-hook
done
```

**Before the bootstrap, the owner creates the private repository `adminSys-secrets`**
(same forge and account, with a `main` branch, git-crypt initialised, content from
`docs/secrets-repository-template/`: `docs/04-secrets-git-crypt.md` §2). The bootstrap mounts it
at `secrets/` as `private/local`, and it arrives **locked**: unlock it on the admin's own machine, never
on a host, with sshKeyGen's genkey (`pixi run genkey crypt-add secrets` once, then `pixi run genkey crypt-unlock
secrets` and `pixi run genkey crypt-lock`; `git-crypt unlock <keyfile>` is only the way back). Without it the bootstrap cannot clone that mount.

The last loop installs the integrity guard as a `pre-commit` hook in the
project and in each private/local spec mount, once per clone: hooks are not
cloned. It never overwrites an existing hook; it prints the line to add.

The private/local mounts (`.agent/.local/*`, `.omniscience`) are on
`adminSys_HT-BETA`, derived by `cgitsync` from the tree; the distant ones
stay on `main`; ComplexGitSync, the tool, stays on `HT-BETA` and is never
written from this tree. sshKeyGen is developed in its own Operating Space,
never from this one.

## Before committing — this project's own fill-ins

Do all of these as part of the change, not as a follow-up. The shape is
[AgentConduct.md](../../.distant/dev-sync/AgentConduct.md) §1.

1. **`pixi run lint` must pass with no new finding**, and `pixi run sys
   detect` must print a `family` line. The shellcheck findings that predate
   the change are listed in the report, not hidden (`audit.md` #1).
2. **No build counter**: adminSys has nothing built. For a change to
   `src/adminsys/` or `tests/`, `pixi run test`, `pixi run lint-py` and
   `pixi run fmt-check` pass (the `py` environment; the default one keeps no Python).
3. **`pixi run check-public` is run again once the lanes' files are tracked**: it scans
   `git ls-files`, so files still untracked at the gate are not scanned. Before a commit
   message is delivered it is run against the committed tree or a clean checkout, or on a
   copy of the working tree without `.git` (which scans every file); the report says which.
   **`cgitsync status`, run from this tree's own root, must show
   `errors=0`**, and the integrity guard must print `clean` in every
   repository the change touched (*Commands*).
4. **`cgitsync version bump {patch,minor,major}`, from the tree's root,
   for every change to `bin/`, `common/`, `lib/`, `os/`, `.config/`, a task,
   or a user document**, `patch` at least; `--dry-run` first. The level is
   the orchestrator's call ([Versioning.md](Versioning.md)). Never
   hand-edit a version field.
5. **Write the `CHANGELOG.md` entry** of the new version, user-facing, in
   the same change.
6. **Update [AdditionalSpecs.md](../.localSpec/AdditionalSpecs.md)** if a
   responsibility moved between the portable part and `os/<family>/`, and
   [CLASSIFICATION.md](../../../CLASSIFICATION.md) with it.
7. **Update every document the doc-impact map names for the change**
   (below), in the same change. The scripts are the reference: a document
   names no command, option, file or task the scripts lack.
8. **Deliver one commit message** and use it unchanged in every repository
   the change touched: `adminSys-<version> <summary>`, plain English, three
   lines at most, the version read from `pixi.toml` after step 4. Deliver it
   as text; committing and pushing are the owner's call.

## The doc-impact map — step 7

| A change to | Updates |
|---|---|
| A `bin/sys` command or option | `bin/sys` usage text, README §3, the doc of `docs/` that covers it |
| `common/*.sh`, `os/<family>/os.sh` | `CLASSIFICATION.md` if a line moved between portable and system-dependent; the `docs/` page of that topic |
| `os/<family>/packages.ini` | README §3.6 if a group is added; `CLASSIFICATION.md` |
| A new OS family | README §4 and §6 (*Status*), `CLASSIFICATION.md` |
| `.config/as.cgs`, the server install | `TUTOS/Config-server-Infra-DigitalTwin.md`, README *A server of the HydrologicalTwin infrastructure* |
| `.config/as-dev-beta.cgs` | this file's *Bootstrapping*, `AgenticManifest.md` |
| `pixi.toml` tasks or environments | README §3, this file's *Commands* |
| `share/tw/*` (`tw-connect`, `tw-gate`, `tw-keys`), `share/host/*`, `roles/tw_connect.py`, `gate/serve.py`, `gate/register.py` | `AdditionalSpecs.md` §8.16.6 and §8.17, `TUTOS/Serve-a-twin.md`, `TUTOS/Groups-logins-ACL.md`, `TUTOS/Install-a-GATE.md`, `docs/02-accounts-and-access.md`; `pixi run lint` reaches `share/tw` and `share/host` (`common/check-syntax.sh`) |
| An `asys` verb (`users`, `system`, `rebuild`, `twin-ready`) or `[host]` profile key | `AdditionalSpecs.md` §8.2, §8.16.3, §8.16.7; README (the four commands), `TUTOS/Install-a-GATE.md`, `docs/02-accounts-and-access.md`; `bin/sys` forwards only `plan` and `apply` |
| A version bump (step 4) | the four `bump-version` targets (`pixi.toml`, `pyproject.toml`, `lib/common.sh`, the README title), written by the script, and `CHANGELOG.md` (step 5) |

## The pair rule — this project's fill-in

The rule in full is [AgentConduct.md](../../.distant/dev-sync/AgentConduct.md)
§4. Implementing a ticket from [DevTickets/openTickets/](DevTickets/openTickets/)
takes a worker agent that makes the change and an independent orchestrator
agent that quotes it against this checklist, runs step 4 (`cgitsync version
bump`), and writes the record with `cgitsync self-history add`. Drafting,
ranking or closing a ticket is orchestration already. A ticket that names
lanes (AgentConduct §4.3) has one worker per lane, each in its own git
worktree (cut from the committed HEAD: the lead checks it, the harness may use a stale
`origin/HEAD`), and still **one** orchestrator: it quotes each lane, then the
merged wave at each gate, writes one `cgitsync self-history add` record per
lane, and makes step 4's call once per gate, never per lane. The harness
puts each worker's worktree in `.claude/worktrees/`, which `.gitignore`
already ignores (its `.claude/` line). The lead removes each lane's worktree
and branch once the lane is merged (`git worktree remove <path>`, then
`git branch -D <branch>`), before the orchestrator quotes the merged whole;
the orchestrator runs the integrity guard as one of its checks
(AgentConduct §4.5). Only the orchestrator writes `CHANGELOG.md`'s version heading, the
version fields and `pixi.lock`. **The orders are in
[CLAUDE.md](../.claude/CLAUDE.md)**, *When the owner says `implement
<ticket>`*.

## Attribution — this project's fill-ins

[AgentConduct.md](../../.distant/dev-sync/AgentConduct.md) §3 states the
rules.

- **No agent credit on a commit**, merge or pull request, in any repository
  of the tree. The README's *LLM assistance* section is the acknowledgement.
- **Private repositories** (`adminSys` itself, `.localSpec`, `.claude`,
  `.dev`, `.omniscience`, `.memory`, `.self-history`) name the real vendor
  and model.
- **Accounting.** What an agent did goes in `.cgitsync/.memory/.self-history`
  only.
- **Commit identity.** Commits use the identity the owner set for this
  repository (`git config user.email`); an agent never changes it.

## Testing — this project's own layout

[DevSpecs.md](../../.distant/dev-sync/DevSpecs.md) *Testing* is the rule.

- The bash scripts have no test suite: `pixi run lint` (syntax and shellcheck, on `bin lib common os` and, since 0.7.0, `share/tw`) and
  `pixi run sys detect` are their gate. The Python package has one, `tests/`, run by
  `pixi run test` on fakes (`tests/fakes.py`); `tests/guards/` holds the static rules (no
  OS name outside `os/rhel.py` and `os/debian.py`, no access to a key or a token) and
  `tests/containers/` the harness for disposable AlmaLinux and Debian containers, which
  skips itself when no podman or docker exists. A test never edits `sys.modules`, and never
  holds a whole private-key armor line (`check-public` blocks it): a fixture builds it from
  two strings. The guards allow exactly two things (plus `.gnupg`, below): the module path
  `adminsys.resources.service` in the OS-name guard, and the exact strings `.ukey` (the empty key directory, `.cgs/.ukey`) and `.gnupg`
  (the ACL exclusion list, AdditionalSpecs §8.16.8) in `roles/twin_host.py` in the secret guard, plus the refusal
  markers in `resources/omniscience.py` and `resources/authorized_key.py`. The `py`
  environment pins no ruff version; `[tool.ruff.lint] select` in `pyproject.toml` does.
- A command that changes a machine is tested on a disposable machine or
  container of the family it targets, never on the workstation; the report
  says on which family it ran, and that it did not run on the other.
- `tests/sandbox/` is such a disposable machine, and needs no root and no container engine: a
  user namespace with its own `/etc`, `/home`, `/var` and `/data`, on the host's kernel and
  read-only `/usr`. The real `asys apply`, `setfacl`, `sudo`, `tw-connect` and `tw-gate` run
  there, and the tests judge what each person is then allowed. A change to a role, a resource or
  `share/tw/` adds its test there. It runs with `pixi run test` and skips, with its reason, where
  user namespaces or `newuidmap` are missing; a skipped sandbox is said in the report. It has no
  systemd and no package manager, and its "rhel" case is detection and commands on this kernel,
  not an AlmaLinux run.
- `os/debian` is untested (README §6): a change there says so in the report.
