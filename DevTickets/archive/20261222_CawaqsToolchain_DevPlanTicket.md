# CawaqsToolchain — a twin builds cawaqs from its own pixi environment, and MOLO1 gets the build role as the safety net of GD

*Created: 2026-12-18*

*Branch: HT-BETA*

*Revised: 2026-12-22 — rank 1-3, moved down one when HostEntry took 1-2 (owner).*

> **CLOSED 2026-12-22 by the owner's decision, without the run on MOLO1.** The work is merged (0.6.8); rows 3 and 4 were
> **never run on a host**, so there is no evidence and the "To run, not ran" blocks of `README.md` and `TUTOS/Install-a-GATE.md`
> stay as they are. The owner closed the ticket because the run was blocked by MOLO1's declaration (0.7.0 refuses `[[person]]`,
> see AccessProfiles), a matter apart from the build role. The `build` role is declared on MOLO1 (secrets commit `7fc5870`)
> and has not been applied; the safety net of GD is therefore **declared, not proved**. Whoever applies MOLO1 next
> runs `asys plan` and `asys apply` twice, then the five `--version` checks, and writes the result in `TUTOS/Install-a-GATE.md`.

> **Roadmap:** [TowardsHTBS](../Roadmap/TowardsHTBS_Roadmap.md), step 1, role DEV2, held by the
> owner (`asys`). Ranked 1-1, first in DEV2's order of work (re-ranked 2026-12-20 by the owner, from 1-7:
> it is ready, and Htb1Takeover, now 1-3, waits for DEV1's `SynthcaseMolo1Cgs`). It runs as soon as D1 and D2 are answered.
> It waits only for G4 (MOLO1 administered, reached 2026-12-16).

> **STOP — do not archive this ticket and do not update the roadmap until the owner has run these
> three steps on MOLO1 (rows 3 and 4; the work is merged as 0.6.8, but nothing has run on a host).**
> 1. **Declare — done 2026-12-20 by the owner.** `"build"` is in MOLO1's `roles` in the secrets
>    repository (commit `7fc5870`). On MOLO1, `cgitsync pull` of the `asys-TS` `.cgs` brings it; then
>    `asys plan`: only `+ package` or `= package` lines of the group `build` are expected. Quote it
>    in full.
> 2. **Apply twice.** `asys apply`, then `asys apply` again: the second ends `0 to add, 0 to change`.
> 3. **Check the tools.** As the twin's account `ht-synthcase-1`: `gcc --version`, `gfortran --version`,
>    `make --version`, `bison --version`, `flex --version` (D2 = a, no trial build).
>
> Only then: turn the "To run, not ran" blocks of `README.md` and `TUTOS/Install-a-GATE.md` into
> "Ran on" with the real outputs (`$MOLO1`, never an address), archive this plan, and do row 7 in the
> same change: the roadmap row turns `done` and the safety net's state is written beside the
> `HT-BETA_1-4_DEV2_SynthcaseCawaqsHtBeta` row (`build` declared on MOLO1 and HTB1, dropped from both
> after GD, D1 = a).

> **From** the short ticket
> [cawaqs-dependencies](../archive/.closedUserTicket/20261218_cawaqs-dependencies.md) (owner,
> 2026-12-18): adminSys did not install cawaqs's dependencies (gcc, gfortran, make, bison, flex).
> The owner suggested that cawaqs's README might be wrong to call them pixi dependencies, and
> proposed a `pixi run make-cawaqs` task with conda dependencies.

