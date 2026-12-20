# CawaqsReadmeToolchain — the README names the compiler and the version that pixi.toml declares, and says the parent-tree build needs no system compiler

*Created: 2026-12-20*

*Branch: HT-BETA*

> **Roadmap:** [TowardsHTBS](../../../adminSys/DevTickets/Roadmap/TowardsHTBS_Roadmap.md) (adminSys), step 0, role DEV2,
> held by the owner. Pile 1, rank 1, the only open plan of this Operating Space. It waits for nothing, so the whole
> plan is free to start once the decisions below are answered. Nothing on the road waits for it.

> **From** the short ticket
> [cawaqs-readme-toolchain](../archive/.closedUserTicket/20261220_cawaqs-readme-toolchain.md) (owner, 2026-12-18,
> transferred from adminSys on 2026-12-20): the README at cawaqs-4.4.3 names the conda-forge gcc 13 and version 4.4.2,
> which `pixi.toml` no longer says. Three things are asked: the toolchain versions, the version, and the pixi path from a
> parent tree.

## Abstract — read this first

**The one-line version.** Correct three lines of the cawaqs `README.md`, the user's front page:
- the *CGSInstall* paragraph says `gcc` 13 and `gfortran` 13, and `pixi.toml` has said `>=15` since 4.4.1;
- the same section says the SemVer is `4.4.2`, while `pixi.toml` says `4.4.3`;
- nothing says that a parent tree building cawaqs with `pixi run -m <path to cawaqs> build` needs no system compiler,
  nor that `./install.sh` or `make_Cawaqs_fromCGS.sh` called directly uses the host's. The user never manages this: the
  pixi tasks (`pixi run install`, `pixi run build`) bring the toolchain transparently. The README says so once, and
  names the host compiler only for the direct call, the exception.

**What this document is.** The request (§1), what exists today (§2), the work (§3), the lanes (§4), the decisions for the
owner (§5) and acceptance (§6).

**Why it exists.** HTBS and ht-synthcase-1 mount cawaqs and build it from their own pixi. A reader on a host without
compilers relies on exactly this paragraph.

**Step 0, before the first edit (owner, 2026-12-20).** `HT-BETA` is synchronised with `main` first (§2.1), then the
plan is read again against the merged tree. The owner confirms explicitly before the work starts.

**What you need to do with it.** Answer §5 before the first edit. One lane, one file.

```mermaid
graph LR
    D["§5 decisions<br/>(owner)"] --> L1["L1 README.md<br/>three passages"]
    L1 --> O["orchestrator<br/>check-version, bump-version"]
    O --> G["gate: README says what pixi.toml says,<br/>pixi run check-version clean"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class L1 here;
```

---

## 1. The request

1. **The toolchain versions.** Write what `pixi.toml` says (`gcc >=15`, `gfortran >=15`), or name `pixi.toml` as the
   reference and write no number.
2. **The version.** Make the bump rewrite the README's copy of the SemVer, or drop the number.
3. **The pixi path from a parent tree.** Say once that `pixi run -m <path to cawaqs> build` needs no system compiler,
   and that `./install.sh` or `make_Cawaqs_fromCGS.sh` called directly uses the host's.

## 2. What exists today (read 2026-12-20, cawaqs root on HT-BETA at 36a6c91, then against `origin/main`)

| Where | What it says | What is true |
|---|---|---|
| README, *CGSInstall*, Prerequisites | conda-forge `gcc` 13, `gfortran` 13 | `pixi.toml`: `gcc = ">=15"`, `gfortran = ">=15"` (ModernGcc, 4.4.1) |
| README, same section, last sentence | the SemVer in `pixi.toml` (`4.4.2`) | `pixi.toml` says `4.4.3` |
| README, badge, line 9 | `Current_version-4.4.2` | `pixi.toml` says `4.4.3`; **fixed by the merge of `main`** (§2.1) |
| README, install table, `./install.sh` row | needs a system `gcc` from 13 up, tested with 13 and 15 | correct, keep |
| README, parent-tree path | not stated | HTBS and ht-synthcase-1 build with `pixi run -m <path> build` |

### 2.1 Step 0 — HT-BETA and main

`HT-BETA` was 3 commits behind `origin/main` (no local `main` branch), and `main` held nothing `HT-BETA` lacked in the
other direction: `6702d7b` (README, LLM-assistance paragraph), `da15763` (merge) and `2d6bd8b` (cawaqs4.4.3, a libfp 0.37
bugfix: `src/Makefile` `V_CAW=4.4.3`, `V_FP=0.37`, `param_caw.h` `4.4.3`, README badges, documentation PDF renamed
`CaWaQS_4_4_3_0_Documentation.pdf`). A trial merge is clean, no conflict. After it:

| Copy | Before the merge | After |
|---|---|---|
| `pixi.toml` | 4.4.3 | 4.4.3 |
| `src/Makefile`, `src/param_caw.h` | 4.4.2 | **4.4.3** |
| README badge | 4.4.2 | **4.4.3** |
| README *CGSInstall* sentence | 4.4.2 | 4.4.2 (stale) |
| `CITATION.cff` | 4.4.2 | 4.4.2 (stale) |

