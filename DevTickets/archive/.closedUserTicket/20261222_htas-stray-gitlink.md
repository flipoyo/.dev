# htas-stray-gitlink — HydrologicalTwinAlphaSeries records ComplexGitSync as a gitlink its .gitmodules does not declare

*Created: 2026-12-05*

From ComplexGitSync's HtbsReady check (2026-12-05), written for the Operating Space of HydrologicalTwinAlphaSeries (HTAS).

**What was seen.** HTBS's `htbs-dev-beta.cgs` was bootstrapped from a clean directory with the tool at 9.5.1. `cgitsync status` ends
with a warning from the guard of 9.3.0:

> stray repository in HydrologicalTwinAlphaSeries: ComplexGitSync is recorded as a repository (gitlink) in
> HydrologicalTwinAlphaSeries, but its .gitmodules does not declare it. Run 'git rm --cached ComplexGitSync' in
> HydrologicalTwinAlphaSeries, then ignore the path or remove the directory.

In HTAS's `HT-BETA` the index holds `160000 99d6272... ComplexGitSync` (it appeared with `4eb5d42 HT-BETA branch initialisation`
and is still there at HTAS `HT-BETA` `75e2300`, the commit named HydrologicalTwinAlphaSeries-1.2.4). Its `.gitmodules` declares only `docs/hydrological_twin`. The same gitlink to a working
copy of the tool is what a `git add --all` records when a copy of ComplexGitSync sits inside another repository.

**What to do, in HTAS.** In HTAS, on `HT-BETA`: `git rm --cached ComplexGitSync`, add `ComplexGitSync/` to its `.gitignore` (or
remove the directory), commit and push. Nothing else changes. HTBS declares ComplexGitSync as its own entry, so HTAS does not need to
hold it. After that, `cgitsync status` in HTBS no longer warns. It is a warning, not an error (`errors=0`), so HTBS is not blocked.

**Why it matters.** From 9.3.0, `commit`, `add` and `release freeze` refuse a tree that would record such a gitlink. An HTAS
commit made through `cgitsync` will refuse until it is removed.

*Transferred 2026-12-22 to HTAS: `HydrologicalTwinAlphaSeries_HT-BETA`, `DevTickets/shortTickets/htas-stray-gitlink.md` (`transfer ticket`, from MetaDevSpace).*
