# HostEntry — a login enters an administered host: asys update brings the host to the latest adminSys, asys-profile tells a login its profile, an unknown login is refused with a registration request, and ORX registers it with asys register, USRX by default

*Created: 2026-12-22*

*Branch: HT-BETA*

> **Roadmap:** [TowardsHTBS](../Roadmap/TowardsHTBS_Roadmap.md), step 1, role DEV2, held by the
> owner. Ranked **1-2**, after AccessProfiles (owner, 2026-12-22). CawaqsToolchain, SplitTwinHosts,
> Htb1Takeover, HostAdminCheck and PocCheck each move down one (1-3 to 1-7), renamed in the same
> change. Ready: it waits for nothing, since AccessProfiles' profiles landed in 0.7.0. HTBS's
> `DPT-HTBS-DEV1-TwinCli` waits for it, since `twin host-connect` calls `asys-profile`.

> **Reduced and re-ranked — 2026-12-24 (owner).** From 1-2 to **1-3**, after GateServe. This plan keeps
> `asys update` only: §2.1, rows 1 and 8 (its update half), lane UP, D1. `asys-profile`, `asys register`,
> `asys unregister` and `AllowGroups` (§2.2, §2.3, rows 2 to 5, lanes PR and RG, D2 to D6) go to GateServe,
> since the client is now `htbs tw-connect` and a person registers by public key. `twin host-connect`
> (TwinCli) no longer exists. The lanes are cut again before this plan is implemented.

> **From the owner**, said in a MetaDevSpace session on 2026-12-22, with HTBS's request
> htbs-twin-cli: *a login must first connect to the HOST: the `host-connect` command. On an
> administered host (adminSys deployed at its latest version; adminSys must have an `update` command
> for updating a host to the latest asys version), instantiate requires connecting to a server as
> `<login>`. asys recognizes the login and allocates a profile. If it is unknown, it asks for
> registration. No registration, no access to the server. The lowest registration level is USRX.*
> The README shows the twin's four steps, and the dev section shows the four install steps.

> **Owner answers — 2026-12-22:**
> - **Registration is a request sent to ORX.** `twin host-connect HOST`, refused for an unknown login,
>   prints a registration request (login, public key, host). The person sends it to ORX, who runs
>   `asys register LOGIN` on that host. The login enters as USRX. Nothing unauthenticated is open on
>   the host.
> - **instantiate is ORX's**: a DEVX or USRX who runs it gets a request for ORX printed, in the same
>   format.
> - **A new plan**, here, rank 1-2. AccessProfiles keeps the twin's side (its §0 and wave D).

## Abstract — read this first

**The one-line version.** Three things a host needs before a person can use a twin there:
- **`asys update`** brings an administered host to the latest adminSys release. It plans first and
  asks before it applies.
- **`asys-profile`**, a small root-owned script any login may run, prints that login's profile on the
  host: `orx`, `devx`, `usrx` or `unregistered`. HTBS's `twin host-connect` reads it.
- **`asys register LOGIN`**, run by ORX from a registration request, declares the login as USRX (or
  higher, only when ORX says so) with its public key, and applies it. A login that is not registered
  has no account and is refused by sshd: no registration, no access.

**What this document is.** The request and answers (above), what exists (§1), the design (§2), how it
meets the other plans (§3), the acceptance (§4), the lanes (§5), the decisions (§6), the risks (§7) and
what stays out (§8).

**Why it exists.** The twin's four steps (AccessProfiles §0.3) start with a login that a host knows.
Today asys makes the declared logins, but a person cannot learn their profile, an unknown person has no
way in but asking ORX in their own words, and a host is brought to a new release with a hand-typed
reference.

**Who it is for.** The owner as DEV2 and ORX. The lead, orchestrator and workers of
`implement HostEntry`. DEV1, whose HTBS `twin` command calls `asys-profile`.

**What you need to do with it.** Pile 1, rank 2, ready. Answer D1 to D6 in wave 0.

```mermaid
graph TD
    L["login"] -->|"ssh HOST asys-profile<br/>(twin host-connect)"| P{"asys-profile"}
    P -->|"orx · devx · usrx"| T["the twin's four steps<br/>(AccessProfiles §0.3)"]
    L -.->|"no account: refused by sshd"| Q["registration request<br/>(I1), sent to ORX"]
    Q --> R["ORX: asys register LOGIN<br/>USRX by default"]
    R -->|"declaration, then asys users"| P
    U["ORX: asys update"] -->|"latest release, plan, apply"| H["administered host"]
    H --- P

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class P,R,U here;
```