> **Owner answers — 2026-12-18**, asked while this plan was written:
> - **The twin's pixi provides the compilers.** A twin builds its compiled code from its own pixi
>   environment, with the conda-forge toolchain. A GATE needs only `base` (git, pixi). The `build`
>   role is for an install outside pixi.
> - **Safety net: yes, MOLO1 now.** `build` is added to MOLO1's declaration and applied, and
>   Htb1Takeover adds it to HTB1. D1 decides when it is dropped.
> - **cawaqs on its current line.** ht-synthcase-1 mounts cawaqs on `HT-BETA` (4.4.x), not on
>   `C365` (3.65). That is the dependency ticket `0-6 synthcase-cawaqs-ht-beta`.
> - **A README fix for cawaqs:** the dependency ticket `0-7 cawaqs-readme-toolchain`.
> - **Rank 1-7**, after Htb1Takeover (re-ranked 1-1 on 2026-12-20, owner: the order of work; 1-2 on 2026-12-22, when
>   AccessProfiles took 1-1).

## Abstract — read this first

**The one-line version.** The owner's diagnosis holds. The twin of stage 0a builds cawaqs with the
host's compilers, and adminSys never installed any on a GATE. The fix comes in three parts:
- **ht-synthcase-1 moves to cawaqs `HT-BETA`.** Its build then runs through cawaqs's own pixi
  environment (`0-6`).
- **cawaqs corrects a stale README line** (`0-7`).
- **adminSys writes the rule and applies the safety net (this plan).** The rule: a twin's
  toolchain comes from its pixi environment, never from the host. The safety net: the `build`
  role on MOLO1, so that GD does not depend on `0-6` landing in time.

**What this document is.** What was found (§1), the rule (§2), the acceptance (§3), the lanes (§4),
the decisions for the owner (§5) and what stays out (§6).

**Why it exists.** DEV1 is porting ht-synthcase-1 to MOLO1 now (`SynthcaseMolo1Cgs`), and MOLO1 has no compiler.
The demonstration of 2027-01-06 (GD) computes on HTB1 and serves from MOLO1. The twin must build
the same way on both hosts.

**Who it is for.** The owner as DEV2, who runs it and answers §5, and who also holds `0-6` and
`0-7` since 2026-12-18 (toolchain work moved from DEV1). DEV1, who is told before `0-6` reaches
ht-synthcase-1. The agents of the `implement CawaqsToolchain` run.

**What you need to do with it.** Pile 1, rank 1, ready. Answer D1 before wave 0 and D2 before
lane M. Transfer `0-6` and `0-7` (`transfer ticket`) when the owner chooses: nothing in this plan
waits for them, only D1's ending of the safety net.

```mermaid
graph TD
    ST["short ticket cawaqs-dependencies<br/>(closed 2026-12-18)"] --> P["this plan"]
    ST --> D6["0-6 synthcase-cawaqs-ht-beta<br/>ht-synthcase-1, DEV1"]
    ST --> D7["0-7 cawaqs-readme-toolchain<br/>cawaqs"]
    subgraph W0["Wave 0: the orchestrator freezes the rule"]
        S["AdditionalSpecs 8.13.2 and 8.13.5,<br/>digest.md"]
    end
    subgraph WA["Wave A"]
        M["M: MOLO1 declares build,<br/>plan, apply, apply again;<br/>Install-a-GATE, README"]
        T["T: test, the build group<br/>gives the five tools"]
    end
    P --> S
    S --> M
    S --> T
    M --> G["Gate: rows 1 to 7 quoted,<br/>release patch"]
    T --> G
    D6 -.->|"D1: the safety net ends<br/>when the twin builds by pixi"| G

    classDef gate fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class G gate;
```

---

## 1. What was found (2026-12-18)

The proposition was checked in each project's files before this plan was written.

