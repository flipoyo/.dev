# AsPackage — adminSys as a class-based Python package with the `asys` command line, for the GATEs of the DigitalTwin infrastructure

*Created: 2026-12-01*

*Branch: HT-BETA*

## Abstract — read this first

**The one-line version.** Turn adminSys's install philosophy (bash commands, the
system-dependent part isolated in `os/`) into a Python package, `adminsys`, whose
classes describe **what a machine must be** and compute **what to change**, behind a
command line `asys` that keeps the verbs and the readability of `bin/sys`: every change is
shown as the shell command it runs before it runs. adminSys owns the **hardware level**
of a GATE (OS, file systems, Unix accounts, services); atCGS and ComplexGitSync own the
**Operating Spaces** (TWINs) it hosts; sshKeyGen's **UniversalKey** is the boundary, and
adminSys only prepares its place.

**What this document is.** The request (§1), what exists (§2), the proposal (§3), the
work in parallel lanes (§4), the decisions for the owner (§5), acceptance (§6), out of
scope (§7).

**Why it exists.** Shell commands are intuitive but say nothing about the state they
reach: run twice, compared across machines, or checked before a TWIN lands, they give
no answer. A GATE of the DigitalTwin infrastructure must be **declared**, checked and
reproduced, the way ComplexGitSync declares a tree in a `.cgs`.

**Who it is for.** The owner, and the agents who implement it.

**What you need to do with it.** Pile 1, rank 1. Answer D7 (§5) to open the contract
C0; wave 0 starts at once, and each other decision blocks only the lanes §4.2 names.
Nothing here is built yet.

```mermaid
graph TD
    subgraph HW["GATE hardware — adminSys (root)"]
        H["Host<br/>OsFamily: Rhel · Debian"] --> L["Level<br/>ORX: /var /dat /home<br/>DEV: /data /home<br/>USR: /home"]
        L --> R["Resources<br/>Package · Service · Firewall<br/>User · Group · Directory+ACL · Sshd"]
    end
    G["UniversalKey slot<br/>adminSys prepares the place<br/>sshKeyGen / atCGS fill it"]
    subgraph OS["Operating Spaces — ComplexGitSync + atCGS (user)"]
        T1["TWIN A<br/>.atcgs gate"]
        T2["TWIN B<br/>.atcgs gate"]
    end
    R --> G
    G --> T1
    G --> T2
    I["identities<br/>sshKeyGen · atCGS register<br/>.omniscience"] -. read only .-> R
    CLI["asys plan · asys apply<br/>shows each shell command"] --> H

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class CLI here;
```

---

## 1. The request

The owner, 2026-12-01 (filed closed as `archive/.closedUserTicket/20261201_as_package.md`):

- adapt the install philosophy to a **class-based Python package**: easier than shell
  commands, but less intuitive; propose a solution;
- the command line is **`asys`**, the project **adminSys** (the request said `as`; the
  owner chose `asys` the same day, since `as` is the GNU assembler `gcc` calls);
- identities are managed by **sshKeyGen and atCGS**, not by adminSys;
- an **admin level on the file systems** of a server: **ORX** (`/var`, `/dat`, `/home`),
  **DEV** (`/data`, `/home`), **USR** (`/home`), a mirror of the git-repository profiles
  ORX, DEVX, USRX of atCGS and GX4G;
- adminSys installs the **hardware GATEs**: remote servers that act as gates of the
  DigitalTwin infrastructure; a GATE hosts **TWINs**, which are Operating Spaces with an
  atCGS gate;
- sshKeyGen's **UniversalKey** sits at the boundary of the hardware and the Operating Spaces.

## 2. What exists today

- **adminSys 0.1.4**: `bin/sys` (one entry, bash) → `common/*.sh` (portable) → the
  `os_*` functions of `os/<family>/os.sh` and the groups of `packages.ini`; families
  `rhel` (tested on AlmaLinux 10) and `debian` (untested). Commands: `detect`, `base`,
  `update`, `pixi`, `ssh-agent`, `ssh-harden`, `crypt-init`, `check-public`. Each runs
  actions; none reports a state or a difference.
