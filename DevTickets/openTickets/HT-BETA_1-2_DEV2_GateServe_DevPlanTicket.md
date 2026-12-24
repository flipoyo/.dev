# GateServe — asys makes a host a GATE that serves `htbs tw-connect NAME`: a registered person asks, as-orx records the state, the profile gets htas or htas-dev

*Created: 2026-12-24*

*Branch: HT-BETA*

> **Roadmap:** [TowardsHTBS](../Roadmap/TowardsHTBS_Roadmap.md), milestone M1, role DEV2, held by the
> owner. Ranked **1-2**, on the critical path: HTBS's TwConnect wave C (M1) waits for it. Ready: waves 0 to B
> run on fakes and in `tests/sandbox`. Wave C, on MOLO1, waits for D9.

> **Owner answers to D1 to D8 — 2026-12-24 (they win over every line below).**
> - **D1** No forced command. htbs gives no GATE name to a person who does not hold it: it is an
>   infrastructure secret of adminSys-secrets. `GATE` below is the alias of someone who has it.
> - **D2** `i` grows only when the Merkle root is new.
> - **D3** The **first `tw-connect` installs** the twin. htbs waits 300 s: the install must fit, or
>   the next call finishes it.
> - **D4** *"What devx receives through htas-dev lands in /data/TWX. What usrx receives through htas
>   lands in $HOME/TWX. The operating space itself and its hypercubes and private distant files live
>   in /var under ORX orchestration."* Then, where HTBS differs: *"when disagreement HTBS wins"*, so
>   `home` in the answer is `/home/TWX`. And *"it is an API. htas runs from /home/TWX connected to
>   /var/TWX or any process held by ORX"*. So `/home/TWX` is the front a USRX runs `pixi run htas` in,
>   never a copy of the Operating Space. The command `htas` and its back end stay HTAS's (§8).
> - **D5** Every state's folder is kept: nothing is removed.
> - **D6** Yes, `AllowGroups as-usrx <administrative group>`, `sshd -t` first.
> - **D7** **Ask ComplexGitSync first** how `.local` is addressed:
>   `dependencies/ComplexGitSync/1-1_local-gate-repository.md`. This plan is not done before the
>   answer; the answer's `local` string is the one HTBS fixes.
> - **D8** as-orx owns `/var/.cgs`; no unix account per twin or state.
> - **D9** stays open, asked before wave C.

> **Owner answers, second round — 2026-12-24 (they win over every line below).** Frozen in AdditionalSpecs
> §8.17; its lane table (§8.17.11) replaces §5's ownership.
> - **.local** *".local is in /data/TWX accessible to devx, so it works. and the project part is in home/TWX
>   accessible to the 3 users opx, devx and usrx"* (opx is ORX). It replaces `.local.git` under `/var/.cgs`
>   in §2.1.
> - **Keys** The `orx` key writes on both `ht-synthcase` and `ht-synthcase-pipeline` (§2.6).
> - **Front** The pixi environment is installed at delivery in `/home/TWX`, read-only to people.
> - **Declaration** The GATE keeps its copy, `/etc/adminsys/gate.toml`; the owner copies it back to
>   adminSys-secrets.
> - **As frozen** `asys tw-connect` runs as root behind one fixed sudo command (§2.2 said as-orx, which
>   cannot create the places); the first `tw-connect` installs the twin (§2.3, D3).
> - **Open for M1** A USRX's `cgitsync bootstrap` fails on the `.local` it cannot read; cgitsync 9.6.0
>   refuses a `MOLO1:` provider (D7).

> **Owner answer — 2026-12-24, later.** AccessProfiles is dropped with no run on MOLO1: *"I don't want to
> break MOLO1 now"*, and the tests are to be hardened rather than a real run planned. So every lane of wave
> A proves its rows in `tests/sandbox` too (real `apply`, `sudo`, ACLs), and nothing is applied on MOLO1
> before the owner answers D9.

> **From** the short ticket [htbs-tw-connect-gate](../archive/.closedUserTicket/20261224_htbs-tw-connect-gate.md),
> sent by HTBS (TwConnect §2.4), and closed in this change.

