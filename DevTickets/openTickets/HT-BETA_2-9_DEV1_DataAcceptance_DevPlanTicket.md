# DataAcceptance — prove the round trip with real DVC, on one machine, offline

*Created: 2026-09-16*

*Branch: HT-BETA*

> **Decisions — 2026-11-30, DEV1.** D4 is answered: the automated SSH test is wanted. It stays in pile 2 and does
> not block the POC (DataArchitecture §7 C6, after discussion with NF). DataRoundTrip R5 now updates its tracked
> dataset with `cgitsync add`; only the first `dvc add` is done by hand. D2 and D3 stay open.

> **Ticket update — 2026-11-30, DEV1.** The scenario uses the declaration shipped in 8.14.1,
> `data = { backend = "dvc" }`. The flat `data_backend` and `data_paths` it used are refused. Its `paths` come from
> DataWorkspace §A8. D4 and WP-E8 are new: the SSH test the POC DevPlan asks for
> ([DataArchitecture](HT-BETA_2-6_DEV1_DataArchitecture_DevPlanTicket.md) §7 C6, open). The merge gate now reads
> `HT-BETA` into `CGS-ALPHA` throughout, as the review below already says. Rank, role and what moved to
> DataRoundTrip are unchanged. Nothing open is decided here.

> **Ticket review — 2026-11-27, on the owner's request** *"shortTicket review and write DevPlanTickets in a proper order of execution. Merge paralell tasks in the same tickets. The goal is a CGS-HT-BETA ready for htbs."* Renumbered `data-repo_2-12` → `HT-BETA_2-9`, on `HT-BETA` with the rest of the workstream.
> **Moved to DataRoundTrip:** WP-E1 to WP-E3 (the scenario and its two negative tests) and WP-E5 (the `dvc` CI job),
> with D1. What stays here: WP-E4 (a private, writable DVC repository in the scenario), WP-E6 (the tutorial and the
> completeness check of the command docs), WP-E7 (specs, and archiving the milestones), D2, and D3, now read as the
> gate before `HT-BETA` merges into `CGS-ALPHA`. Step 4 of the scenario switches from `dvc add` by hand to
> `cgitsync add` once DataWorkspace has landed.
> **Ticket review — 2026-11-11, owner's decision.** Renumbered `data-repo_2-7` → `data-repo_2-12`: ranked behind every other ticket: the data workstream comes later (owner: everything on data will come later). Its relative order within the seven is unchanged. The owner's priorities for the week: the MOLONARI achievement (Friday 2026-11-13) and atCGS running (`LinkAtCGS`).

> **Ticket review — 2026-10-20, owner's decision.** Renumbered `data-repo_2-9` → `data-repo_2-7`: Omniscience moved to priority 1, and pile 2 was compacted to run 1..N (TICKETLIFECYCLE §2.1). Pile 1 is the Omniscience workstream, split into Omniscience and its six milestone tickets PushAnchor, OperatingSpaceId, InclusionProofs, OmniscienceRegister, OmniscienceAppend, OmniscienceQuery (owner's short ticket `update-omniscience`). Pile 2 order: the seven data-repo tickets, WorkingAreaRename, StateLocking, BranchProtection; order unchanged within each workstream.

> **Ticket review — 2026-10-08, owner's decision.** Renumbered `data-repo_2-7` → `data-repo_2-9`: each priority is one pile counted across branches (TICKETLIFECYCLE §2), which this backlog had numbered per branch. Pile 2 order: AutofixBlindSpot, PackageHygiene, the seven data-repo tickets, Omniscience, WorkingAreaRename, StateLocking; order unchanged within its workstream.

> **Milestone M6** of [DataArchitecture](HT-BETA_2-6_DEV1_DataArchitecture_DevPlanTicket.md),
> and the gate the workstream merges through. Needs
> [DataPublication](HT-BETA_2-8_DEV1_DataPublication_DevPlanTicket.md).
> Analysed from §9/P6 and §11 of the owner's short ticket,
> `.dev/DevTickets/archive/.closedUserTicket/20260916_DevPlanTicket_DataManager_DVC.md`.

## Abstract — read this first

**The one-line version.** One integration test drives a two-repository
scientific workspace through author, publish, freeze, change, and restore
with real DVC and a temporary filesystem remote — then proves the restored
bytes are the released bytes, and that a missing object fails loudly.

**What this document is.** The last milestone: the acceptance evidence, and
the user documentation that goes with it.