---

## 1. What exists today (0.7.0)

- **Profiles.** The declaration lists the logins in `[host] orx`, `devx` and `usrx`. `gate/schema.py`
  resolves the cascade (`Profiles`), reserves `as-`, `devx-` and `usrx-`, and refuses `[[person]]`.
  `asys users` applies the accounts, keys and group members.
- **Rebuilding the host's checkout.** `asys rebuild host --ref REF` (role `rebuild-host`) checks
  `/opt/adminSys` out at a reference, builds `pixi install -e py`, and gives the tree back to root. The
  reference is typed by hand.
- **sshd.** `ssh-harden` hardens sshd. No `AllowGroups` is set, so any account with a key may log
  in.
- **Nothing tells a login its profile**, and nothing reads a registration request.

## 2. The design

### 2.1 `asys update`

`asys update [--to TAG] [--dry-run] [--yes]`, run by ORX on the host:
1. finds the latest release: the highest `adminSys-X.Y.Z` tag on the checkout's origin (D1), or `TAG`;
2. refuses a downgrade, and says so when the host is already there;
3. runs `rebuild-host` at that tag;
4. then runs `asys plan` with the new release, shows it, asks, and applies on `--yes` or a yes;
5. prints the version before and after.

`--dry-run` prints the plain commands of every step (`git fetch --tags`, `git checkout`,
`pixi install -e py`, `chown`, `chmod`) and runs nothing: AccessProfiles §0.4's rule that every step
can be done by hand.

### 2.2 `asys-profile`

`share/host/asys-profile`, installed as `/usr/local/bin/asys-profile` (root, `0755`), plain bash. It
reads only the caller's groups (`id -nG`) and prints one word, `orx`, `devx` or `usrx`, the highest
profile the login holds. It exits 0. A login with no profile group prints `unregistered` and exits 3.
It reads no declaration and needs no sudo, so any login can run it, and so can HTBS's
`twin host-connect` (D2).

### 2.3 Registration

- **The request (I1).** HTBS's `twin host-connect`, when ssh refuses the login, prints a TOML block:
  `kind = "register"`, `login`, `host` (the alias), `pubkey`, `profile = "usrx"` and `date`. The same
  format carries the other requests for ORX: `kind = "instantiate"` (with `tw`, `i`) and
  `kind = "pipeline"` (with `tw`, `i`, `stage`), which HTBS's TwinCli prints. F0 freezes it in
  AdditionalSpecs §8.17. The person sends it to ORX; how is not asys's.
- **`asys register LOGIN --key FILE|- [--profile usrx|devx|orx] [--host NAME] [--yes]`**, run by ORX.
  It takes the request, or its fields, and writes the login into the host declaration, in the list of
  its profile (`usrx` unless `--profile` says otherwise), with its public key (D3). It refuses a
  reserved name, a login already declared (and names its profile), and a key that is not an ssh public
  key. Then it plans `asys users`, shows the plan, asks, and applies.
