# MainMergeReadiness — before the merge, every build takes a library's own `main` as CaWaQS's `main` line, as `cgitsync` 9 does

*Created: 2026-12-02*

*Branch: 4X*

> **From the owner, ORX, 2026-12-02:** *"cawaqs project historically compiling cawaqs with makeCaWaQS.sh is not
> compatible anymore with makeCaWaqs_frombranch. [...] This shift creates the merging difficulty. Before merging
> cawaqs, makeCaWaQS must behave like a GitTree."* This is DEV1's first open ticket on the
> [Merge4XIntoMain roadmap](../Roadmap/Merge4XIntoMain_Roadmap.md). It replaces CgsPinForMain, dropped the same day.
> MergeRehearsal waits for it, so that the practice merge runs on the tree the owner will merge.

> **The rule, as the owner settled it later that day, after a discussion with collaborators.** A library's `main` is
> shared and never prefixed: *"libprint main est partagée entre cawaqs main et prose-pa main. On ne veut pas
> cawaqs_main et prose-pa_main, seulement main."* Two intermediate versions of this ticket opened a `cawaqs` branch,
> then a `cawaqs_main` branch, in every library, and kept each library's `main` in sync with it. Both are withdrawn,
> and no such branch was ever created. ComplexGitSync carries the rule in SharedMainBranch (9.0.0), and the one-line
> refusal of `merge --into` in MergeIntoOpenLine. So the historic `make_Cawaqs.sh` was right, and the GitTree and
> `make_Cawaqs_from_branches.sh` now come to it.

## Abstract — read this first

**The one-line version.** Make `make_Cawaqs_from_branches.sh -b main` build every library on its own `main`, as
`make_Cawaqs.sh` already does and as `cgitsync` 9 does. Then move the `cgs` pin to that `cgitsync`, and check the dry
run of the merge.

**What this document is.** Why the merge is blocked (§1), the rule (§2), the steps (§3), the acceptance (§4) and the
decisions left to the owner (§5).

**Why it exists.** Three ways of building CaWaQS name three different library branches for CaWaQS's `main`. They must
agree before the owner merges `4X` into `main`.

**Who it is for.** DEV1, who implements it, and ORX, who answers §5 and reads the result at gate G2.

**What you need to do with it.** Answer §5. MR1 to MR3 can start now. MR0 and MR4 wait for ComplexGitSync's release
of SharedMainBranch and MergeIntoOpenLine.

```mermaid
graph LR
    X["ComplexGitSync 9.x:<br/>SharedMainBranch,<br/>MergeIntoOpenLine (external)"] --> MR0["MR0 cgs pin<br/>on that release"]
    T["MainMergeReadiness (DEV1)<br/>YOU ARE HERE"] --> MR1["MR1 scripts: -b main<br/>gives main"]
    MR1 --> MR2["MR2 make_Cawaqs.sh and<br/>from_branches agree"]
    MR2 --> MR3["MR3 the rule written down"]
    MR0 --> MR4["MR4 dry run, gates, release"]
    MR3 --> MR4
    MR4 -->|"G2"| R["MergeRehearsal, then<br/>Merge4XIntoMain"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class T here;
```

---

## 1. Why the merge is blocked

| How CaWaQS is built | A library's branch for CaWaQS's `main` | For the line `4X` |
|---|---|---|
| `src/make_Cawaqs.sh`, the historic installer | the library's own `main`: no `-p` or `-b` reaches `clean_install_2.sh`, so `parse_project_branch.sh` falls back to `main`. **Right.** | — |
| `src/make_Cawaqs_from_branches.sh -p cawaqs -b <B>` (scripts 1.0.0) | `cawaqs_main`, then `main` if absent. **Wrong** | `cawaqs_4X` |
| the GitTree: `cgitsync`, and `make_Cawaqs_fromCGS.sh`, which builds what it checked out | `cawaqs` up to 8.18.1, **wrong**. The library's own `main` from 9.0.0 (SharedMainBranch), **right** | `cawaqs_4X` |

`cgitsync merge 4X --into main` (8.18.1) refuses every library, because their target `cawaqs` exists nowhere. It
also refuses the root, which has `main` only on its remote. After SharedMainBranch the libraries' target is their
own `main`. After MergeIntoOpenLine the refusal names `cgitsync branch create main`, which creates the local `main`
from `origin/main` in the root and in every library.

## 2. The rule (owner, 2026-12-02)

- **A library's `main` is shared and never prefixed.** CaWaQS's `main` uses each library's `main`, which other
  projects use too (`libprint`'s `main` is also prose-pa's). There is no `cawaqs_main`.
- **Every other line of CaWaQS is `cawaqs_<B>`** in the libraries and `scripts`: `cawaqs_4X` for `4X`.
- **A `default_branch` declared on a library's entry** is the line it follows: `main` stays `main`, and any other
  name `D` gives `cawaqs_D`. CaWaQS's `.cgs` files declare none today.
- The private mounts (`.dev`, `.localSpec`, `.claude`, `.omniscience`) and the memory keep their branches.

## 3. Steps

