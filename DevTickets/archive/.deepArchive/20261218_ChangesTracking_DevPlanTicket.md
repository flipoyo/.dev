# ChangesTracking — load `changes`, the author `flipoyo`, and the gates that enforce PaperSpec R1–R3

*Created: 2026-12-18*

*Branch: main*

## Abstract — read this first

**What this document is.** The plan of the first ticket of `taki2026-essd`.
It makes the paper's LaTeX able to carry tracked changes, and makes the rule
"an agent writes only through `changes`, as `flipoyo`, and never names
itself" checkable by a machine.

**Why it exists.** [PaperSpec.md](../../../.localSpec/PaperSpec.md) R1–R3
already bind every agent, but `main.tex` does not load `changes` yet. No agent
can obey R1 until it does, and only an orchestrator reading by eye catches a
breach of R1 or R3.

**What you will find.** The deliverables, the one direct edit this ticket is
allowed, the gates, the known traps of the package, the decisions for the
owner, and the lane.

**Who it is for.** The worker and the orchestrator of `implement
ChangesTracking`, and the owner answering the decisions.

**What you need to do with it.** Answer *Decisions for the owner* first. Then
implement in one lane.

```mermaid
graph TD
    P["main.tex preamble<br/>\usepackage{changes}<br/>\definechangesauthor: flipoyo, mtaki, dgoetz"] --> B["pixi run build-paper<br/>(draft, changes shown)"]
    P --> F["pixi run build-final<br/>(changes accepted, view only)"]
    K["check_tracked_changes.py<br/>R1: reject markup = HEAD<br/>R2: id=flipoyo only<br/>R3: no agent name"] --> T["check_tracked_changes.py"]
    H["commit-msg hook<br/>R3: no trailer, no name"] --> T
    T --> ORX["orchestrator gate of implement"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class P,K,H here;
```

---

## 1. Deliverables

1. **The preamble of `main.tex`** loads the package and defines the authors:

   ```latex
   \usepackage[markup=bfit,commentmarkup=margin,ulem={normalem}]{changes}
   \definechangesauthor[name={flipoyo}, color=orange]{flipoyo}
   \definechangesauthor[name={mtaki}, color=violet]{mtaki}
   \definechangesauthor[name={dgoetz}, color=olive]{dgoetz}
   ```

   `ulem={normalem}` keeps `\emph` in italics. Without it `ulem` turns every
   `\emph` of the paper into an underline. `commentmarkup=margin` keeps the
   paper's own `\todo`: the default loads `todonotes`, which defines `\todo`
   too (found at the first build). The owner's answers (section 4) set the
   other options, the extra authors and `\listofchanges`, which sits before
   `\end{document}`.

2. **`pixi.toml`** gains `build-final`, a PDF with every change accepted,
   for viewing only:
   `latexmk -pdf -interaction=nonstopmode -halt-on-error -jobname=main-final -usepretex='\PassOptionsToPackage{final}{changes}' main.tex`.
   It never rewrites `main.tex`. The paper's pixi tasks never name the
   checker or the hook (PaperSpec R3: no agentic reference traceable from the
   sources). Both run from `.agent/`:
   `python3 -I .agent/.local/.dev/scripts/check_tracked_changes.py` and
   `.../scripts/install_hooks.py`. The latter installs the commit-msg hook in
   the paper repository's `.git/hooks/` (untracked) and in each writable
   mount.

3. **`.agent/.local/.dev/scripts/check_tracked_changes.py`** (stdlib only, run
   with `python -I`). It compares each changed `.tex` file with `HEAD` and
   fails on:
   - **R1.** Rejecting only the markup added since `HEAD` does not give back
     the file at `HEAD`. Rejecting means `\added{x}` gives nothing,
     `\deleted{x}` gives `x`, and `\replaced{a}{b}` gives `b`; `\comment` and
     `\highlight` are taken out. Balanced braces are parsed, not matched with
     a regex.
   - **R2.** A new `changes` macro without `[id=flipoyo]`, or with another id.
     A new `\definechangesauthor`.
   - **R3.** A word from the deny list in the diff or in any tracked file of
     the paper repository, or a staged `.gitignore` that names a mount. The
     list (`Claude`, `Anthropic`, `GPT`, `OpenAI`, `Copilot`, `Gemini`,
     `Mistral`, `agent`, `agentic`, `.agent`, case-insensitive) is read from a
     file under `.agent/`, so the paper repository never holds it.

   `--allow-preamble` lets this ticket's own preamble edit through. No other
   use is allowed.

