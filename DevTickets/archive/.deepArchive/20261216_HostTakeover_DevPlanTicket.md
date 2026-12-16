> **Split — 2026-12-16, owner's decision** (short ticket
> [molo1-first-deployment](.closedUserTicket/20261216_molo1-first-deployment.md)). Never implemented.
> HTB1 must not be broken: it is partitioned and DEV1 built a twin there. MOLO1 is free to break,
> so it becomes the first deployment test. The plan is split in two:
> - [Molo1Takeover](../openTickets/HT-BETA_1-3_DEV2_Molo1Takeover_DevPlanTicket.md) takes lane GK,
>   the run on MOLO1 (surveyed first, it was partitioned by hand), the data plan, and a check that
>   ht-synthcase-1, deployed on MOLO1 from its branch `MOLO1`, conforms to the levels. Its Gate A is
>   G4. It plans HTB1 read-only, and never applies there.
> - [Htb1Takeover](../openTickets/HT-BETA_1-6_DEV2_Htb1Takeover_DevPlanTicket.md) takes wave A's
>   HTB1 run, after Molo1Takeover and with DEV1's written agreement. Its archiving is G3.
>
> The `.cgs` of ht-synthcase-1 on MOLO1 is the dependency ticket
> [synthcase-molo1-cgs](../dependencies/ht-synthcase-1/1-1_synthcase-molo1-cgs.md).

# HostTakeover — asys takes over HTB1 (AlmaLinux) without breaking it, installs MOLO1 (Debian), and places every twin's data

*Created: 2026-12-14*

*Branch: HT-BETA*

> **Roadmap:** [TowardsHTBS](../Roadmap/TowardsHTBS_Roadmap.md), step 1, role DEV2. It waits for G2
> (HostLevels released) and HostInventory. Its wave A is G3, which lets the proof of concept run in
> the final layout; its archiving is G4, which lets HTBS recompose a State on MOLO1.

> **Replaces** wave A of [FirstGate](../archive/20261214_FirstGate_DevPlanTicket.md) and the
> container proof of [AsPackageFinal](../archive/20261214_AsPackageFinal_DevPlanTicket.md), both
> archived on 2026-12-14.

> **Owner answers — 2026-12-14:**
> - **HTB1 is already installed** (AlmaLinux) and in use. DEV1, another person, deployed HTAS on it
>   and runs hydrologicalTwin there with its data under DVC. The ORX and DEV1 accounts exist and log
>   in by SSH; DEV2 (the owner) is to be made.
> - **MOLO1** (Debian) will be administered too, for continuous delivery. The Ubuntu laptops are
>   not administered by adminSys.
> - **One kind of install only: `<project>-dev-<branch>.cgs`**, with its three kinds of mount:
>   `private/distant`, `private/local`, and the project.
> - **Handling data properly is what matters**: the data of cgitsync and the encrypted register.
> - **No container proof.** Containers come back later.

> **Owner answers — 2026-12-15** (sshKeyGen 1.1.0 and 1.2.0 read: `genkey crypt-init`, `crypt-add`,
> `crypt-unlock`, `crypt-lock`; `genkey create --server NAME --hosts-file` writes a `Host` block with
> the address, port and login of the inventory; the UniversalKey and the crypt store live in
> `~/.cgs/.ukey/`):
> - **adminSys follows genkey inside this plan**, in a lane of wave A, **GK**: the twin-host role
>   makes `/home/<account>/.cgs/.ukey` instead of `/home/<account>/.ukey`, and the documents unlock
>   the secrets repository with `genkey crypt-unlock` instead of by hand. This lifts, for GK only,
>   the rule that this plan changes nothing in `src/adminsys/` (§6).
> - **`$HTB1` and `$MOLO1` carry the address only** (roadmap, open point 12): decided here, as D6.