- **MR0. Move the `cgs` pin** to the ComplexGitSync `HT-BETA` release that carries SharedMainBranch and
  MergeIntoOpenLine: `pixi update -e cgs complexgitsync`. `pixi run cgitsync --version` prints 9.x. This waits for
  that release.
- **MR1. `-b main` gives `main` in the scripts.** In `scripts` (on `cawaqs_4X`), `parse_project_branch.sh` derives
  `DEP_BRANCH = main` when the branch is `main`, with or without `-p`, and `P_B` for `-p P -b B` otherwise. The
  fallback to `main` stays, and is reported. `scripts` is released at its own version.
- **MR2. The two installers agree.** `make_Cawaqs.sh` keeps building on each library's `main`. Check that
  `make_Cawaqs_from_branches.sh -p cawaqs -b main` checks out the same branches, and that `-b 4X` is unchanged
  (`cawaqs_4X`). If `make_Cawaqs.sh` can call the same path (`-p cawaqs -b main`) without changing its arguments, one
  code path is better than two (MD2).
- **MR3. Write the rule down**: in `.localSpec/AdditionalSpecs.md` (libraries and build rules), in `scripts`'
  README, and in the public documentation where the installers are described.
- **MR4. Dry run, gates and release.** On the 9.x pin, from the cawaqs root on `4X`, run
  `pixi run cgitsync merge 4X --into main --dry-run`. If it refuses because `main` is only on the remotes, run the
  command it names (`cgitsync branch create main`, which moves no `main`), then run the dry run again. Then
  `pixi run build`, `pixi run check-version`, and `pixi run cgitsync status` with `errors=0`. The orchestrator
  decides the version level.

## 4. Acceptance

- `pixi.lock` pins a ComplexGitSync 9.x release from `HT-BETA`.
- `make_Cawaqs.sh` and `make_Cawaqs_from_branches.sh -p cawaqs -b main` both log every library on branch `main`,
  and build. `-p cawaqs -b 4X` logs `cawaqs_4X`, as before.
- `pixi run cgitsync merge 4X --into main --dry-run` plans `main <- cawaqs_4X` for the 17 libraries and `scripts`,
  and `main <- 4X` for the root, and refuses nothing. Its plan is copied into the history ticket.
- No library holds a `cawaqs` or `cawaqs_main` branch.
- The roadmap is updated in the change that archives this ticket: its node `done`, G2 dated, MergeRehearsal
  `ready`.

## 5. Decisions for the owner

- **MD1. Do the private mounts open their `main` line in MR4?** `cgitsync branch create main` acts on the whole
  tree except the private/distant mounts. So `.dev`, `.localSpec`, `.claude` and `.omniscience` would get `cawaqs`,
  their unchanged private/local rule, and the memory `ComplexGitSync_cawaqs`. Recommended: yes, published with
  `pixi run cgitsync push --private`. The other choice is `--private` left out and those branches made later.
- **MD2. One installer path or two.** Recommended: `make_Cawaqs.sh` without `-b` calls the same path as
  `make_Cawaqs_from_branches.sh -p cawaqs -b main`, so they cannot drift apart again. The other choice is to leave
  `make_Cawaqs.sh` as it is, since it is already right.
- **MD3. Does the fallback to a library's `main` stay in the scripts?** Recommended: yes, reported, for a line like
  `cawaqs_<B>` that a library does not have yet. The other choice is to refuse.

---

## 6. Result — archived 2026-12-02, gate G2 reached

*Implemented 2026-12-02 as cawaqs 4.3.4, `scripts` 1.0.1. Owner answers: MD1 no (private mounts skipped), MD2 one path, MD3 fallback stays, reported.*

- **MR0.** `pixi update -e cgs complexgitsync`: 8.18.1 to 9.0.1. `cgitsync --version` prints 9.0.1.
- **MR1.** `parse_project_branch.sh`: `-b main` gives `main`, with or without `-p`; `-p cawaqs -b 4X` gives `cawaqs_4X`.
- **MR2.** `make_Cawaqs_from_branches.sh` follows the same rule and takes `--no-root-checkout`. `make_Cawaqs.sh all` and `PATH` run `-p cawaqs -b main`; `update` stays the former script.
- **MR3.** The rule is in the root README, `scripts` README and `AdditionalSpecs.md`.
- **MR4.** Local `main` created with `git branch main origin/main` in the root, `scripts` and the 17 libraries (not the private mounts, MD1). Dry run of `cgitsync merge 4X --into main` on 9.0.1: `scripts` and `libprint` fast-forward, the 16 other libraries already have `main`, the root `main <- 4X` refuses on `CITATION.cff`, `README.md`, `src/Makefile`, `src/input.y`, `src/param_caw.h` (the guide of Merge4XIntoMain section 2). No library holds `cawaqs` or `cawaqs_main`.
- **Gates.** `pixi run build` exit 0; `-p cawaqs -b 4X` install and build exit 0, 21 lines on `cawaqs_4X`; `check-version` 4.3.4 ok; `cgitsync status` `errors=0`.
- **Known limit, reported.** Until `scripts`' `main` holds 1.0.1 (the owner's merge), `-b main` and `make_Cawaqs.sh all` stop with the message that this scripts branch is older than 1.0.0. The merge brings `scripts` first in the plan. MergeRehearsal checks it on the merged tree.