Two points the merge raises: (a) `4.4.3` now names two different changes, the libfp bugfix of `main` and the cgitsync pin
of `HT-BETA`, with no new number; (b) the merge brings `V_FP=0.37`, and the library repositories (`src/libfp`) are not
touched by this ticket: the owner checks that the pinned libfp line agrees (`.config/cawaqs.cgs`). The merge is a commit
the owner asks for; it is not part of the README lane.

**The bump already rewrites the README copy.** `versioning.py` (`.dev/scripts`) has two README targets, the badge and the
sentence, and `AdditionalSpecs.md` lists the README among the copies `bump-version` writes. So item 2 is not a missing
feature. Commit 36a6c91 (cawaqs-4.4.3, a cgitsync pin update) moved `pixi.toml` to 4.4.3 without `bump-version`. The merge of
`main` re-syncs three copies by the other 4.4.3; only the README sentence and `CITATION.cff` stay at 4.4.2.

## 3. The work

1. **Toolchain.** In the *CGSInstall* Prerequisites sentence, replace `gcc` 13, `gfortran` 13 by a pointer to
   `pixi.toml` (D1).
2. **Version.** Per D2: re-sync every copy with `pixi run bump-version`, or drop the number from the sentence.
3. **Parent tree.** Add one sentence in *CGSInstall*, after the Prerequisites sentence: through the pixi tasks
   (`pixi run install`, `pixi run build`, and `pixi run -m <path to cawaqs> build` from a parent tree) the toolchain
   comes from pixi and the user manages no compiler; only `./install.sh` or `src/make_Cawaqs_fromCGS.sh` called
   directly use the compilers of the host.
4. **Check by hand.** Every other gcc mention of the README (install table, line 112; manual build, line 141) stays
   true; do not reword them.

## 4. Lanes

One lane. Its single file is the one two lanes would both edit: the three passages sit in the same *CGSInstall*
section of `README.md`, a few lines apart, so two workers would edit the same paragraph.

| Lane | Owns | Wave |
|---|---|---|
| **L1 README** | `cawaqs/README.md` (the cawaqs root repository, branch `HT-BETA`): the three passages of §3 | 1 |
| **Orchestrator** | `pixi run check-version`; the version call (`bump-version`, D2); the record; the commit message | after L1 |

- **Frozen interface:** none. The version copies belong to `bump-version`; L1 never edits the badge or a number by hand
  (digest, *the one SemVer*).
- **Gate of wave 1:** `pixi run check-version` clean, and no `gcc` number of the README disagrees with `pixi.toml`.
- **Not a lane, not touched:** libraries, `src/scripts`, `pixi.toml`. If D2 is "drop the number", `.dev/scripts/versioning.py`
  loses its sentence target: that is a second file in this Operating Space's `.dev`, done by the orchestrator in the same
  change, never in parallel with L1.
- **Another Operating Space:** none must act. HTBS and ht-synthcase-1 only read the result.

## 5. Decisions for the owner

| # | Question | Recommendation |
|---|---|---|
| D1 | Write `gcc` 15 and `gfortran` 15 in the README, or name `pixi.toml` and write no number? | Name `pixi.toml` and write no number: the number was wrong once already (13 after 4.4.1), and no script rewrites it |
| D2 | Keep the number in the README and let `bump-version` rewrite it, or drop it? | Keep it: the bump already rewrites it, and the badge shows it anyway. The orchestrator runs `bump-version` once to bring the two stale copies (README sentence, `CITATION.cff`) to the SemVer |
| D3 | Which level of bump? A README-only change; `4.4.3` already names two changes after the merge | Patch, to 4.4.4, so that every copy and `pixi.toml` agree and the commit is `cawaqs-4.4.4`; the alternative is a re-sync at 4.4.3 with no new number (needs the owner's exception, Versioning.md) |
| D4 | The ticket names `HT-BETA` (and `4X`). Write on `HT-BETA` only? | `HT-BETA` only: `4X` receives it by the merge the owner makes |
| D5 | Should the parent-tree sentence name the `-m` form with the HTBS example, or stay generic? | Generic: `pixi run -m <path to cawaqs> build`, no project name in the front page |
| D6 | Commit the merge of `main` into `HT-BETA` before the README lane, as its own commit? | Yes, own commit, message in the style of fe08595 (`Merge main into HT-BETA`, no version bump) |

## 6. Acceptance

- The README names no compiler number that `pixi.toml` contradicts.
- `HT-BETA` contains `origin/main` (`git log HT-BETA..origin/main` empty).
- The README, `pixi.toml`, `src/param_caw.h`, `src/Makefile` and `CITATION.cff` carry one SemVer (`pixi run check-version`).
- One sentence says the parent-tree pixi build needs no system compiler, and that `./install.sh` or
  `make_Cawaqs_fromCGS.sh` called directly uses the host's.
- No `.c` or `.h` change, no signature change, no library touched.
- The ticket is archived with its deep copy, and the roadmap TowardsHTBS (adminSys) is updated in the same change by the
  owner of that roadmap: node `done`, row stamped.

---

*Done 2026-12-20: README toolchain sentence rewritten, SemVer 4.4.4 in every copy (check-version ok), HT-BETA merged with main, libfp merged to 0.37. Roadmap TowardsHTBS (adminSys) is updated by its owner.*