> **Owner answers — 2026-12-24:**
> - htbs is the twin API on the client side. It connects to a GATE, which operates the back end, where
>   htbs is converted into `htas` (USRX) and `htas-dev` (DEVX).
> - The GATE side is this one plan. It replaces AccessProfiles wave D, and takes `asys-profile`,
>   `asys register`, `asys unregister` and `AllowGroups` from HostEntry, which keeps `asys update`.
> - M1 is MOLO1 serving the command. By hand is the fallback of each step, not a milestone.

## Abstract — read this first

**The one-line version.** `ssh GATE tw-connect NAME`, sent by htbs, runs `asys tw-connect NAME` as as-orx:
it finds the twin, records its state with cgitsync, delivers it to the profile of the person who asks, and
prints one TOML answer that htbs can check.

**What this document is.** What exists (§1), the design (§2), the meeting points with other plans (§3), the
acceptance (§4), the lanes (§5), the decisions for the owner (§6), the risks (§7) and what stays out (§8).

**Why it exists.** The client is released (HTBS 0.7.0) and tested against a fake GATE. No real GATE answers it.

**Who it is for.** The owner, as DEV2 and ORX. The lead, orchestrator and workers of `implement GateServe`.
DEV1, whose client reads the answer.

**What you need to do with it.** Answer D1 to D8 (§6), then run waves F0 to B.

```mermaid
sequenceDiagram
    participant X as htbs (X)
    participant L as X's login on the GATE
    participant O as as-orx (asys tw-connect)
    participant R as provider
    X->>L: ssh GATE tw-connect NAME
    L->>O: sudo, one fixed command
    O->>O: profile of the login, whereis NAME
    O->>R: a new state: STATE and release tag pushed, temporary key orx
    O->>O: deliver /home/TWX or /data/TWX
    O-->>X: one TOML answer on stdout, with STATE
```

---

## 1. What exists today (adminSys 0.7.0)

- **Profiles and ACLs** (AdditionalSpecs §8.16): as-orx, as-devx and as-usrx are locked, and nobody logs in
  as a profile. A person has a personal login, held in one profile by the declaration.
- **`/usr/local/bin/tw-connect`** takes `<TW> [<i>] [dev <str>]` and runs `tw-serve`, by sudo, as the account
  `ht-<TW>-<i>`. It bootstraps a recipe; it records no state and prints no answer.
- **`ssh-harden`** sets `PasswordAuthentication no`. A first key cannot be copied by its owner.
- **sshKeyGen 2.7.0** has `genkey temp` (ssh and GPG keys that end, served by an agent). There is no
  `genkey twin-key`, which AccessProfiles wave D expected.
- **cgitsync 9.7.0** has local variables and `release freeze`.
- **HTBS 0.7.0** fixes both ends of the wire: `docs/tw-connect.md` §6 (the request) and §7 (the answer).
- **`htas1/ht-synthcase`** has `main` and `1-poc-06.01`, no `HT-BETA` (2026-12-24). `ht-synthcase-pipeline`
  could not be read that day.

## 2. The design

### 2.1 Names and places

The names are the roadmap's §1. The places:

| Place | Holds | Written by | Read by |
|---|---|---|---|
| `/var/.cgs/htbs-TS/TW/` | the twin's back end: the install, `.local.git`, `.cgitsync/.memory` with every STATE | as-orx | as-orx |
| `/home/TWX` | the twin delivered to a USRX | as-orx | as-usrx |
| `/data/TWX` | the twin delivered to a DEVX | as-orx, then as-devx | as-devx; never as-usrx |
| `/var/.cgs/.tempkeys/` | the temporary keys, by name (`orx`, `devx`, `usrx`) | genkey, as as-orx | as-orx |

`TS` is written once, when the pipeline is installed on the host.

### 2.2 The way in

1. htbs runs `ssh GATE tw-connect NAME` as X's personal login (D1).
2. `/usr/local/bin/tw-connect` checks NAME against `^[a-z][a-z0-9]*$`, then runs one fixed command by sudo, as
   as-orx: `asys tw-connect NAME`.
