# CommitMessageQuotes — `cgitsync commit` refuses a message that holds an apostrophe, a double quote or a bare dollar sign

*Created: 2026-12-02*

*Branch: CGS-ALPHA*

> **From the owner, ORX, 2026-12-02**, at `update agent`: AgentConduct §2 now says a commit message holds **no quote
> character**, because the owner commits it from a shell. This project's checker refuses only the backtick and `$(`.
> `update agent` may not change `src/`, so the owner asked for this ticket, in pile 2. It is on no roadmap. The agents
> already follow the rule, and the digest states it.

## Abstract — read this first

**The one-line version.** Make `CommitMessageRule` refuse an apostrophe, a double quote and any `$`, each named, as it
refuses the backtick today.

**What this document is.** One step, its acceptance, the lanes, and the decisions.

**Why it exists.** `tree/commit_message.py` (`CommitMessageRule.violations`) refuses `` ` `` and `$(`. A message written as
`the file's version` or `fix "x"` still breaks the owner's shell: the apostrophe or the quote ends or opens a string.
The pattern now names all four characters (AgentConduct §2).

**Who it is for.** DEV2, and the orchestrator.

**What you need to do with it.** Answer §4, then do Q1.

```mermaid
graph LR
    T["CommitMessageQuotes<br/>YOU ARE HERE"] --> Q1["Q1 violations() names<br/>', double quote, $"]
    Q1 --> Q2["Q2 the digest and cgitsync-dev.md<br/>say the tool enforces it"]
```

---

## 1. Steps

- **Q1. The refusal.** In `CommitMessageRule.violations`, replace the `` ` `` and `$(` tests by one test per character
  AgentConduct §2 names: `'`, `"`, `` ` `` and `$`. Each is named in the message, with the reason (a shell opens, ends
  or expands a string) and a rewrite hint (write `the version of the file`, not `the file's version`). It applies in a
  tree that adopts DevSpec, as today, to `cgitsync commit` and to the release commit.
- **Q2. The words.** `digest.md` line "`cgitsync commit` refuses a message that breaks that rule" lists the four characters.
  The user guide's passage on the commit rule lists them. `CHANGELOG.md` names the change. The PDFs are rebuilt.

## 2. Acceptance

- `test_commit_message.py`: each of the four characters, alone, is refused and named; a message holding none passes;
  `$` in a message that has no `(` is refused; a message already refused for its prefix lists both problems.
- `cgitsync commit "cgitsync-9.0.0 the file's version"` exits non-zero before anything is committed.
- `pixi run lint`, `pixi run test`, and `cgitsync status` with `errors=0`.

## 3. Lanes

One lane. Q1 and Q2 both follow from one test file and one source file, `tree/commit_message.py`, and the words of Q2 depend on
the final wording of its messages, so two lanes would each wait for the other. The size is small, which is not the reason.

## 4. Decisions for the owner

- **QD1. The version.** Recommended: `9.0.1`, a patch: a message that was accepted is now refused, and no command or
  branch changes. The other choice is a minor, since a user's habit breaks.
- **QD2. A tree that does not adopt DevSpec.** Recommended: unchanged, the rule applies only where it applies today.
