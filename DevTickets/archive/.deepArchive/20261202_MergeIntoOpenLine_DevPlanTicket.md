# MergeIntoOpenLine — a `merge --into` refused for a line the tree has not opened names `cgitsync branch create`

*Created: 2026-12-02*

*Branch: HT-BETA*

> **Implemented — 2026-12-02 (`cgitsync-9.0.1`), by a worker and a launched orchestrator; no decision was open.** M1 and M2
> as written, with two differences. *(1)* The root counts as holding the target when its plan says so, or when one read-only
> `ls-remote` finds it on its remote; that probe runs only on the refusal path and an offline failure is read as no. *(2)* The
> `--dry-run` note reads the plans only, so a single-branch clone whose root has no remote-tracking ref for the target gets
> the note on the real refusal and not in the dry run; the user guide does not say so yet. The new tests are in
> `tests/integration/test_shared_main_branch_trees.py`.

> **From the owner, ORX, 2026-12-02** (short ticket [SharedMainLine](../archive/.closedUserTicket/20261202_SharedMainLine.md),
> filed by CaWaQS's development workspace, and request [main-is-shared](../archive/.closedUserTicket/20261202_main-is-shared.md)).
> This ticket was reworked several times that day as the naming rule was settled. Its final form:
> - **The naming rule is SharedMainBranch's**, which comes first. On the project's `main` a shared repository is on its
>   own `main`, so `merge 4X --into main` merges `cawaqs_4X` into each library's `main`. That is what SharedMainLine
>   S1 asked.
> - **This ticket changes the refusal**, not the derivation. A tree often holds a target only on its remote: CaWaQS's
>   root and its 18 libraries have `origin/main` and no local `main`. Today the refusal lists one
>   `git -C <path> branch main origin/main` per repository. It must name the one command that opens the line
>   everywhere, `cgitsync branch create main`. That also answers SharedMainLine S2.
> - **Placement (owner):** DEV2, rank 1-4 on the [HTBS roadmap](../Roadmap/HTBS_Roadmap.md), after SharedMainBranch
>   and before PinToolVersion. CaWaQS's merge waits for both. HTBS does not need it itself, because its `.cgs`
>   declares CaWaQS `private = true`.

## Abstract — read this first

**The one-line version.** `merge 4X --into main` refuses when the target line is not open locally. One
`cgitsync branch create main` opens it in every repository. The refusal must say so.

**What this document is.** What was checked (§1), the step (M1), the user-guide paragraph (M2), and the acceptance.

**Why it exists.** A refusal that names no way out, or nineteen ways, is read as a bug in the tool. It was, on
2026-12-02: CaWaQS read it as a gap in the naming rule, which started SharedMainLine.

**Who it is for.** DEV2, who implements it, and the orchestrator, who quotes it.

**What you need to do with it.** Wait for SharedMainBranch, then do M1 and M2. No decision is open.

```mermaid
graph LR
    S["SharedMainBranch:<br/>a library's main line is main"] --> R["merge 4X --into main<br/>refused: main only on the remotes"]
    R -->|"M1: names it"| B["cgitsync branch create main<br/>local main from origin/main,<br/>root and libraries"]
    B --> M["merge 4X --into main<br/>lib: main <- cawaqs_4X<br/>root: main <- 4X"]
    T["MergeIntoOpenLine<br/>YOU ARE HERE"] -.-> R

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class T here;
```

---

## 1. What was checked (2026-12-02, cgitsync 8.18.1)

A throwaway tree of CaWaQS's shape on local bare remotes: project `cawaqs` on `4X`, a root with `main` and `4X`, and
a library with `main` and `cawaqs_4X`.

| Step | Result |
|---|---|
| `merge 4X --into main` | Refused, naming each repository: `Create the branch where the work is, then run this again`, and no command |
| `branch create main`, from `4X` | Every repository gets its line for `main` (in 8.18.1 the library's was `cawaqs`; after SharedMainBranch it is its own `main`, created locally from `origin/main`) |
| `merge 4X --into main` again | Planned and merged, as fast-forwards |

`MergeTarget.refuse` (`tree/operations/merge_target.py`) is right to refuse: the command never creates its own
target, since a missing branch is as likely a typing mistake. It is wrong only in not naming the command.

## 2. Steps

### M1. The refusal names `cgitsync branch create <target>`

- When `--into <target>` is a project branch the tree can open, the refusal says, once for the whole tree:
  `cgitsync branch create <target>`, then run the merge again. The tree can open it when the root holds `<target>`,
  locally or on its remote. This covers both `no-local-target` (only `origin/<target>`) and `no-target` (a shared
  repository's `<project>_<target>` not created yet), in one line.
- When the root does not hold `<target>` anywhere, the refusal stays as it is: that is the typing-mistake case.
- `merge --into` still creates nothing. `--dry-run` prints the same line.

### M2. The user guide says how a line is opened before its first merge

In `docs/Text/user_guide.tex`, under `merge --into`, say:
- A tree that has never been on `<target>` opens it with `cgitsync branch create <target>` first.
- On the project's `main`, a shared repository's line is its own `main` (SharedMainBranch), so the merge writes
  into the library's `main`, the line every project shares.

`CHANGELOG.md` names the change. The PDFs are rebuilt.

## 3. Acceptance

- An integration test of CaWaQS's shape, after SharedMainBranch: the refusal names `cgitsync branch create main`.
  After running it, `merge 4X --into main` merges the root's `4X` into `main` and the library's `cawaqs_4X` into its
  own `main`.
- A target the root does not hold, such as `--into mian`, is refused with today's wording, and nothing is created.
- The existing `merge --into` tests (`test_merge_into.py`) pass, or change only in the words of the refusal.
- `pixi run lint`, `pixi run test`, and `cgitsync status` with `errors=0`.

## 4. Decisions for the owner

None open. Answered by ORX on 2026-12-02:
- the naming rule is SharedMainBranch's;
- this ticket changes the refusal and the user guide;
- S2 is answered by M1's single line, with no `--track` option;
- it sits before CaWaQS's merge, on the HTBS roadmap.
