# AccessProfiles — asys makes the three host profiles as-orx, as-devx and as-usrx, the twins' ACLs and tw-connect, and the README deploys a GATE in four commands

*Created: 2026-12-22*

*Branch: HT-BETA*

> **Dropped — 2026-12-24, owner's decision.** *"The real run will be done on HTB1 once demo is done on
> MOLO1. I don't want to break MOLO1 now."* Waves A and B stay, released in 0.7.0. Wave C, the closure on
> MOLO1, was never run and will not be: its rows 11 and 12 go to
> [Htb1Takeover](../openTickets/HT-BETA_1-5_DEV2_Htb1Takeover_DevPlanTicket.md). Wave D was already
> dropped. D10 falls with wave C: `molo1-groups.sh` stays on MOLO1, which keeps its hand-made setup.
> In place of a real run the owner asked for harder tests: `tests/sandbox/`, which found and led to the
> fix of four defects of 0.7.0 (CHANGELOG).

> **Roadmap:** [TowardsHTBS](../Roadmap/TowardsHTBS_Roadmap.md), step 1, role DEV2, held by the
> owner. Ranked **1-1**, first in pile 1 (owner, 2026-12-22: "mandatory for speeding up the HTBS
> roadmap"). Ready: it waits for nothing, since G4 is reached. Htb1Takeover waits for it, because
> HTB1 must replay MOLO1's layout, and since 2026-12-21 that layout holds these profiles. So does
> GD, through Htb1Takeover (G3).

> **Owner answer — 2026-12-24 (wave D dropped; it wins over every line below).** HTBS 0.7.0 is the twin
> API on the client side, and the GATE side is one new plan, GateServe. So:
> - **this plan ends at Gate C**, the closure on MOLO1 (row 11). It is archived there;
> - wave D (§2.4, rows 14 to 20, lanes F1, TW2, TH2, DD, R2, D11 to D17) is dropped: no `tw-orx`, no
>   `tw-keys`. D13 is moot: Htb1Takeover waits for M1;
> - §0 is history. Its names (`TWX=ht-$TW-$i`) and its four steps are replaced by the roadmap's §1.
>   Its rule §0.4 stays: every step can be done by hand, in bash.

> **Owner answer, F0 — 2026-12-22 (naming).** `$TW-$i`, never `TWi`: account `ht-$TW-$i`, or `ht-$TW`
> with no `$i` (the latest generation); recipe `.config/$TW-$i.cgs` or `.config/$TW.cgs`; D6 becomes
> `tw-connect $TW [$i] [dev <str>]`. Frozen in AdditionalSpecs §8.16.6.

> **Owner answer — 2026-12-22 (tw-connect waits for two plans).** Waves A and B landed in adminSys
> 0.7.0 (`share/tw/tw-connect` and `tw-serve`, as MOLO1 ran them). Wave C, the closure on MOLO1, is the
> owner's. The lane TW comes back in a new **wave D** (§2.4), which rewrites `tw-connect` once two
> plans are **both archived**: ComplexGitSync's `DPT-CG-DEV3-LocalVariables` (a `.cgs` variable
> `DATA`, set per install) and sshKeyGen's `DPT-SK-DEV4-ProfileKeys` (temporary keys per profile,
> given to a session by `genkey twin-key agent`). Both were planned from MetaDevSpace on 2026-12-22,
> LocalVariables at rank 1-1 in ComplexGitSync, ProfileKeys at rank 1-4 in sshKeyGen (after the plans the owner is running there), both on this roadmap. This plan is now archived at Gate D, not at Gate C.

