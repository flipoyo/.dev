# Versioning — how adminSys numbers what it releases

*Created: 2026-12-01*

*Fills in: ../../.distant/dev-sync/Versioning.md*

## Abstract — read this first

**The one-line version.** adminSys uses real SemVer, read from `pixi.toml`
and copied to `lib/common.sh` and the README title, all written by
`pixi run bump-version`, which `cgitsync version bump` runs. Nothing
automatic writes it: there is no CI. The rule itself is
[Versioning.md](../../.distant/dev-sync/Versioning.md) in `DevSpec`.

**What this document is.** The fill-in of the shared versioning rule: the
scheme, the public interface it is measured against, where the version
lives, the commands, and how a release is tagged.

**Why it exists.** Up to 0.1.4 the owner bumped the three copies by hand,
one patch per published change, each with its CHANGELOG entry. The
Operating Space (2026-12-01) gives that a script, so the copies can no
longer drift.

**What you will find.** The scheme and public interface, where the version
lives, the commands, the CHANGELOG, and the release tag.

**Who it is for.** The worker who changes a script, the orchestrator who
chooses the release level, and the owner.

**What you need to do with it.** Before calling a change done, the
orchestrator runs `cgitsync version bump <level>`, and the commit message
carries the new version ([as-dev.md](as-dev.md), steps 4 and 8).

```mermaid
graph LR
    C["change to bin/, common/, lib/, os/<br/>or to what a task does"] --> CV["cgitsync version bump &lt;level&gt;<br/>YOU ARE HERE"]
    CV -->|"runs"| BV["pixi run bump-version"]
    BV --> P["pixi.toml<br/>read first"]
    BV --> L["lib/common.sh"]
    BV --> R["README.md title"]
    P --> M["commit message and tag<br/>adminSys-&lt;version&gt;"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class CV here;
```

---

## The scheme, and the public interface

**Real SemVer** (`MAJOR.MINOR.PATCH`), still `0.y.z`: the interface may
change between minor versions until the owner declares `1.0.0`. The public
interface is what [AdditionalSpecs.md](../.localSpec/AdditionalSpecs.md) §4
names: the `bin/sys` commands and their options, the `pixi run` tasks, the
`os/<family>/os.sh` function names, the `packages.ini` group names, and the
`.config/*.cgs` install specs.

| Position | Increments when | For example |
|---|---|---|
| **MAJOR** | The interface breaks (from `1.0.0`) | A `bin/sys` or `asys` command is removed or renamed |
| **MINOR** | Capability is added, compatibly | A new `bin/sys` or `asys` command, a new OS family, a new install spec |
| **PATCH** | Behaviour or documentation is fixed, nothing added | A fix in a script, a new doc or tutorial |

## Where the version lives

| File | Field | Role |
|---|---|---|
| `pixi.toml` | `[workspace].version` | The one `cgitsync` reads: commit prefix, release tag, `cgitsync version` |
| `pyproject.toml` | `[project].version` | The version of the `adminsys` Python package, shown by `asys --version`; always equal to `pixi.toml`'s |
| `lib/common.sh` | `ADMINSYS_VERSION` | The copy `bin/sys` shows, on a server without pixi |
| `README.md` | the title, `# adminSys v<version>` | The front page |

`bump-version` writes every target or none: it checks that each holds the
same version as `pixi.toml` before it writes any. A new file that would hold
the version becomes a target (its `TARGETS` list) in the same change, or
holds no literal version.

## Who bumps what — the commands

| Who | Does | With |
|---|---|---|
| **Orchestrator** | Decides MAJOR/MINOR/PATCH and bumps; under `implement`, after quoting the work | `cgitsync version bump {patch,minor,major}` from the tree's root (`--dry-run` first), or `pixi run bump-version {major,minor,patch} [--dry-run]` |
| **Worker** | Never bumps the version under `implement`; for a fix the owner asks for directly, `patch` | — |
| **CI** | There is none: the local gate replaces it | Never writes a version |

There is no build counter: nothing is built; `adminsys` is installed from the tree,
in editable mode, and its version is the one in `pyproject.toml`.

## The CHANGELOG

Every version has its `## <version>` entry in `CHANGELOG.md`, written in the
same change as the bump, plain English, user-facing. It is history, not a
copy of the version: `bump-version` does not write it.

## `cgitsync version` — the same bump, across the tree

`cgitsync version bump` runs each modified versioned repository's own
`bump-version` task and checks the root moved by the level asked; it
commits, pushes and tags nothing. ComplexGitSync, mounted here as the tool,
is another project's and is never bumped from this tree.

## The release tag

A release is tagged `adminSys-<version>` by `cgitsync release freeze`, the
version read from `pixi.toml`. Run it after the bump.
