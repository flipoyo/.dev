# RoadmapReadability — TowardsHTBS rewritten by Operating Space, each ticket saying where it lives and what kind it is, the past moved to an annex

*Created: 2026-12-18*

*Branch: HT-BETA*

> **Roadmap:** [TowardsHTBS](../Roadmap/TowardsHTBS_Roadmap.md), held by ORX (the owner). The plan
> is about the roadmap itself, not about a step: no gate waits for it, and it waits for none. It is
> ready now, ranked 1-8 after the plans already in the pile.

> **From** the short ticket
> [roadmap-readability](../archive/.closedUserTicket/20261218_roadmap-readability.md) (owner,
> 2026-12-18): the roadmap has become almost impossible to read. Nobody can see what is a ticket,
> or in which Operating Space it lives. Clarify it, regroup where possible, write requests saying
> what to simplify, and look at the rationale for the split of tasks between DEV1 and the others.

> **Owner answers — 2026-12-18**, asked while this plan was written:
> - **Layout: by Operating Space.** One short table per Operating Space, saying where its tickets
>   live. The steps and the gates become a column and a timeline graph.
> - **Naming: the `<step>-<rank>_` prefix of a request is kept.** MetaDevSpace (protoTw) gets the
>   duty to keep the numbering coherent on the roadmap after each of its merge requests and
>   actions, and a generated view of where each ticket lives. Request
>   [roadmap-numbering-and-view](../dependencies/MetaDevSpace/roadmap-numbering-and-view.md).
> - **History, settled points and the detail of done tickets go to an annex**,
>   `Roadmap/TowardsHTBS_Log.md`. The roadmap keeps a one-line *Done* list and the open points.
> - **Tooling moves from DEV1 to the owner.** `0-6 synthcase-cawaqs-ht-beta` and
>   `0-7 cawaqs-readme-toolchain` are DEV2's, since DEV2 already holds CawaqsToolchain (applied in
>   this run). DEV1 keeps the twins' content.
> - **A proposal for the shared form** of a roadmap (TICKETLIFECYCLE §8):
>   [roadmap-form](../dependencies/.ticketing/roadmap-form.md).
> - Kept from earlier today, not asked again: the roadmap **stays in adminSys** (MetaDevSpace's
>   plan RoadmapMove, dropped by the owner: DEV1 is used to it).

## Abstract — read this first

**The one-line version.** TowardsHTBS keeps its goal, its gates and its seven section numbers.
Its §3 is rewritten as one short table per Operating Space, each row saying what kind of ticket it
is and where its file lives. Everything past moves to an annex, `TowardsHTBS_Log.md`: the history,
the settled points and the long cells of done tickets. The roadmap then reads in one pass, and
the annex keeps every word.

**What this document is.** What makes the roadmap unreadable, measured (§1); the target shape,
which the orchestrator freezes before any lane (§2); the rationale of the roles (§3); the
acceptance (§4); the lanes (§5); the decisions for the owner (§6); the requests to other places
(§7); what stays out (§8).

**Why it exists.** In five days, 33 rows across 9 projects and 15 history rows piled up in one
518-line file. Each row carries its own history, and a ticket keeps up to three names. The road
to GD (2027-01-06) is now hard to follow, for the owner as ORX and for DEV1.

**Who it is for.** The owner as ORX, who runs it and answers §6. DEV1, who edits the roadmap too
and reads the new layout before it lands (D2). The agents of the `implement RoadmapReadability`
run.

**What you need to do with it.** Answer D1 to D3, then implement. Before the commit, pull `.dev`
again: DEV1 commits to the roadmap the same day, as `b3c0469` did, and their rows must be carried
into the new layout.

```mermaid
graph TD
    O["today: 518 lines, 33 rows,<br/>9 projects, 7 kinds, 3 names per ticket"] --> W0
    subgraph W0["Wave 0: the orchestrator freezes the shape (section 2)"]
        F["section numbers 1 to 7,<br/>the Operating Space list and piles,<br/>columns and kinds, what moves"]
    end
    subgraph WA["Wave A"]
        R["R: TowardsHTBS_Roadmap.md<br/>section 3 by Operating Space,<br/>graph, abstract, one-line cells"]
        L["L: TowardsHTBS_Log.md<br/>history, settled points,<br/>done-ticket detail, word for word"]
        N["N: DevTickets/README.md<br/>the kinds, the annex,<br/>one name after a transfer"]
    end
    F --> R
    F --> L
    F --> N
    R --> G["Gate: rows 1 to 8 quoted,<br/>DEV1 read it (D2), pulled again"]
    L --> G
    N --> G
    MS["request to MetaDevSpace:<br/>numbering, xos road"] -.->|"later: ORX checks<br/>against the view"| G
    TK["proposal to .ticketing:<br/>the form of section 8"] -.-> G

    classDef gate fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class G gate;
```

