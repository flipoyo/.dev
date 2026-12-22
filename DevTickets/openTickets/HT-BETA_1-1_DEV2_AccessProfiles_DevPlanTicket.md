# AccessProfiles — asys makes the three host profiles as-orx, as-devx and as-usrx, the twins' ACLs and tw-connect, and the README deploys a GATE in four commands

*Created: 2026-12-22*

*Branch: HT-BETA*

> **Roadmap:** [TowardsHTBS](../Roadmap/TowardsHTBS_Roadmap.md), step 1, role DEV2, held by the
> owner. Ranked **1-1**, first in pile 1 (owner, 2026-12-22: "mandatory for speeding up the HTBS
> roadmap"). Ready: it waits for nothing, since G4 is reached. Htb1Takeover waits for it, because
> HTB1 must replay MOLO1's layout, and since 2026-12-21 that layout holds these profiles. So does
> GD, through Htb1Takeover (G3).

> **Owner answer, F0 — 2026-12-22 (naming).** `$TW-$i`, never `TWi`: account `ht-$TW-$i`, or `ht-$TW`
> with no `$i` (the latest generation); recipe `.config/$TW-$i.cgs` or `.config/$TW.cgs`; D6 becomes
> `tw-connect $TW [$i] [dev <str>]`. Frozen in AdditionalSpecs §8.16.6.

> **Owner answer — 2026-12-22 (tw-connect waits for two plans).** Waves A and B landed in adminSys
> 0.7.0 (`share/tw/tw-connect` and `tw-serve`, as MOLO1 ran them). Wave C, the closure on MOLO1, is the
> owner's. The lane TW comes back in a new **wave D** (§2.4), which rewrites `tw-connect` once two
> plans are **both archived**: ComplexGitSync's `DPT-CG-DEV3-LocalVariables` (a `.cgs` variable
> `DATA`, set per install) and sshKeyGen's `DPT-SK-DEV4-ProfileKeys` (temporary keys per profile,
> given to a session by `genkey twin-key agent`). Both were planned from MetaDevSpace on 2026-12-22,
> each rank 1-1 in its pile and on this roadmap. This plan is now archived at Gate D, not at Gate C.