3. asys takes the login from `SUDO_USER` and its profile from the groups. It never takes a profile from an
   argument. A login in no profile is refused.

Standard output holds the answer and nothing else. Logs go to stderr.

### 2.3 Serving

`asys tw-connect NAME [--dry-run]`, under a lock for each twin:

1. **whereis:** find `/var/.cgs/htbs-TS/TW`. Unknown twin: exit non-zero, with a message that names it.
2. **State:** let cgitsync build the GitTree State. If its Merkle root is new, write `TW-i.gts`, run
   `cgitsync release freeze` and push with the temporary key `orx`. Otherwise, serve the current `i` (D2).
3. **Deliver** TWX to the profile's place (§2.1), with the ACLs of §8.16.
4. **Convert:** give the profile its one task, in the `pixi.toml` of the answer: `htas` for a USRX,
   `htas-dev` for a DEVX. This is where htbs becomes HTAS's CLI.
5. **Answer** with the document of §2.4.

A failure before step 5 prints no answer and leaves `i` as it was. htbs waits 300 s at most, so the install
of the twin is done beforehand by ORX, with `asys twin install NAME` (D3).

### 2.4 The answer

One TOML document, exactly as `docs/tw-connect.md` §7 checks it: `tw`, `twx`, `i`, `branch`, `pipeline`,
`local`, `cgs`, `home`, `host_ts`, `state`, `merkle_root`, `gts`, and the two optional keys `role` and `pixi`,
which this plan always sends. `home` is `/home/TWX` for both profiles, since the client checks it (D4).

### 2.5 Registration: no registration, no access

- **The request** is what htbs prints: `kind = "tw-connect"`, `name`, `gate`, `login` (optional) and
  `public_keys`.
- **`asys register FILE|- [--profile usrx|devx|orx] [--login LOGIN]`**, run by ORX, shows the login and each
  key's fingerprint, then writes the login into the host declaration, `usrx` by default. It refuses a
  reserved name, a login already declared, and a key that is not a public ssh key. Then it plans and applies.
- **`asys unregister LOGIN`** locks the account, takes it out of its groups and removes its keys.
- **`asys-profile`** prints the caller's profile: `orx`, `devx`, `usrx` or `unregistered`.
- **sshd** admits only the members of as-usrx and the administrative group (D6).

### 2.6 The keys

as-orx makes them with `genkey temp create`, one per name and repository. `orx` writes on
`ht-synthcase-pipeline`; `usrx` and `devx` read `ht-synthcase`. genkey prints each public key, and ORX registers it at the
provider. An agent serves them for a lifetime; no profile reads a key file. asys itself never makes or
reads a private key (AdditionalSpecs §5): it calls the agent through one helper, `tw-keys`.

### 2.7 By hand

`asys tw-connect NAME --dry-run`, `asys register --dry-run` and `tw-keys --dry-run` print plain bash. A new
`TUTOS/Serve-a-twin.md` gives the whole path, each command with its bash below.

## 3. How it meets the other plans

- **AccessProfiles** is dropped (archived 2026-12-24). This plan changes AdditionalSpecs §8.16.6
  (`tw-connect`). MOLO1 never received the 0.7.0 model through `asys`.
- **HostEntry** (1-3) keeps `asys update`. `cli.py` is edited by both plans: one after the other.
- **Htb1Takeover** (1-5) brings this to HTB1 by `asys apply`, for GD.
- **GateLevels** (2-1, 2027) replaces the declaration by atCGS as the source of the profiles.
- **HTBS:** a change to the request or the answer is a request to HTBS first. Four points of the client were
  sent on 2026-12-24 (`htbs-gate-side`).
- **From ComplexGitSync** ([accessprofiles-local-variables-frozen](../archive/.closedUserTicket/20261224_accessprofiles-local-variables-frozen.md)):
  a local variable is relative to the install's root, never absolute; `CGSDATA` must be exported inside the sudo
  call; `release load` in place needs `--yes`.

## 4. Acceptance