---

## 1. What makes it unreadable (measured on 2026-12-18, `.dev` at `2d65801`)

| # | Finding | Measure |
|---|---|---|
| F1 | **Seven kinds of item in one table, with no column saying which.** An adminSys plan, an adminSys short ticket, a request not yet transferred, a request transferred and planned elsewhere under another name, another project's own ticket, a request closed here without a transfer, and a ticket split and dropped | 33 rows in §3, the kind only guessable from the wording of the first cell |
| F2 | **No row says where its file lives.** ht-synthcase-1's plans sit in MetaDevSpace's `.dev` (`DevTickets/hosted/ht-synthcase-1/`), RolesClarification in atCGS's pile, HostLevelKeys in sshKeyGen's, the requests here in `dependencies/<OSp>/`; several projects have many dated clones in `~/.cgs/` | 9 projects, 3 kinds of pile, 1 hosted pile |
| F3 | **One ticket, several names.** The request `0-3 synthcase-poc-on-htb1` is the hosted plan `HT-BETA_1-2_DEV1_SynthcasePocOnHtb1`. `1-1` means the request synthcase-molo1-cgs, also the hosted plan `HT-BETA_1-1_DEV1_SynthcaseMolo1Cgs`, and HostLevelKeys's rank in sshKeyGen. `1-4` is a request to sshKeyGen and the rank of PocCheck | 3 meanings of `1-1`, 2 of `1-4` |
| F4 | **Cells hold history and design.** Status cells carry PR numbers, commits, dates and test reports; *What the goal needs* cells restate the tickets | the longest line is 975 characters; 40 lines are over 300 |
| F5 | **The past takes as much room as the present** | 10 of 33 rows are done or split; 15 history rows; 9 settled points |
| F6 | **One fact, five places.** The transfer of `1-1`, `0-3` and `0-5` is written in the abstract, the graph legend, *Stage 0a*, the step-0 and step-1 tables, open point 1 and the history | 7 places |
| F7 | **Design inside the roadmap.** *Stage 0a*'s table of the split twin's places restates AdditionalSpecs §8.13.2 and `0-5`'s plan; TICKETLIFECYCLE §8 says a roadmap holds no design | one 7-row table |
| F8 | **The graph shows steps, not Operating Spaces** | 30 nodes, 3 subgraphs by step |

## 2. The target shape (frozen in wave 0)

The orchestrator checks this section against the live roadmap, pulled again, and commits the
skeleton of the two files (headings only) before wave A. Lanes R and L code against it.

**Kept unchanged, because others cite them:**
- the section numbers **1** roles, **2** names, **3** tickets, **4** gates, **5** shared files,
  **6** working rules, **7** open points, in TICKETLIFECYCLE §8's order. MetaDevSpace's
  `MetaDevSpace.md` cites *TowardsHTBS §6*;
- every open point's number: a point keeps its number for life, and the hosted plans cite them
  (open point 22);
- the `<step>-<rank>_` prefixes of the requests still waiting (owner answer).

**The abstract** is at most 30 lines. *What you need to do with it* gives the next action per
person (DEV1, the owner per role), with nothing past in it.

**The graph** has one subgraph per Operating Space and draws only live tickets and the gates. The
gates make the timeline: stage 0a to GD, step 1 to G3 and G6, step 2. Its colors are the three
states of TICKETLIFECYCLE §8, and its legend sits under it, dated.

**§3, by Operating Space.** First a six-line *Stage 0a* sequence (the dates to GD). Then one
subsection per Operating Space, in the order of the critical path (D3). Each subsection heading
names the Operating Space and its pile:

| Operating Space | Its pile, where the files live |
|---|---|
| adminSys (here) | `.agent/.local/.dev/DevTickets/` of this tree; requests to others in `dependencies/<OSp>/` until `transfer ticket` |
| ht-synthcase-1 | hosted in MetaDevSpace: its `.dev`, `DevTickets/hosted/ht-synthcase-1/` |
| HTBS (HydrologicalTwinBetaSeries) | its own `.agent/.local/.dev/DevTickets/` |
| HTAS, cawaqsviz, cawaqs, atCGS, sshKeyGen, ComplexGitSync | the same, each its own |

