# DataOnRoot — a root repository keeps the `data` it declares

*Created: 2026-11-30*

*Branch: HT-BETA*

> **Origin.** The short ticket [data-on-root](.closedUserTicket/20261130_data-on-root.md), found by DEV1.
> DEV1 answered its decisions on 2026-11-30, before the first edit, and asked for a planning ticket and an
> orchestrator. The ticket is at the end of pile 1 and has no role, because it is not on the HTBS roadmap yet. ORX
> places it there. It is needed before step A2 of
> [DvcBackend](../openTickets/HT-BETA_1-4_DEV1_DvcBackend_DevPlanTicket.md).

## Abstract — read this first

**The one-line version.** `data = { backend = "dvc" }` on the root repository is accepted, then dropped without an
error. This ticket keeps it, and says what happens when a parent and a nested `.cgs` declare `data` for the same
repository.

**What this document is.** The cause, the rule, the steps and the acceptance list of one bug fix.

**Why it exists.** `ht-synthcase-1` keeps its results under DVC in its root. Its four States of 2026-11-25 declare
schema 1 and hold no `data`. DvcBackend and DataRoundTrip would treat that root as Git-only and skip its data.

**Who it is for.** The worker and the orchestrator, and ORX, who places the ticket on the roadmap.

**What you need to do with it.** Follow §3. §2 holds the answered decisions. Nothing is open.

```mermaid
graph TD
    P["Root entry of the project's .cgs"] --> F["_apply_repo_identity<br/>YOU ARE HERE"]
    N["Root entry of a nested .cgs"] --> C{"Does its data differ from<br/>what the parent declared?"}
    C -->|"yes"| X["Refused before the tree changes,<br/>naming both files"]
    C -->|"no, or only one declares it"| F
    F --> K["The declared data is kept"]
    K --> G[".gts, schema 2"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class F here;
```

---

## 1. The cause

An ordinary entry takes its `data` from `DataSpec.from_entry`. The root's entry is filled in by
`_apply_repo_identity` (`tree/git_tree.py`), which does not copy `data`. `registry.py` calls it for the root of the
project's `.cgs`. `discovery.py` calls it when a nested `.cgs` describes the repository that holds it
(`relative_path = "."`). Reading a `.gts` is not affected: it already keeps `data` on every repository.

Assigning the nested value directly would add a second bug: a nested `.cgs` with no `data` would erase what the
parent declares.

## 2. The rule, and its decisions

| Parent `.cgs` | Nested `.cgs`, its own root entry | Result | Decision |
|---|---|---|---|
| declares `data` | none | The parent's is kept | Neither declaration is lost (short ticket) |
| none | declares `data` | The nested one is used | **D1**, DEV1, 2026-11-30 |
| declares `data` | the same | Kept | — |
| declares `data` | different | `NestedConfigDiscoveryError`, naming the repository and both files | **D2**, DEV1, 2026-11-30 |

- **D2 cannot happen yet**, because `"dvc"` is the only accepted value. It can once DvcBackend S1 adds `service`. The
  check compares whole `DataSpec` values, so it will cover `service` without a change.
- **D2 is checked before discovery changes that repository's entry.** The error can then still name the file that
  declared the parent's value.
- **`data` follows the identity.** When a `.cgs` has two entries that can be its root (one matched by project name,
  then one at `"."`), the last one gives the root its identity, so its `data` is used, and never the other entry's.
  Only a nested `.cgs` falls back to the parent's. Refusing a second root entry is a wider change, out of scope (§5).
- **D3. Process (DEV1, 2026-11-30):** a planning ticket and an independent orchestrator.

## 3. Steps

1. Tests first, each seen to fail for the right reason.
2. `_apply_repo_identity` takes `data` from the entry that gives the identity. A nested `.cgs` that declares none
   falls back to the parent's.
3. `discover_nested_configs` refuses a conflict before it promotes the entry.
4. AdditionalSpecs (the `data` section), the digest, the user guide, the CHANGELOG, and `pixi run bump-build`.

No ceiling is raised, no command is added, and no schema changes: a State that holds `data` declares schema 2, as
DataSchema already says.

## 4. Acceptance

- `data` on the root goes from `.cgs` to the tree, to a schema-2 `.gts`, and back, with the `.cgs` deleted. The
  rebuilt tree has the same `gittree_root` and writes `data` back to a `.cgs`. A child's `data` still does the same.
- It also works when the root is found by its project name, and when it is the only repository.
- Each row of §2 has a test. The conflict test checks that the message names the repository and both files, and that
  the repository's entry is unchanged.
- A schema-1 State written before the fix, whose root had lost its `data`, still loads, verifies and keeps its name.
- With real Git on local repositories: `pull` with an old `.gts` still records no `data`, and `pull` with the `.cgs`
  records it under schema 2.
- A root never takes the `data` of another entry, in the project's `.cgs` or in a nested one.
- A Git-only tree's State is byte for byte what it was, and no golden vector moves.
- `pixi run lint`, `pixi run test` and `pixi run check-ceilings` pass, and `cgitsync status` shows `errors=0`.

## 5. Out of scope

- **States already written.** They are not rewritten. Restoring one still needs `dvc pull` by hand. **A new State is
  not enough to record the root's `data`:** most commands load the latest `.gts`, which prevails over the `.cgs`, so
  the missing `data` carries over to the next State. In an existing workspace, run `cgitsync pull <spec>.cgs` once. It
  reads the `.cgs` again and writes a State that records the `data`. It contacts the remotes and can update the
  repositories, so the user runs it.
- **Two entries that can both be the root of one `.cgs`.** The entry that loses its place is dropped, as before this
  ticket. Refusing such a file by name would be a separate decision.
- **A refusal in the middle of a discovery pass.** The refused repository's entry is unchanged, but nested files read
  earlier in the same pass have already been applied. Other errors raised there behave the same way.
- **A repository already in the tree that another nested `.cgs` lists as its child.** Discovery skips the second
  entry, and its `data` with it. That is a separate path from the one fixed here.
