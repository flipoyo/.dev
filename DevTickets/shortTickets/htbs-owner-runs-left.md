# htbs-owner-runs-left

*Created: 2026-12-09*

What FinalHTBSReady (1-7) left open when the owner closed the HTBS roadmap on 2026-12-09, so that nothing is lost. The owner's
decision: the tool is ready, HTBS's own plan HtbsPixiRebalance starts first. Each item is the owner's or another role's to run, in its
own time; none blocks HTBS.

1. **Remote-writing checks** (FinalHTBSReady item 4): on `ht-synthcase-1`'s shape, `push`, `initialise`, `release freeze` and
   `release load` with the DVC remote named by its alias, then the restore on `HT-BETA-1` (`$HTB1`) and `sha256sum` file by file.
   Optional: `release freeze` in CaWaQS (done for `cawaqs-4.4.3`).
2. **DEV1's three records**: `DataOnRoot`, `DataRoundTrip` and `DvcBackend` read `MISSING` in `pixi run check-tickets`; DEV1
   publishes them with `cgitsync push --private`.
3. **Bookkeeping**: `transfer ticket` for `dependencies/HTAS/htas-stray-gitlink.md` (finding F-A) and the closing of the HTAS
   dependency short tickets in HTAS's own space; F-C is the short ticket `state-install-partial`; F-D (`unmeasured` counts detached
   pins) is deferred.
4. **Item 3 on HTBS's real `.cgs`** is HTBS's own wave 4 (its plan HtbsPixiRebalance), not run here again.