**Why it exists.** Every milestone before this tests its own layer, mostly
against a fake backend. None of them proves the claim the workstream is
for: *a release recorded by CGS can be reconstituted exactly, data
included.* That claim can only be tested end to end, and it is the claim a
scientist relies on when they cite a release in a paper.

**What you will find.** §1 the ten-step scenario. §2 the two negative
tests, which matter more than the happy path. §3 what the test may not use.
§4 the documentation. §5 decisions. §6 work packages. §7 acceptance.

**Who it is for.** Whoever takes M6, and whoever reviews the merge of
`HT-BETA` into `CGS-ALPHA`.

**What you need to do with it.** Build §2 before §1's happy path is
polished. A round-trip test that cannot fail proves nothing.

```mermaid
graph LR
    A["dataset A<br/>author, publish, freeze R1"] --> B["dataset B<br/>author, publish"]
    B --> F["fresh workspace<br/>release load R1, nothing local"]
    F --> V["code SHA == R1<br/>forcing SHA == R1<br/>bytes == A<br/>YOU ARE HERE"]
    F --> N["object removed from the remote<br/>-> NOT READY, not success"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class V here;
```

---

## 1. The scenario

Two repositories, made locally, standing in for the owner's hydrological
twin: a code repository and a forcing repository declared with
`data = { backend = "dvc", paths = [...] }`. `paths` needs DataWorkspace §A8.
Until it lands, DataRoundTrip R5 runs this scenario with
`data = { backend = "dvc" }`. The first `dvc add` is done by hand, and
`cgitsync add` makes the later updates (DataRoundTrip R6).

1. Create the code repository and the forcing repository.
2. Declare both in a `.cgs`; the forcing one carries the data declarations.
3. `cgitsync initialise` or `bootstrap` — dataset **A** is materialised.
4. Modify the forcing dataset through CGS: `add`, then `commit`, then
   `push`.
5. `cgitsync release freeze "R1" --force-tag R1` — the `.gts` captures the exact Git SHA and
   the backend identity.
6. Modify the forcing dataset to **B**; `add`, `commit`, `push`.
7. From a **fresh** workspace, `release load R1 --workspace fresh`, from the root tag alone.
8. Assert the code SHA is R1's, the forcing SHA is R1's, and the bytes are
   A's.

Steps 9 and 10 are §2.

## 2. The two tests that matter

**9. Remove a needed object from the test remote and the cache, then
restore.** The restore must **fail**, and leave the release state
`NOT_READY`. Reporting success with a dataset that is not there is the
precise failure this whole workstream exists to prevent, and this is the
only test that catches it.

**10. Assert no content hashes and no credentials are in the CGS
snapshots.** Read the `.gts`, the `.cgitsync` state and the register, and
assert that no backend object hash, token, signed URL or remote credential
appears in any of them. The prohibition is easy to state and easy to
violate by accident — a debug field, a diagnostic that was not scrubbed.

## 3. What the test may not use

- **No cloud credentials and no external network.** A temporary filesystem
  DVC remote, and local Git repositories.
- **No large dataset.** A small stand-in file exercises the same code path;
  a real NetCDF file makes the suite unusable and proves nothing extra.
- **No hand-run backend command in the supported lifecycle.** If the test
  has to call `dvc` directly to make a step work, the step is not
  implemented yet — that is the point of the test.
- **Not in the default environment.** It needs the `dvc` feature, so it is
  marked and runs in that environment. `pixi run test` in the default
  environment must stay green without it.

## 4. The documentation this milestone owes

A short guide, written for a scientist rather than for a contributor:
declaring data in a `.cgs`, authoring a dataset through CGS, publishing,
working offline, restoring a release, and reading the diagnostics when data
is missing. The straightforward-English bar is strictest here — this
reader has no other context to lean on.

`docs/Text/user_guide.tex` must already be correct from M3 to M5; this
milestone checks that it is, rather than writing it late. `README.md` gets
no command or option from this workstream (README-UX, 2026-10-06): only
one use-case row, a sentence long, linking the guide above.

## 5. Decisions — your call

### D1. Does this test run in CI, or only on demand?

Recommendation: **in CI, in the `dvc` environment, on every push.** It is
slower than the unit suite and it is the only evidence for the workstream's
central claim; a test that only runs when someone remembers is a test that
will be broken when it matters. If the runtime becomes a problem, mark it
and run it on merges to `main` rather than deleting the coverage.

### D2. Is one scenario enough?