> **Owner answers — 2026-12-15** (short ticket `ht-synthcase`): DEV1's work on HTB1 includes the
> synthetic twin ht-synthcase-1, its tests 8 and 9. In that person's home
> (`~/Programmes/TwinSync/TESTING/…`) they left:
> - a DVC store and a served workspace (release `ht-synthcase-1-H1`);
> - an HTAS server in a `tmux` session on `127.0.0.1:8000` (HTAS `120-poc-server-mask`, `d68ef1a`);
> - symlinks in `~` (`~/TWIN9_DATASTORE`, `~/twin9-serve`, `~/twin9-htas-work`) that the release
>   still names;
> - an SSH key limited to `127.0.0.1`.
>
> ht-synthcase-1 is a twin of HTB1 like HTAS and HTBS: it gets its account, groups and three
> places, and its request `synthcase-poc-on-htb1` moves into them after G3. Row 2's *same request* is
> test 9's: `CHECKS/mask_request.json`, the GeoPackage's SHA-256 compared before and after.

## Abstract — read this first

**The one-line version.** `asys` has never run on a real machine. This plan runs it first on HTB1,
which already hosts HTAS and DEV1's work. `asys plan` comes first, and its output is reviewed with
DEV1 before any `apply`, so nothing running is removed. It then installs MOLO1 (Debian) the same
way. Before the first `apply`, it brings the role and the documents in line with sshKeyGen's
genkey: the empty UniversalKey place, the unlock of the secrets repository, and how `ssh` reaches a
host with its login and port. It writes the data plan of a host: where each twin's DVC data, cgitsync `.memory` and
`.omniscience` live, which level reads or writes them, and how they are backed up. Each host is
installed from a `-dev-` `.cgs` only.

**What this document is.** What adminSys owns on the two hosts (§1), the data plan (§2), the
acceptance (§3), the lanes and waves (§4), the decisions for the owner (§5), what stays out (§6).

**Why it exists.** The proof of concept of step 0 runs on HTB1 and recomposes its States on MOLO1.
It needs both hosts administered in the layout HostLevels freezes, and it needs their data in the
right place. Without that, the `.bin` it publishes are either readable by the wrong people or lost.

**Who it is for.** The owner, who holds the hosts and answers §5. DEV1, who reviews the `asys plan`
of HTB1. The agents of the `implement HostTakeover` run.

**What you need to do with it.** Pile 1, rank 3. Answer D1 to D4, D6 and D7 before wave A, and
D5 before wave B. Nothing is applied on HTB1 before DEV1 has read its plan.

```mermaid
graph TD
    G2["G2: HostLevels released"] --> A
    INV["HostInventory archived<br/>$HTB1, $MOLO1"] --> A
    SKG["sshKeyGen 1.1.0<br/>genkey crypt-unlock,<br/>~/.cgs/.ukey, Host blocks"] --> GK
    subgraph WA["Wave A: HTB1, AlmaLinux"]
        GK["GK genkey alignment:<br/>.cgs/.ukey place, unlock by genkey,<br/>D6 login and port"]
        A["A1 run: install from asys-dev-beta.cgs,<br/>declaration, asys plan read with DEV1,<br/>apply, apply again"]
        DP["DP data plan<br/>docs/06, the HTB1 column"]
    end
    GK --> A
    A --> GA["Gate A = G3<br/>HTB1 administered"]
    DP --> GA
    GA --> B
    subgraph WB["Wave B: MOLO1, Debian"]
        B["B1 run: fresh install,<br/>same declaration shape, apply twice"]
        B --> BD["B1 docs: MOLO1 column,<br/>Ran on, the spec lines"]
    end
    BD --> GB["Gate B = G4<br/>this plan archived"]

    classDef gate fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class G2,GA,GB gate;
```

---

## 1. What adminSys owns on HTB1 and MOLO1

| Host | Family | Today | After this plan |
|---|---|---|---|
| HTB1 | RHEL (AlmaLinux) | installed by hand; HTAS deployed by DEV1, with DVC data; ht-synthcase-1's tests 8 and 9 (store, served workspace, HTAS server on `127.0.0.1:8000`); accounts ORX and DEV1 | administered by `asys` from its declaration; the twins it hosts (HTAS, ht-synthcase-1, HTBS) have their per-twin groups and the three places of HostLevels; DEV2 made; nothing of DEV1's work removed or moved without DEV1's agreement |
| MOLO1 | Debian | not installed by adminSys | installed and administered the same way: the first run of `os/debian` on a real machine (audit.md row 2) |

