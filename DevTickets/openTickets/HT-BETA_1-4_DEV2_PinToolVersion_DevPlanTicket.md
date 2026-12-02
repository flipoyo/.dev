# PinToolVersion — HTBS pins ComplexGitSync on a protected release branch, and `tag` on an entry is refused by name

*Created: 2026-12-02*

*Branch: HT-BETA*

> **From the owner, ORX, 2026-12-02** (short ticket
> [pin-tool-version](../archive/.closedUserTicket/20261202_pin-tool-version.md), closed with this ticket): *"integrate
> shortTicket pin-tool-version in the roadmap for DEV2. It seems to be mandatory before 1-6_ORX."* ORX chose the
> short ticket's option **B, with C as the exact record, plus a refusal of `tag` by name**. Fixing `tag` (option D) is
> the separate ticket [TagPin](HT-BETA_2-10_DEV2_TagPin_DevPlanTicket.md), after the goal. Options A and E are not
> taken. This is a DEV2 ticket on the [HTBS roadmap](../Roadmap/HTBS_Roadmap.md), and HtbsReady waits for it.

> **Re-ranked twice — 2026-12-02, ORX:** `1-3` became `1-4` when [MergeIntoOpenLine](HT-BETA_2-11_DEV2_MergeIntoOpenLine_DevPlanTicket.md)
> was put first in the DEV2 lane, then `1-3` again the same day, when that ticket went to pile 2: CaWaQS's merge
> does not need it (CaWaQS's MainMergeReadiness opens the `cawaqs` line itself). This ticket waits for nothing.

> **Re-ranked — 2026-12-02, ORX: `1-3` became `1-4` again.** [StrictDerivedBranch](HT-BETA_1-3_DEV2_StrictDerivedBranch_DevPlanTicket.md)
> comes first in the DEV2 lane. It is a MAJOR release, and HTBS's first pin should already carry the final naming
> rule. P2's release branch is therefore cut from a 9.x release.

## Abstract — read this first

**The one-line version.** HTBS needs a fixed ComplexGitSync version to pin. A `tag` on an entry does not keep one
today, and loses it with no warning. So HTBS pins a release branch that nobody moves, the State records the exact
commit, and a `.cgs` that puts `tag` on an entry is refused by name instead of silently losing its pin.

**What this document is.** Three steps (P1 the refusal, P2 the release branch, P3 the user guide), their acceptance,
and the decisions the owner answers before the first edit.

**Why it exists.** HtbsReady §1.3 tells HTBS the version to pin, but nothing said how a `.cgs` pins it. The short
ticket tried every form on 2026-11-30, with 8.16.2, on throwaway remotes. A `default_branch` typed on a `private`
entry works in every case, nested `initialise` included. A `tag` fails at install, or is lost after a `git fetch`
while `status` still says `errors=0`. A silent loss is not acceptable for a bit-for-bit rerun.

**Who it is for.** DEV2, who implements it, the orchestrator, who quotes it, and ORX, who checks the pin in
HtbsReady.

**What you need to do with it.** Wait for StrictDerivedBranch to be archived. Answer §4, then do P1, then P2 on P1's release, then P3.

```mermaid
graph LR
    T["PinToolVersion (DEV2)<br/>YOU ARE HERE"] --> P1["P1 tag on an entry<br/>refused by name"]
    T --> P3["P3 user guide:<br/>how to pin the tool"]
    P1 --> P2["P2 release branch,<br/>protected, at P1's release"]
    P2 --> H["HtbsReady (ORX)<br/>checks the pin on HTBS"]
    D["TagPin (DEV2, pile 2)"] -.->|"lifts the refusal<br/>once tag works"| P1

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class T here;
```

---

## 1. What the code does today

The short ticket names four causes, each read in the code on 2026-12-02:

| Cause | Where | Effect |
|---|---|---|
| A fresh entry is aimed again at `<project>_<branch>`, tag or not | `Installer._reaim_parents`, `orchestre/installer.py` | a non-private entry with a tag is cloned again on a branch |
| Only remote-tracking branches count as published | `local_only_commit_count`, `git_repo/git_runner.py` | a fresh clone of a tag looks like unpublished work, so `bootstrap` and a second `initialise` refuse it |
| A private, read-only entry goes back to its `default_branch` on `checkout` | `resolve_propagated_ref`, `git_repo/git_branch.py` | the tag is lost on the next `checkout` or `git fetch`, with no warning |
| The adopted tool's branch is compared with the tag's name | `RunningInstall._record`, `orchestre/running_install.py` | a tool checked out on its tag is never `READY` |

This ticket fixes none of them. It refuses `tag` where they apply (P1), and HTBS pins a branch instead (P2). TagPin
fixes them.

## 2. Steps

### P1. A `tag` on an entry of a `.cgs` is refused by name

- `validate`, `bootstrap`, `initialise` and `pull <spec>.cgs` refuse a hand-written `.cgs` whose entry, other than the
  root, carries `tag`, before anything is cloned. The message names the repository and the file, says the pin would
  be lost, and names the form that works: `default_branch = "<release branch>"` with `private = true`.
- **The root keeps `tag`**: the short ticket shows it works, detached, and `branch create` then `checkout` start
  work from it.
- **A `.gts` is not touched.** `release freeze`, `release load` and `bootstrap <.gts>` record and restore tags. The
  refusal is in the reading of a `.cgs` (`tree/cgs_format.py`), not in `resolve_declared_ref`, which both formats
  share.
- Unit tests that write `tag` on an entry of a `.cgs` (`test_registry.py`, `test_registry_client.py`,
  `test_documents.py`, `test_git_branch.py`, `test_root_repo_identity.py`, as of 2026-12-02) either test the
  refusal, use the root, or read a `.gts`. A test is never deleted to make the check pass.

### P2. The release branch HTBS pins

- After P1 is released, create the release branch (§4 PD1) at that release's commit on `HT-BETA`, push it, and push
  the release tag. Today the remote holds only `ComplexGitSync-8.5.0`, so there is nothing else to pin.
- Protect the branch on the Git host: no force-push, no deletion, pushes only by the people §4 PD2 names. This is
  done by hand on the host. `cgitsync` adds no call to a host's API (gx4g's privilege, digest).
