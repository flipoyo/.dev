# MergeIntoOpenLine — a `merge --into` refused for a line the tree has not opened names `cgitsync branch create`

*Created: 2026-12-02*

*Branch: HT-BETA*

> **Ticket update — 2026-12-02, ORX: the naming answer below is reversed.** The owner decided later that day that a
> shared dependency is on `<project>_<branch>` with no exception for `main` (request
> [strict-derived-branch](../archive/.closedUserTicket/20261202_strict-derived-branch.md), carried by
> [StrictDerivedBranch](HT-BETA_1-3_DEV2_StrictDerivedBranch_DevPlanTicket.md)). So on CaWaQS's `main` a library's line
> is `cawaqs_main`, not `cawaqs`. Everything below that says "`<project>` on `main`" or names a library's `cawaqs`
> branch reads `<project>_main` and `cawaqs_main` once StrictDerivedBranch is released. §1 is kept as it was checked,
> with 8.18.1. This ticket waits for StrictDerivedBranch. Its point, a refusal that names `cgitsync branch create`,
> holds under either rule.

> **From the owner, ORX, 2026-12-02** (short ticket [SharedMainLine](../archive/.closedUserTicket/20261202_SharedMainLine.md),
> filed by CaWaQS's development workspace and closed with this ticket). The request found a refusal and read it as a
> gap in the branch-naming rule. ORX's answers:
> - **S1 is not taken.** On project `main`, a shared repository stays on `<project>` (`cawaqs`), as RootBareBranch Q1
>   decided. The merge goes into that line, not into the library's own `main`, which the tree does not show.
>   `merge` already derives its targets from the GitTree, as `checkout` and `branch create` do.
> - **The gap is the refusal's wording.** It says "Create the branch where the work is" and names no command.
>   This ticket makes it name `cgitsync branch create <target>`, which opens the line in every repository, the root
>   included. That one line also answers S2 (19 refusals, one per repository).
> - On the HTBS roadmap: DEV2, **before PinToolVersion**, so the release HTBS pins carries it. HTBS does not need
>   the change itself, because its `.cgs` declares CaWaQS `private = true`.

> **Re-ranked — 2026-12-02, ORX: `1-3` became `2-11`, after the goal.** The merge protocol already works with
> cgitsync 8.18.1: open the line with `cgitsync branch create <target>`, then `merge --into <target>`. CaWaQS adopts
> it on its own side (its ticket MainMergeReadiness): it opens `cawaqs` in every library first, makes its build
> scripts take `cawaqs` as a library's line for CaWaQS's `main` as the GitTree does, and, by convention, keeps each
> library's own `main` in sync with `cawaqs`. Nothing waits for this ticket any more, so it is polish: the refusal's
> words (M1), and a user-guide paragraph that states the protocol and that convention (M2).

## Abstract — read this first

**The one-line version.** `merge 4X --into main` refuses in a tree that never opened its `main` line. One
`cgitsync branch create main` fixes that. The refusal must say so.

**What this document is.** What was checked, one step (M1, the refusal and its words), the user-guide paragraph
(M2), and the acceptance.

**Why it exists.** CaWaQS's tree (root on `4X`, 17 libraries and `scripts` on `cawaqs_4X`) cannot merge `4X` into
`main`. Its libraries hold no `cawaqs` branch and its root holds `main` only from its remote. Nobody ever ran
`branch create main` in that tree. The refusal lists each repository and names no way out, so the user concluded
the naming rule was wrong.

**Who it is for.** DEV2, who implements it, and the orchestrator, who quotes it.

**What you need to do with it.** After the HTBS goal, do M1 and M2. No decision is open.

```mermaid
graph LR
    R["merge 4X --into main<br/>refused: no 'cawaqs', no local 'main'"] -->|"today: no command named"| U["user reads it as<br/>a naming-rule bug"]
    R -->|"M1: names it"| B["cgitsync branch create main<br/>lib: cawaqs at its main's tip<br/>root: main from origin/main"]
    B --> M["merge 4X --into main<br/>lib: cawaqs <- cawaqs_4X<br/>root: main <- 4X"]
    T["MergeIntoOpenLine<br/>YOU ARE HERE"] -.-> R

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class T here;
```

---

## 1. What was checked (2026-12-02, cgitsync 8.18.1)

A throwaway tree of CaWaQS's shape on local bare remotes: project `cawaqs` on `4X`, a root with `main` and `4X`, and
a library with `main` and `cawaqs_4X`, each development branch one commit ahead of `main`.

| Step | Result |
|---|---|
| `merge 4X --into main` | Refused: `lib: no branch 'cawaqs'; cawaqs: no branch 'main'. Create the branch where the work is, then run this again` |
| `branch create main`, from `4X` | The library gets `cawaqs` at the tip of its own `main` (CheckoutBareTip, reported). The root gets `main` |
| `merge 4X --into main` again | Plan `lib: cawaqs <- cawaqs_4X` and `cawaqs: main <- 4X`, both fast-forwards. Merged. The library's own `main` is not moved |

So the derivation is consistent across `checkout`, `branch create` and `merge`. `MergeTarget.refuse`
(`tree/operations/merge_target.py`) is right to refuse, because the command never creates its own target (a missing
branch is as likely a typing mistake). It is wrong only in not naming the command that opens the line.

## 2. Steps

### M1. The refusal names `cgitsync branch create <target>`

- When `--into <target>` is a project branch the tree can open, the refusal says, once for the whole tree:
  `cgitsync branch create <target>`, then run the merge again. The tree can open it when the root holds `<target>`,
  locally or on its remote, and every other repository is missing only its derived branch for it
  (`GitTreeBranches.target`). This covers both `no-target` (a library without `cawaqs`) and `no-local-target` (a root
  with only `origin/main`), and it is one line, not one per repository.
- When the root does not hold `<target>` anywhere, the refusal stays as it is: that is the typing-mistake case.
- `merge --into` still creates nothing. `--dry-run` prints the same line.
- The per-repository `git -C <path> branch <target> origin/<target>` block of MergeIntoLocalTarget stays for a
  repository that `branch create` would not open.

### M2. The user guide says how a line is opened before its first merge

In `docs/Text/user_guide.tex`, under `merge --into`: a tree that has never been on `<target>` opens it with
`cgitsync branch create <target>` first. In a library, the line for project `main` is `<project>_main` (StrictDerivedBranch),
started at the tip of the library's own `main`, and the merge goes there. The library's own `main` is the library's, not the
project's. `cgitsync` never moves a library's own `main`. A project that wants it to follow, as CaWaQS does by
convention (each library's `main` kept in sync with `cawaqs_main`), does that in the library, after its release. That is
not a `cgitsync` step. `CHANGELOG.md` names the change. The PDFs are rebuilt.

## 3. Acceptance

- An integration test of CaWaQS's shape: the refusal names `cgitsync branch create main`. After running it,
  `merge 4X --into main` fast-forwards the root's `main` and the library's `cawaqs`, and leaves the library's own
  `main` where it was.
- A target the root does not hold, such as `--into mian`, is refused with today's wording, and nothing is created.
- The existing `merge --into` tests (`test_merge_into.py`) pass unchanged, or change only in the words of the
  refusal.
- `pixi run lint`, `pixi run test`, and `cgitsync status` with `errors=0`.

## 4. Decisions for the owner

None open. Answered by ORX on 2026-12-02: the line for project `main` keeps the name `<project>` (no change to the
branch-naming contract); the ticket changes the refusal and the user guide, not the derivation; S2 is answered by
M1's single line, with no `--track` option.