- **`asys unregister LOGIN [--yes]`**: the departure (docs/02's checklist). It takes the login out of
  the declaration, then plans and applies (D5).
- **No registration, no access.** Only a declared login has an account and a key. With D4 (a), sshd
  also allows only the members of `as-usrx` (which every profile holds, by the cascade) and the
  administrative group.

### 2.4 The README and its dev section

The owner's word of 2026-12-22: the README shows the twin's four steps, and the dev section shows the
four install steps. AccessProfiles' wave D lane DD writes the README introduction (the twin's steps,
HTBS's commands). This plan adds `asys update` to the install steps of the dev section, where the
four install verbs moved, and `asys register` and `asys-profile` to *Profiles and logins* in
`TUTOS/Install-a-GATE.md` and to docs/02.

## 3. How it meets the other plans

- **AccessProfiles** (1-1) owns the profiles, the twins, `tw-orx` and `tw-connect`. This plan reads
  `Profiles` and `PROFILE_NAMES` and changes neither. Its F0 writes §8.17 beside AccessProfiles'
  §8.16.
- **HTBS's TwinCli** codes against I1 and `asys-profile`'s output (one word, exit codes 0 and 3). A
  change to either is a breaking change for HTBS, told by a request in `dependencies/` there.
- **Htb1Takeover** (1-5) brings HTB1 to the release of its day: once this plan is archived,
  `asys update` is that step.
- **HostAdminCheck** (1-6) gains nothing new: its row 1 (`asys plan` empty on both hosts) is what
  `asys update` leaves.
- **sshKeyGen** deploys a person's keys and ssh aliases (HostKeys, GitIdentities). The public key in a
  registration request is the person's, made by genkey or not.

## 4. Acceptance

| # | Row | Evidence | Lane |
|---|---|---|---|
| 1 | `asys update` finds the latest release tag (D1), refuses a downgrade, rebuilds `/opt/adminSys` at it, then plans and asks before it applies; `--dry-run` prints the plain commands and changes nothing | `tests/test_update.py`, `tests/test_role_rebuild.py` | UP |
| 2 | `asys-profile` prints `orx`, `devx` or `usrx` for a login in the matching group, the highest when several, and `unregistered` with exit code 3 otherwise; it reads no file but the group database | `tests/test_role_host_entry.py`; `bash -n`; on MOLO1 as each profile and as a test login | PR |
| 3 | `asys register` writes a new login into the declaration as `usrx` by default, with its key; refuses a reserved name, a login already declared and a bad key; then plans and applies `users`; `asys unregister` follows D5 | `tests/test_register.py`, `tests/test_cli.py` | RG, CLI |
| 4 | The registration request of I1 parses for its three kinds, and `asys register` accepts it on stdin | `tests/test_register.py` | RG |
| 5 | With D4 (a), sshd's `AllowGroups` names `as-usrx` and the administrative group, its configuration passes `sshd -t` before it is reloaded, and an unregistered key login is refused | `tests/test_role_ssh_harden.py`; on MOLO1, two sessions kept open | PR |
| 6 | AdditionalSpecs §8.2 (the verbs `update`, `register`, `unregister`), new §8.17 (I1, `asys-profile`, the rule "no registration, no access") and the digest say what §2 says | the diff | F0 |
| 7 | The README's dev section lists the install steps with `asys update`; `TUTOS/Install-a-GATE.md` and docs/02 say how a person registers and how ORX registers and unregisters; every command named exists | the files; the orchestrator's link check | DOC |
| 8 | **On MOLO1**: `asys update --dry-run` then `asys update` to the latest release; a test login refused, registered from its request, then reads `usrx`; unregistered again | the owner's run, quoted | R1 |
| 9 | lint, test, the guards, `check-public`, `cgitsync status` `errors=0`, `tree_integrity.py` | the orchestrator's quote | orchestrator |

## 5. Lanes

**Nobody writes outside this tree**: lead, orchestrator and workers. This is repeated in every launch
prompt.

| Wave | Lane | Waits for | Owns | Delivers |
|---|---|---|---|---|
| 0 | the lead | — | nothing in the repository; asks D1 to D6 with `AskUserQuestion` | the answers |
| F0 | the orchestrator | wave 0 | `.agent/.local/.localSpec/AdditionalSpecs.md` (§8.2, new §8.17), `.agent/.local/.localSpec/digest.md` | row 6; the interfaces below, frozen |
| A | **UP** update | F0 | new `src/adminsys/update.py`, `src/adminsys/roles/rebuild_host.py`, new `tests/test_update.py`, `tests/test_role_rebuild.py` | row 1 |
| A | **PR** profile and sshd | F0 | new `share/host/asys-profile`, new `src/adminsys/roles/host_entry.py` (installs `asys-profile`), `src/adminsys/roles/gate.py` (lists it), `src/adminsys/roles/ssh_harden.py` (D4), new `tests/test_role_host_entry.py`, `tests/test_role_gate.py`, `tests/test_role_ssh_harden.py` | rows 2, 5 |
| A | **RG** register | F0 | new `src/adminsys/gate/register.py` (the request, the declaration's edit), new `tests/test_register.py` | rows 3 (declaration part), 4 |
| A | **CLI** the verbs | F0 | `src/adminsys/cli.py`, `tests/test_cli.py` | row 3 (command part); `update`, `register`, `unregister` wired |
| B | **DOC** | Gate A | `README.md` (the dev section only), `TUTOS/Install-a-GATE.md`, `docs/02-accounts-and-access.md` | row 7 |
| C | **R1** run on MOLO1 | Gate B | nothing in the repository but the *Ran on* lines; the root steps are the owner's | row 8 |

**Interfaces frozen by F0**, which two lanes share:
- **I1**, the request for ORX (RG → CLI; and HTBS's TwinCli): its TOML keys per `kind`, in
  AdditionalSpecs §8.17.
- `update.py` (UP → CLI): `latest_release(origin) -> str`, `Update(to: str | None).plan()`.
- `gate/register.py` (RG → CLI): `Registration.from_request(text)`, `register(decl_path, login, key,
  profile) -> Path`, `unregister(decl_path, login) -> Path`.
- `roles/host_entry.py` (PR → CLI): `HostEntryRole()` and its place in `GateRole`.
- `asys-profile`'s output and exit codes (PR → HTBS).

Each wave-A lane codes against stubs of the others until they merge.

**Files two lanes would both edit.** `cli.py` is CLI's only: UP and RG deliver functions, and CLI
wires them. `roles/gate.py` is PR's only here. AccessProfiles' wave D does not touch it, but if the
two plans run at once, the orchestrator merges `gate.py` once. `README.md` is DOC's (the dev section)
here and DD's (the introduction) in AccessProfiles' wave D, one after the other. `pixi.toml` belongs to
no lane: `bump-version` at Gate A.

**Gates.**
- *Gate A*: the whole suite on fakes, `lint-py`, `lint`, the guards, `check-public`; rows 1 to 6.
  Release proposed: **minor** (0.8.0, or the next minor if AccessProfiles' Gate D takes it first): new
  verbs and a new sshd rule.
- *Gate B*: row 7. Release: patch.
- *Gate C*: row 8 quoted from the owner's run, row 9. This plan is archived, its roadmap row turns
  `done`, and TwinCli loses it from its *Waits for*.

## 6. Decisions for the owner

Asked with `AskUserQuestion` in wave 0, before F0.

- **D1 — What "the latest version" is.**
  - (a) The highest release tag `adminSys-X.Y.Z` on the checkout's origin.
  - (b) The tip of `HT-BETA`.

  *Recommendation: (a). A host runs what was released and quoted on MOLO1, never a commit in progress;
  `--to` still names any tag.* **Blocks:** UP.
- **D2 — How a login reads its profile.**
  - (a) `asys-profile`, a plain script reading only the caller's groups, open to every login.
  - (b) `asys profile`, through a sudoers line, reading the declaration as applied.

  *Recommendation: (a). It needs no sudo and no declaration, and the groups are what access is made
  of.* **Blocks:** PR.
- **D3 — Where `asys register` writes.**
  - (a) The host declaration in the secrets repository (`secrets/hosts/<NAME>.toml`, git-crypt), where
    ORX keeps it unlocked; ORX commits it.
  - (b) A host-local file, `0600`, outside every repository.

  *Recommendation: (a). One file stays the whole truth of a host, as AccessProfiles D1 chose for the
  profiles.* **Blocks:** RG.
- **D4 — Does sshd enforce "no registration, no access"?**
  - (a) Yes: `AllowGroups as-usrx <administrative group>` in `ssh-harden`.
  - (b) No: only the absence of an account and a key refuses a login.

  *Recommendation: (a). A stray account (a service, a test login) then cannot log in either. The risk
  is a lockout, so `sshd -t` runs first and two sessions stay open (§7).* **Blocks:** PR.
- **D5 — What `asys unregister` does.**
  - (a) Locks the account, takes it out of every group and removes its key; the home stays 30 days,
    then ORX deletes it by hand.
  - (b) Deletes the account and its home at once.

  *Recommendation: (a). A departure loses access at once, and nothing of a person's work is lost by a
  typo.* **Blocks:** RG, CLI.
- **D6 — The verbs' names.** Proposed: `asys update`, `asys register`, `asys unregister`, and the
  script `asys-profile`. *The owner names them; a recommendation is not the answer.* **Blocks:** CLI,
  PR, and HTBS's TwinCli.

## 7. Risks

- **A lockout by `AllowGroups`.** A wrong group list closes sshd to everyone. `sshd -t` runs before the
  reload, the administrative group is always in the list, and two sessions stay open from the first
  apply (Htb1Takeover's *Proved on MOLO1*).
- **An update that breaks.** A release with a breaking change applies a large plan. `asys update` shows
  the plan before it applies, and a downgrade is refused, never forced.
- **A request carries a key that is not the person's.** ORX checks who sent the request before
  `asys register`. asys checks only the key's form.

## 8. Out of scope

- HTBS's `twin host-connect`, which prints the request and reads `asys-profile`: TwinCli, in HTBS.
- `twin instantiate`'s host side (`tw-orx instantiate`) and the twins' places: AccessProfiles wave D.
- A self-service registration on the host: refused by the owner (2026-12-22).
- A person's keys and ssh aliases: sshKeyGen's HostKeys and GitIdentities.
- Raising a profile from a request: only `--profile`, typed by ORX.