Each row has these columns, in this order. §8's six (link, role, status, waits for, unblocks, what
the goal needs) are all kept:

| Step | Ticket | Kind | Role | Status | Waits for | Unblocks | Needs |
|---|---|---|---|---|---|---|---|

- **Ticket:** one name, linked. For a request still here, its `<step>-<rank>_<name>`. For one
  transferred, the receiver's file name only, never the old prefix.
- **Kind**, one word from five:

  | Kind | Means | Its file |
  |---|---|---|
  | `plan` | a planning ticket of that Operating Space | its `openTickets/` |
  | `short` | a short ticket of that Operating Space, not planned yet | its `shortTickets/` |
  | `request` | adminSys's dependency ticket, not transferred yet | adminSys `dependencies/<OSp>/` |
  | `own` | a ticket that Operating Space opened itself, never sent from here | its pile |
  | `check` | an ORX plan that checks a step | adminSys `openTickets/` |

- **Status:** `done`, `ready` or `waiting`, and nothing else. A date, a PR, a commit or a test goes
  to the ticket or to the Log.
- **Waits for** and **Unblocks:** ticket names and gates only.
- **Needs:** one line, at most 160 characters. The detail stays in the ticket.

A last subsection, **Done**, lists each done ticket in one line: its link, the version it landed
in, and the date. Its former cells go to the Log.

**§4 to §7.** One line per gate and per shared file. §6 keeps its rules. §7 keeps the open points
only, each at most five lines, each naming the ticket that will close it.

**What moves to `TowardsHTBS_Log.md`, word for word:** §8 *History*, §7 *Settled*, the long
cells of the done rows, *Stage 0a*'s table of places (which also stays cited from `0-5`'s plan and
AdditionalSpecs §8.13.2), and the dated parts of the status cells. The Log opens with an abstract
and a graph (DOCSTYLE §1) and is archived with the roadmap.

## 3. The roles, and why each is held by whom

The new §1 gets a *Why* column. Its content, read from the roadmap, the plans and the tests:

| Role | Holds | Held by | Why |
|---|---|---|---|
| ORX | the roadmap, the gates, the three checks | the owner | the one who decides what the road is |
| DEV1 | the twins' content: HTAS, cawaqsviz, ht-synthcase-1 (its `.cgs`, data and runs), HTBS | the second person | DEV1 built and ran the twins on HTB1 (tests 8 to 11, the results and memory repositories on DEV1's own account) and merged HTAS's and cawaqsviz's server work. The twins' data and runs are DEV1's practice |
| DEV2 | adminSys, and since 2026-12-18 the twins' toolchain (CawaqsToolchain, `0-6`, `0-7`) | the owner | the hosts and what a host must give a twin. Toolchain and packaging hold no hydrology, so they leave DEV1's critical path to GD (owner answer) |
| DEV3 | atCGS, ComplexGitSync's work on the road | the owner | the owner writes both tools |
| DEV4 | sshKeyGen | the owner | the owner writes the keys tool |

**The concentration to keep in sight.** The path to GD still runs `1-1` (DEV1), then Htb1Takeover
and G3 (DEV2), then `0-5` (DEV1). Moving the toolchain takes `0-6` off DEV1. `0-6`'s point 7 asks
DEV1 whether `HT-BETA_1-2` folds into `HT-BETA_1-3`, so that one DEV1 plan instead of two carries
the run on HTB1 to GD.

## 4. Acceptance

| # | Line | Evidence |
|---|---|---|
| 1 | Every row says its Operating Space and its kind | each §3 row sits under an Operating Space heading and has a Kind from §2 |
| 2 | One hop to any ticket's file | every link resolves. A ticket in another Operating Space is linked, or its heading names its pile path, read from that Operating Space itself |
| 3 | One name per ticket | no row and no prose names both a request's prefix and the receiver's plan; the three meanings of `1-1` and the two of `1-4` are gone (`grep` quoted) |
| 4 | Shorter | the roadmap is at most half its words (3,832 or fewer, against 7,664) and no table cell is over 160 characters, unless D1 sets other numbers |
| 5 | Nothing lost | every line removed from the roadmap is in the Log, word for word, or is a cell cut to one line whose full text is in the Log or in its ticket: a diff of the two versions checked line by line, the result quoted |
| 6 | What others cite still holds | section numbers 1 to 7 and every open point's number unchanged; MetaDevSpace's *TowardsHTBS §6* still lands on the working rules |
| 7 | The form holds | every mermaid node declared; the three state colors and the dated legend of TICKETLIFECYCLE §8; DOCSTYLE §1 for the Log |
| 8 | The README follows | `DevTickets/README.md` §1 names the kinds and the one-name rule after a transfer; §4 lists the Log beside the roadmap |

