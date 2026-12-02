A generic proposal for ComplexGitSync HT-BETA, seen with cgitsync 9.0.2 (HT-BETA-v9.0.2, `da22647`), 2026-12-02. The workspace is cited only as an example.

| # | Proposal | Kind |
|---|---|---|
| P1 | A node whose checked-out branch is not the one its snapshot records is not `[ALIGNED]` | a defect |
| P2 | A way to take the live branches back into the snapshot after Git commands run by hand | a missing escape |
| P3 | `commit` and `push` refuse, or warn, while the snapshot and the tree disagree on a branch | a gap |
| P4 | A pending self-history record is not lost when an Operating Space is retired | a gap |

## What happened

An Operating Space was bootstrapped from a `.cgs` whose branch map was the `4X` line: root on `4X`, libraries on `<project>_4X`, private repositories on `<project>_4X`, memory on `ComplexGitSync_<project>_4X`. The owner then closed the line into `main` by hand: `cgitsync checkout main` was refused (local changes) and `cgitsync merge 4X --into main` was refused (five conflicts), so the checkout and the merge were done with plain `git` in every repository, and one commit was made with plain `git commit`.

From then on cgitsync behaved wrongly in that Operating Space, while Git itself was healthy: `git fsck` clean, no merge or rebase in progress, no lock, every repository clean and pushed.

The snapshot (`.cgitsync/state/<hash>.gts`) was the difference. Written by `push` after the hand merge, it still read:

```
cawaqs (root) [ALIGNED] @8c295d5 br=4X fb=main          <- checked out: main @a3e0064
libap (leaf) [ALIGNED] @107f968 br=<project>_4X fb=main  <- checked out: main (16 libraries and scripts alike)
.dev (leaf) [ALIGNED] @5a3feee br=<project>_4X ...       <- checked out: <project> (.claude, .localSpec, omniscience alike)
.memory (leaf) [ALIGNED] @d00a8b3 br=ComplexGitSync_<project>_4X  <- checked out: ComplexGitSync_<project>
```

Every node was marked `[ALIGNED]`, since every commit matched; only the branch names were wrong, in all 28 nodes. A new Operating Space bootstrapped from the updated `.cgs` (`main` everywhere) worked at once, with each node at the same commit as before.

## P1. Alignment compares the branch, not only the commit

`[ALIGNED]` is given when the checked-out commit matches the recorded one. A node checked out on another branch at the same commit is not aligned: the next `commit`, `push` or `merge` acts on the recorded branch, not on the one in the working copy.

- Give such a node a state of its own (for example `[BRANCH-DRIFT] br=4X, checked out main`), shown by `status` and written in the snapshot.
- The tree is not `READY` while one node drifts.

## P2. Take the live branches back, on the owner's word

After a hand `git checkout` or `git merge`, the only way out was a new Operating Space. Offer a command that reads the branch checked out in each repository, shows the change node by node, and on confirmation writes a new snapshot and a ledger entry saying it was taken from the working tree, not from a `.cgs`. A drift it cannot explain (a detached HEAD, a branch absent from the remote) is reported and not taken.

## P3. Refuse to act on a drifted tree

`commit` and `push` should check the live branches against the snapshot before acting, and stop with a message naming the drifted nodes and the P2 command. This is likely the cause still open in P4 of the earlier ticket PairGateOwnerBypass: `push --all` ended `status: ok, pushed: 7` right after a hand checkout and merge, while the remote of every repository but `.memory` stayed where it was. A push planned on branches the working copies were no longer on would do exactly that.

## P4. Pending self-history records are local only

`cgitsync self-history add` wrote its record to `.cgitsync/.self-history/` with `pushed = false`. That folder is the pending half, gitignored, and no later `push` folded it into `.cgitsync/.memory/.self-history`, which did not exist. Retiring the Operating Space would have lost the record of the pair rule for that ticket; it was saved by copying the file by hand into the new Operating Space, where `self-history list` reads it.

- `push` folds pending records into the memory, or says in one line how many records stay pending and why.
- `status` names pending records, so an Operating Space is not retired with records only it holds.

Needed by: a development workspace that closed its `4X` line into `main` by hand (example: CaWaQS 4.4.0, Merge4XIntoMain). Nothing here waits for it: the new Operating Space works, and the record was copied.

Transferred to ComplexGitSync HT-BETA (ComplexGitSync-20261202105554, DevTickets/shortTickets/), 2026-12-02, unchanged. Closed here.