| # | Row | Evidence | Lane |
|---|---|---|---|
| 1 | `tw-connect` refuses a bad NAME and any extra argument, and runs only the fixed sudo command; the sudoers file passes `visudo -cf` | `tests/test_role_tw_connect.py`; `bash -n` | WAY |
| 2 | The profile comes from the groups of `SUDO_USER`; no profile: refused | `tests/test_serve.py` | SERVE |
| 3 | An unchanged twin keeps its `i`; a new Merkle root gives `i + 1`; a failure leaves `i`; two calls at once give one state | `tests/test_serve.py` | SERVE |
| 4 | The answer is accepted by the client's own parser, for a USRX and a DEVX | `tests/test_answer.py`, on the example of `docs/tw-connect.md` §7 | SERVE |
| 5 | stdout holds the TOML and nothing else, logs on stderr | `tests/test_serve.py` | SERVE |
| 6 | `asys register` reads the request htbs prints, shows the fingerprints and refuses what §2.5 lists; `unregister` removes access | `tests/test_register.py` | REG |
| 7 | `asys-profile` prints the four words; sshd's `AllowGroups` passes `sshd -t` before the reload | `tests/test_role_host_entry.py`, `tests/test_role_ssh_harden.py` | HOST |
| 8 | A USRX never reads `/data/TWX` or `/var/.cgs`; no profile reads a key file | `tests/test_role_twin_host.py`; `getfacl` on MOLO1 | HOST |
| 9 | Each `--dry-run` prints bash that `bash -n` accepts, and changes nothing | the tests of each lane | all |
| 10 | AdditionalSpecs §8.16.6 and new §8.17, and the digest, say §2 | the diff | F0 |
| 11 | `TUTOS/Serve-a-twin.md`, `TUTOS/Install-a-GATE.md`, docs/02 and the README name only commands that exist | the orchestrator's link check | DOC |
| 12 | **On MOLO1 (M1):** DEV1 unregistered gets the request; registered, is served; the Merkle root is the same on both sides; the state and its tag are on `ht-synthcase-pipeline`; VS Code opens `/home/synthcase-1` | the owner's and DEV1's runs, quoted | R1 |
| 13 | lint, tests, guards, `check-public`, `cgitsync status` `errors=0`, `tree_integrity.py` | the orchestrator's quote | orchestrator |

## 5. Lanes

**Nobody writes outside this tree**: lead, orchestrator and workers. This is repeated in every launch prompt.

| Wave | Lane | Waits for | Owns | Rows |
|---|---|---|---|---|
| 0 | the lead | — | nothing; asks D1 to D8 | — |
| F0 | the orchestrator | wave 0 | `.localSpec/AdditionalSpecs.md` (§8.16.6, new §8.17), `.localSpec/digest.md` | 10 |
| A | **WAY** | F0 | `share/tw/*` (`tw-connect` rewritten, `tw-serve` removed, new `tw-keys`), `src/adminsys/roles/tw_connect.py`, `src/adminsys/roles/rebuild_twin.py`, `tests/test_role_tw_connect.py`, `tests/test_role_rebuild.py` | 1 |
| A | **SERVE** | F0 | new `src/adminsys/gate/serve.py`, new `src/adminsys/gate/answer.py`, new `tests/test_serve.py`, new `tests/test_answer.py` | 2 to 5 |
| A | **REG** | F0 | new `src/adminsys/gate/register.py`, new `tests/test_register.py` | 6 |
| A | **HOST** | F0 | new `share/host/asys-profile`, new `src/adminsys/roles/host_entry.py`, `src/adminsys/roles/gate.py`, `src/adminsys/roles/twin_host.py`, `src/adminsys/roles/ssh_harden.py`, and their four test files | 7, 8 |
| A | **CLI** | F0 | `src/adminsys/cli.py`, `tests/test_cli.py` | the verbs `tw-connect`, `twin install`, `register`, `unregister` |
| B | **DOC** | Gate A | new `TUTOS/Serve-a-twin.md`, `TUTOS/Install-a-GATE.md`, `docs/02-accounts-and-access.md`, `README.md` | 11 |
| C | **R1** | Gate B; D9; TwConnect lane L0 | nothing but the *Ran on* lines; the root steps are the owner's | 12 |