## 5. The lanes

**Nobody writes outside this tree.** MetaDevSpace, `.ticketing` and ht-synthcase-1 are reached
only through §7's requests.

| Wave | Lane | Waits for | Owns | Delivers |
|---|---|---|---|---|
| 0 | the orchestrator | D1, D3 | the skeleton of `Roadmap/TowardsHTBS_Roadmap.md` and `Roadmap/TowardsHTBS_Log.md` (headings only), §2 checked against the live roadmap | the frozen shape |
| A | **R** roadmap | wave 0 | `Roadmap/TowardsHTBS_Roadmap.md` | rows 1 to 4, 6, 7 |
| A | **L** log | wave 0 | `Roadmap/TowardsHTBS_Log.md` (new) | row 5, with R's diff |
| A | **N** names | wave 0 | `DevTickets/README.md` | row 8 |

**Interfaces shared.** §2: the section numbers, the Operating Space list, the columns, the kinds
and the list of what moves. R removes what moves, and L adds it, both reading the roadmap at
wave 0's commit, so neither waits for the other. The orchestrator checks row 5 on the merged pair.

**Gate.** Rows 1 to 8 quoted by the orchestrator, D2's reading done, `.dev` pulled again just
before the commit and DEV1's rows carried over. No release: tickets and roadmap only, as every
earlier roadmap change. This plan is archived in the same change, and the new roadmap's history
(in the Log) gets its line.

## 6. Decisions for the owner

Asked with `AskUserQuestion` before the first edit of the wave or lane each one blocks.

- **D1 — The size target of row 4.** Options: (a) half the words and 160 characters per cell, as
  row 4 says; (b) other numbers. *Recommendation: (a).* **Blocks:** wave 0.
- **D2 — DEV1 reads the new layout before it lands.** DEV1 is used to the old one, which is why
  RoadmapMove was dropped. Options:
  - (a) DEV1 reads the rewritten roadmap and the Log before the commit, and the owner carries
    DEV1's remarks;
  - (b) the owner alone decides, and DEV1 is told after.

  *Recommendation: (a).* **Blocks:** the gate.
- **D3 — The order of the Operating Space subsections.** Options:
  - (a) the critical path: ht-synthcase-1, adminSys, HTBS, then HTAS, cawaqsviz, cawaqs, sshKeyGen,
    atCGS, ComplexGitSync;
  - (b) adminSys first, then the others alphabetically.

  *Recommendation: (a): the reader meets the road to GD first.* **Blocks:** wave 0.

## 7. Requests to other places (not lanes)

Nothing in §5 waits for them. Lane R uses the names as they are today.

| Request | To | What to simplify |
|---|---|---|
| [roadmap-numbering-and-view](../dependencies/MetaDevSpace/roadmap-numbering-and-view.md) | MetaDevSpace (protoTw) | after each `merge request` or transfer, keep the roadmap's numbering and names coherent; `pixi run xos road TowardsHTBS`, a read-only view of where each ticket lives and its state; `merge request` step 3 writes rows in §2's form |
| [roadmap-form](../dependencies/.ticketing/roadmap-form.md) | `.ticketing` (the shared TICKETLIFECYCLE, edited by the owner) | §8's table gets an Operating Space and a Kind; one-line cells; history and settled points in an annex; one name after a transfer |
| [0-6 synthcase-cawaqs-ht-beta](../dependencies/ht-synthcase-1/0-6_synthcase-cawaqs-ht-beta.md), point 7 | ht-synthcase-1 (DEV1's pile) | whether `HT-BETA_1-2_DEV1_SynthcasePocOnHtb1` folds into `HT-BETA_1-3_DEV1_SynthcaseSplitTwin`, both waiting for G3 |

## 8. Out of scope

- Moving the roadmap out of adminSys: dropped on 2026-12-18 (RoadmapMove).
- The text of the requests still waiting in `dependencies/`: each is rewritten only with its own
  project's change, or at its transfer.
- Other Operating Spaces' piles, ranks and plans: cited, never edited (§6 of the roadmap).
- A new role for a person: none is invented. DEV1 stays the one second person.
