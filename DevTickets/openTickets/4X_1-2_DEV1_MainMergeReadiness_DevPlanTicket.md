# MainMergeReadiness — before the merge, `cawaqs_main` is every library's reference for CaWaQS's `main`, in the GitTree and in the build scripts

*Created: 2026-12-02*

*Branch: 4X*

> **From the owner, ORX, 2026-12-02:** *"cawaqs project historically compiling cawaqs with makeCaWaQS.sh is not
> compatible anymore with makeCaWaqs_frombranch. Indeed makeCaWaqs doesn't consider cawaqs as being the main
> branch of every library but main. This shift creates the merging difficulty. Before merging cawaqs, makeCaWaQS
> must behave like a GitTree, which means for every library main is no reference anymore but the reference branch
> for a project is project-name. We can say by convention that every project that has cawaqs maintains main sync
> to cawaqs. The cawaqs branch must be created everywhere first."* This is DEV1's first open ticket on the
> [Merge4XIntoMain roadmap](../Roadmap/Merge4XIntoMain_Roadmap.md). It replaces CgsPinForMain, dropped the same day.
> MergeRehearsal waits for it, so that the practice merge runs on the tree the owner will merge.

> **Ticket update — 2026-12-02, owner, later the same day:** *"the management of main as special makes no sense
> because some dev may call it Master, or Main or other things. So the rule is strictly project-name_branch for
> dependencies. No exception."* A library's line for CaWaQS's `main` is therefore **`cawaqs_main`**, not `cawaqs`.
> ComplexGitSync makes that change in its ticket StrictDerivedBranch, a MAJOR release (9.0.0). Until then `cgitsync`
> derives `cawaqs`, so the steps that use `cgitsync` (MR0, MR1) wait for that release, and the convention reads
> `cawaqs_main`. The scripts already compute `cawaqs_main`, so MR2 only checks them. The private mounts keep
> `cawaqs` on `main`: the strict rule covers the shared dependencies only.

## Abstract — read this first

**The one-line version.** Once ComplexGitSync 9.0.0 is out, open a `cawaqs_main` branch in every library and in
`scripts`, at the tip of their own `main`. Make `make_Cawaqs.sh` build on it, as `make_Cawaqs_from_branches.sh` and
`cgitsync` then do. From then on, keep each library's `main` in sync with its `cawaqs_main`.

**What this document is.** Why the merge is blocked (§1), the convention the owner set (§2), the steps (§3), the
acceptance (§4) and the decisions left to the owner (§5).

**Why it exists.** Three ways of building CaWaQS name three different library branches for CaWaQS's `main`. The
`main` released by other contributors (cawaqs 4.1.0 and 4.1.1) was built against the libraries' own `main`. So
`cgitsync merge 4X --into main` has no library line to merge into, and refuses.

**Who it is for.** DEV1, who implements it, and ORX, who answers §5 and reads the result at gate G2.

**What you need to do with it.** Answer §5. MR2 to MR4 can start now. MR0 and MR1 wait for ComplexGitSync's
StrictDerivedBranch release. Then MR5.

```mermaid
graph LR
    X["ComplexGitSync 9.0.0:<br/>StrictDerivedBranch (external)"] --> MR0["MR0 cgs pin<br/>on that release"]
    MR0 --> MR1["MR1 cgitsync branch create main:<br/>cawaqs_main in every library and scripts"]
    T["MainMergeReadiness (DEV1)<br/>YOU ARE HERE"] --> MR2["MR2 scripts: -p P -b main<br/>gives P_main (check)"]
    MR2 --> MR3["MR3 make_Cawaqs.sh builds<br/>the libraries on cawaqs_main"]
    MR3 --> MR4["MR4 the convention written:<br/>main follows cawaqs_main"]
    MR1 --> MR5["MR5 dry run, gates, release"]
    MR4 --> MR5
    MR5 -->|"G2"| R["MergeRehearsal, then<br/>Merge4XIntoMain"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class T here;
```

---

## 1. Why the merge is blocked

| How CaWaQS is built | A library's branch for CaWaQS's `main` | For the line `4X` |
|---|---|---|
| `src/make_Cawaqs.sh`, the historic installer | the library's own `main`: no `-p` or `-b` reaches `clean_install_2.sh`, so `parse_project_branch.sh` falls back to `main` | — |
| `src/make_Cawaqs_from_branches.sh -p cawaqs -b <B>` (scripts 1.0.0) | `cawaqs_main`, then `main` if absent | `cawaqs_4X` |
| the GitTree: `cgitsync`, and `make_Cawaqs_fromCGS.sh`, which builds what it checked out | `cawaqs` up to 8.18.1; **`cawaqs_main` from 9.0.0** (StrictDerivedBranch) | `cawaqs_4X` |

The three agree on `4X` and disagree on `main`. CaWaQS moved from the first row to the others when it adopted
`cgitsync` (LibsOnCawaqs4X, 2026-11-24), but only for `4X`: nobody ever opened the `main` line. On 2026-12-02,
ComplexGitSync checked a throwaway tree of the same shape. `merge 4X --into main` refuses while the library line is
missing. Once `cgitsync branch create main` has opened it, the merge plans and runs. The owner then made the line's
name strict, so the second and third rows agree after 9.0.0.

