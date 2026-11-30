HtbsReady §1.3 tells HTBS which ComplexGitSync version to pin (`HT-BETA` vX). It does not say how a `.cgs` pins it. The obvious way, `tag = "..."` on the entry, does not work reliably today. When it does install, the repository is detached, so nobody can develop from it. Please choose the form of the pin before HtbsReady starts.

There is also nothing to pin yet: the only tag on the remote is `ComplexGitSync-8.5.0`, and 8.16.2 has none.

## What was tried

On 2026-11-30, with the 8.16.2 command line, on throwaway local remotes. Nothing was pushed. HTBS's own `.cgs` was not available, so it was not tested. `lib` stands for any dependency.

With `tag`:

| Case | Result |
|---|---|
| `bootstrap`, `lib` not private | **Fails**, even in an empty folder: "2 commits on a detached HEAD that no remote has". No State is written. |
| `bootstrap`, `lib` with `private = true` | Works, detached at the tag. Commit and push of the root still work. |
| then `checkout <new branch>` | **Fails halfway**: the root has moved, `lib` has not. `checkout main` then fails too. |
| the same, after a `git fetch` in `lib` | **The pin is lost without a warning**: `lib` moves to `main`, and `status` says `errors=0`. |
| a second `initialise`, `lib` private | **Refused**, with the same "no remote has" message. |
| nested `initialise`, tool declared with a tag and checked out on it | **Fails**: "did not produce a READY tree". |
| the same, tool checked out on `HT-BETA` | `READY`, but the tool stays on `HT-BETA`, with a warning and a recorded fallback. This also happens if the tag names another version. |
| the root itself on a tag | Works, detached. `commit` is refused. After `branch create <name>` and `checkout <name>`, commit and push work. |

Without `tag`:

| Case | Result |
|---|---|
| `default_branch = "HT-BETA"` typed on `lib`, private or not | Works, on the branch. `checkout` of another branch leaves it there. It follows the branch, so it is not a fixed version. |
| the running tool, private, declared and checked out on `HT-BETA` | Nested `initialise` is `READY`, with no fallback. |
| `release freeze`, then `release load <n> --workspace <name>` after the remotes moved on | Works. Every repository is at its recorded commit **and on its branch**, behind its remote. `checkout <new branch>`, commit and push then work for the root; the private dependency stays where it was. Without `--workspace`, the code detaches every repository by design (not run). |

## Why `tag` fails

- `_reaim_parents` (`orchestre/installer.py`) does not skip entries with a tag. After cloning, it marks every non-private one to be cloned again on `<project>_<branch>`.
- `local_only_commit_count` (`git_repo/git_runner.py`) only looks at remote-tracking branches. A fresh clone of a tag has none, so all its commits look unpublished. This blocks the second clone above, and a second `initialise`. Fixing only this check would be worse: the first bug could then replace the pinned version.
- `resolve_propagated_ref` (`git_repo/git_branch.py`) sends a private, read-only entry to its `default_branch` on `checkout`, even if it declares a tag. From reading the code, a non-private one loses its tag too.
- `RunningInstall._record` (`orchestre/running_install.py`) compares the current branch with the tag's name. They never match when detached, and it records a branch with no name.

In a nested install, the pin also cannot choose the tool's version. The tool is cloned by hand first, and `initialise` never moves it (NestedInstall D2). So the install instructions must name the same version as the `.cgs`.

## Options

| | Fixed by the `.cgs` alone? | Can develop from it? | Work needed |
|---|---|---|---|
| **A.** Pin `HT-BETA` | No, it moves. Only the State records the commit. | Yes | None |
| **B.** Pin a release branch, one per version (for example `release-8.17.0`), never moved | Yes, if nobody moves it. Protect it on GitHub. | Yes, from a new branch | Create and protect the branch |
| **C.** Reload a release: `release load --workspace`, or `bootstrap` from its `.gts` | No, it needs the State. It is the exact record of the whole tree. | Yes, from a new branch | A release. It makes a new standalone workspace, not a nested install. |
| **D.** Fix `tag` in a `.cgs`, still detached | Yes, if the tag is never moved | Only after creating a branch | Fix the four causes, with tests |
| **E.** D, plus a key that starts a local branch at the tag | Yes, if the tag is never moved | Yes, directly | D, plus a change to the `.cgs` format, for ORX to decide. Reusing a shared branch name would leave that branch behind its remote, so the name must be new. |

"Can develop from it" is about Git. With `private = true`, HTBS's cgitsync commands never commit to the tool. To change the tool, use a ComplexGitSync development workspace: start a branch at the pinned version, release the change, then move HTBS's pin.

## Suggested

1. **For HtbsReady: B, with C as the exact record.** Neither needs a code change. HTBS types the release branch as `default_branch` on the tool's entry, with `private = true`. The hand clone uses the same branch. HTBS's own State records the tool's commit, so a moved branch can be detected. A fix gets a new release branch, and HTBS changes its pin.
2. **D as a separate ticket**, not needed for HtbsReady if B is chosen. Until it is done, do not use `tag` in HTBS's `.cgs`. If ORX prefers a tag pin, D must come before HtbsReady. At the least, `tag` should be refused by name where it does not work: losing a pin silently is not acceptable for a bit-for-bit rerun.
3. **Not E for now.** Using a fixed version and developing from it are separate needs, and a new branch already covers the second.

## Asked of ORX

- Choose the form of the pin, and write it in HtbsReady §1.3. If it is B, also choose the branch name, who creates it, and who may push to it.
- Place D on the roadmap, or after it.
- Add these checks to HtbsReady §1.2, using HTBS's real `.cgs` and the chosen pin:
  - After `HT-BETA` has moved on, a new install gets the same tool commit, and the State records it.
  - Nested `initialise` ends `READY` with no fallback on the tool, and so does a second run.
  - `checkout` to a new branch and back leaves the tool at the same commit.
  - In a ComplexGitSync development workspace, a new branch started at the pinned version can be committed and pushed.

For ORX to place on the HTBS roadmap, before HtbsReady.