> **From** three short tickets, archived in this change:
> [shortTicket-adminSys](../archive/.closedUserTicket/20261222_shortTicket-adminSys.md) (the
> request, in French),
> [tuto-groups-logins-acl](../archive/.closedUserTicket/20261222_tuto-groups-logins-acl.md) (the
> model and the commands, as applied on MOLO1 on 2026-12-21) and
> [mapping-partitions-securite](../archive/.closedUserTicket/20261222_mapping-partitions-securite.md)
> (MOLO1's partitions and its security levels N0 to N7, in French). Read all three before wave 0.
> They are the reference for what MOLO1 runs today.

> **Owner answers — 2026-12-22**, asked while this plan was written:
> - **Rank 1-1.** CawaqsToolchain, SplitTwinHosts, Htb1Takeover, HostAdminCheck and PocCheck each
>   move down one (1-2 to 1-6), renamed in the same change.
> - **Profiles are host-wide, and `[[person]]` is refused.** A member of as-devx is DEVX on every
>   twin of the host. `[[person]]` is refused with its reason, as `[gate] level` was. This
>   overturns AdditionalSpecs §8.13.1 ("DEVX or USRX on one twin gives nothing on another") and its
>   digest line. GateLevels' per-twin derivation is re-decided there (note added to GateLevels).
> - **asys takes over tw-connect.** `tw-connect`, `tw-serve`, `/etc/sudoers.d/tw-connect`,
>   `/usr/local/lib/tw` and `/var/lib/twin-keys/<account>` enter the repository and are made by
>   `asys`. Once a fresh apply on MOLO1 changes nothing, `molo1-groups.sh` is retired.
> - **Four new asys verbs.** The README's introduction deploys a GATE in four commands: user
>   management, system administration, environment rebuild, twin readiness. Each is a thin front on
>   the engine, which already selects roles with `--role`.

## Abstract — read this first

**The one-line version.** On 2026-12-21 MOLO1 was moved by hand, with `molo1-groups.sh`, to a new
access model: three nested profiles (as-orx ⊃ as-devx ⊃ as-usrx), each one a locked user and a
group, which give each twin's groups their members and open each twin's directories through ACLs.
A profile reaches the twin's identity only through `tw-connect`. `asys` still builds the twins'
groups from `[[person]]` lines and knows nothing of the ACLs or of tw-connect, so the next
`asys apply` on MOLO1 would undo the model, and Htb1Takeover cannot replay it on HTB1. This plan
brings the model into the spec and the code. It also publishes the tutorial and the security map
as TUTOS, and rewrites the README so that a GATE is deployed in four commands, from the side of
ORX, DEVX and USRX.

**What this document is.** The model (§1), what changes (§2), the acceptance (§3), the lanes,
waves and gates (§4), the decisions for the owner (§5), the risks (§6) and what stays out (§7).

**Why it exists.** The road to GD (2027-01-06) runs through Htb1Takeover, which replays MOLO1 on
HTB1. Until `asys` holds what MOLO1 holds, each takeover is a hand-run script, and each apply is a
risk to the host it administers.

**Who it is for.** The owner as DEV2, who answers §5 and runs wave C on MOLO1. The lead,
orchestrator and workers of the `implement AccessProfiles` run. DEV1, who logs in to MOLO1 as a
member of as-devx.

**What you need to do with it.** Pile 1, rank 1. Waves A and B are merged (0.7.0); wave C is the
owner's run on MOLO1. Wave D waits for `DPT-CG-DEV3-LocalVariables` and `DPT-SK-DEV4-ProfileKeys` to
be archived; answer D11 to D13 when it starts. D13 decides whether Htb1Takeover waits for Gate C or
for Gate D.

```mermaid
graph TD
    W0["Wave 0, lead<br/>D1 to D10 · MOLO1's four files read"] --> F0
    F0["F0, orchestrator<br/>AdditionalSpecs 8.13 amended, 8.16 new,<br/>8.2 four verbs, digest"] --> A
    subgraph A["Wave A, code, five lanes in parallel"]
        PF["PF profiles<br/>schema, levels"]
        RS["RS resources<br/>TreeAcl, File"]
        TH["TH twin-host role<br/>groups, ACLs, order"]
        TW["TW tw-connect<br/>scripts, sudoers, twin-keys"]
        CV["CV four verbs<br/>cli, readiness"]
    end
    A --> GA{{"Gate A: merged on fakes<br/>release minor"}}
    GA --> B
    subgraph B["Wave B, docs, two lanes"]
        DT["DT TUTOS<br/>tutorial, security levels, Install-a-GATE"]
        DR["DR README and docs<br/>four commands, three perspectives"]
    end
    B --> GB{{"Gate B: docs match the scripts<br/>release patch"}}
    GB --> C["Wave C, owner on MOLO1<br/>apply changes nothing; molo1-groups.sh retired"]
    C --> GC{{"Gate C: the model closed on MOLO1"}}
    LV["DPT-CG-DEV3-LocalVariables<br/>archived"] --> D
    PK["DPT-SK-DEV4-ProfileKeys<br/>archived"] --> D
    GC --> D["Wave D, TW2 then DD<br/>tw-connect with DATA and profile keys"]
    D --> GDD{{"Gate D: run on MOLO1, archived"}}

    classDef gate fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class F0,GA,GB,GC,GDD gate;
```

---

## 1. The model, as MOLO1 runs it (2026-12-21)

The archived tutorial is the reference. It names roles only (ORX, DEV1, DEVj, `$TW-$i`); the logins
stay in the host's declaration. `$TW` is a twin's name (its project name), `$i` its generation; the account is `ht-$TW-$i`, or `ht-$TW` for the latest generation (owner, 2026-12-22). Below, `<account>` is that account.

**Profiles.** Each login is given one profile, and the profile carries the rights. Linux cannot
nest groups, so the nesting is a cascade of memberships.

| Profile | Includes | Held by | Is also |
|---|---|---|---|
| `as-orx` | as-devx, as-usrx | ORX, with the administrative group (`wheel` or `sudo`) | a user, password locked, primary group as-orx, member of as-devx and as-usrx |
| `as-devx` | as-usrx | DEV1, DEVj | a user, password locked, primary group as-devx, member of as-usrx |
| `as-usrx` | — | users | a user, password locked, primary group as-usrx |

**A twin's groups.**

| Group | Members | Gives |
|---|---|---|
| `<account>` | the account only, **no human login** | `/var/twin/<account>`, the sensitive data |
| `devx-<account>` | the account, and the members of as-devx | `/data/twin/<account>`; `tw-connect` in dev mode |
| `usrx-<account>` | the members of as-usrx | `tw-connect` in usr mode |

**ACLs** (tutorial §3; N levels from the security map):

| Directory | Level | Mode | as-orx | as-devx | as-usrx |
|---|---|---|---|---|---|
| `/var/twin/<account>` | N2 | `0750` + ACL | `rX` | — | — |
| `/var/lib/twin-keys/<account>` | N3 | `2750`, group as-orx | read (group) | — | — |
| `/data/twin/<account>` | N4 | `2770` + ACL | `rwX` | `rwX` | — |
| `/home/<account>`, the directory itself | N5 | `0700` + ACL | via sudo | `rX` | `rX` |
| `/home/<account>/*` and `/home/<account>/.config` | N5 | + ACL and default ACL | via sudo | `rwX` | `rX` |
| `/home/<account>/.ssh`, `.gnupg`, `.cgs` | N1 | `0700`, **no ACL** | via sudo | — | — |
| `/home/<login>`, `/home/as-*` | N6 | `0700` (D2 for `/home/as-*`) | — | — | — |

Three rules come with it: a home directory is **never** group-writable (sshd's StrictModes refuses
a key login otherwise, and the ACL mask counts as group bits); `.ssh`, `.gnupg` and `.cgs` never
carry an ACL; **ACLs are set before anyone is removed from a group**, so that no one loses access in
between. USRX still never reads `/data` (digest, AdditionalSpecs §8.13.2): no ACL of
`/data/twin/<account>` names as-usrx or `usrx-<account>`.

**Acting as the twin.** A profile never gets a shell as an account. It runs only `tw-serve`, through
`/etc/sudoers.d/tw-connect`:

```
%as-devx           ALL=(<account> : devx-<account>) NOPASSWD: /usr/local/lib/tw/tw-serve <account> <recipe> dev *
%as-usrx, %as-devx ALL=(<account> : usrx-<account>) NOPASSWD: /usr/local/lib/tw/tw-serve <account> <recipe> usr
```

The user's command is `tw-connect $TW [$i]` (usr mode) or `tw-connect $TW [$i] dev <str>` (dev
mode; MOLO1's `<name> <i>` is `$TW $i`). It interprets `/home/<account>/.config/<recipe>.cgs` or
`<recipe>-dev-<str>.cgs`, `<recipe>` being `$TW-$i` or `$TW`. ORX keeps full sudo.

## 2. What changes

### 2.1 The spec (F0, the orchestrator)

- **AdditionalSpecs §8.13.1** rewritten: ORX, DEVX and USRX are host-wide profiles, held through
  `as-orx`, `as-devx` and `as-usrx`. The sentence "DEVX or USRX on one twin gives nothing on
  another" goes. The per-twin groups stay, and their members are derived from the profiles.
- **§8.13.2**: the places table gains the ACLs, `/var/lib/twin-keys/<account>` and the N levels of
  §1. Nothing is moved. A twin's `.cgs` keeps the same rule.
- **§8.13.4**: the profile lists of the declaration (D1). `[[person]]` is refused with a message
  that says why and what to write instead. `as-*` names are reserved (D7).
- **§8.13.5**: the order of `TwinHostRole`, with ACLs **before** `GroupMembers` (the third rule of
  §1).
- **§8.13.7**: D1, D5 and D6 of 2026-12-14 are marked "superseded by §8.16, 2026-12-22", and are
  not rewritten.
- **New §8.16, *Access profiles, ACLs and tw-connect***: the frozen interfaces of §4 below, the
  three rules of §1, and the security levels N0 to N7, cited by the TUTOS and not repeated.
- **§8.2**: the four verbs (D5) and the roles each one selects.
- **digest.md**: the line "A machine level is given per twin" is replaced. New lines for each
  `MUST`/`NEVER` of §1: profiles are locked; no human login in a twin's own group; no group write on
  a home; no ACL on `.ssh`, `.gnupg` or `.cgs`; ACLs before removals; a profile reaches a twin only
  through `tw-serve`.
- **CLASSIFICATION.md**, if F0 puts the sudoers directory or its check in `os/<family>/`.

### 2.2 The code (wave A)

- **Profiles and declaration.** The schema reads the profile members (D1), resolves the cascade
  (an ORX login is in all three profiles, a DEVX login in two), reserves the names (D7) and refuses
  `[[person]]`.
- **Two resources.** `TreeAcl`: the ACL and default ACL of a directory and of its content, with
  named exclusions and a depth (D9). `File`: a file installed with its content, owner, group and
  mode, and an optional check command run on a temporary copy before it replaces the real one
  (`visudo -cf` for the sudoers rule). `Directory` already holds a one-path ACL (`AclEntry`, with
  `default`): `TreeAcl` is for the content only.
- **The twin-host role.** The three profiles as users and groups; per twin, the members derived
  from the profiles; the ACLs of §1; and the answer places of D3. The order is groups, then users,
  then directories and ACLs, then group members.
- **tw-connect.** The scripts in the repository (`share/tw/`, final path set by F0), installed
  as `/usr/local/bin/tw-connect` and `/usr/local/lib/tw/tw-serve`; the sudoers rule generated from
  the declared twins; `/var/lib/twin-keys/<account>`. The command's arguments are set by D6.
- **Four verbs** (D4, D5). Each prints its plan, asks, then applies; `plan` and `apply` keep
  running everything. `twin-ready` is read-only and reports from three sides: ORX (the plan is
  empty), DEVX (writes `/data/twin/<account>`, may run `tw-serve … dev`), USRX (may run `tw-serve … usr`,
  is refused `/data/twin/<account>`).

### 2.3 The docs (wave B)

- **Two new TUTOS**, in English (DOCSTYLE §5), each with its abstract and graph:
  `TUTOS/Groups-logins-ACL.md`, from the tutorial (§5 there becomes the four verbs;
  `molo1-groups.sh` is gone), and `TUTOS/Host-security-levels.md`, from the map (partitions, N0 to
  N7, who reaches what; the hardening of the map listed as **proposed, not applied**, D8). Final
  names are set by F0.
- **README.md** becomes straightforward. Under the title and the graph comes an introduction with
  **the four commands only**, one line each, then one table that says what ORX, DEVX and USRX each
  run and get (ORX runs the four; DEVX runs `tw-connect $TW [$i] dev <str>`; USRX runs
  `tw-connect $TW [$i]`). The long `asys` paragraph of §3 moves to `TUTOS/Install-a-GATE.md`, and the
  README links to it. §5's table lists the two new TUTOS.
- **TUTOS/Install-a-GATE.md**: *Persons and logins* becomes *Profiles and logins*; steps 4 to 6
  use the verbs.
- **docs/02** §6 and §11 and its checklists (a new user is given a profile, a departure removes it);
  **docs/06** §1, §2 and §5 (the throwaway DEVX and USRX test logins are removed, as on MOLO1);
  **TUTOS/Config-server-Infra-DigitalTwin.md**, *Declaring the server as a GATE*.

### 2.4 tw-connect, second pass (wave D)

What the 0.7.0 scripts lack, and what the two plans give them. The lane TW2 codes against their frozen
interfaces, cited here and not frozen again.

- **The data place, through `DATA`** (LocalVariables §2.2, §3). `tw-serve` installs the twin at a
  fixed place of the account's home (D11), and passes `DATA=<that place's path to
  /data/twin/<account>>` to `cgitsync bootstrap`. Every entry of the recipe written `$DATA/...` then
  lands under `/data/twin/<account>`, made by asys with its ACLs, and the recipe is the same file on
  MOLO1 and HTB1. `tw-serve` never sets an ACL and never writes the recipe.
- **The profile's keys, by an agent** (ProfileKeys §2.3, I1). Before `tw-serve`, `tw-connect` runs a
  root helper through a sudoers line of its own (D12), which calls `genkey twin-key agent $TW [$i]
  --mode usr|dev --lifetime <t>`. Usr mode gets the usrx key, dev mode the devx and usrx keys (the
  cascade, ProfileKeys D1). The socket is handed to `tw-serve`, which sets `SSH_AUTH_SOCK` and the
  session's ssh config (sudo resets the environment). The account reads no key file.
- **No other change.** The arguments `tw-connect $TW [$i] [dev <str>]`, the accounts, the groups and
  the first sudoers rule stay as §1 says.
- **The docs.** `TUTOS/Groups-logins-ACL.md` and `TUTOS/Install-a-GATE.md` gain the step where ORX
  makes a twin's three keys (`genkey twin-key create`, ProfileKeys §2.4); the README's
  three-perspective table says what each profile's session reaches.

## 3. Acceptance

| # | Row | Evidence | Lane |
|---|---|---|---|
| 1 | `as-orx`, `as-devx`, `as-usrx` are made as locked users and as groups, with the cascade of §1; the names are reserved | tests; on MOLO1 `getent group`, `id` of each, `passwd -S` shows `L` | PF, TH |
| 2 | A declaration with `[[person]]` is refused with its reason; the profile lists of D1 are read | `tests/test_schema.py`, `tests/test_load.py` | PF |
| 3 | `devx-<account>` = the account plus the members of as-devx; `usrx-<account>` = the members of as-usrx; the group `<account>` holds no human login | `tests/test_role_twin_host.py`; `getent group` on MOLO1 | TH |
| 4 | The ACLs of §1 are planned and checked; no home is group-writable; `.ssh`, `.gnupg` and `.cgs` have none; ACLs come before any removal from a group | tests (order asserted); `getfacl -p` on MOLO1 | RS, TH |
| 5 | tw-connect: the scripts are installed from the repository; the sudoers rule passes `visudo -cf` before it is written; `sudo -l -U <devx login>` lists only `tw-serve` | `tests/test_role_tw_connect.py`; on MOLO1 | TW |
| 6 | The four verbs exist, each plans before it applies, and `twin-ready` changes nothing and reports ORX, DEVX and USRX | `tests/test_cli.py`, `tests/test_readiness.py`; run on MOLO1 | CV |
| 7 | AdditionalSpecs §8.2, §8.13 and §8.16, and the digest, say what §2.1 lists; USRX still never reads `/data` | the diff | F0 |
| 8 | The tutorial and the security map are TUTOS in English; the hardening is marked proposed | the two files | DT |
| 9 | The README introduction holds the four commands and the three-perspective table, and nothing else before *1. Install the system*; every link resolves; no command is named that the scripts lack | the README; the orchestrator's link check | DR |
| 10 | The test logins are gone from docs/06 and from every user document | `grep -ri 'test login'` over README, docs and TUTOS prints nothing | DR |
| 11 | **Closure on MOLO1**: a fresh `asys plan` after the apply ends `0 to add, 0 to change`, groups and ACLs included; `molo1-groups.sh`'s dry run proposes no action; then it is retired (D10) | the owner's run, quoted | wave C |
| 12 | GateLevels and Htb1Takeover agree with this plan; anything another Operating Space must change is a ticket in `dependencies/<name>/`; nothing is written outside this tree | the report | lead |
| 13 | The eight steps, the integrity guard clean, `cgitsync status` `errors=0`, `check-public` passes | the orchestrator's quote | orchestrator |
| 14 | `tw-serve` bootstraps at the place of D11 with `DATA`, so every `$DATA` entry lands under `/data/twin/<account>`; one recipe serves MOLO1 and HTB1 | `tests/test_role_tw_connect.py`, the scripts' lint; on MOLO1 | TW2 |
| 15 | A usr-mode session holds only the usrx key, a dev-mode one the devx and usrx keys, each in an agent with a lifetime; the account reads no key file; the helper's sudoers line passes `visudo -cf` and `sudo -l -U <devx login>` lists only `tw-serve` and the helper | `tests/test_role_tw_connect.py`; `ssh-add -l` in each mode on MOLO1 | TW2 |
| 16 | The TUTOS and the README say how ORX makes a twin's keys and what each profile's session reaches; every command named exists | the files; the orchestrator's link check | DD |
| 17 | **Closure of wave D on MOLO1**: `tw-connect synthcase 1` and `tw-connect synthcase 1 dev <str>` install ht-synthcase-1 with its data under `/data/twin/<account>`, each clones what its profile may and is refused the rest | the owner's run, quoted | R2 |

## 4. The lanes

**Nobody writes outside this tree**: lead, orchestrator and workers. This is repeated in every
launch prompt.

| Wave | Lane | Waits for | Owns | Delivers |
|---|---|---|---|---|
| 0 | the lead | — | nothing in the repository. Asks D1 to D10 with `AskUserQuestion`. The owner copies `molo1-groups.sh`, `tw-connect`, `tw-serve` and `/etc/sudoers.d/tw-connect` from MOLO1 to the session's scratch folder; the lead reads them in full before any lane may use them (no address, key or login in clear) | the answers; the four files read |
| F0 | the orchestrator | wave 0 | `.agent/.local/.localSpec/AdditionalSpecs.md` (§8.2, §8.13.1, §8.13.2, §8.13.4, §8.13.5, §8.13.7, new §8.16), `.agent/.local/.localSpec/digest.md`, `CLASSIFICATION.md` if needed | row 7; the interfaces below, frozen |
| A | **PF** profiles and declaration | F0 | `src/adminsys/gate/schema.py`, `src/adminsys/gate/load.py`, `src/adminsys/levels.py`, `tests/test_schema.py`, `tests/test_load.py`, `tests/test_levels.py` | rows 1 (names), 2 |
| A | **RS** resources | F0 | new `src/adminsys/resources/tree_acl.py`, new `src/adminsys/resources/file.py`, `src/adminsys/resources/__init__.py`, new `tests/test_tree_acl.py`, new `tests/test_file.py`; and `src/adminsys/os/*.py` with `tests/test_debian.py`, `tests/test_rhel.py` only if F0 puts the sudoers check in `os/` | row 4 (resource part) |
| A | **TH** twin-host role | F0 | `src/adminsys/roles/twin_host.py`, `src/adminsys/roles/gate.py`, `tests/test_role_twin_host.py`, `tests/test_role_gate.py`, the `tests/guards/` allow-list if a new string needs it | rows 1 (cascade), 3, 4 (role part) |
| A | **TW** tw-connect | F0, the four files read | new `share/tw/tw-connect`, new `share/tw/tw-serve`, new `src/adminsys/roles/tw_connect.py`, new `tests/test_role_tw_connect.py` | row 5 |
| A | **CV** four verbs | F0 | `src/adminsys/cli.py`, new `src/adminsys/readiness.py`, `tests/test_cli.py`, new `tests/test_readiness.py` | row 6 |
| B | **DT** TUTOS | Gate A | new `TUTOS/Groups-logins-ACL.md`, new `TUTOS/Host-security-levels.md`, `TUTOS/Install-a-GATE.md` | row 8 |
| B | **DR** README and docs | Gate A | `README.md`, `docs/02-accounts-and-access.md`, `docs/06-data-on-a-host.md`, `TUTOS/Config-server-Infra-DigitalTwin.md` | rows 9, 10 |
| C | **R1** run on MOLO1 | Gate B | nothing in the repository but the *Ran on* lines and docs/06 §5's evidence, after the run; the root steps are the owner's | row 11 |
| D | **TW2** tw-connect, second pass | Gate C; `DPT-CG-DEV3-LocalVariables` and `DPT-SK-DEV4-ProfileKeys` archived | `share/tw/tw-connect`, `share/tw/tw-serve`, the new helper in `share/tw/` (D12), `src/adminsys/roles/tw_connect.py`, `tests/test_role_tw_connect.py` | rows 14, 15 |
| D | **DD** docs | TW2 merged | `TUTOS/Groups-logins-ACL.md`, `TUTOS/Install-a-GATE.md`, `README.md` | row 16 |
| D | **R2** run on MOLO1 | DD merged | nothing in the repository but the *Ran on* lines, after the run; `genkey twin-key create` and the root steps are the owner's | row 17 |

**Interfaces frozen by F0**, which two lanes share:

- `gate/schema.py` (PF → TH, TW, CV): `Profiles(orx, devx, usrx)`, each a tuple of logins with the
  cascade already resolved; `Gate.profiles` in place of `Gate.persons`; `PROFILE_NAMES`; the
  reserved prefix (D7); the refusal text of `[[person]]`.
- `resources/tree_acl.py` (RS → TH): `TreeAcl(path, entries, default_entries, exclude, depth)`,
  with its `describe()` and the `setfacl` and `getfacl` forms it plans.
- `resources/file.py` (RS → TW): `File(path, content, owner, group, mode, check_cmd="")`.
- `roles/tw_connect.py` (TW → TH, CV): `TwConnectRole(twins)`, its name, and how `GateRole` lists
  it after `TwinHostRole`. `roles/gate.py` is TH's: TW delivers the class, TH wires it.
- `roles/twin_host.py` (TH → CV): `TwinHostRole(twins, profiles, orx)` and its order, written out
  in §8.13.5 as amended.
- `cli.py` (CV): the four verbs' names and the roles each selects, through the existing `--role`
  mechanism. No engine change.
- The paths `share/tw/` and the two TUTOS' names: DR's README links to DT's files.

Each wave-A lane codes against stubs of the others until they merge.

**Files two lanes would both edit.** `roles/gate.py` is TH's only. `resources/__init__.py` is RS's
only. `pixi.toml` belongs to no lane: if `pixi run lint` does not reach `share/tw/`, the
orchestrator changes the lint task at Gate A, with the version bump (`pixi.toml` is a
`bump-version` target). `TUTOS/Install-a-GATE.md` is DT's in wave B and R1's in wave C, one after
the other. `README.md` is DR's in wave B and R1's in wave C.

**Gates.**
- *Gate A*: the whole suite on fakes, `lint-py`, `lint`, the guards, `check-public`; rows 1 to 7.
  Release proposed: **minor** (0.7.0), because a declaration with `[[person]]` is now refused.
- *Gate B*: rows 8 to 10, every link resolving, every command named in a document present in the
  scripts. Release: patch.
- *Gate C*: row 11 quoted from the owner's run, rows 12 and 13. Release: patch, docs only. The
  plan stays open for wave D. If D13 is (a), Htb1Takeover loses this plan from its *Waits for* here.
- *Gate D*: rows 14 to 17, row 17 quoted from the owner's run. Release proposed: **minor** (0.8.0), a
  new sudoers line and a changed `tw-serve`. This plan is archived and the roadmap updated in the same
  change: its row turns `done`, and, if D13 is (b), Htb1Takeover loses it from its *Waits for*.

**Wave D's interfaces** are the two plans', frozen in their own Operating Spaces: LocalVariables §2.2
(`bootstrap ... NAME=PATH`, `CGS<NAME>`), ProfileKeys I1 and the output line of `genkey twin-key
agent`. TW2 reads them from their released specs before it starts; a change there is a new ticket
here. `TUTOS/Install-a-GATE.md` and `README.md` are R1's in wave C, then DD's in wave D, one after
the other.

## 5. Decisions for the owner

Asked with `AskUserQuestion` in wave 0, before F0.

- **D1 — Where the profile members are declared.**
  - (a) In the host declaration `secrets/hosts/<NAME>.toml`, in `[host]`: `orx`, `devx` and
    `usrx`, three lists of logins. A login is written once, in its highest profile, and the cascade
    is derived.
  - (b) In a host-local file with mode `0600`, outside every repository, as the tutorial says
    today.

  *Recommendation: (a). The declaration already holds the logins of `orx`, it is git-crypt
  encrypted, and one file stays the whole truth of a host. The tutorial's local file was the bridge
  while asys lacked profiles.* **Blocks:** PF.
- **D2 — Are `/home/as-devx` and `/home/as-usrx` opened to their group's members?** (asked by the
  short ticket)
  - (a) No: `0700`, as the security map puts them in N6, and nobody logs in as a profile.
  - (b) Yes: `2770`, a shared folder per profile.

  *Recommendation: (a). A shared folder belongs under `/data`, where ACLs are already set.*
  **Blocks:** TH.
- **D3 — Who gets the answer place `/home/<login>/twin/<account>`** (AdditionalSpecs §8.13.2,
  still in the digest).
  - (a) Every member of as-usrx (and so every login), for every twin of the host.
  - (b) Nobody until a twin asks: the place is dropped from the role, and §8.13.2 says so.

  *Recommendation: (a). It keeps the digest's rule ("a twin's answer goes to
  `/home/<login>/twin/<account>` only") and follows the host-wide profiles.* **Blocks:** TH.
- **D4 — What "environment rebuild" rebuilds.**
  - (a) The host's adminSys install: `/opt/adminSys` brought to a named commit, `pixi install -e
    py`, root-only rights restored. These are the README's *Getting ready for host installation*
    steps, as one verb.
  - (b) A twin's environment: as the twin's account, through `tw-serve`, its `.cgs` recomposed and
    its pixi environments installed. asys calls the twin's tasks and never writes them (§8.13.2).
  - (c) Both, as `rebuild host` and `rebuild twin <account>`.

  *Recommendation: (c). An ORX needs (a) at each release of adminSys, and a DEVX needs (b) at each
  release of a twin. Each one is a few lines over the engine.* **Blocks:** CV, TW.
- **D5 — The four verbs' names.** Proposed: `asys users` (profiles, logins, group members),
  `asys system` (`base`, `ssh-harden`, and `build` where declared), `asys rebuild` (D4),
  `asys twin-ready [account]` (read-only). `plan` and `apply` keep running every role. *The owner
  names them; a recommendation is not the answer.* **Blocks:** CV, DR.
- **D6 — tw-connect's argument.**
  - (a) `<name> <i>`, as on MOLO1: the account must then be `ht-<name>-<i>`, a rule the spec does
    not have today.
  - (b) The account itself, `tw-connect <account> [dev <str>]`, with MOLO1's `<name> <i>` still
    accepted as long as its users need it.

  *Recommendation: (b). The declaration knows accounts, not names, and a twin such as `htas` has no
  `<i>`.* **Blocks:** TW. **Settled 2026-12-22, then corrected by the owner:** `tw-connect $TW [$i] [dev <str>]`
  (see the naming answer at the head); the account is resolved, not typed.
- **D7 — Reserved names.**
  - (a) Exactly `as-orx`, `as-devx` and `as-usrx`, as logins and as accounts.
  - (b) Any name starting with `as-`.

  *Recommendation: (b). The 0.3.0 groups `as-dev` and `as-usr` may still exist on a host, and a
  later profile cannot then collide with a login.* **Blocks:** PF.
- **D8 — The hardening the security map proposes** (`nosuid,nodev` on `/home` and `/data`,
  `noexec` on `/data`, `/var/twin` on its own partition or LUKS, XFS quotas per twin, an off-host
  backup of N1, N2 and N5).
  - (a) Written in `TUTOS/Host-security-levels.md` as proposed, not applied. Each item that the
    owner wants becomes a short ticket; the backup joins backup-class-raid1.
  - (b) `asys twin-ready` also reports the mount options and the quotas, without changing them.

  *Recommendation: (a), with (b) as a later short ticket. Mount options are set at install
  (docs/01), and nothing on the road to GD needs them.* **Blocks:** DT, CV.
- **D9 — How deep `TreeAcl` checks `/home/<account>`.**
  - (a) The directory, its default ACL, and its first-level entries, at each plan. New files
    inherit through the default ACL, and `twin-ready --deep` walks the whole tree.
  - (b) The whole tree at each plan.

  *Recommendation: (a). A twin's home holds whole Operating Spaces, so a full walk at each plan is
  slow, and the default ACL already covers what is created later.* **Blocks:** RS, TH.
- **D10 — `molo1-groups.sh` after the closure.**
  - (a) Deleted from MOLO1 by the owner once row 11 holds.
  - (b) Kept on MOLO1 as a dry-run audit.

  *Recommendation: (a). Two tools that write the same groups end up disagreeing.* **Blocks:**
  wave C.

Asked when wave D starts (owner answer of 2026-12-22, above):

- **D11 — Where `tw-serve` installs the twin, and so the value of `DATA`.** A value of `DATA` counts
  from the install's root (LocalVariables D2).
  - (a) `bootstrap --cgs-path /home/<account>`, so the install is `/home/<account>/<target>` and
    `DATA=../../../data/twin/<account>`.
  - (b) The standalone default, `/home/<account>/.cgs/<target>-<timestamp>`, and `tw-serve` computes
    the relative path each time.

  *Recommendation: (a). One fixed place per recipe makes the value a constant, and `twin-ready` can
  check it.* **Blocks:** TW2.
- **D12 — The key helper.**
  - (a) A new script `share/tw/tw-keys`, installed as `/usr/local/lib/tw/tw-keys` (root, `0755`), the
    only one that calls `genkey twin-key agent`, through its own sudoers line per mode.
  - (b) The sudoers line names `genkey twin-key agent` directly, from asys's install of sshKeyGen.

  *Recommendation: (a). The sudoers rule then names one fixed script with fixed arguments, as for
  `tw-serve`, and genkey's install place can change without touching sudoers.* **Blocks:** TW2.
- **D13 — What Htb1Takeover waits for.** It waits for this plan to be archived, which is now Gate D,
  after LocalVariables and ProfileKeys.
  - (a) Gate C only: HTB1 replays MOLO1's model (profiles, groups, ACLs, the 0.7.0 tw-connect), and
    wave D is replayed on HTB1 by its own `asys apply`.
  - (b) Gate D: HTB1 is taken over only with the final tw-connect.

  *Recommendation: (a). G3 and GD then do not wait for two other Operating Spaces, and wave D reaches
  HTB1 like any later release.* **Blocks:** the roadmap's rows of Htb1Takeover, and G3.

## 6. Risks

- **G3 slides behind wave D.** Htb1Takeover waits for this plan to be archived (Gate D), so for
  LocalVariables and ProfileKeys too, unless D13 is (a). Ask D13 before Gate C.
- **The first apply on MOLO1 removes logins** from `devx-<account>` and `usrx-<account>` if the profile lists
  do not match what `molo1-groups.sh` made. Before the first apply, R1 compares the plan's `~` lines
  with `getent group`. ACLs come before removals (§1), so access does not drop in between.
- **ACLs on a twin's home and sshd.** A wrong mask makes the home group-writable, and key logins
  fail for the twin. Keep two ssh sessions open from the first apply (Htb1Takeover's *Proved on
  MOLO1*).
- **A broken sudoers rule locks sudo.** `File` checks it with `visudo -cf` on a temporary copy, and
  never writes it when the check fails. Row 5 tests it.
- **The guards.** New strings (`sudoers`, `.ssh`, `.gnupg`) may trip `tests/guards/`. TH owns the
  allow-list, and only F0 may widen it.
- **Collision with step 2.** GateLevels derived per-twin levels from atCGS. Its D1 and its
  acceptance row 3 are now re-decided there (note added). Nothing of step 2 starts before G6.

## 7. Out of scope

- The pro and perso separation (short ticket identity-profiles, `identity_profile`, step 2). It
  shares only the word "profile" with this plan.
- Reading the profiles from atCGS, a signed ORX, and keys per level: GateLevels.
- The `~` shown for a group made in the same run: short ticket group-members-same-run. TH may fix it
  only if its test is already in TH's files.
- The pixi pin of the `pixi` resource: short ticket pixi-pin.
- A twin split across two hosts: SplitTwinHosts.
- The worked example of ht-synthcase-1 in docs/06: short ticket synthcase-docs, which follows this
  plan's docs/06.
- Applying the hardening of D8.
- The code of `cgitsync mount` and of `genkey twin-key`: the plans `DPT-CG-DEV3-LocalVariables` and
  `DPT-SK-DEV4-ProfileKeys`, in their own Operating Spaces.
- Any file of another Operating Space. If HTBS's `.cgs` needs a change because §8.13.2 now holds
  ACLs, F0 writes the request in `dependencies/HydrologicalTwinBetaSeries/`.
