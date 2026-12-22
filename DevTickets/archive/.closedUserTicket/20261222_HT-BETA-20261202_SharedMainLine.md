One generic proposal for ComplexGitSync HT-BETA, seen with cgitsync 8.18.1 (HT-BETA `7f095c4`), 2026-12-02. It stands on ComplexGitSync's own model. The workspace where the need was observed is cited only as an example: it uses ComplexGitSync as a development tool, and its roadmap waits for this release only because its owner chose to test `merge` on it.

| # | Proposal | Kind |
|---|---|---|
| S1 | A shared repository's line for the project's `main` is its own `main` | a gap in the branch-naming rule |
| S2 | One refusal lists every repository that lacks a local target | ergonomics, for consideration |

## S1. A shared repository follows its own `main` when the project is on `main`

Since RootBareBranch (8.11.1), every repository that is not private takes `<project>_<b>` for the project branch `<b>`. The derivation goes through `git_branch.private_local_branch`, whose rule is `main -> <project>`, `<b> -> <project>_<b>`. For a private/local repository that is right: its `main` is an empty skeleton, and the project's settings live on `<project>`. For a shared repository (a library, a Parent's dependency) it is wrong: its `main` is the published line every project shares, and no branch named `<project>` exists there.

Observed, in a tree whose root is on `4X` and whose 17 libraries and `scripts` are on `cawaqs_4X`:

```text
$ pixi run cgitsync merge 4X --into main --dry-run
plan_order=scripts: cawaqs <- cawaqs_4X (no such branch here — would refuse) -> libwet: cawaqs <- cawaqs_4X … -> cawaqs: main <- 4X (no local branch here, only the remote's — would refuse)
refused=true
  scripts: no branch 'cawaqs'
  …
```

So a project cannot bring a development line back to its published line with `merge --into main`, which is the most common merge there is. The same derivation is presumably what `checkout main`, `branch create`, `push` and a bootstrap on `main` use.

- For a repository that is not private, the project branch `main` maps to the repository's own `main`. Its `fallback_branch` may be the better source if it can name something other than `main`; the rule should say which.
- Every other project branch `<b>` keeps `<project>_<b>`.
- Private/local repositories keep `main -> <project>`.
- The reverse, `merge main --into <b>`, then derives `<project>_<b> <- main` for the same repositories.
- Document it with the branch-naming rule, and add the case to the tests of `merge --into` and `checkout`.

## S2. One refusal for every missing local target

`merge --into main` refuses a target only the remote holds, naming `git -C <root> branch main origin/main` (MergeIntoLocalTarget, 8.8.2). Once S1 is in, a tree of 19 repositories will refuse 19 times over. The refusal already lists each repository. Proposed: also print the commands as one block a user can copy, or offer `--track` to create every missing local target from its remote in the same run. The refusal itself stays the default.

Needed by: a development workspace's own merge of its `4X` line into `main` (example: CaWaQS's Merge4XIntoMain roadmap, gate G3).

*Transferred 2026-12-22 to ComplexGitSync: `ComplexGitSync_HT-BETA`, `DevTickets/shortTickets/HT-BETA-20261202_SharedMainLine.md` (`transfer ticket`, from MetaDevSpace).*
