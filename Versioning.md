# Versioning — how MetaDevSpace (repository protoTw) numbers what it releases

*Created: 2026-12-18*

*Fills in: ../../.distant/dev-sync/Versioning.md*

## Abstract — read this first

**The one-line version.** MetaDevSpace uses SemVer, measured against what a person or an agent
relies on in it: its tree, its owner command `merge request`, and the `xos` command line. One
command bumps it everywhere; there is no build counter. The rule itself is
[Versioning.md](../../.distant/dev-sync/Versioning.md) in `DevSpec`.

**Who it is for.** The orchestrator who chooses the level, and the owner.

**What you need to do with it.** Before writing a commit message:
`pixi run bump-version {major,minor,patch}` (`--dry-run` first), then a message that starts with
`MetaDevSpace-<new version>`.

```mermaid
graph LR
    C["a change to the tree, xos,<br/>or the rule MetaDevSpace.md"] --> V["pixi run bump-version<br/>patch at least"]
    V --> M["commit message<br/>MetaDevSpace-&lt;version&gt;"]
    M --> R["on a release: cgitsync release freeze<br/>tag MetaDevSpace-&lt;version&gt;"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class V here;
```

---

## 1. Scheme and public interface

**SemVer**, because members' owners and agents depend on MetaDevSpace behaving the same between two
releases. The public interface is:

| Part | MAJOR when | MINOR when | PATCH when |
|---|---|---|---|
| The tree, `.config/protoTw.cgs` | a member changes branch or path, or leaves | a member or a mount is added | a comment, a fallback |
| The owner command `merge request` (`.localSpec/MetaDevSpace.md` §3) | its words or its steps change | a step or an option is added | its wording is clarified |
| `xos` (`.dev/scripts/xos.py`, `xos.toml`) | a command or flag is removed or changes meaning | a command, a flag or a mapped OSp is added | a fix |

Everything else (tickets, roadmaps, the README's prose) is not public: it moves no version by
itself.

## 2. Where the number lives

No build counter: MetaDevSpace ships no package. The release version is written in:

| File | Field | Role |
|---|---|---|
| `pixi.toml` (the root, repository protoTw) | `[workspace] version` | the reference |
| `.agent/.local/.dev/scripts/xos.py` | `__version__` | mirror, printed by `pixi run xos --version` |

## 3. The command

`pixi run bump-version {major,minor,patch} [--pre STAGE] [--dry-run]`
(`.agent/.local/.dev/scripts/bump_version.py`). It reads `pixi.toml`, rewrites both files in memory,
and writes them only when both rewrites succeeded. `--pre alpha` gives `X.Y.Z-alpha.1`, then
`-alpha.2` on the next `--pre alpha`; a bump without `--pre` from a pre-release releases it.

Nothing is rebuilt after a bump. `pixi.lock` does not carry the workspace version.

## 4. The release register

A release is `pixi run cgitsync release freeze "<what it ships>" --force-tag <version>` on the owner's word:
it records the State in the tree's ledger and tags `MetaDevSpace-<version>` in every writable
repository (the root and MetaDevSpace's own planning and memory; never a member, which cgitsync
does not write). The ledger is the register.

## 5. Exception

The root's first commit (2026-12-18, `253b793`) starts with `protoTw-0.1.0`, the repository's name.
From 0.2.0 on, messages and tags start with `MetaDevSpace-`, the project's name, as cgitsync tags
it (owner, 2026-12-18).
