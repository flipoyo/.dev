# Versioning — how HydrologicalTwinBetaSeries numbers what it releases

*Created: 2026-12-09*

*Fills in: ../../.distant/dev-sync/Versioning.md*

## Abstract — read this first

**The one-line version.** HydrologicalTwinBetaSeries uses real SemVer, read
from `pixi.toml`, with three copies that change with it and that
`tests/unit/test_version.py` holds equal. Nothing automatic writes it: there
is no CI. The rule itself is
[Versioning.md](../../.distant/dev-sync/Versioning.md) in `DevSpec`.

**What this document is.** The fill-in of the shared versioning rule: the
scheme, the public interface it is measured against, where the version
lives, who bumps it, and when a release is tagged.

**Why it exists.** HTBS is laid out as ComplexGitSync and HTAS are: a
`pixi.toml` that holds the version beside a `pyproject.toml` kept for the
build. Unlike them, it has no `bump-version` task yet (`audit.md` #4).

**What you will find.** The scheme and public interface, where the version
lives, who bumps what, and the release tag.

**Who it is for.** The worker who changes `src/`, the orchestrator who
chooses the release level, and the owner.

**What you need to do with it.** Before calling a change done, the
orchestrator bumps the version, and the commit message carries it
([htbs-dev.md](htbs-dev.md), steps 4 and 8).

```mermaid
graph LR
    C["change to src/<br/>or to a .cgs"] --> CV["bump, by the orchestrator<br/>YOU ARE HERE"]
    CV --> P["pixi.toml<br/>read first"]
    CV --> PY["pyproject.toml"]
    CV --> INIT["__init__.py __version__"]
    CV --> RD["README.md title"]
    P --> T["test_version.py<br/>all four equal"]
    P --> M["commit message<br/>HydrologicalTwinBetaSeries-&lt;version&gt;"]
    M -.->|"only when the owner asks"| TAG["release tag"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class CV here;
```

---

## The scheme, and the public interface

**Real SemVer** (`MAJOR.MINOR.PATCH`, with an optional `-<stage>.<N>`
pre-release suffix), measured against the public interface that
[AdditionalSpecs.md](../.localSpec/AdditionalSpecs.md) §4 names. HTBS is
below `1.0.0`: until then, a MINOR bump may break the interface (SemVer §4).

| Position | Increments when |
|---|---|
| **MAJOR** | The public interface breaks (from `1.0.0` on) |
| **MINOR** | Capability is added: a new Operating Space, a new public symbol, a new Pixi task, or a change of how HTBS is developed (its owner commands and their orders, after `update agent` for example; owner, 2026-12-09) |
| **PATCH** | Behaviour is fixed, nothing added |

## Where the version lives

| File | Field | Role |
|---|---|---|
| `pixi.toml` | `[workspace].version` | The one `cgitsync` reads: commit prefix, release tag |
| `pyproject.toml` | `[project].version` | The copy the build needs |
| `src/HydrologicalTwinBetaSeries/__init__.py` | `__version__` | The package's own copy |
| `README.md` | the title, `# HydrologicalTwinBetaSeries v<version>` | The front page |

`test_version.py` fails when any copy differs from `pixi.toml`. A new file
that would hold the version gets a test in the same change, or holds no
literal version at all.

## Who bumps what

| Who | Does |
|---|---|
| **Orchestrator** | Decides MAJOR/MINOR/PATCH and writes the four copies in one change; under `implement`, after quoting the work |
| **Worker** | Never bumps the version under `implement`; for a fix the owner asks for directly, `patch` |
| **CI** | There is none: the local gate, `pixi run lint` and `pixi run test`, replaces it. It never writes a version |

When a `bump-version` task exists, `cgitsync version bump <level>` will run
it, and this section will name it.

## The release tag

**A bump is not a release: it is never tagged on its own** (owner,
2026-12-09). The version still prefixes every commit message. A tag is
needed only when something must install HTBS at a fixed, checkable state:
another Operating Space that pins HTBS by `tag`, or a published twin result
that must be rebuilt as it was. Until then, no agent runs
`cgitsync release freeze` or proposes it.

When the owner asks for a release, it is tagged
`HydrologicalTwinBetaSeries-<version>` by `cgitsync release freeze`, the
version read from `pixi.toml`, on the commit that carries that version, so
the tag and the commit prefix agree.