4. **`.agent/.local/.dev/scripts/hooks/commit-msg`.** It refuses a message
   with `Co-Authored-By`, `Generated with`, an agent `Signed-off-by`, or a
   name from the deny list.

5. **Tests** of the checker and the hook, on fixtures written to a temporary
   directory. Each test passes a good file and fails a bad one: an edit
   outside markup, a reflowed line, a missing id, a foreign id, a name in a
   `%` comment, a trailer.

6. **[CLAUDE.md](../../../.claude/CLAUDE.md)**: step 5 of `implement` names
   the checker as the orchestrator's first gate.

## 2. The one direct edit

The preamble lines of deliverable 1, and the one line `\listofchanges` before
`\end{document}` (the owner's answer to decision 5), are the only direct edit
to `main.tex` this ticket makes. The owner approves this exception by
approving the ticket. Nothing else in the text changes. The orchestrator
checks that the diff of `main.tex` has exactly those lines and nothing else.
`--allow-preamble` lets through exactly those lines: the `changes` package
load without `final`, a `\definechangesauthor` for `flipoyo`, `mtaki` or
`dgoetz`, and `\listofchanges`.

## 3. Known traps of `changes` v4.2.1

| Trap | What to do |
|---|---|
| `ulem` redefines `\emph` | `ulem={normalem}` (deliverable 1) |
| `\deleted` or `\replaced` around `\cite`, math or `\ref` | compile a test sentence of each kind; document what fails in PaperSpec R1 |
| markup in `\section{}` or `\caption{}` (moving arguments, PDF bookmarks) | the same test; if it breaks, R1 forbids it there and a `\comment` is used beside it |
| a macro across `\par` | forbidden by R1; the checker flags a blank line inside a macro argument |
| the existing `\todo` and `\note` macros | `changes` loads `todonotes` by default, whose `\todo` clashes. Fixed by `commentmarkup=margin` (tested) |

## 4. Decisions for the owner

Ask each with `AskUserQuestion` before the first edit.

1. **Markup style.** The default (added text in colour and underlined,
   deleted text struck out), or `markup=bfit`, `markup=nocolor`?
2. **Colour of `flipoyo`.** Orange is proposed, away from the blue links and
   the red `\todo`.
3. **The co-authors.** Do Mariam Taki and Damien Goetz get ids of their own
   (`mtaki`, `dgoetz`) for their Overleaf edits, or does the package carry
   only agent work?
4. **`.bib`.** May an agent append a new entry, which `changes` cannot mark,
   when a `\cite` inside `\added` needs it? Never change an existing entry.
5. **`\listofchanges`.** Show the list of changes at the end of the draft PDF,
   or not?
6. **Accepting changes.** Do the authors accept on Overleaf by hand, or with
   `pyMergeChanges.py`, run by the owner only?

### Owner's answers (2026-12-18)

| # | Decision | Answer |
|---|---|---|
| 1 | Markup style | `markup=bfit` |
| 2 | Colour of `flipoyo` | orange |
| 3 | Co-authors | add `mtaki` and `dgoetz`. The worker chose their colours: violet and olive. |
| 4 | `.bib` | an agent may append a new entry, and never change an existing one |
| 5 | `\listofchanges` | yes, at the end of the draft PDF |
| 6 | Accepting changes | by hand on Overleaf. `pyMergeChanges.py` is not used. |

### Results of the tests of section 3

Recorded in [PaperSpec.md](../../../.localSpec/PaperSpec.md) R1, *What was
tested*. In short: markup around `\cite`, math and `\ref` compiles. Markup in
a title or caption compiles but prints the author id there. `\todo` clashed
with `todonotes`, fixed by `commentmarkup=margin`.

## 5. Lanes

**One lane.** Deliverables 1, 2 and 6 touch `main.tex`, `pixi.toml` and
CLAUDE.md. Deliverables 3–5 sit in `.agent/.local/.dev`, which a worktree
does not copy. Splitting the work would not make it faster, and the
orchestrator would check two halves of one rule apart.

| Wave | Work | Gate |
|---|---|---|
| 1 | deliverables 3–5 (checker, hook, tests) | tests pass |
| 2 | deliverables 1–2 (preamble, pixi tasks), then 6 | `build-paper` and `build-final` succeed; the checker passes with `--allow-preamble`; the trap table is filled in |

## 6. Done when

- `pixi run build-paper` shows a test `\replaced[id=flipoyo]{a}{b}` in
  orange, and `pixi run build-final` shows only `a`. The test is then
  reverted, so it never reaches `main`.
- The checker fails on each bad fixture and passes on the
  committed tree.
- The hook refuses a message with a trailer.
- No tracked file of the paper repository contains a name from the deny list.
