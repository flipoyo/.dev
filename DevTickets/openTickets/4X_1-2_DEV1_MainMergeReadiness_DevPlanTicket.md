# MainMergeReadiness — before the merge, `cawaqs` is every library's reference for CaWaQS's `main`, in the GitTree and in the build scripts

*Created: 2026-12-02*

*Branch: 4X*

> **From the owner, ORX, 2026-12-02:** *"cawaqs project historically compiling cawaqs with makeCaWaQS.sh is not
> compatible anymore with makeCaWaqs_frombranch. Indeed makeCaWaqs doesn't consider cawaqs as being the main
> branch of every library but main. This shift creates the merging difficulty. Before merging cawaqs, makeCaWaQS
> must behave like a GitTree, which means for every library main is no reference anymore but the reference branch
> for a project is project-name. We can say by convention that every project that has cawaqs maintains main sync
> to cawaqs. The cawaqs branch must be created everywhere first."* This is DEV1's first open ticket on the
> [Merge4XIntoMain roadmap](../Roadmap/Merge4XIntoMain_Roadmap.md). It replaces CgsPinForMain, dropped the same day:
> ComplexGitSync 8.18.1 already merges once the `cawaqs` branch exists, so no ComplexGitSync release is awaited.
> MergeRehearsal waits for it, so that the practice merge runs on the tree the owner will merge.

## Abstract — read this first

**The one-line version.** Open a `cawaqs` branch in every library and in `scripts`, at the tip of their own
`main`. Then make the build scripts take `cawaqs` as the library line of CaWaQS's `main`, as `cgitsync` already
does, and keep each library's `main` in sync with its `cawaqs` from then on.

**What this document is.** Why the merge is blocked (§1), the convention the owner set (§2), the steps (§3), the
acceptance (§4) and the decisions left to the owner (§5).

**Why it exists.** Three ways of building CaWaQS name three different library branches for CaWaQS's `main`. The
`main` released by other contributors (cawaqs 4.1.0 and 4.1.1) was built against the libraries' own `main`.
`cgitsync` derives `cawaqs`, which exists in no library. So `cgitsync merge 4X --into main` has nothing to merge
into, and refuses.

**Who it is for.** DEV1, who implements it, and ORX, who answers §5 and reads the result at gate G2.

**What you need to do with it.** Answer §5, then do MR1 first, then MR2 to MR5.

```mermaid
graph LR
    T["MainMergeReadiness (DEV1)<br/>YOU ARE HERE"] --> MR1["MR1 cgitsync branch create main:<br/>cawaqs in every library and scripts"]
    MR1 --> MR2["MR2 scripts: -p P -b main gives P"]
    MR2 --> MR3["MR3 make_Cawaqs.sh builds<br/>the libraries on cawaqs"]
    MR3 --> MR4["MR4 the convention written:<br/>main follows cawaqs"]
    MR4 -->|"G2"| R["MergeRehearsal, then<br/>Merge4XIntoMain"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class T here;
```

---

## 1. Why the merge is blocked

| How CaWaQS is built | A library's branch for CaWaQS's `main` | For the line `4X` |
|---|---|---|
| `src/make_Cawaqs.sh`, the historic installer | the library's own `main`: no `-p` or `-b` reaches `clean_install_2.sh`, so `parse_project_branch.sh` falls back to `main` | — |
| `src/make_Cawaqs_from_branches.sh -p cawaqs -b <B>` (scripts 1.0.0) | `cawaqs_main`, which does not exist, then `main` | `cawaqs_4X` |
| the GitTree: `cgitsync`, and `make_Cawaqs_fromCGS.sh`, which builds what it checked out | `cawaqs` (ComplexGitSync RootBareBranch: `<project>` on `main`) | `cawaqs_4X` |

The three agree on `4X` and disagree on `main`. CaWaQS moved from the first row to the third when it adopted
`cgitsync` (LibsOnCawaqs4X, 2026-11-24), but only for `4X`: nobody ever opened the `main` line of the GitTree.

ComplexGitSync checked this on 2026-12-02, on a throwaway tree of the same shape (root on `4X`, a library on
`cawaqs_4X`):
1. `merge 4X --into main` refuses, because the library has no `cawaqs` and the root has no local `main`.
2. `cgitsync branch create main`, run from `4X`, gives the library `cawaqs` at the tip of its own `main`, and
   gives the root its `main`.
3. The merge then plans `cawaqs <- cawaqs_4X` and `main <- 4X`, and merges.