**One install path.** adminSys reaches each host from `.config/asys-dev-beta.cgs`: the project,
`private/distant` (read-only tools and shared specs) and `private/local` (`.memory`,
`.omniscience`, the agentic mounts). `asys` runs as root only from the root-owned `/opt/adminSys`
(AdditionalSpecs §5). What becomes of `.config/asys.cgs` is D2.

## 2. The data plan of a host

Written in a new user document, `docs/06-data-on-a-host.md`, with one column per host. For each
kind of data it says where it lives, who may read and write it, where its backup goes, and how it
moves to another host.

| Data | Place (HostLevels §8.13) | Read and written by | Backup and move (as D4 decides) |
|---|---|---|---|
| A twin's sensitive data (HTAS's protected inputs) | `/var/twin/<account>` | the twin's account, under ORX | outside Git; D4 |
| A twin's development data and published outputs (`.bin`) | `/data/twin/<account>` | the twin's DEVX group; written by the ORX run | DVC: cache and remote as D3 says; the State that names them is in `.memory` |
| `.cgitsync/.memory` and `.omniscience` of the twin's Operating Space | inside the Operating Space, under the place its `.cgs` gives (HTBS's `htbs-poc-on-htb1`, point 1) | the twin's account; DEVX through Git | pushed to their private remotes by `pixi run cgitsync push --private`; recomposed elsewhere from there |
| The answer to a user | `/home/<login>/twin/<account>` | the twin writes, the person reads | not backed up by adminSys |
| The inventory and the host declarations | the secrets repository, git-crypt, mounted at `secrets/` (HostInventory) | the admin's own machine | its private remote, encrypted |
| The twin's sensitive data in Git | a git-crypt repository of the twin (HTBS's `htbs-poc-on-htb1`, point 5), checked out under `/var/twin/<account>` | the twin's account, unlocked by `genkey crypt-unlock` | its private remote, encrypted |
| The git-crypt keys | the sealed files `<uid>.ukey` and `<uid>.crypt.ukey`, copied into `/home/<account>/.cgs/.ukey` for a session (sshKeyGen 1.1.0, its card 05 *On a host*); the repository key sits in `.git/git-crypt/` until `genkey crypt-lock` | the twin's account | the owner's UniversalKey and crypt store; the two sealed files stay on the host after `crypt-lock` until removed by hand, and `docs/06` says so; a symmetric key passes through the host for the proof of concept, GPG mode in 2027 (`git-crypt-gpg`) |

The `.memory` risk of atCGS's note is accepted for the proof of concept (owner, 2026-12-14) and the
document says so.

## 3. Acceptance

The evidence is recorded in the CHANGELOG under *Ran on*, each host named `$HTB1` or `$MOLO1` and
by its family, never by its address.

| # | Line | Evidence | Wave |
|---|---|---|---|
| 1 | `asys` runs on HTB1 only from the root-owned `/opt/adminSys`, installed from `asys-dev-beta.cgs` | the install steps quoted; a group-writable folder of the path gives the refusal of AdditionalSpecs §5 | A |
| 2 | Nothing of DEV1's work is lost | the first `asys plan` on HTB1, quoted in full; each `-` or `~` line agreed by DEV1 in writing, or removed from the declaration before `apply`; HTAS answers the same request before and after: test 9's `CHECKS/mask_request.json` sent to the HTAS server, the GeoPackage's SHA-256 identical | A |
| 3 | HTB1 is administered | two `asys apply` runs, the second `0 to add, 0 to change`; `stat` of the three places of each twin; DEV2 logs in | A |
| 4 | The data plan holds on HTB1 | `docs/06` HTB1 column; `ls -l` and `getfacl` of each place match it; a USRX is refused a read of `/data/twin/<account>` | A |
| 5 | MOLO1 is administered | the same as rows 1 and 3, on Debian | B |
| 6 | Nothing private is published | `bin/sys check-public` clean on the committed tree at each gate | A, B |
| 7 | The specs no longer cite AsPackageFinal | CLAUDE.md (*adminSys*), `.localSpec/AGENT.md` (*Dev*), AdditionalSpecs §1 and audit.md row 2 cite this plan instead; the orchestrator writes them at Gate B | B |
| 8 | The UniversalKey place is genkey's | `asys plan` of the twin-host role makes `/home/<account>/.cgs/.ukey`, empty, `<account>:<account>`, `0700`, and no `/home/<account>/.ukey`; `pixi run test` and `pixi run lint-py` pass, the secret guard allowing that one string; on HTB1, `genkey where` as the twin's account finds the place | A |
| 9 | The secrets repository is unlocked by genkey | `docs/04-secrets-git-crypt.md`, the header of `.config/asys-dev-beta.cgs`, `docs/secrets-repository-template/README.md`, `as-dev.md` and CLAUDE.md say `genkey crypt-add` once, then `genkey crypt-unlock secrets` and `genkey crypt-lock`; the owner's machine shows `secrets` `unlocked` in `cgitsync status` after `genkey crypt-unlock`; `git-crypt unlock` with a key file stays only as the way back | A |
| 10 | `ssh` reaches a host with its login and port | as D6 decides; quoted with `ssh` to `$HTB1` or `htb1`, never the address | A |