Recommendation: one scenario, plus the two negatives. A second scenario
duplicating the first with different file names would cost minutes per run
and prove nothing new. A private DVC-backed repository in the same tree,
however, is worth adding to the *same* scenario — the owner's example has
one, and its permissions must survive the round trip.

### D3. What is the merge gate for `HT-BETA` into `CGS-ALPHA`?

Recommendation: this test green in CI, `pixi run lint`, `pixi run test` and
`pixi run check-ceilings` green in the default environment, and the
documentation written. Say so explicitly, so the branch does not merge on
"the unit tests pass".

### D4. Is there also a test over SSH? (new, 2026-11-30)

**Answered, 2026-11-30 (DEV1): yes, as a separate test that does not block the
POC.** DvcBackend D7 includes `dvc-ssh`. The test uses a temporary SSH server on
this machine, on a non-standard port. Its alias is read through an `Include`,
and its throwaway key needs no prompt. It covers:
- **Transfers:** a push, a pull, and a `service = { alias, path }` remote
  written by DvcBackend S6.
- **Corruption:** with `verify = true`, a corrupted remote object makes the pull
  fail. So far that is tested only on a filesystem remote.

Real servers are checked by hand before the demo. The original analysis follows.

The POC DevPlan (WP3) asks for an integration test over `ssh` on a
non-standard port, and one with a remote on another host (DataArchitecture
§7 C6, open, for NF). The scenario above uses a filesystem remote, so it
never exercises `dvc-ssh` or the `service` alias.

Recommendation: keep the scenario as it is. If NF confirms C6 and DvcBackend
D7 includes `dvc-ssh`, add a small, separate test against a temporary SSH
server on this machine, on a non-standard port and reached by its alias.
That still respects §3: no external network and no real credentials, only a
throwaway key. Another host needs a real machine, so HtbsReady checks that.

## 6. Work packages

| WP | Depends on | Touches | Deliverable |
|---|---|---|---|
| **WP-E1** | M5 | **Moved to DataRoundTrip R5 (2026-11-27).** `tests/integration/` | The fixture: two local repositories, a temporary filesystem remote, a small stand-in dataset, and a `.cgs` that declares them |
| **WP-E2** | WP-E1 | **Moved to DataRoundTrip R5.** `tests/integration/` | §1's steps 1–8, asserting SHAs and bytes |
| **WP-E3** | WP-E1 | **Moved to DataRoundTrip R5.** `tests/integration/` | §2's two negative tests |
| **WP-E4** | D2 | `tests/integration/` | A private, writable, DVC-backed repository inside the same scenario, with its permissions asserted |
| **WP-E5** | D1 | **Moved to DataRoundTrip R5 and DvcBackend A3.** `.github/workflows/ci.yml` | The `dvc` environment job |
| **WP-E8** | DvcBackend A3 and S6 | `tests/integration/` | D4's SSH test, marked `dvc` and skipped where no SSH server is available |
| **WP-E6** | — | `docs/tutorials/`, `README.md`, `docs/Text/user_guide.tex` | §4's guide, one row in README's *What you can do with it* table pointing at it, and a check that the command documentation from M3–M5 is complete. The guide's commands work over HTTPS, as every tutorial's do (TutorialsOverHttps) |
| **WP-E7** | all | `.localSpec/AdditionalSpecs.md`, this ticket and its five siblings | Architecture sections updated; the six milestone tickets archived as they land |

## 7. Acceptance

- The scenario in §1 passes, end to end, with real DVC, no network and no
  credentials.
- The restored workspace's bytes equal dataset A's, and both SHAs are R1's.
- With a required object removed, the restore fails and reports
  `NOT_READY`; it never reports success.
- No content hash and no credential appears anywhere in the CGS snapshots,
  proven by reading them.
- A private DVC-backed repository survives the round trip with its
  permissions intact.
- `pixi run test` in the **default** environment passes without DVC
  installed.
- The SSH test (D4) passes in the `dvc` environment, and no output or snapshot
  holds the server's address.
- The guide exists and a reader who has never used DVC can follow it.
- `pixi run lint`, `pixi run test` and `pixi run check-ceilings` pass, and
  `HT-BETA` is ready to merge into `CGS-ALPHA`.

## 8. What this milestone does not cover

* **Performance.** No benchmark of a real multi-gigabyte transfer.
* **Cloud remotes.** S3, GCS and the rest are configuration, and the test
  deliberately avoids them.
* **Git LFS.** Still unimplemented, still unblocked.