## 2. The convention (owner, 2026-12-02)

- **A library's reference branch for a project is `<project>_<branch>`, with no exception:** `cawaqs_main` for
  CaWaQS's `main`, `cawaqs_<B>` for CaWaQS's line `<B>`. A library's own `main` is no longer a reference for CaWaQS,
  in any build.
- **Every library that has a `cawaqs_main` branch keeps its `main` in sync with `cawaqs_main`:** `main` follows
  `cawaqs_main`. A program that still installs from a library's `main` (`list_all_prosepa.dat`,
  `install_all_prosepa.sh`, the CRIVE lists) then gets what CaWaQS released.

## 3. Steps

- **MR0. Move the `cgs` pin** to the ComplexGitSync `HT-BETA` release that carries StrictDerivedBranch:
  `pixi update -e cgs complexgitsync`. `pixi run cgitsync --version` prints 9.x. This waits for that release.
- **MR1. Open `cawaqs_main` everywhere.** From the cawaqs root, on `4X`, clean:
  `pixi run cgitsync branch create main`. Each of the 17 libraries and `scripts` gets `cawaqs_main` at the tip of its
  own `main` (cgitsync reports each one), and the root gets its local `main` from `origin/main`. Then
  `pixi run cgitsync push` publishes them. Check in each library that `cawaqs_main` and `origin/main` are the same
  commit. The private mounts follow §5 MD1. Nothing is checked out: the tree stays on `4X`.
- **MR2. The scripts already follow the rule. Check them.** `scripts`' `parse_project_branch.sh` gives
  `-p P -b B` → `P_B` for every `B`, `main` included. Confirm that `make_Cawaqs_from_branches.sh -p cawaqs -b main`
  asks for `cawaqs_main` in every library. The fallback to `main` stays, and is reported, for a library not opened
  yet (MD3). No change is expected to `scripts`.
- **MR3. `make_Cawaqs.sh` builds like a GitTree.** With no `-b`, it builds CaWaQS's `main` line: it clones `scripts`
  on `cawaqs_main` and passes `-p cawaqs -b main` to `clean_install_2.sh`, so every library is on `cawaqs_main`. Its
  arguments (`all`, a path, `update`) are unchanged. `make_Cawaqs_from_branches.sh -p cawaqs -b main` then gives the
  same checkouts, and `-b 4X` is unchanged.
- **MR4. Write the convention down**: in `.localSpec/AdditionalSpecs.md` (libraries and build rules), in `scripts`'
  README, and in the public documentation where `make_Cawaqs.sh` is described. Say who syncs `main` to
  `cawaqs_main`, and when (MD2).
- **MR5. Dry run, gates and release.** `pixi run cgitsync merge 4X --into main --dry-run`, then `pixi run build`,
  `pixi run check-version`, and `pixi run cgitsync status` with `errors=0`. The orchestrator decides the version
  level.

## 4. Acceptance

- `pixi.lock` pins a ComplexGitSync 9.x release from `HT-BETA`.
- `cawaqs_main` exists on the remote of the 17 libraries and `scripts`, at their `main`'s tip of MR1's day.
- In a clean install path, `make_Cawaqs.sh` logs every library on branch `cawaqs_main`, and builds.
  `make_Cawaqs_from_branches.sh -p cawaqs -b main` checks out the same branches, and `-p cawaqs -b 4X` is unchanged.
- `pixi run cgitsync merge 4X --into main --dry-run` plans `cawaqs_main <- cawaqs_4X` for the 17 libraries and
  `scripts`, and `main <- 4X` for the root, and refuses nothing. Its plan is copied into the history ticket.
- The roadmap is updated in the change that archives this ticket: its node `done`, G2 dated, MergeRehearsal
  `ready`.

## 5. Decisions for the owner

- **MD1. Do the private mounts open their `main` line too?** `cgitsync branch create main` acts on the whole tree
  except the private/distant mounts. `.dev`, `.localSpec`, `.claude` and `.omniscience` would get `cawaqs` (the
  private/local rule, unchanged by StrictDerivedBranch), and the memory `ComplexGitSync_cawaqs`. Recommended: yes,
  published with `pixi run cgitsync push --private`. The other choice is to open only the root, the libraries and
  `scripts`.
- **MD2. Who keeps a library's `main` in sync with `cawaqs_main`, and how.** Recommended: whoever releases on
  CaWaQS's `main`, right after the release: `git push origin cawaqs_main:main` in each library the release touched,
  fast-forward only. A library whose `main` moved on its own first merges that `main` into `cawaqs_main`. The other
  choice is a `scripts` command that does this for every library of the tree.
- **MD3. Does the fallback to a library's `main` stay in the scripts?** Recommended: yes, reported, for a library
  that no CaWaQS line has opened yet. The other choice is to refuse, which would break installs from an older tree.