## 4. The lanes

**GK comes first in wave A.** A1's first `apply` runs the twin-host role on HTB1, so the
UniversalKey place must be genkey's before it. GK and A1 both edit `TUTOS/Install-a-GATE.md` and the
header of `.config/asys-dev-beta.cgs`, so GK is merged before A1 starts.

**One run lane per wave, on purpose.** Each wave is a run on one real machine, followed by the
documents it corrects. The run and its documents both edit `TUTOS/Install-a-GATE.md` (the run
fixes a step that fails; the documents add *Ran on*), so they are one lane, in that order. The data
plan has its own file and is a lane of its own. **Nobody writes outside this tree**: what HTBS must
change in its `.cgs` is its dependency ticket `htbs-poc-on-htb1`. A code defect of `asys`
found on a host, such as a parity line AsPackageFinal listed, is written as a short ticket here and
fixed by its own plan.

| Wave | Lane | Waits for | Owns | Delivers |
|---|---|---|---|---|
| A | **GK** genkey alignment | sshKeyGen 1.1.0 (released), D6, D7 | `src/adminsys/roles/twin_host.py` (`HIDDEN_DIR`), `tests/test_role_twin_host.py`, `tests/guards/guardlib.py` (the one allowed string), AdditionalSpecs §8.6, §8.11 row 18, §8.13 and the twin-host example, `digest.md` (the guard line), `docs/04-secrets-git-crypt.md`, `docs/secrets-repository-template/README.md`, `as-dev.md` (the secrets mount), CLAUDE.md (*Layout*), and, before A1, `TUTOS/Install-a-GATE.md` and the header of `.config/asys-dev-beta.cgs`; `src/adminsys/hosts.py` only if D6 is (b) | rows 8 to 10 |
| A | **A1** HTB1 | G2, HostInventory, GK merged, D1, D2, D5 | the declaration of HTB1 (where D1 says), `TUTOS/Install-a-GATE.md`, the header of `.config/asys-dev-beta.cgs` (only if the run shows a wrong step) | rows 1 to 3, 6 |
| A | **DP** data plan | G2, D3, D4 | new `docs/06-data-on-a-host.md`, `docs/02-accounts-and-access.md` | §2, row 4 with A1's output |
| B | **B1** MOLO1 | Gate A | the declaration of MOLO1, `TUTOS/Install-a-GATE.md`, `docs/06-data-on-a-host.md` (its MOLO1 column) | rows 5, 6 |

