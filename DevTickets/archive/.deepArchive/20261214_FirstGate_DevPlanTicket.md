> **Dropped — 2026-12-14, owner's decision.** Superseded, never implemented. The roadmap TowardsHTBS was cut into three steps.
> Wave A becomes the plan HostTakeover (step 1): HTB1 (AlmaLinux) is already installed and runs
> HTAS, so it is taken over rather than installed, and MOLO1 (Debian) follows, without waiting for
> a container proof. Wave B (persons from atCGS, the operator's level, keys per level) moves to
> the plan GateLevels (step 2, 2027). Nothing of this plan was implemented.

# FirstGate — the first real GATE, administered by asys, hosting the HTBS twin

*Created: 2026-12-13*

*Branch: HT-BETA*

> **Roadmap:** [TowardsHTBS](../Roadmap/TowardsHTBS_Roadmap.md), role DEV1. Wave A waits for G3
> (AsPackageFinal archived); wave B for MachineLevels and sshKeyGen's HostLevelKeys.

## Abstract — read this first

**The one-line version.** Install one real server as a GATE, with `asys` from the root-owned
`/opt/adminSys`, and declare one TWIN on it: HydrologicalTwinBetaSeries. Wave A gives the twin
its account, its areas and its `.ukey` place, and shows that a second `asys apply` changes nothing.
Wave B adds the persons from atCGS's roles, and what the twin's operator gets on the machine
(atCGS's question of `sudo -iu`). Both are written in `docs/02`.

**What this document is.** The steps of atCGS's note Road to HTBS that adminSys owns (§1), the
acceptance (§2), the lanes and waves (§3), the decisions for the owner (§4), what stays out (§5).

**Why it exists.** The roadmap TowardsHTBS ends in a first HTBS release on a server adminSys
administers. adminSys has run on fakes, and after AsPackageFinal on containers, but never on a real
machine. atCGS's note puts this first: *Run a real GATE* (step 1) and *Settle the twin operator's
host level* (step 4), both *In: adminSys*.

**Who it is for.** The owner, who holds the server and answers §4, and the agents of the
`implement FirstGate` run.

**What you need to do with it.** Answer D1 and D2 before wave A, and D3 before wave B. Nothing is
run on the server before AsPackageFinal is archived.

```mermaid
graph TD
    G3["G3: AsPackageFinal archived<br/>asys proven on containers"] --> A
    subgraph WA["Wave A: step 1"]
        A["A1 run: bootstrap, /opt/adminSys,<br/>GATE file with the HTBS twin,<br/>asys apply twice"]
        A --> AD["A1 docs: Install-a-GATE,<br/>Ran on a real GATE"]
    end
    AD --> GA["Gate A: evidence quoted,<br/>check-public"]
    GA --> HT["HTBS: atcgs-gate<br/>(its own Operating Space)"]
    ML["MachineLevels archived<br/>HostLevelKeys archived"] --> B
    GA --> B
    subgraph WB["Wave B: step 4 and the persons"]
        B["B1 run: roles file, persons,<br/>operator level, level keys"]
        B --> BD["B1 docs: docs/02 states<br/>what a twin OPX gets"]
    end
    BD --> GB["Gate B: close"]

    classDef gate fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class G3,GA,GB gate;
```

---

## 1. What adminSys owns of the road to HTBS

| Step of atCGS's note | Here | Done when (from the note, in RolesClarification's words) |
|---|---|---|
| 1. Run a real GATE | wave A | on the AlmaLinux 10 server (D2), a second `asys apply` shows only `=` lines, and the HTBS twin account, its private area `/var/twin/<account>`, its public area `/data/twin/<account>` and its `.ukey` place exist |
| 4. The twin operator's host level | wave B | `docs/02-accounts-and-access.md` states what a twin's OPX gets on the GATE (MachineLevels D4), and the GATE shows it: the OPX of HTBS reaches HTBS's account and nothing else |

The other steps belong to atCGS, ComplexGitSync and HTBS. They are asked through
`DevTickets/dependencies/` and listed in the roadmap.

## 2. Acceptance

The evidence is recorded in the CHANGELOG entry under *Ran on*, with the server's family and
version. The server's name and address never appear there in clear.

| # | Line | Evidence | Wave |
|---|---|---|---|
| 1 | The server runs `asys` only from the root-owned `/opt/adminSys` | the steps of the header of `.config/asys.cgs`, then `bin/sys apply` as root; a folder of the path made group-writable gives the refusal of AsPackageFinal's row 7 | A |
| 2 | Step 1 of the note | the output of two `bin/sys apply <GATE file>` runs, the second with `0 to add, 0 to change`; `stat` of the four places of the HTBS twin | A |
| 3 | Nothing private is published | `bin/sys check-public` clean on the committed tree. The GATE declaration lives where D1 says, never in a public file | A, B |
| 4 | The persons come from atCGS | with a `--roles` file (or the command, MachineLevels D9): a person who is DEV on HTBS is DEVX on HTBS only, a USR is USRX, and ORX comes only from the signed declaration | B |
| 5 | Step 4 of the note | `docs/02` states the rule of MachineLevels D4, and on the GATE the OPX of HTBS reaches HTBS's account and is refused anything else as root | B |
| 6 | A key per (server, level) opens its level | with keys from sshKeyGen's HostLevelKeys, `ssh <server>-devx` lands in the account MachineLevels D6 gives that level, and nowhere else | B |

## 3. The lanes

**One lane per wave, on purpose.** Each wave is a run on one real machine followed by the documents
it corrects. The run and the documents both edit `TUTOS/Install-a-GATE.md` (the run fixes a step
that fails, the documents add *Ran on a real GATE*), so they are one lane, done in that order.
Nobody writes outside this tree: what HTBS or atCGS must do on the GATE is already asked in
`DevTickets/dependencies/`.

| Wave | Lane | Waits for | Owns | Delivers |
|---|---|---|---|---|
| A | **A1** first GATE | G3, D1, D2 | the GATE declaration (where D1 says), `TUTOS/Install-a-GATE.md`, `.config/asys.cgs` (its header, only if the run shows a wrong step) | §2 rows 1 to 3 |
| B | **B1** persons and operator | Gate A; MachineLevels and HostLevelKeys archived; D3 | the GATE declaration, `docs/02-accounts-and-access.md`, `TUTOS/Install-a-GATE.md` | §2 rows 3 to 6 |

**Interfaces shared.** None inside this plan. It uses, unchanged: `asys` as AsPackageFinal and
MachineLevels leave it, the GATE TOML of MachineLevels, the `roles show` JSON of atCGS 2.1.0, and
the key names of HostLevelKeys. A defect found in them is a defect of their plan, sent back to it,
or a dependency ticket when it is another project's.

**Gates.** *Gate A*: rows 1 to 3 quoted by the orchestrator; release proposed patch (documents and
install header). The HTBS run of `atcgs-gate` may start on the GATE. *Gate B*: rows 3 to 6
quoted; release proposed patch; this plan archived and the roadmap updated in the same change.

## 4. Decisions for the owner

Asked with `AskUserQuestion` before the first edit of the wave each one blocks.

- **D1 — Where the GATE declaration lives** (AsPackage's D5, left open). It names a server and its
  twins. Options: (a) a private repository of GATEs, mounted in this tree by
  `.config/asys-dev-beta.cgs` and cloned by `.config/asys.cgs` on the GATE; (b) `secrets/gates/`
  of adminSys, under git-crypt; (c) only on the GATE, outside git. *Recommendation: (a), as
  AsPackage proposed. It is read-only on the GATE.* **Blocks:** A1.
- **D2 — Which server.** Options: (a) the AlmaLinux 10 server the RHEL layer was written from, as
  atCGS's note says; (b) a new provider machine, installed for this. *Recommendation: (a). Say
  when it may be changed.* **Blocks:** A1.
- **D3 — Who is admitted at first.** Options: (a) the owner only, at every level, until the
  goal's check; (b) the owner plus named persons (their logins and atCGS UIDs given then).
  atCGS's note warns that a DEVX's `.memory` key opens every twin's memory branch.
  *Recommendation: (a). The risk is accepted for a team of one, and the roadmap keeps it open.*
  **Blocks:** B1.

## 5. Out of scope

- Installing HTBS itself, `OPX init`, cawaqs, the resimulation: HTBS's and atCGS's, asked through
  `DevTickets/dependencies/`.
- A second GATE, Debian on a real machine, quotas.
- Any change to `src/adminsys/`. A code defect found on the server goes back to the plan that
  owns the code, or becomes a short ticket.