> **Owner spec — 2026-12-22 (the twin deployment protocol).** Rigorous; it overrides every line of
> this plan that differs, and §0 states it. HTBS is the twins' execution environment. A twin is named
> by `PREFIX=ht`, `TW` (the twin's name, its project name) and `i` (the instantiation number of `TW`),
> recomposed as `TWX=$PREFIX-$TW-$i`. `$TWX` is a user and a group. `devx-$TWX` reaches
> `/data/twin/$TWX` through as-devx, with the recipe `$TW-dev-$i.cgs`, fed with the `htas-dev` CLI.
> `usrx-$TWX` reaches `/home/$TWX`, fed only with `pixi run htas`. ORX uses cgitsync, genkey and asys
> only to orchestrate DEVX and USRX. The deployment is **four steps, each automatic, each also done by
> hand in bash**, so that a host survives a failure of the agents (owner). Answers, asked while §0
> was written: a session (`tw-connect`) runs no cgitsync; `i` is always given, and `ht-$TW` is
> dropped; `dev <str>` is dropped, one dev tree per instance; `DATA=/data/twin/$TWX` in both trees.

> **Owner spec, continued — 2026-12-22 (the pipeline).** The pipeline is orchestrated by ORX on
> `/var`. DEVX uses only the `htas-dev` CLI, USRX only the `htas` CLI. At each step, once something
> has executed, ORX writes the `.cgs` of the next level. For ht-synthcase-1 the pipeline is static,
> hypercube recomposition only: ORX receives `TW` and `i` and **initiates** `$TWX`, then writes
> `synthcase-dev-1.cgs` and sends it to DEVX. DEVX **configures** with `htas-dev`, which reports to
> ORX, and ORX writes the public `.cgs` and sends it to USRX. USRX **asks** with `htas`, which asks
> DEVX, and the answer goes to ORX, which **registers** the state with cgitsync. These four are the
> stages of the pipeline that `interact` asks for (§0.3).

> **Owner spec, continued — 2026-12-22 (the twin's commands).** The README shows the twin's four
> steps, and the dev section shows the four install steps. The steps are commands of HTBS
> (HydrologicalTwinBetaSeries, a Python project on DevSpecs, CLI `pixi run twin`): **1. instantiate,
> or 2. reach; 3. interact; 4. request**. A login first connects to the host: `host-connect`. On an
> administered host (adminSys at its latest version, `asys update`), asys recognizes the login and
> gives its profile. An unknown login asks for registration, and without registration it has no
> access; the lowest level is USRX. ORX instantiates `$TWX`: the file system and the groups' ACLs.
> **reach** finds the twin's host in the HTBS register and opens `/home/$TWX/README.md`. **interact**
> is a pipeline request for ORX. **request** is `htas` for USRX and `htas-dev` for DEVX. Test 12's
> deployment bash becomes HTBS's `twin deploy manual`. Answers: registration is a request sent to ORX;
> instantiate is ORX's, and others get a request printed; adminSys's side of entry is a new plan,
> HostEntry (1-2). HTBS plans its side as `DPT-HTBS-DEV1-TwinCli`, DEV1 agreeing.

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

**What this document is.** The twin deployment protocol in four steps (§0), the model as MOLO1 runs
it (§1), what changes (§2), the acceptance (§3), the lanes, waves and gates (§4), the decisions for
the owner (§5), the risks (§6) and what stays out (§7).

**Why it exists.** The road to GD (2027-01-06) runs through Htb1Takeover, which replays MOLO1 on
HTB1. Until `asys` holds what MOLO1 holds, each takeover is a hand-run script, and each apply is a
risk to the host it administers.

**Who it is for.** The owner as DEV2, who answers §5 and runs wave C on MOLO1. The lead,
orchestrator and workers of the `implement AccessProfiles` run. DEV1, who logs in to MOLO1 as a
member of as-devx.

**What you need to do with it.** Pile 1, rank 1. Waves A and B are merged (0.7.0); wave C is the
owner's run on MOLO1. Wave D waits for `DPT-CG-DEV3-LocalVariables` and `DPT-SK-DEV4-ProfileKeys` to
be archived; answer D11 to D17 when it starts. Wave D builds §0, the twin deployment protocol in
four steps, which every lane of wave D codes to. D13 decides whether Htb1Takeover waits for Gate C or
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
    GC --> D["Wave D, F1, TW2 and TH2, then DD<br/>the four steps of §0, by tool and by hand"]
    D --> GDD{{"Gate D: run on MOLO1, archived"}}

    classDef gate fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class F0,GA,GB,GC,GDD gate;
```

---

## 0. The twin deployment protocol (owner, 2026-12-22)

The rule this plan's wave D builds, and that every plan deploying a twin follows. F1 freezes it as
AdditionalSpecs §8.16 (its naming replaces §8.16.6), and the TUTOS cite it without repeating it.

### 0.1 Names

| Name | Value | ht-synthcase-1 |
|---|---|---|
| `PREFIX` | `ht`, fixed | `ht` |
| `TW` | the twin's name, its project name: `^[a-z][a-z0-9]*$` | `synthcase` |
| `i` | the instantiation number of `TW`: an integer ≥ 1, **always given** | `1` |
| `TWX` | `$PREFIX-$TW-$i`: the twin's **user and group**, and its project repository `htas1/$TWX` (ProfileKeys D7) | `ht-synthcase-1` |

Every name below is recomposed from `TW` and `i`, never typed a second time. There is no form
without `i`: the 0.7.0 account `ht-$TW` (the latest generation) is refused from Gate D.

### 0.2 Who works where

| Who | Place | Its recipe | Uses | Hands over to |
|---|---|---|---|---|
| ORX | `/var/twin/$TWX`, where it orchestrates the pipeline, as `$TWX` through sudo | writes `$TW-dev-$i.cgs` and `$TW-$i.cgs`; records the State | asys, genkey and cgitsync, nothing else | DEVX, the dev recipe; USRX, the public recipe |
| DEVX | `/data/twin/$TWX`, through `devx-$TWX`: `$TWX` and the members of as-devx | `$TW-dev-$i.cgs`, the **dev tree** | the `htas-dev` CLI, nothing else | ORX: what `htas-dev` executed |
| USRX | `/home/$TWX`, through `usrx-$TWX`: the members of as-usrx | `$TW-$i.cgs`, the **public tree** | the `htas` CLI (`pixi run htas`), nothing else | DEVX: the request `htas` sends; the answer goes to ORX |

- **ORX orchestrates DEVX and USRX only.** It never runs `htas` or `htas-dev`. DEVX and USRX never run
  cgitsync, genkey or asys.
- **A level gets its recipe from ORX once the level before it has executed** (owner). ORX writes each
  recipe in `/var/twin/$TWX` (D15) and installs it, as `$TWX`, where the next level works.
- **The data place.** The USRX login itself never reads `/data/twin/$TWX`. `htas`, run as `$TWX` in a
  usr session, does, because `$TWX` is a member of `devx-$TWX`. Both trees are installed with
  `DATA=/data/twin/$TWX` (ComplexGitSync's LocalVariables), so an entry written `$DATA/...` is the same
  place on every host, and one pair of recipes serves MOLO1 and HTB1.

### 0.3 The four steps

**The twin's commands** are HTBS's (`DPT-HTBS-DEV1-TwinCli`), and adminSys gives each its host side.
They are the README's introduction.

| Step | Command (HTBS) | Who | On the host (adminSys) | Done when |
|---|---|---|---|---|
| 0 | `twin host-connect HOST` | any login | `asys-profile` gives the profile; an unregistered login is refused by sshd and gets a registration request for ORX, who runs `asys register` (HostEntry) | the profile is printed |
| 1 | `twin instantiate TW i` | ORX; others get a request for ORX | `tw-orx instantiate $TW $i` (D14): asys makes `$TWX` (user and group, `devx-$TWX`, `usrx-$TWX`, the four places, the ACLs of §1 and D16, the sudoers rules), and genkey makes its three keys; HTBS writes the twin's host in its register | `asys plan` ends `0 to add, 0 to change`; `genkey twin-key list $TW $i` shows three live keys |
| 2 | or `twin reach TW i` | any registered login | the host comes from the HTBS register; `/home/$TWX/README.md` opens (`usrx-$TWX` reads it) | the README is shown |
| 3 | `twin interact TW i` | DEVX, USRX | a pipeline request for ORX, who runs the pipeline below with `tw-orx` | the stage asked has run |
| 4 | `twin request TW i` | USRX, DEVX | `tw-connect $TW $i -- ARGS` runs `htas` (USRX), `tw-connect $TW $i dev -- ARGS` runs `htas-dev` (DEVX) | the CLI's own exit code |

**The pipeline that interact asks for.** ORX orchestrates it on `/var/twin/$TWX`. At each stage,
once something has executed, ORX writes the next level's `.cgs`. The pipeline of ht-synthcase-1 is
static: hypercube recomposition only.

| Stage | Who, where | Runs | ORX then writes | Done when |
|---|---|---|---|---|
| 1 **Initiate** | ORX, `/var/twin/$TWX`: `tw-orx initiate $TW $i` (D14) | once `$TWX` is instantiated, ORX writes the dev recipe (D15) | `$TW-dev-$i.cgs`, installed by cgitsync as `$TWX` in `/data/twin/$TWX`: **sent to DEVX** | the dev tree's `cgitsync status` gives `errors=0` |
| 2 **Configure** | DEVX, `/data/twin/$TWX`: `tw-connect $TW $i dev` | `htas-dev` configures the twin; what it executed goes to ORX (D17) | `$TW-$i.cgs`, the public recipe, installed by cgitsync as `$TWX` in `/home/$TWX` (`tw-orx publish $TW $i`): **sent to USRX** | the public tree's `cgitsync status` gives `errors=0` |
| 3 **Ask** | USRX, `/home/$TWX`: `tw-connect $TW $i` | `pixi run htas` asks; the request goes to DEVX, whose HTAS answers it (D17) | nothing: the answer is **sent to ORX** | the answer is in `/home/$TWX` |
| 4 **Register** | ORX, `/var/twin/$TWX`: `tw-orx register $TW $i` | `cgitsync` records the State of the cycle: the two recipes, what each level executed, the answer | the State, in the ledger | `cgitsync status` gives `errors=0`, and the State is listed |

Instantiation runs once per twin; initiate at each release of it; configure when DEVX configures;
ask and register at each request. Each command plans, shows its plan, then applies. A session (`tw-connect`) gets its
keys by agent (dev: devx and usrx; usr: usrx), and ORX's commands get all three (ProfileKeys' deploy
mode).

### 0.4 By hand, in bash

The owner's rule (2026-12-22): **every step can be done by hand, in bash**, so that a host can be
deployed and repaired when the agents or the tools fail.

- **Every tool prints its plain commands.** `asys plan`, `genkey twin-key create --dry-run`,
  `tw-orx <verb> --dry-run` and `tw-connect --dry-run` print the shell commands they would run
  (`groupadd`, `useradd`, `install -d`, `setfacl`, `visudo -cf`, `ssh-keygen`, `ssh-agent`,
  `ssh-add -t`, `sudo -u $TWX -g ...`, `pixi run cgitsync bootstrap ...`, `pixi run cgitsync release
  freeze ...`), one per line, with no hidden state.
- **One tutorial holds them.** `TUTOS/Deploy-a-twin.md` gives the four steps, each with its command
  and, below it, the same step in plain bash, run on MOLO1 (row 18).
- **The tools accept a state made by hand.** After a step done by hand, the tool's plan finds nothing
  to change: `asys plan` ends `0 to add, 0 to change`; `genkey twin-key list` shows keys whose
  `key.toml` was written by hand; `cgitsync status` gives `errors=0`.
- **No step depends on an agent.** Nothing in the four steps calls Claude, a ticket, or a script only
  an agent runs. The sudoers rules and the scripts of `share/tw/` are plain bash, readable on the host.

A sketch, frozen by F1 and completed by DD in the tutorial:

```bash
PREFIX=ht; TW=synthcase; i=1; TWX="$PREFIX-$TW-$i"
# 0. host-connect (any login): the profile, or a registration request for ORX (HostEntry)
ssh "$HOST" asys-profile
# 1. instantiate (ORX, tw-orx instantiate): the twin (asys; TUTOS/Groups-logins-ACL.md), its keys (genkey)
groupadd "$TWX"; useradd -m -d "/home/$TWX" -g "$TWX" -s /usr/sbin/nologin "$TWX"
groupadd "devx-$TWX"; groupadd "usrx-$TWX"; usermod -aG "devx-$TWX" "$TWX"
install -d -m 2770 -g "devx-$TWX" "/data/twin/$TWX"     # with the ACLs of §1, before any removal
for p in orx devx usrx; do
  install -d -m 0700 "/var/lib/twin-keys/$TWX/$p"
  ssh-keygen -t ed25519 -N '' -C "$TWX/$p/$(hostname -s)/<end date>" -f "/var/lib/twin-keys/$TWX/$p/id_ed25519"
done
# 2. reach: the host from the HTBS register, then /home/$TWX/README.md
# 3. interact: the pipeline. initiate (ORX) writes /var/twin/$TWX/.config/$TW-dev-$i.cgs (D15),
#    then installs it for DEVX, as the twin
sudo -u "$TWX" -H env SSH_AUTH_SOCK="<socket>" CGSDATA="<value of D11>" \
  pixi run cgitsync bootstrap "/var/twin/$TWX/.config/$TW-dev-$i.cgs" ...   # in /data/twin/$TWX
#    configure (DEVX), then ORX publishes $TW-$i.cgs in /home/$TWX the same way
#    ask (USRX), then register (ORX)
sudo -u "$TWX" -H pixi run cgitsync release freeze ...
# 4. request
tw-connect "$TW" "$i" dev -- ...   # DEVX: htas-dev in the dev tree
tw-connect "$TW" "$i" -- ...       # USRX: pixi run htas in the public tree
# HTBS: pixi run twin deploy manual STEP TW i runs test 12's steps the same way, by hand
```

## 1. The model, as MOLO1 runs it (2026-12-21)

The archived tutorial is the reference. It names roles only (ORX, DEV1, DEVj, `$TW-$i`); the logins
stay in the host's declaration. `$TW` is a twin's name (its project name), `$i` its instantiation number, always given: the account is `$TWX`, `ht-$TW-$i` (§0.1). The 0.7.0 form `ht-$TW`, with no `$i`, is refused from Gate D. Below, `<account>` is `$TWX`.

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
`<recipe>-dev-<str>.cgs`, `<recipe>` being `$TW-$i` or `$TW`. ORX keeps full sudo. This is 0.7.0, as
MOLO1 runs it. **From Gate D** the command is `tw-connect $TW $i [dev]` (§0.3, step 4): no `<str>`,
no bootstrap; the dev tree is in `/data/twin/<account>`, the public tree in `/home/<account>`, and
ORX installs each one when it sends it (§0.3, the pipeline's initiate and configure).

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

### 2.4 Wave D: the four steps of §0

What the 0.7.0 scripts lack, and what LocalVariables and ProfileKeys give them. The lanes code against
§0 (frozen by F1) and the two plans' frozen interfaces, cited here and not frozen again.

- **The spec (F1).** AdditionalSpecs §8.16 takes §0: the names, who works where, the four steps, the
  hand-overs and the bash rule. §8.16.6's `ht-$TW` form goes. The digest gains one line for each
  `MUST` of §0.2 and §0.4.
- **tw-orx is ORX's (TW2, D14).** `tw-orx instantiate|initiate|publish|register $TW $i [--dry-run]`,
  run by ORX with sudo. `instantiate` is step 1 of §0.3, what HTBS's `twin instantiate` calls: asys and
  genkey for `$TWX`. `initiate` is the pipeline's first stage: the dev recipe written (D15) and
  installed in `/data/twin/$TWX`. `publish` ends the configure stage: the public recipe written and
  installed in `/home/$TWX`, refused while DEVX's configuration has not executed. `register` is the
  last stage: the State recorded. Each install runs, as `$TWX`, with an agent in deploy mode (the orx, devx and usrx keys,
  ProfileKeys) and `DATA=/data/twin/$TWX` (LocalVariables §2.2), exported as `CGSDATA`, which is also
  the by-hand form. A tree already installed is pulled, not bootstrapped again.
- **tw-connect is step 4's host side (TW2).** `tw-connect $TW $i [dev]`: `$i` is required, and `ht-$TW`
  and `dev <str>` are refused with a message naming the new form. It runs the key helper (D12), then
  `tw-serve`, which runs `htas-dev` in the dev tree (group `devx-$TWX`) or `pixi run htas` in the
  public tree (group `usrx-$TWX`), with the session's arguments. `tw-serve` no longer bootstraps: it
  never runs cgitsync, sets no ACL and writes no recipe.
- **The keys, by an agent (TW2).** The helper `tw-keys` (D12) calls `genkey twin-key agent $TW $i
  --mode deploy|dev|usr --lifetime <t>`: deploy for `tw-orx`, dev and usr for `tw-connect`. The
  socket is handed on, with `SSH_AUTH_SOCK` and the session's ssh config set, since sudo resets the
  environment. `$TWX` reads no key file.
- **The ACLs follow §0.2 (TH2, D16).** The ACL of `/data/twin/$TWX` names `devx-$TWX`, and that of
  `/home/$TWX` names `usrx-$TWX`.
- **The hand-overs (D17)** use the places, and HTAS's own channels where it has them.
- **The by-hand path (§0.4).** Every script of `share/tw/` gains `--dry-run`, which prints the plain
  commands it would run, as `asys plan` already does.
- **The docs (DD).** The owner's word of 2026-12-22: **the README shows the twin's four steps, and
  the dev section shows the four install steps.** The README's introduction becomes `host-connect`,
  then the four steps of §0.3, one line each, with what ORX, DEVX and USRX each run (HTBS's commands,
  and the host side of each). The four install verbs of wave B (D5) and `asys update` (HostEntry) move
  to the README's dev section. A new `TUTOS/Deploy-a-twin.md` gives the steps and the pipeline with
  their bash, and names HTBS's `twin deploy manual` as the by-hand deployment.
  `TUTOS/Groups-logins-ACL.md` and `TUTOS/Install-a-GATE.md` point to it.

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
| 14 | **ORX's four commands**: `tw-orx instantiate $TW $i` makes `$TWX` through asys and genkey; `tw-orx initiate $TW $i` writes `$TW-dev-$i.cgs` in `/var/twin/$TWX` (D15) and installs it, as `$TWX`, in `/data/twin/$TWX`; `tw-orx publish $TW $i` writes and installs `$TW-$i.cgs` in `/home/$TWX` (D11), each with `DATA=/data/twin/$TWX`, and refuses while DEVX's configuration has not executed; `tw-orx register $TW $i` records the cycle's State; run again, each changes nothing; one pair of recipes serves MOLO1 and HTB1 | `tests/test_role_tw_connect.py`, the scripts' lint; on MOLO1 | TW2 |
| 15 | **The keys**: `tw-orx`'s agent holds the orx, devx and usrx keys, a dev session the devx and usrx keys, a usr session the usrx key, each with a lifetime; `$TWX` reads no key file; each sudoers line passes `visudo -cf`; `sudo -l -U <devx login>` lists only `tw-serve` and `tw-keys` | `tests/test_role_tw_connect.py`; `ssh-add -l` in each mode on MOLO1 | TW2 |
| 16 | **Step 4's host side**: `tw-connect` requires `$i` and refuses `ht-$TW` and `dev <str>`, naming the new form; a dev session runs only `htas-dev`, in the dev tree, as group `devx-$TWX`; a usr session only `pixi run htas`, in the public tree, as group `usrx-$TWX`; neither runs cgitsync; what `htas-dev` executed reaches ORX, and the request of `htas` reaches DEVX, as D17 says | `tests/test_role_tw_connect.py`; on MOLO1 | TW2 |
| 17 | **The ACLs of §0.2** (D16): `/data/twin/$TWX` names `devx-$TWX`, `/home/$TWX` names `usrx-$TWX`; a USRX login is refused a read of `/data/twin/$TWX`; §1's order (ACLs before removals) holds | `tests/test_role_twin_host.py`; `getfacl -p` on MOLO1 | TH2 |
| 18 | **By hand** (§0.4): each `tw-orx` verb's and `tw-connect`'s `--dry-run`, `genkey twin-key create --dry-run` and `asys plan` print the plain commands; on MOLO1, a twin deployed by hand from `TUTOS/Deploy-a-twin.md` alone leaves `asys plan` at `0 to add, 0 to change`, `genkey twin-key list` showing its three keys and `cgitsync status` at `errors=0` in both trees, and its State registered | the owner's run, quoted | R2 |
| 19 | **Closure of wave D on MOLO1**: for `synthcase 1`, the four steps through HTBS's `twin` once TwinCli is merged, else through the host commands: instantiate, reach, interact (initiate, configure with `htas-dev`, publish, ask with `htas`, register), request; the README opens with the twin's four steps and its dev section holds the install steps; `tw-connect synthcase 1 dev` and `tw-connect synthcase 1` each reach their place and CLI and are refused the rest; the TUTOS and the README name only commands that exist | the owner's run, quoted; the orchestrator's link check | R2, DD |
| 20 | AdditionalSpecs §8.16 and the digest say §0: the names, who reaches what, the four steps and the bash rule; §8.16.6's `ht-$TW` form is gone | the diff | F1 |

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
| D | **F1** the orchestrator | Gate C; `DPT-CG-DEV3-LocalVariables` and `DPT-SK-DEV4-ProfileKeys` archived; D11 to D17 answered | `.agent/.local/.localSpec/AdditionalSpecs.md` (§8.16, §8.16.6), `.agent/.local/.localSpec/digest.md` | row 20; §0 frozen |
| D | **TW2** ORX's commands and the sessions | F1 | `share/tw/tw-connect`, `share/tw/tw-serve`, new `share/tw/tw-orx` (D14), new `share/tw/tw-keys` (D12), `src/adminsys/roles/tw_connect.py`, `tests/test_role_tw_connect.py` | rows 14, 15, 16 |
| D | **TH2** the ACLs of §0.2 | F1; only if D16 is (a) | `src/adminsys/roles/twin_host.py`, `tests/test_role_twin_host.py` | row 17 |
| D | **DD** docs | TW2 and TH2 merged | new `TUTOS/Deploy-a-twin.md`, `TUTOS/Groups-logins-ACL.md`, `TUTOS/Install-a-GATE.md`, `README.md` | row 19 (docs part) |
| D | **R2** run on MOLO1 | DD merged | nothing in the repository but the *Ran on* lines, after the run; ORX's steps (initiate, publish, register) and the by-hand twin are the owner's, as ORX; DEV1 runs `htas-dev` and a USRX `htas` | rows 18, 19 |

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
- *Gate D*: rows 14 to 20, rows 18 and 19 quoted from the owner's run. Release proposed: **minor**
  (0.8.0): `tw-connect`'s arguments change (`$i` required, `dev <str>` gone), `tw-serve` no longer
  bootstraps, and `tw-orx`, `tw-keys` and their sudoers lines are new. This plan is archived and the roadmap updated in the same
  change: its row turns `done`, and, if D13 is (b), Htb1Takeover loses it from its *Waits for*.

**Wave D's interfaces** are §0, frozen by F1, and the two plans', frozen in their own Operating
Spaces: LocalVariables §2.2 (`bootstrap ... NAME=PATH`, `CGS<NAME>`), ProfileKeys I1 (its modes
`deploy`, `dev` and `usr`) and the output line of `genkey twin-key agent`. TW2 owns the scripts and TH2
the role: the sudoers rules are generated in `roles/tw_connect.py`, the ACLs in `roles/twin_host.py`,
so no file is shared. TW2 reads them from their released specs before it starts; a change there is a new ticket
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
  (see the naming answer at the head); the account is resolved, not typed. **From Gate D:**
  `tw-connect $TW $i [dev]` (§0, owner spec of 2026-12-22).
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

- **D11 — The two trees' folders.** §0 fixes the places (`/data/twin/$TWX`, `/home/$TWX`) and
  `DATA=/data/twin/$TWX`; this fixes the folder of each tree in its place.
  - (a) `/data/twin/$TWX/$TW-dev-$i` and `/home/$TWX/$TW-$i` (`bootstrap --cgs-path`); the `$DATA`
    entries land beside the dev tree. Spelled relative (LocalVariables D2 a), `DATA` is `..` in the
    dev tree and `../../../data/twin/$TWX` in the public tree.
  - (b) The places themselves as roots: the dev tree is `/data/twin/$TWX`, the public tree `/home/$TWX`.

  *Recommendation: (a). The home keeps `.ssh`, `.config` and its pixi environment apart from the tree,
  the dev tree does not mix with the data it mounts, and each value is a constant `twin-ready` can
  check.* **Blocks:** TW2.
- **D12 — The key helper.**
  - (a) A new script `share/tw/tw-keys`, installed as `/usr/local/lib/tw/tw-keys` (root, `0755`), the
    only one that calls `genkey twin-key agent`, through its own sudoers line per mode: `deploy` for
    `tw-orx` (ORX), `dev` and `usr` for `tw-connect`.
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
- **D14 — ORX's commands** (§0.3: instantiate, then the pipeline's initiate, publish and register).
  - (a) One script `share/tw/tw-orx`, installed as `/usr/local/sbin/tw-orx` (root, `0755`), run by ORX
    with sudo, with four verbs, `instantiate`, `initiate`, `publish` and `register`: each the bash of
    its step in `TUTOS/Deploy-a-twin.md`, line for line. `instantiate` calls asys and genkey; the other
    three call cgitsync as `$TWX`.
  - (b) Four asys verbs in `cli.py`.

  *Recommendation: (a). asys plans the host and never runs a twin's tasks (§8.13.2), and a script ORX
  reads on the host is the by-hand path itself.* **Blocks:** TW2.
- **D15 — What ORX writes each recipe from.** ORX writes `$TW-dev-$i.cgs` at step 1 and `$TW-$i.cgs`
  at step 2, in `/var/twin/$TWX/.config/` (the account's, as-orx `rX`).
  - (a) From templates in the twin's project repository `htas1/$TWX` (`.config/`), at the ref ORX
    names, read with the usrx key and filled in with `TW`, `i`, and, for the public recipe, what
    `htas-dev` executed.
  - (b) ORX writes both by hand each time.

  *Recommendation: (a), with (b) as its by-hand form. The recipes then have one source, the forge, and
  two hosts cannot drift.* **Blocks:** TW2.
- **D16 — The ACLs, by twin group or by profile.** §1 (0.7.0, as MOLO1 runs it) names the profiles:
  as-devx `rwX` on `/data/twin/<account>` and `/home/<account>/*`, as-usrx `rX` on `/home/<account>`.
  §0.2 names the twin's groups.
  - (a) As §0.2: `devx-$TWX` `rwX` on `/data/twin/$TWX`, `usrx-$TWX` `rX` on `/home/$TWX`. DEVX loses
    the write on `/home/$TWX/*`, which no step needs, since ORX installs the public tree.
  - (b) Keep §1's ACLs; §0.2 then says who works where, not what the ACLs name.

  *Recommendation: (a). The members are the same, so nobody loses a read, and the ACLs then say what
  the spec says.* **Blocks:** TH2.
- **D17 — How a level hands over to the next** (§0.3: `htas-dev` to ORX, `htas` to DEVX, the answer
  to ORX).
  - (a) By places, with no new channel. `htas-dev` writes what it executed in `/data/twin/$TWX`, which
    ORX reads (as-orx `rwX`). `htas` sends its request to DEVX's HTAS server, as HTAS's remote mode
    does. The answer lands in `/home/$TWX`, which ORX reads at step 4.
  - (b) By a spool per level, which ORX reads and empties.

  *Recommendation: (a). The places and their ACLs already exist, and a spool is a fourth place to
  secure. If HTAS lacks part of (a), F1 writes the request in
  `dependencies/HydrologicalTwinAlphaSeries/`.* **Blocks:** TW2, and R2's run.

## 6. Risks

- **0.7.0's users on MOLO1.** From Gate D, `tw-connect $TW` with no `$i` and `dev <str>` are refused,
  and `tw-serve` no longer bootstraps. R2 tells DEV1 before the apply, and each refusal names the new
  form.
- **A failure of the agents.** §0.4's path is run by row 18 before the plan is archived, so a host can
  be deployed and repaired from `TUTOS/Deploy-a-twin.md` alone.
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
- HTBS's commands (`twin host-connect`, `instantiate`, `reach`, `interact`, `request`,
  `deploy manual`) and its register: `DPT-HTBS-DEV1-TwinCli`, in HTBS. The login's entry (`asys
  update`, `asys-profile`, `asys register`): HostEntry (1-2).
- HTAS's channels for the hand-overs of §0.3 (`htas-dev` to ORX, `htas` to DEVX): HTAS's. If D17 (a)
  finds one missing, F1 writes the request in `dependencies/HydrologicalTwinAlphaSeries/`.
- Any file of another Operating Space. If HTBS's `.cgs` needs a change because §8.13.2 now holds
  ACLs, F0 writes the request in `dependencies/HydrologicalTwinBetaSeries/`.