**Interfaces shared.** One changes, frozen by the orchestrator before GK starts: the UniversalKey
place of AdditionalSpecs §8.6 and §8.13, from `/home/<account>/.ukey` to
`/home/<account>/.cgs/.ukey` (genkey's `~/.cgs/.ukey`). No host was applied with the old place, so
nothing migrates. If D6 is (b), the output of `asys hosts env` (AdditionalSpecs §8.15) changes too.
Otherwise A1 uses `asys` as HostLevels leaves it and the `$HTB1` and `$MOLO1` of HostInventory. DP reads A1's output for row 4: the lead hands it over, and DP edits no
file of A1.

**Gates.** *Gate GK*: rows 8 to 10 quoted, before A1 starts. Release proposed minor (the place
the twin-host role makes changes). *Gate A (G3)*: rows 1 to 4 and 6 quoted by the orchestrator.
Release proposed patch (documents and install header). The proof of concept may run in the final layout on HTB1.
*Gate B (G4)*: rows 5 to 7 quoted. Release proposed patch. This plan is archived and the roadmap
updated in the same change.

## 5. Decisions for the owner

Asked with `AskUserQuestion` before the first edit of the wave each one blocks.

- **D1 — Where a host's declaration lives** (AsPackage's D5, left open). It names a host and its
  twins. Options: (a) `secrets/hosts/<NAME>.toml` in the secrets repository (HostInventory), next to the
  inventory; (b) a private repository of declarations, mounted by `asys-dev-beta.cgs`; (c) only on
  the host, outside Git. *Recommendation: (a). One encrypted place for everything about the hosts,
  and no new repository before 2027.* **Blocks:** A1.
- **D2 — What becomes of `.config/asys.cgs`** (the server install, no agentic mount). Options:
  (a) kept and frozen, unused in step 1, revisited with GateLevels; (b) removed now, `-dev-` being
  the only install. *Recommendation: (a). Removing a published install is a step-2 decision.*
  **Blocks:** A1.
- **D3 — Where DVC keeps a twin's cache and remote on a host.** Options: (a) the cache under
  `/data/twin/<account>/.dvc-cache`, the remote as the twin already has it; (b) a cache shared by
  the twins of a host, under `/data/dvc-cache`; (c) as DEV1 set it on HTB1, written down unchanged.
  *Recommendation: (c) on HTB1 for step 0, then (a) on MOLO1. A shared cache crosses twins.*
  **Blocks:** DP.
- **D4 — Backup of `/var/twin/<account>`.** Options: (a) none in step 1, said in `docs/06`;
  (b) a nightly copy to an encrypted place D4 names. *Recommendation: (a) for the proof of concept,
  with the risk written down.* **Blocks:** DP.
- **D5 — The first `asys plan` on HTB1 proposes to change or remove something DEV1 set up.**
  Options: (a) stop, and either change the declaration or get DEV1's written agreement line by
  line; (b) apply what only touches groups and modes, ask for the rest. *Recommendation: (a).*
  **Blocks:** A1.

- **D6 — How `ssh` reaches a host with its login and port** (roadmap, open point 12). `$HTB1` and
  `$MOLO1` carry the address only, so `ssh $HTB1` uses the local login and port 22 and ignores the
  `login` and `port` of `hosts.toml`. Options: (a) genkey's `Host` blocks: `genkey create --server
  htb1 --hosts-file secrets/hosts.toml` on the admin's machine writes `Host htb1` with the address,
  port and login, `ssh htb1` is the documented way, and `$HTB1` stays the bare address for scripts;
  (b) `asys hosts env` exports `<login>@<address>`, and the port through a second variable.
  *Recommendation: (a). adminSys writes no `Host` block (AdditionalSpecs §8.15), genkey does, and
  nothing in `src/adminsys/` changes.* **Blocks:** GK.
- **D7 — The mode of `/home/<account>/.cgs`**, the parent of the UniversalKey place, when the
  twin-host role makes it. Options: (a) `0700`, `<account>:<account>`, like `.ukey`; (b) made with
  the account's default mode, only `.ukey` set to `0700`. *Recommendation: (b). `~/.cgs` also holds
  the Operating Spaces a person installs, and genkey itself only sets `.ukey` to `0700`.*
  **Blocks:** GK.

## 6. Out of scope

- The HTAS and HTBS installs themselves, cawaqs, cawaqsviz, the pipeline, the comparison of the
  `.bin`: step 0, in HTBS and cawaqsviz, through `DevTickets/dependencies/`.
- The laptops.
- Persons read from atCGS, signed ORX, the operator's `sudo -iu`, keys per level: GateLevels.
- Containers, quotas, a third host.
- Any change to `src/adminsys/` other than lane GK's (owner, 2026-12-15): a defect found goes to
  the plan that owns the code, or becomes a short ticket.
- Anything in sshKeyGen: genkey is used as released (1.2.0).