- A later fix gets a new release branch. An existing one is never moved. HTBS changes its pin to take a fix.

### P3. The user guide says how to pin the tool

- Extend the passage in `docs/Text/user_guide.tex` that says a project keeping the tool on a fixed branch declares
  it `private = true` with that `default_branch` (NestedInstall). Add: the release branch form, the hand clone on the
  same branch (in a nested install `initialise` never moves the tool), the State as the exact record of its commit,
  and why `tag` on an entry is refused.
- `CHANGELOG.md` names the refusal. The PDFs are rebuilt.

## 3. Acceptance

- A `.cgs` with `tag` on a non-root entry is refused by name by `validate`, `bootstrap` and `initialise`, before
  any clone. The root on a tag still installs.
- `release freeze`, then `release load`, still restore every repository at its recorded commit (the existing
  release tests pass unchanged).
- A nested `initialise` with the tool declared `private = true` on a branch named like PD1's ends `READY` with no
  fallback on the tool, and so does a second run.
- The release branch exists on the remote at the release commit, is protected, and the release tag is pushed.
- `pixi run lint`, `pixi run test`, and `cgitsync status` with `errors=0`.

## 4. Decisions for the owner

Asked before the first edit. A recommendation is never the answer.

- **PD1. The release branch's name.** Recommended: `release-<version>`, for example `release-9.0.1`. A name with
  `_` is refused by the tool. One branch per released version.
- **PD2. Who creates the branch, and who may push to it.** Recommended: ORX creates and protects it. Nobody pushes
  to it after creation.
- **PD3. Is the refusal for every non-root entry, or only for the cases that fail?** Recommended: every non-root
  entry. The short ticket shows the private case works at first and then loses its pin later. A rule that depends
  on the privacy flags is harder to state than "not on an entry".