| # | Fact | Where it was read |
|---|---|---|
| 1 | adminSys has the compilers as an opt-in group `build` (`gcc g++ gfortran flex bison make pkgconf patch diffutils` on Debian, `gcc gcc-c++ gcc-gfortran ...` on RHEL), applied by the `build` role or `bin/sys base --with build` | `os/<family>/packages.ini`, `src/adminsys/roles/build.py` |
| 2 | The GATE recipe applies `roles = ["base", "ssh-harden", "gate"]`. MOLO1 got that, so it has no compilers | `TUTOS/Install-a-GATE.md`, Molo1Takeover |
| 3 | On its `4X` / `HT-BETA` line, cawaqs's `pixi.toml` declares the toolchain as conda-forge dependencies (`gcc >=15`, `gfortran >=15`, `make`, `bison`, `flex` at `cawaqs-4.4.3`). Its `install` and `build` tasks use it: `make_Cawaqs_fromCGS.sh` calls `gcc` from `PATH`, which pixi puts first. HTBS builds that way (`pixi run -m <path> <task>`) | cawaqs `pixi.toml` at `cawaqs-4.4.3`; HTBS `pixi.toml` |
| 4 | So cawaqs's README is **right** that pixi supplies the toolchain. It is out of date on two details: it says conda-forge gcc 13 (the pin was lifted in 4.4.1, ModernGcc), and it names version 4.4.2 at 4.4.3 | cawaqs `README.md` at `cawaqs-4.4.3` |
| 5 | ht-synthcase-1 mounts cawaqs on `C365`, which is cawaqs 3.65: no `pixi.toml`, never merged into `HT-BETA`, with a README that asks for system compilers | ht-synthcase-1's `.config/ht-testcase-*.cgs`; `git log origin/HT-BETA..origin/C365` |
| 6 | Test 10's recipe calls `./make_Cawaqs_fromCGS.sh gcc` directly, outside pixi, through a wrapper `exec /usr/bin/gcc -fpermissive` (AlmaLinux's gcc 14 refuses some old C of 3.65) | ht-synthcase-1's `20261217_Report_PocHTB1.md` |
| 7 | The `[environment] tools = { gcc, gfortran, make, flex, bison, dvc }` of ht-synthcase-1's `.cgs` builds nothing. cgitsync only records in the State the versions it finds on `PATH` | ComplexGitSync `tree/tree_env.py`, `tree/environment_spec.py` |

**Conclusion.** The flaw is not in cawaqs's README: the twin does not use cawaqs's pixi path. The
owner's `make-cawaqs` task is right, and it belongs to the twin (`0-6`), which delegates to cawaqs's
own environment. No toolchain is declared twice. This also closes the roadmap's open point 4 (the
`-fpermissive` wrapper): it is not needed on cawaqs 4.4.x.

## 2. The rule (frozen in wave 0)

The wording is the orchestrator's. Its content is fixed by the owner's answers:

- **AdditionalSpecs §8.13.2** (the rule a twin's `.cgs` follows): a twin builds its compiled code
  in the pixi environment of the project that declares it. That is `pixi run -m <path> <task>` for
  a mounted project such as cawaqs, with the toolchain from conda-forge, never the host's compilers.
  A GATE's host therefore needs only what `base` installs (git, pixi).
- **AdditionalSpecs §8.13.5** (the roles): `build` is for a project installed outside pixi. Until
  D1's condition is met, it is also the safety net of MOLO1 and HTB1 (CawaqsToolchain,
  Htb1Takeover).
- **digest.md**: one line for the rule, citing §8.13.2.

No responsibility moves between the portable part and `os/<family>/`, so `CLASSIFICATION.md` does
not change.

## 3. Acceptance

The evidence is recorded in the CHANGELOG under *Ran on*, with the host named `$MOLO1` and by its
family, never by its address.