**Interfaces frozen by F0:**
- the sudo command and what it reads (WAY → SERVE);
- `serve.py`: `Served = serve(name, login, host)`, and its exit codes (SERVE → CLI);
- `register.py`: `Request.from_toml(text)`, `register(...)`, `unregister(...)` (REG → CLI);
- `tw-keys`: its arguments and the line it prints (WAY → SERVE);
- the places and their ACLs, as constants in `twin_host.py` (HOST → SERVE).

Each wave-A lane codes against stubs of the others until they merge. No file has two owners; `pixi.toml` is
the orchestrator's, with the version bump.

**Gates.** *Gate A:* rows 1 to 10, on fakes; release proposed **minor** (0.8.0): the arguments of `tw-connect`
change. *Gate B:* row 11; patch. *Gate C:* rows 12 and 13; this is **M1**, and the plan is archived.

## 6. Decisions for the owner

Asked with `AskUserQuestion` in wave 0. A recommendation is never the answer.

- **D1 — A forced command?** HTBS asked for one on as-usrx's `authorized_keys`.
  (a) None: X's own login runs `tw-connect` as an ordinary command. (b) Forced on every registered key.
  *Recommendation: (a). Nobody logs in as a profile, and (b) blocks the VS Code session htbs offers on the same alias. sudo is the
  control.*
- **D2 — When does `i` grow?** (a) Only when the Merkle root is new. (b) At each `tw-connect`.
  *Recommendation: (a), the owner's word of 2026-12-23: `i` counts the states.*
- **D3 — Who installs a twin on the GATE?** (a) ORX, once, with `asys twin install NAME`. (b) The first
  `tw-connect` does. *Recommendation: (a). An install can take longer than the 300 s htbs waits.*
- **D4 — What does a DEVX read in `home`?** The client accepts only `/home/TWX`.
  (a) Send `/home/TWX`, and say `/data/TWX` on stderr. (b) Ask HTBS to accept `/data/TWX` when `role` is `devx`.
  *Recommendation: (a) for M1, then (b).*
- **D5 — Old states on the host.** `TWX` holds `i`, so each state has its own place.
  (a) Keep the last three and what is in use; every STATE stays in the memory. (b) Keep all.
  *Recommendation: (a). Data fill `/home` otherwise.*
- **D6 — Does sshd enforce registration?** (a) Yes, `AllowGroups as-usrx <administrative group>`. (b) No.
  *Recommendation: (a), with `sshd -t` first and two sessions kept open.*
- **D7 — How is `.local` addressed?** cgitsync reads `provider:owner/repository` only, and the bare repository
  on MOLO1 has no provider. (a) The answer names it, and nothing clones it in M1. (b) A request to
  ComplexGitSync first. *Recommendation: (a), then (b) for M2.*
- **D8 — The unix account of a twin.** (a) as-orx owns `/var/.cgs`, and no account is made per state.
  (b) One account per twin, `ht-NAME`. *Recommendation: (a). A state is not a user, and the declaration would
  change at each `i`.*
- **D9 — How is MOLO1 served without breaking it?** Asked before wave C. MOLO1 runs a hand-made setup, and
  an `asys apply` of the gate role would replace its groups, ACLs and `tw-connect`. (a) By hand, from the
  by-hand path of §2.7, with no `asys apply` on MOLO1. (b) `asys apply` after the plan is read and MOLO1's
  state saved. *No recommendation: it is the owner's host.*

## 7. Risks

- **A privileged entry open to every registered login.** One fixed sudo command, one validated argument, no
  shell, no path taken from the caller.
- **A lockout by `AllowGroups`.** See D6.
- **A key that is not the person's.** ORX checks who sent the request; asys only shows the fingerprints.
- **A push that fails after the freeze.** The state stays local, the answer is not sent, and the next call
  pushes it before anything else.
- **The date.** GD is on 2027-01-06 and M1 comes before it. If wave A is late, M1's steps are done by hand
  from §2.7, and the roadmap says so.

## 8. Out of scope

- The client: HTBS. The commands `htas` and `htas-dev`: HTAS.
- `asys update`: HostEntry. A twin across two hosts: dropped.
- Profiles read from atCGS: GateLevels.