- **Bootstrap constraint**: a fresh server has bash and nothing else; `bin/sys` needs
  only git to be fetched. Python comes with pixi, after step 3.2 of the README.
- **atCGS** (1.13.2-alpha): the gate of an Operating Space; profiles **OPX** (`0000`),
  **DEV** (`1000`), **USR** (`1100`), **PUB** (`1111`) written in each twin's register
  (`.cgitsync/.memory/.register`); identities published in `.omniscience`; ssh keys
  sealed in the UniversalKey, loaded into a private ssh-agent for one command, never `~/.ssh`.
- **sshKeyGen** (0.4.3): makes keys, UniversalKey, deploy keys; its ticket `GitIdentities`
  (its own Operating Space) plans identity profiles bound per repository.

## 3. The proposal

### 3.1 Declarative classes, imperative display

The intuitive part of a shell script is that you can read what it does. The package
keeps that, and adds what a script lacks, the state:

```text
$ asys plan gates/htb1.toml
host htb1 (rhel, AlmaLinux 10) — level ORX
  + package fail2ban            dnf install -y fail2ban
  + service fail2ban enabled    systemctl enable --now fail2ban
  ~ directory /dat              chmod 2770 /dat ; chgrp as-orx /dat
  = sshd PasswordAuthentication no
2 to add, 1 to change, 12 unchanged
$ sudo asys apply gates/htb1.toml       # the same list, then runs it
```

Every resource class has three methods: `check()` reads the machine, `plan()` returns the
changes, `apply()` runs them; each change carries the **exact shell command** it runs,
so `plan` reads like the script it replaces and `apply` is idempotent: run twice, the
second run changes nothing.

### 3.2 The classes

