# LibprintReconcile — one `libprint` again: `main`'s 1.25 merged into `cawaqs_4X`, released as 1.26

*Created: 2026-12-02*

*Branch: 4X*

> **From the owner, 2026-12-02** (short ticket
> [merge-4XintoMain](../archive/.closedUserTicket/20261202_merge-4XintoMain.md), answers through
> `AskUserQuestion`): DEV1 merges `libprint`'s `main` into `cawaqs_4X` before the owner's merge, keeping 4X's API
> and `main`'s typo fixes, and releases it as 1.26. The owner's merge then fast-forwards `libprint`. This is
> DEV1's first ticket on the [Merge4XIntoMain roadmap](../Roadmap/Merge4XIntoMain_Roadmap.md).

## Abstract — read this first

**The one-line version.** Two different `libprint` 1.25 exist. This ticket merges `main`'s into `cawaqs_4X`,
keeps the API that accepts both a build number and a SemVer, and releases the result as 1.26, so that no archive
named `libprint1.25` can mean two things.

**What this document is.** The analysis of the two 1.25s (§1), the steps (§2), the acceptance (§3) and the one
decision left to the owner (§4).

**Why it exists.** The archive's name is its version: `libprint` builds `libprint$(V_LP)_$(COMPILO).a`, and every
library and cawaqs link `-lprint$(V_LP)_$(COMPILO)`. Both lines build `libprint1.25_gcc.a`, with different
symbols. Whichever is built last in a shared `$LIB_HYDROSYSTEM_PATH` wins. Code compiled against 4X's header then
fails to link (`LP_log_file_header_semver` missing), or code compiled against one passes a `double` where the
other expects a `char *`. This is the point of attention the owner named: it must be settled before the merge.

**Who it is for.** DEV1 (worker and orchestrator), and ORX, who reads the result at gate G1.

**What you need to do with it.** Answer §4, then follow §2 in the development workspace, on `cawaqs_4X`.

```mermaid
graph LR
    B["819ee66<br/>libprint 1.24"] --> X["b7ef8d0 (cawaqs_4X)<br/>1.25: double + _semver,<br/>_Generic under one name"]
    B --> N["8377c2c (main)<br/>1.25: char * only"]
    X --> R["merge: 4X's API,<br/>main's typo fixes<br/>= 1.26"]
    N --> R
    R -->|"owner's merge:<br/>fast-forward"| M["main"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class R here;
```

---

## 1. The two 1.25s

| | `cawaqs_4X` (`b7ef8d0`, cawaqs 4.3.0, 2026-11-25) | `main` (`a6f2945`, merged in `8377c2c`, 2026-11-30) |
|---|---|---|
| `LP_log_file_header`, `LP_file_header` | Keep their `double` signature; `_semver` twins take a `const char *`; a `_Generic` macro picks one under the old name | Signature changed from `double` to `char *` |
| A caller passing a `double` (`VERSION_MSH` in `libmesh`'s `test_MSH.c`) | Compiles | Does not compile |
| A caller passing a string (cawaqs's `NVERSION_CAW`) | Compiles | Compiles |
| `LP_file_header`'s format | `%s` for the SemVer | `%4.2f` for a `char *`: undefined behaviour |
| Other changes | — | Typos in comments (`format_file.c`, `manage_file.c`), `@brief` comment style |

`main`'s change breaks a public prototype, which the libraries are shared for and must not do (AdditionalSpecs
§The layers). It is also the change `.dev`'s [Versioning.md](../../Versioning.md) already rules on: *a `libprint`
commit that changes the log header's signature is dropped, not merged, since `libprint` 1.25 already accepts a
string.* Here it cannot be left out of the history, since it is on `main`. Its content is dropped in the merge.

**The trial merge** (2026-12-02, a throwaway clone) conflicts in `src/function_lprint.h` and
`src/usual_functions.c` only. `Makefile` and `param_lprint.h` agree (both 1.25). The typo fixes merge cleanly.

**Every caller is safe with 4X's API**, on both lines: cawaqs's `main_cawaqs.c` passes the string
`NVERSION_CAW`, and `libhyd`'s `main_HYDRO.c` and `libmesh`'s `test_MSH.c` pass a build number. `main`'s `libaq`
deleted its `test_AQ.c`, which was the other caller.

## 2. Steps

- **L0. Repair the 4.3.2 release first.** On 2026-12-02 `pixi run check-version` fails: `README.md` still reads
  `4.3.1` in its *Current_version* badge and in the sentence on the SemVer in `pixi.toml`, while `pixi.toml` says
  `4.3.2` (commit `a1d01db` missed them). `bump-version` refuses to run while a copy disagrees, so L5 cannot run
  until LD2 is applied.
- **L1. Merge.** In `src/libprint`, on `cawaqs_4X`, after `git fetch`: `git merge --no-ff origin/main`. Resolve
  both files with `cawaqs_4X`'s side for every hunk that touches a declaration or a function body. `main`'s
  comment-only lines may stay. Afterwards, `git diff b7ef8d0 -- src/function_lprint.h src/usual_functions.c` must
  show comment lines only.
- **L2. Release the build.** `pixi run bump-build libprint`: 1.25 to 1.26 in `libprint`'s `Makefile` and
  `param_lprint.h`, and `V_LP` in cawaqs's `src/Makefile`. The other libraries' `V_LP` copies are left as they are
  (Versioning, `bump-build`): `write_dep_version.awk` rewrites them at install time.
- **L3. Build and run.** `pixi run build`, then the regression cases (`cawaqs-dev.md`, step 1). The log's first
  line reads `# CaWaQS <SemVer> -- Log file`.
- **L4. Both call forms.** Compile a ten-line program against the 1.26 header and archive, calling
  `LP_log_file_header` once with a `double` and once with a string, with gcc in its default mode and with
  `-std=gnu99`. The output must show `%4.2f` for the first and the string for the second. Where it lives is LD1.
- **L5. Release cawaqs.** The orchestrator decides the level (a patch, since cawaqs's `src/Makefile` moved) and
  runs `pixi run bump-version`.

## 3. Acceptance

- `libprint`'s `cawaqs_4X` contains `origin/main`: `git merge-base --is-ancestor origin/main cawaqs_4X` succeeds,
  so the owner's merge is a fast-forward for `libprint`.
- `VERSION_LP` and `V_LP` read 1.26, in `libprint` and in cawaqs's `src/Makefile`. `pixi run check-version`
  passes.
- L3 and L4 pass, and their output is copied into the history ticket.
- `pixi run cgitsync status` shows `errors=0`. One commit message, `cawaqs-<SemVer>`, for `libprint`, the cawaqs
  root and `.dev`, which archives this ticket and updates the roadmap (node `done`, MergeRehearsal `ready`, G1
  dated).

## 4. Decisions for the owner

- **LD1. Where the check of both call forms lives.** Recommended: a throwaway program, with its output recorded in
  the history ticket. `libprint` has no test suite, and its `test_lib.c` is a program other projects build. The
  other choice is a call of each form added to `test_lib.c`.
- **LD2. How the two stale README copies are repaired (L0).** Recommended: set both to `4.3.2` by hand, as the
  owner's stated exception to "never hand-edit a copy" for this repair only, in this ticket's change, so that
  `bump-version` then moves every copy together. The other choice is a separate commit before this ticket, with
  the same edit.
