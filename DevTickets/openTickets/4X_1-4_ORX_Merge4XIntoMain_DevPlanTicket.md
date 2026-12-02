# Merge4XIntoMain — the owner merges `4X` into `main` with `cgitsync`, across the whole tree, and releases it

*Created: 2026-12-02*

*Branch: 4X*

> **From the owner, 2026-12-02** (short ticket
> [merge-4XintoMain](../archive/.closedUserTicket/20261202_merge-4XintoMain.md), answers through
> `AskUserQuestion`): the owner runs `cgitsync merge` by hand, to test it on the most complicated Operating Space
> there is, and resolves the root's conflicts during it with DEV1's guide. This is ORX's ticket, the last of the
> [Merge4XIntoMain roadmap](../Roadmap/Merge4XIntoMain_Roadmap.md). It is the owner's merge, the one way `main` is
> reached from `4X` (DevTickets README §2).

> **Ticket update — 2026-12-02, ORX.** CaWaQS's `main` line is the GitTree's: in each library and in `scripts` the
> merge goes into the `cawaqs_main` branch, which MainMergeReadiness opens at the tip of their own `main`. Each library's
> own `main` then follows `cawaqs_main` (the owner's convention, MainMergeReadiness §2), in the new step M5b. CgsPinForMain
> is dropped: `cgitsync` 8.18.1 already plans this merge. The gates are renumbered: G2 is MainMergeReadiness, G3 is
> MergeRehearsal. M1, M2, M3, M5b, OD4 and the acceptance are changed. §2 is unchanged.

> **Update — 2026-12-02, owner, later the same day:** a library's line for CaWaQS's `main` is `cawaqs_main`
> (`<project>_<branch>` with no exception for `main`, ComplexGitSync's StrictDerivedBranch, 9.0.0). This ticket's
> mentions of that line now read `cawaqs_main`. The merge now needs cgitsync 9.x, not 8.18.1 as said above: the
> `cgs` pin moves in MainMergeReadiness MR0, before gate G2.

## Abstract — read this first

**The one-line version.** Once `libprint` is reconciled (G1), `cawaqs_main` is opened in every library and the scripts
build on it (G2), and the rehearsal has built the merged tree (G3), the owner runs
`pixi run cgitsync merge 4X --into main --resolve --all-conflicts`, resolves the root with §2, releases `main`,
brings each library's `main` level with its `cawaqs_main`, and brings `4X` back level with `main`.

**What this document is.** The steps of the merge (§1), the resolution guide for the root (§2), the acceptance
(§3), and the decisions only the owner can make (§4).

**Why it exists.** `main` moved without `4X` (cawaqs 4.1.0 and 4.1.1). Both lines now claim versions the other
also used, and both made the same "SemVer in C" change their own way. The merge has to pick one line of versions
and one `libprint`, and the rest of the tree must agree with that choice.

**Who it is for.** The owner, as ORX. DEV1 reads §2 for the rehearsal.

**What you need to do with it.** Wait for G3, answer §4, then follow §1.

```mermaid
graph LR
    G2["G2: cawaqs opened<br/>everywhere"] --> M1["M1-M2: check the lines,<br/>dry run"]
    G3["G3: rehearsal<br/>built and ran"] --> M1
    M1 --> M3["M3: cgitsync merge 4X<br/>--into main --resolve"]
    M3 --> M4["M4-M5: gates,<br/>release on main"]
    M4 --> M5b["M5b: each library's main<br/>follows cawaqs"]
    M5b --> M6["M6: 4X follows main"]
    M6 --> G4["G4: roadmap archived"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class M3 here;
```

---

## 1. Steps

- **M0. Start clean.** `pixi run cgitsync status` from the cawaqs root: `errors=0`, nothing dirty, nothing
  ahead or behind. If `origin/main` or `4X` moved in any repository since MergeRehearsal's report, ask for the
  rehearsal again (roadmap §7, rule 3).
- **M1. The `main` line exists in every repository.** MainMergeReadiness opened it: the root holds a local `main`,
  and the 17 libraries and `scripts` hold `cawaqs_main`, pushed. If one is missing, `pixi run cgitsync branch create main`
  opens it, from `4X`.
- **M2. Dry run.** `pixi run cgitsync merge 4X --into main --no-ff --dry-run` (OD3). The plan reads
  `cawaqs_main <- cawaqs_4X` for each library and `scripts`, and `main <- 4X` for the root, and no private repository.
- **M3. Merge.** `pixi run cgitsync merge 4X --into main --no-ff --resolve --all-conflicts`. Expected, from
  MergeRehearsal: nothing to merge in 16 libraries, `libprint` and `scripts` merged without conflict, the root
  stopping in the merge tool on the five files of §2.
- **M4. Gates on `main`.** `pixi run build` with every library on `main`, the regression cases (`cawaqs-dev.md`,
  step 1), `pixi run check-version`.
- **M5. Release.** `pixi run -e agentic bump-version <level>` at the level of OD1, then one commit message for
  every repository the merge touched, then `pixi run cgitsync push`.
- **M5b. Each library's `main` follows `cawaqs_main`.** The owner's convention (MainMergeReadiness §2, and its MD2): in
  each library and in `scripts`, `main` is brought level with the `cawaqs_main` just released, fast-forward only. A
  library whose `main` moved since MR1 first merges that `main` into `cawaqs_main`, then this step is redone.
- **M6. `4X` follows `main`.** As OD2 says.
- **M7. Report what `cgitsync` did.** Every refusal, wrong plan or surprise of M1 to M6 becomes a request in
  `dependency/CGS/`, for ComplexGitSync's own tickets.
- **M8. Close.** Archive this ticket, then stamp and archive the roadmap with its deep copy (TICKETLIFECYCLE §8).

## 2. The root's resolution guide

From the trial merge of 2026-12-02, base `943eeac`, `main` at `5d4e7d5`, `4X` at `a1d01db`. MergeRehearsal
checks it. Where it finds the guide wrong, ORX corrects this section at G2.

| File | Hunks | Take | Why |
|---|---|---|---|
| `src/param_caw.h` | 1: `NVERSION_CAW` | `4X`'s line | `.dev` Versioning, *A branch that predates this*: keep 4X's version line, then bump by what the merge brings (M5) |
| `src/Makefile` | 1: `V_CAW` | `4X`'s, unquoted | Same rule. `main`'s `SOURCESLIB` (`FP_manage_elecatch_coupled.c`) merges by itself and stays |
| `src/input.y` | 3: re-indentation, *Picard* | `main`'s side, all three | Both sides already print `NVERSION_CAW` with `%s`. `main` adds the indentation and the spelling fix |
| `CITATION.cff` | the whole file | `main`'s content, with `4X`'s LF line endings | `4X` changed only the line endings and the version. `main` capitalised the family names. `bump-version` then writes the version and date |
| `README.md` | 4 | Hunk 1: `4X`'s *Current_version* badge, `main`'s *Documentation* and *Wiki* badges. Hunk 2: `main`'s documentation link. Hunks 3 and 4: `4X`'s (`cawaqs<SemVer>`) | `bump-version` rewrites the version badge, never the documentation (D7). The PDF on `main` is `CaWaQS_4_1_1_0_Documentation.pdf` |

Everything else merges by itself: `pixi.toml`, `pixi.lock`, `install.sh`, `.config/` and the install scripts from
`4X`, and the renamed sources and the PDF from `main`.

## 3. Acceptance

- The root's `main`, and each library's and `scripts`' `cawaqs_main`, contain their `4X` line, and are pushed.
- Each library's and `scripts`' own `main` is at its `cawaqs_main` (M5b), and pushed.
- M4 passes on `main`. `check-version` passes at the version of OD1.
- `pixi run cgitsync status` shows `errors=0`, with the tree back on `4X` after M6.
- M7's findings are filed. The roadmap is archived.

## 4. Decisions for the owner

- **OD1. The version after the merge.** `main` brings new features (`STORAGE_CONFINED`, binary source inputs)
  and removes the command-file keyword `SPECIFIC_YIELD_FACTOR`, now `S_FACTOR`, so a command file that uses it
  no longer parses. Recommended: **5.0.0**, which is what regular SemVer gives for a removed keyword (Versioning
  §The scheme). The other choice is 4.4.0, as `main` itself called its change a minor (4.1.0), which is an
  exception for that release only.
- **OD2. How `4X` comes back level with `main`.** Recommended: `pixi run cgitsync merge main --into 4X --ff-only`,
  which also tests the reverse derivation, so that the next `4X` work starts from the merged tree. The other
  choice is to leave `4X` where it is.
- **OD3. A merge commit everywhere.** Recommended: `--no-ff`, so that each repository's `main` shows where `4X`
  came in. The other choice is to let `libprint` and `scripts` fast-forward.
- **OD4. `scripts` 1.0.0 on `main`.** The merge moves `scripts`' `cawaqs_main` to 1.0.0, and M5b its `main`, whose `-p` and `-b` options
  break its older calls (cawaqs 4.3.0). Other programs that install from `scripts`' `main`
  (`list_all_prosepa.dat`, `install_all_prosepa.sh`) get it too. Recommended: take it, and tell the maintainers of
  those programs. The other choice is to keep `scripts` out of this merge, which `cgitsync` cannot do in one
  command.