| Class | Replaces | Holds |
|---|---|---|
| `Host` | `bin/sys detect` | the machine: name, `OsFamily`, `Level`, its resources |
| `OsFamily` → `Rhel`, `Debian` | `os/<family>/os.sh` | package manager, firewall, sudo group, ssh service name; `packages.ini` stays data |
| `Level` → `ORX`, `DEV`, `USR` | — (new) | the file-system layout and the Unix groups of that level (3.3) |
| `Resource` → `Package`, `Service`, `FirewallRule`, `User`, `Group`, `Directory` (owner, mode, ACL, quota), `SshdSetting`, `AuthorizedKey`, `PixiInstall` | `common/*.sh` | one thing on the machine, with `check/plan/apply` |
| `Role` → `Base`, `Build`, `SshHarden`, `Gate`, `TwinHost` | the `bin/sys` commands | a named set of resources (`asys apply --role base` = today's `sys base`) |
| `Gate` | — (new) | a `Host` of the DigitalTwin infrastructure: its level, the TWINs it hosts, the UniversalKey slots |

The OS boundary of adminSys holds unchanged: **only `OsFamily` subclasses know which
distribution runs**; a `Resource` asks its `Host.os` for a command, never names `dnf`.

### 3.3 The levels — hardware mirror of the atCGS profiles

| Level | File systems | Unix group | Mirrors (atCGS / GX4G) |
|---|---|---|---|
| **ORX** | `/var`, `/dat`, `/home` | `as-orx` (and `wheel`/`sudo`) | OPX / ORX: runs the GATE and its TWINs |
| **DEV** | `/data`, `/home` | `as-dev` | DEV / DEVX: develops on a TWIN |
| **USR** | `/home` | `as-usr` | USR / USRX: reads a TWIN |

A person's level on a GATE is **read**, never decided by adminSys: from the atCGS
register of the TWINs the GATE hosts (the highest profile wins), or from the GATE's
declaration (3.5) while atCGS has no API for it (D3). adminSys turns it into a Unix
account, a group and the ACLs of the level's directories.

### 3.4 The boundary: hardware, UniversalKey, Operating Spaces

| | adminSys | sshKeyGen | atCGS / ComplexGitSync |
|---|---|---|---|
| Runs as | root, on the GATE | the person | the person, inside a TWIN |
| Owns | OS, packages, firewall, sshd, Unix accounts, groups, `/var` `/dat` `/data` `/home` layout, ACLs, quotas | keys, the UniversalKey, the identity profiles | the TWINs: `.cgs`, register, profiles, `.omniscience` |
| UniversalKey | **prepares the place**: a private directory per account (0700), no private key in `~/.ssh` for a TWIN account, a tmpfs for agent sockets | **writes and opens** the UniversalKey | **loads** its keys for one command |
| Keys | installs **public** keys only (`AuthorizedKey`), read from `.omniscience` or a deploy key | makes them | uses them |

adminSys never reads a secret, never holds a token, never writes a private key.

### 3.5 Declaring a GATE

One TOML file per GATE, versioned in a private repository (D5), not in adminSys:

```toml
[gate]
name = "htb1"
level = "ORX"
roles = ["base", "ssh-harden", "gate"]

[[twin]]
cgs = "github:flipoyo/HydrologicalTwinAlphaSeries:htas-beta.cgs"   # the TWIN's install spec
account = "htas"                 # the Unix account that holds the Operating Space
area = "/dat/twins/htas"
```

`asys apply` makes the accounts and the areas; installing the TWIN itself is
`cgitsync bootstrap` run **as that account**, by atCGS (D6), never by root.

### 3.6 Packaging and the command line

- **Python package `adminsys`** (src layout, `pyproject.toml` beside `pixi.toml`, as
  ComplexGitSync and HTAS); Python in a new pixi feature, the default environment stays
  Python-free for the bash bootstrap.
- **`asys` is the command line**: the package's console script, and a pixi task
  (`pixi run asys plan …`). The name is free on the system and on conda-forge; the PyPI
  name `asys` is taken, so the distribution stays `adminsys` (D1).
- **Root without trusting user-writable code**: `sudo asys apply` must not run Python from
  a tree the admin's account can write, or any process of that account becomes root. The
  GATE install puts adminSys in a root-owned place (`/opt/adminSys`, from `as.cgs`) and
  `apply` runs from there (D4).
- **`bin/sys` stays** for the bootstrap (bash, no Python) and calls the package once it
  is installed; a `bin/sys` command is retired only when its `Role` has parity (D2).

## 4. The work — parallel lanes

The work is cut into **lanes** that run at the same time. One thing makes that possible:
a small **contract** (C0) that fixes every interface and every class signature before
anyone writes a body. After it, each lane fills in its own files against stubs and
fakes, and the lanes meet only at three **joins**. The critical path is four steps
(C0 → the longest lane → a join → J3), where the milestone plan had five steps in a row.

```mermaid
graph LR
    D7["D7 answered"] --> C0
    subgraph W0["Wave 0 — starts now"]
        C0["C0 contract"]
        L5["L5 gate TOML"]
        L7["L7 root install<br/>bin/sys front"]
        LH["LH container<br/>harness"]
        L8["L8 guard tests"]
        L9["L9 doc drafts"]
    end
    subgraph W1["Wave 1 — after C0, all in parallel"]
        L1["L1 OsFamily<br/>Rhel · Debian · detect"]
        L2a["L2a Package<br/>Service"]
        L2b["L2b FirewallRule"]
        L2c["L2c SshdSetting"]
        L2d["L2d PixiInstall"]
        L3a["L3a User · Group"]
        L3b["L3b Directory<br/>ACL · quota"]
        L3c["L3c AuthorizedKey<br/>.omniscience reader"]
        L4["L4 engine<br/>plan · apply · Role"]
        L6["L6 Level<br/>ORX · DEV · USR"]
    end
    C0 --> L1 & L2a & L2b & L2c & L2d & L3a & L3b & L3c & L4 & L6
    L1 & L2a & L2b & L2c & L2d & L4 & LH --> J1["J1 system roles<br/>Base · Build · SshHarden"]
    L3a & L3b & L3c & L4 & L5 & L6 --> J2["J2 Gate · TwinHost"]
    J1 & J2 & L7 & L8 & L9 --> J3["J3 acceptance §6<br/>docs final"]

    classDef join fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class C0,J1,J2,J3 join;
```

### 4.1 The contract (C0) — the only serial step

One worker, small, merged before wave 1 opens. It holds **no logic**: interfaces,
signatures, stubs that raise `NotImplementedError`, and the fakes the lanes test against.

- `pyproject.toml` (src layout), the pixi feature with **every** dependency the lanes
  need (pytest, ruff; `tomllib` is stdlib), the `asys` console script and pixi task.
- `cli.py` with every subcommand already declared (`detect`, `plan`, `apply`, `--role`,
  `--help`), each calling a stub: no lane edits `cli.py` afterwards.
- `core/`: `Change` (kind `+ ~ =`, label, **exact shell command**), `Resource` (abstract
  `check/plan/apply`), `Runner` (runs and logs a command; `FakeRunner` records it),
  `Host`.
- `os/base.py`: the abstract `OsFamily`, i.e. every method a resource may ask for
  (install, service enable, firewall rule, sudo group, ssh service name, package group).
- The **constructor signature** of every resource, `Role`, `Level` and `Gate`, as stubs, so
  a lane that composes another lane's class codes against the signature, not the body.
- `tests/fakes.py`: `FakeOsFamily`, `FakeRunner`, a fake root file system.

D7 is the only decision that blocks C0: push or pull decides whether `Runner` is local
or goes over ssh.

### 4.2 The lanes

Each lane is one worker in its own git worktree, quoted by its own orchestrator, and
**owns its files**: no two lanes write the same file. Paths are under `src/adminsys/`
unless stated; each lane also owns `tests/test_<its module>.py`.

| Lane | Wave | Waits for | Owns | Delivers |
|---|---|---|---|---|
| **C0** contract | 0 | D7 | `pyproject.toml`, `pixi.toml`, `cli.py`, `core/`, `os/base.py`, `tests/fakes.py`, every stub | 4.1 |
| **L5** gate TOML | 0 | — (D5 only decides where the files live) | `gate/schema.py`, `gate/load.py` | the TOML of 3.5 parsed and validated into a `Gate` dataclass |
| **L7** root install | 0 | D2, D4 | `.config/as.cgs`, `bin/sys` | adminSys root-owned under `/opt/adminSys`; `bin/sys` calls `asys` once installed, else stays bash |
| **LH** harness | 0 | — | `tests/containers/` | disposable AlmaLinux and Debian containers, a fixture that runs `common/*.sh` or `asys` inside one and returns the machine's state |
| **L8** guards | 0 | — | `tests/guards/` | the static tests of §6: no package manager, firewall or service name outside `os/`; no import or file access towards a key, a UniversalKey or a token |
| **L9** doc drafts | 0 | — | `TUTOS/Install-a-GATE.md` (new), drafts of `TUTOS/Config-server-Infra-DigitalTwin.md` and the `asys` section of `README.md` | written from this ticket; finished at J3 |
| **L1** OS families | 1 | C0 | `os/rhel.py`, `os/debian.py`, `os/packages.py`, `host.py` body | `packages.ini` read as data; `asys detect` prints what `bin/sys detect` prints; tests on fake `/etc/os-release` |
| **L2a** | 1 | C0 | `resources/package.py`, `resources/service.py` | `Package`, `Service` |
| **L2b** | 1 | C0 | `resources/firewall.py` | `FirewallRule` |
| **L2c** | 1 | C0 | `resources/sshd.py` | `SshdSetting`, with the keep-a-session-open guard of docs/02 |
| **L2d** | 1 | C0 | `resources/pixi.py` | `PixiInstall` |
| **L3a** | 1 | C0 | `resources/account.py` | `User`, `Group` |
| **L3b** | 1 | C0 | `resources/directory.py` | `Directory` with owner, mode, ACL, quota |
| **L3c** | 1 | C0 | `resources/authorized_key.py`, `omniscience.py` | `AuthorizedKey`, public keys read from `.omniscience` |
| **L4** engine | 1 | C0 | `engine/plan.py`, `engine/apply.py`, `roles/role.py` | the `plan` display of 3.1 with its totals, `apply` with the command log, `Role` as a named set of resources, the idempotence test on fakes |
| **L6** levels | 1 | C0, D3 | `levels.py` | `ORX`, `DEV`, `USR` as data: directories and groups of 3.3 |

Every resource lane tests against `FakeOsFamily` and `FakeRunner` only: none waits for
L1 or L4.

### 4.3 The joins

| Join | Waits for | Owns | Delivers |
|---|---|---|---|
| **J1** system roles | L1, L2a–d, L4, LH | `roles/base.py`, `roles/build.py`, `roles/ssh_harden.py` | `asys plan --role base` compared with `common/base.sh` on a fresh container of each family; `apply` twice, second run 0 change |
| **J2** gate | L3a–c, L4, L5, L6, D6 | `roles/gate.py`, `roles/twin_host.py` | `Gate`, `TwinHost`: accounts, areas, UniversalKey places of 3.4, from a gate TOML |
| **J3** acceptance | J1, J2, L7, L8, L9 | the final docs, `CHANGELOG.md` | every line of §6 on a container of each family; L9's drafts finished; `bin/sys` commands retired or kept per D2 |

J1 and J2 run in parallel: J2 resolves role names (`"base"`) through `Role`, not through
J1's classes, and J3 checks a gate TOML that names both.

### 4.4 The rules that keep the lanes apart

- **One lane, one set of files.** A lane that needs a change in a file it does not own
  (a signature in C0, most often) stops and asks; the change lands in C0's files as its
  own small commit, and every lane rebases on it.
- **Shared files belong to the merge, not to a lane**: `CHANGELOG.md`, the version
  fields and `pixi.lock` are written only by the orchestrator when it merges a lane, one
  merge at a time.
- **Each lane lands as its own commit** (one concern per commit), quoted against the
  eight steps by its own orchestrator.
- **Versions, proposed** (the orchestrator decides): a lane is a `patch`; each join is a
  `minor`: C0 → 0.2.0, J1 → 0.3.0, J2 → 0.4.0, J3 → 0.5.0.

## 5. Decisions for the owner

- **D1 — The command name: decided** (owner, 2026-12-01). The command line is `asys`;
  the package and its PyPI distribution are `adminsys`.
- **D2 — `bin/sys` during the transition**: kept as the bash bootstrap and as a thin
  front of the package (proposed), or retired at M3.
- **D3 — ORX versus OPX.** atCGS's profiles are OPX/DEV/USR/PUB; the request says ORX,
  DEVX, USRX (GX4G). Which spelling does adminSys use, and does a level come from the
  atCGS register (needs an atCGS reading interface) or from the GATE TOML?
- **D4 — Root execution**: `/opt/adminSys` root-owned, installed by `as.cgs` as root
  (proposed), or `apply` as a separate root-owned pixi environment.
- **D5 — Where GATE declarations live**: a private repository of GATEs (proposed, it
  names servers and addresses), or `secrets/` of adminSys under git-crypt.
- **D6 — Who installs a TWIN on a GATE**: atCGS as the TWIN's account (proposed), or
  `asys apply` calling `cgitsync bootstrap` through `sudo -u`.
- **D7 — Push or pull**: `asys apply` runs **on the GATE** from its own adminSys
  (proposed, as with VS Code Remote-SSH today), or from the operator's machine over ssh
  to many GATEs (Ansible-like, more to secure).

## 6. Acceptance

- `asys plan` on a machine already set up by `bin/sys base` reports **0 change**; on a
  fresh AlmaLinux container it lists what `common/base.sh` would do, each line with its
  shell command.
- `sudo asys apply` twice in a row: the second run changes nothing.
- No `Resource` names a package manager, a firewall or a service name: only `OsFamily`
  does (test).
- The default pixi environment still has no Python, and `bin/sys detect` still works on
  a server with only bash and git.
- No code path of `adminsys` reads a private key, a UniversalKey or a token (test on the
  imports and the file accesses).
- `pixi run asys --help` and the installed `asys` show the same commands.

## 7. Out of scope

- Making, storing or loading keys and identities (sshKeyGen `GitIdentities`, atCGS).
- Installing the content of a TWIN (ComplexGitSync, atCGS).
- Configuration management of machines outside the DigitalTwin infrastructure.