So the request SharedMainLine (`dependency/CGS/`) was answered with no change to the naming rule. ComplexGitSync
only plans for its refusal to name `cgitsync branch create`, after its own goal (MergeIntoOpenLine, pile 2).

## 2. The convention (owner, 2026-12-02)

- **A library's reference branch for a project is named after the project:** `cawaqs` for CaWaQS's `main`,
  `cawaqs_<B>` for CaWaQS's line `<B>`. A library's own `main` is no longer a reference for CaWaQS, in any build.
- **Every library that has a `cawaqs` branch keeps its `main` in sync with `cawaqs`:** `main` follows `cawaqs`.
  A program that still installs from a library's `main` (`list_all_prosepa.dat`, `install_all_prosepa.sh`, the
  CRIVE lists) then gets what CaWaQS released, and the historic habit keeps working.

## 3. Steps

- **MR1. Open `cawaqs` everywhere, first.** From the cawaqs root, on `4X`, clean:
  `pixi run cgitsync branch create main`. Each of the 17 libraries and `scripts` gets `cawaqs` at the tip of its own
  `main` (cgitsync reports each one), and the root gets its local `main` from `origin/main`. Then
  `pixi run cgitsync push` publishes them. Check in each library that `cawaqs` and `origin/main` are the same commit.
  The private mounts follow §5 MD1. Nothing is checked out: the tree stays on `4X`.
- **MR2. The scripts follow the GitTree.** In `scripts` (on `cawaqs_4X`), `parse_project_branch.sh` derives
  `DEP_BRANCH` as the GitTree does: `-p P -b main` gives `P`, `-p P -b B` gives `P_B`. The fallback to `main`
  stays, and is reported, for a library not opened yet (MD3). `scripts` is released at its own version.
- **MR3. `make_Cawaqs.sh` builds like a GitTree.** With no `-b`, it builds CaWaQS's `main` line: it clones
  `scripts` on `cawaqs` and passes `-p cawaqs -b main` to `clean_install_2.sh`, so every library is on `cawaqs`.
  Its arguments (`all`, a path, `update`) are unchanged. `make_Cawaqs_from_branches.sh -p cawaqs -b main` then gives
  the same checkouts, and `-b 4X` is unchanged.
- **MR4. Write the convention down**: in `.localSpec/AdditionalSpecs.md` (libraries and build rules), in `scripts`'
  README, and in the public documentation where `make_Cawaqs.sh` is described. Say who syncs `main` to `cawaqs`, and
  when (MD2).
- **MR5. Gates and release.** `pixi run build`, `pixi run check-version`, `pixi run cgitsync status` with
  `errors=0`. The orchestrator decides CaWaQS's and `scripts`' version levels.

## 4. Acceptance

- `cawaqs` exists on the remote of the 17 libraries and `scripts`, at their `main`'s tip of MR1's day.
- In a clean install path, `make_Cawaqs.sh` logs every library on branch `cawaqs`, and builds.
  `make_Cawaqs_from_branches.sh -p cawaqs -b main` checks out the same branches, and `-p cawaqs -b 4X` is unchanged.
- `pixi run cgitsync merge 4X --into main --dry-run` plans `cawaqs <- cawaqs_4X` for the 17 libraries and
  `scripts`, and `main <- 4X` for the root, and refuses nothing. Its plan is copied into the history ticket.
- The roadmap is updated in the change that archives this ticket: its node `done`, G2 dated, MergeRehearsal
  `ready`.

## 5. Decisions for the owner

- **MD1. Do the private mounts open `cawaqs` too?** `cgitsync branch create main` acts on the whole tree except
  the private/distant mounts, so `.dev`, `.localSpec`, `.claude` and `.omniscience` would get `cawaqs`, and the
  memory `ComplexGitSync_cawaqs`. Recommended: yes, because that is the GitTree of the `main` line, published with
  `pixi run cgitsync push --private`. The other choice is to open only the root, the libraries and `scripts`.
- **MD2. Who keeps a library's `main` in sync with `cawaqs`, and how.** Recommended: whoever releases on
  CaWaQS's `main`, right after the release: `git push origin cawaqs:main` in each library the release touched,
  fast-forward only. A library whose `main` moved on its own first merges that `main` into `cawaqs`. The other
  choice is a `scripts` command that does this for every library of the tree.
- **MD3. Does the fallback to a library's `main` stay in the scripts?** Recommended: yes, reported, for a library
  that no CaWaQS line has opened yet. The other choice is to refuse, which would break installs from an older tree.
