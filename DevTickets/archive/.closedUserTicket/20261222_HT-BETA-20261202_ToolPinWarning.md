One generic proposal for ComplexGitSync HT-BETA, seen with cgitsync 9.0.2 (`da22647`), 2026-12-02. The workspace where it was seen is cited only as an example.

| # | Proposal | Kind |
|---|---|---|
| T1 | After a `.cgs` moves the tool onto its release branch, `status` says how to record the State again, and does not offer the way back | ergonomics |

## T1. The split-branch warning after PinToolVersion

A development workspace follows the user guide of 9.0.2: the tool entry of its `.cgs` gets `default_branch = fallback_branch = "HT-BETA-v9.0.2"`, the mount is checked out on that branch, the `cgs` environment of `pixi.toml` follows it. `status` then reads clean, synced, `recorded_mismatch=0`, `errors=0`, and still prints:

```text
warning: tree is split across branches — ComplexGitSync is on 'HT-BETA-v9.0.2', expected 'HT-BETA'. Run 'cgitsync checkout <branch>' to put it back.
```

The expectation looks like the one of the State loaded from the ledger (`source=… .gts (from ledger)`), recorded before the `.cgs` changed. The advice is the wrong way round: the `.cgs` is the new truth, and `checkout` would move the tool back.

- When the `.cgs` and the loaded State disagree on a private/distant entry's branch, say so in those words, and name the command that records the State again from the `.cgs`.
- The user guide's pin section could end with that command, as the last step.

Needed by: a development workspace's merge of its `4X` line into `main`, which wants the tool fixed on the release branch and a quiet `status` (example: CaWaQS's Merge4XIntoMain roadmap, gate G2b). Nothing waits for it.

*Transferred 2026-12-22 to ComplexGitSync: `ComplexGitSync_HT-BETA`, `DevTickets/shortTickets/HT-BETA-20261202_ToolPinWarning.md` (`transfer ticket`, from MetaDevSpace).*
