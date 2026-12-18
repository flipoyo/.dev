# .dev — how MetaDevSpace's work gets done

*Created: 2026-09-22*

## Abstract — read this first

**What this is.** MetaDevSpace's own `.dev`, on `MetaDevSpace_HT-BETA` (private, writable): how a
change made from protoTw is finished, how MetaDevSpace numbers its releases, its planning surface,
and the scripts behind `pixi run xos`, `agentic` and `bump-version`. The same repository holds every
other Operating Space's planning on its own branch, `<project>_HT-BETA`, reached only through
`pixi run xos open <OSp>`, never by changing this mount's branch.

**Who it is for.** Any agent working in protoTw, and the owner.

**What you need to do with it.** Before a commit message, follow `MetaDevSpace-dev.md`. Each document
here fills in a shared pattern of `dev-sync` (`DevSpec`, read-only) or `ticket` and opens with a
`*Fills in:*` line; the pattern holds the rule.

```mermaid
graph TD
    R[".dev on MetaDevSpace_HT-BETA<br/>YOU ARE HERE"] --> D["MetaDevSpace-dev.md<br/>the eight steps, the pair rule"]
    R --> V["Versioning.md<br/>MetaDevSpace-&lt;version&gt;"]
    R --> T["DevTickets/<br/>own and hosted tickets"]
    R --> S["scripts/<br/>xos · agentic · bump_version"]
    S -.->|"xos open"| O["&lt;project&gt;_HT-BETA<br/>other OSps' planning, .xos/ worktrees"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class R here;
```

---

| File | What it holds | Fills in |
|---|---|---|
| [MetaDevSpace-dev.md](MetaDevSpace-dev.md) | the commands, where a change may land (MetaDevSpace's own files, a member, another OSp's planning), the eight steps, lanes without isolation, attribution | `AgentConduct.md` |
| [Versioning.md](Versioning.md) | SemVer of the tree, `merge request` and `xos`; `pixi run bump-version`; tags `MetaDevSpace-<version>` | `Versioning.md` |
| [DevTickets/README.md](DevTickets/README.md) | MetaDevSpace's own tickets, the ones hosted for cawaqsviz and ht-synthcase-1, branches and prefixes | `TICKETLIFECYCLE.md` |
| `scripts/xos.py`, `scripts/xos.toml` | the inter-OSp mechanics: `spaces`, `list`, `roadmap`, `open`, `status`, `close`, `transfer`, `members`; which `dependencies/<folder>` goes to which OSp | — (rule: `.localSpec/MetaDevSpace.md`) |
| `scripts/agentic.py` | `pixi run agentic [--check]`: the owner commands of `.localSpec/AgenticManifest.md` against the orders of `.claude/CLAUDE.md` | — (SpecTree §8) |
| `scripts/bump_version.py` | `pixi run bump-version`: the root `pixi.toml` and `xos.py` at once | — (`Versioning.md` §3) |

This branch was seeded from ComplexGitSync's `ComplexGitSync_HT-BETA` (2026-12-18); the checklist,
once `cgitsync-dev.md`, became `MetaDevSpace-dev.md` and ComplexGitSync's tickets were removed. A
member's own checklist and tickets stay on its own planning branch.