| # | Line | Evidence |
|---|---|---|
| 1 | The rule is in the spec | §8.13.2, §8.13.5 and digest.md, quoted (wave 0) |
| 2 | A GATE's documents say when `build` is needed | the `build` row of `TUTOS/Install-a-GATE.md`'s roles table; the GATE example still `base, ssh-harden, gate`; the `--with build` line of `README.md` says *only for a project built outside pixi* |
| 3 | MOLO1 declares `build`, and nothing else changes | `asys plan` quoted in full: only `+ package` or `= package` lines of the group `build`; `apply`, then `apply` again ending `0 to add, 0 to change` |
| 4 | The tools answer on MOLO1 | as D2 says (at least `gcc`, `gfortran`, `make`, `bison`, `flex --version` as the twin's account `ht-synthcase-1`) |
| 5 | The `build` group keeps what cawaqs needs | a test: on each family, the group `build` installs the commands gcc, gfortran, make, bison and flex; it fails if one is dropped |
| 6 | Nothing private is published | `bin/sys check-public` clean on the committed tree |
| 7 | The roadmap follows | at archiving: this row `done`; the safety net's state written beside `0-6`'s row |

## 4. The lanes

**Nobody writes outside this tree.** MOLO1's declaration sits in the secrets repository
(`secrets/hosts/MOLO1.toml`, Molo1Takeover's D1). The owner commits it there; adminSys tracks
nothing under `secrets/`. ht-synthcase-1 and cawaqs are reached only through `0-6` and `0-7`.

| Wave | Lane | Waits for | Owns | Delivers |
|---|---|---|---|---|
| 0 | the orchestrator | D1 | `.agent/.local/.localSpec/AdditionalSpecs.md` (§8.13.2, §8.13.5), `.agent/.local/.localSpec/digest.md` | row 1, frozen before wave A |
| A | **M** MOLO1 | wave 0, D2; the owner runs the root steps, as on MOLO1 (Htb1Takeover, *Proved on MOLO1*, steps 2 to 4) | MOLO1's declaration (in `secrets/`), `TUTOS/Install-a-GATE.md` (the roles table and its status block), `README.md` (the `--with build` line and the status) | rows 2 to 4 |
| A | **T** test | wave 0 | `tests/test_role_build.py` | row 5 |

**Interfaces shared.** Only the rule of §2, frozen in wave 0. Lane M cites it, and lane T tests the
contract it states. Neither lane touches `src/adminsys/`: a defect found there becomes a short ticket.

**Why M is one lane.** The run on MOLO1 and the documents it corrects both edit
`TUTOS/Install-a-GATE.md` (its status block says what ran), so they cannot be split.

**Gate.** Rows 1 to 7 quoted by the orchestrator. Release proposed: patch (docs, spec, one test, no
code). This plan is archived and the roadmap updated in the same change.

## 5. Decisions for the owner

Asked with `AskUserQuestion` before the first edit of the lane or wave each one blocks.

- **D1 — When the safety net ends.** `0-6` is done on both hosts when the twin builds through
  cawaqs's pixi on MOLO1 and on HTB1. Then:
  - (a) `build` is dropped from MOLO1's and HTB1's declarations. The packages stay installed,
    because `asys` removes nothing, and §8.13.5 says *until*;
  - (b) `build` stays declared as a standing fallback, and §8.13.5 says so.

  *Recommendation: (a) after GD, so that the hosts follow the rule of §2 and the State that cgitsync
  records names the pixi compiler, not the host's (see `0-6` point 3).* **Blocks:** wave 0 (the
  wording of §8.13.5).
- **D2 — The evidence of row 4.** Options:
  - (a) the `--version` of the five tools, as the twin's account;
  - (b) also a trial build of cawaqs `HT-BETA` on MOLO1 with the host's compilers, in a scratch
    folder of the owner's, removed after.

  *Recommendation: (a). Building the twin is DEV1's (`SynthcaseMolo1Cgs`, `0-6`). cawaqs 4.4.1 states that any
  gcc from 13 up compiles it, and Debian 13 ships gcc 14.* **Blocks:** lane M.

## 6. Out of scope

- The `make-cawaqs` task, the move of ht-synthcase-1 to cawaqs `HT-BETA`, and porting its inputs
  from 3.65: `0-6`, in ht-synthcase-1, held by DEV2 with DEV1 for the inputs.
- cawaqs's README: `0-7`.
- `build` on HTB1: Htb1Takeover adds it to HTB1's declaration (its D2, note of 2026-12-18).
- `autotools`: cawaqs does not need it.
- Any change to `src/adminsys/` or `os/<family>/packages.ini`: the group already holds the five
  tools.
