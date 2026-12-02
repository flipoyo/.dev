# CgsPinForMain — the `cgs` environment pins the ComplexGitSync release whose `merge --into main` plans each library's own `main`

*Created: 2026-12-02*

*Branch: 4X*

> **Dropped — 2026-12-02, owner's decision.** No ComplexGitSync release is needed. `cgitsync` 8.18.1 already derives
> `cawaqs` as each library's line for CaWaQS's `main`. The merge was blocked only because no library had that
> branch: `cgitsync branch create main` opens it, and the merge then plans and runs (checked on a throwaway tree of
> the same shape). The owner set the convention that makes it the reference: a library's branch for a project is
> named after the project, and its `main` is kept in sync with `cawaqs`. That work is
> [MainMergeReadiness](../openTickets/4X_1-2_DEV1_MainMergeReadiness_DevPlanTicket.md). The request SharedMainLine
> was answered in ComplexGitSync with no change to the naming rule.

> **From the owner, 2026-12-02** (short ticket
> [merge-4XintoMain](../archive/.closedUserTicket/20261202_merge-4XintoMain.md), answer through
> `AskUserQuestion`): the blocker is sent to ComplexGitSync as a request, and the roadmap waits for its release.
> This is DEV1's third ticket on the [Merge4XIntoMain roadmap](../Roadmap/Merge4XIntoMain_Roadmap.md). It waits
> for nothing in CaWaQS, only for that release.

## Abstract — read this first

**The one-line version.** When ComplexGitSync's `HT-BETA` ships
[SharedMainLine](../dependencies/ComplexGitSync/HT-BETA-20261202_SharedMainLine.md), the `cgs` environment moves its pin to
that release, and the dry run of the owner's merge must then plan `main <- cawaqs_4X` for every library.

**What this document is.** The steps (§1) and acceptance (§2) of moving one pin, and the decision left to the
owner (§3).

**Why it exists.** With cgitsync 8.18.1, `pixi run cgitsync merge 4X --into main --dry-run` plans
`cawaqs <- cawaqs_4X` for the 17 libraries and `scripts`, and refuses: no branch `cawaqs` exists there. Nothing
in CaWaQS can fix that, and CaWaQS does not work around it (roadmap §7, rule 5).

**Who it is for.** DEV1, and ORX at gate G3.

**What you need to do with it.** Wait for the release, then answer §3 and follow §1.

```mermaid
graph LR
    D["dependency/CGS/<br/>SharedMainLine"] -->|"ORX transfers"| C["ComplexGitSync HT-BETA<br/>release"]
    C --> P["pixi.lock: cgs env<br/>on that release"]
    P --> Dry["dry run: main <- cawaqs_4X<br/>for each library"]
    Dry -->|"G3"| M["Merge4XIntoMain (ORX)"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class P here;
```

---

## 1. Steps

- **P1. Move the pin.** `pixi update -e cgs complexgitsync` (the command `pixi.toml`'s header names), so that
  `pixi.lock` names the `HT-BETA` commit that carries SharedMainLine. `pixi run cgitsync --version` prints it.
- **P2. Dry run.** From the cawaqs root, `pixi run cgitsync merge 4X --into main --dry-run`. The plan must read
  `<library>: main <- cawaqs_4X` for the 17 libraries and `scripts`, and `cawaqs: main <- 4X` for the root. It
  must touch no private repository. If the root and the libraries have no local `main` yet, the refusal names
  the command for each. That is expected, and step M1 of Merge4XIntoMain answers it.
- **P3. Gates.** `pixi run cgitsync status` (`errors=0`), `pixi run build`. The orchestrator decides whether a
  change to `pixi.lock` alone is a release (PD1).

## 2. Acceptance

- `pixi.lock` pins the release, and P2's plan is copied into the history ticket.
- The roadmap is updated in the change that archives this ticket: its node `done`, G3 dated.

## 3. Decisions for the owner

- **PD1. Is a new `cgs` pin a CaWaQS release?** Recommended: a patch, as cawaqs 4.3.2 was for the `cgs`
  environment. The other choice is no release, since CaWaQS never depends on ComplexGitSync and its build does
  not change.
