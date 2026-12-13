# Versioning — how atCGS numbers what it releases

*Created: 2026-11-05*

*Fills in: ../../.distant/dev-sync/Versioning.md*

## Abstract — read this first

**The one-line version.** atCGS uses plain SemVer since 1.14.0, measured against the public
interface below, with no build counter. `pixi run bump-version <level>` writes the version
into every file that states it at once; the orchestrator chooses the level.

**What this document is.** The fill-in of the shared versioning rule: the scheme, the public
interface, where the version lives, the command, what to write after it, and the exceptions.
It replaces `atcgs-versioning.md` (2026-11-05), which described the `-alpha` line.

**Why it exists.** The shared rule names no file and no command; these are atCGS's.

**Who it is for.** The worker, the orchestrator who chooses the level, the owner.

**What you need to do with it.** After a change that is released, run the bump, write the
CHANGELOG entry, then the commit message ([atcgs-dev.md](atcgs-dev.md) steps 4 and 8).

```mermaid
graph LR
    C["a released change<br/>(atcgs/, scripts/, spec/,<br/>examples/, .config/, a task)"] --> V["pixi run bump-version<br/>patch at least<br/>YOU ARE HERE"]
    V --> L["CHANGELOG.md entry"]
    L --> M["commit message<br/>cgs-&lt;new version&gt;"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class V here;
```

---

## The scheme

**SemVer**, `MAJOR.MINOR.PATCH` with an optional `-<stage>`, because atCGS is a tool other
projects install as their gate (`.atcgs`) and must be able to trust. A level releases: it
drops a pre-release stage unless `--pre` names one.

| Level | Here, when |
|---|---|
| **MAJOR** | A verb, selector, option, task or JSON key of the public interface is removed or renamed; a file an older release wrote (register, UniversalKey, pin) can no longer be read; the shared contract with sshKeyGen (AdditionalSpecs §3) changes |
| **MINOR** | A verb, option, task, twin spec or use case is added, compatibly |
| **PATCH** | A fix, a changed message, a doc-only change to what a command prints, with nothing added |

**The public interface:**

- the `pixi run cgs` command line (and the `cgs` console script): the selectors
  `OPX DEV USR PUB`, the verbs (`init request enrol admit revoke publish intake onboard
  user-credential generate-ukey login`), the `login` operations per level, and the JSON keys
  they print;
- the `pixi.toml` task names (`cgs cgitsync test lint contract-inspect identity-demo
  local-remote deploy-keys`) and the distribution name `atcgs`;
- the register's journal formats, the UniversalKey's bytes and place, the pin
  (`spec/opx.toml`), and `spec/contracts.toml`;
- the workspace `.config/cgs-dev-beta.cgs` and the twin specs in `examples/*.cgs`;
- the environment variables a user sets (`ATCGS_AUTHORIZE`, `ATCGS_UKEYS`, `ATCGS_REGISTER`,
  `ATCGS_KDF_PROFILE`, …).

Not public: internal modules and their Python names, tests, scripts' output text, the
private mounts.

**No build counter.** One package with one manifest version needs none.

## The history of the scheme

| Versions | Line | Rule |
|---|---|---|
| up to 1.13.2-alpha | `CGS-ALPHA` | `MAJOR.MINOR.PATCH-alpha`: a level kept the bare `-alpha` stage |
| from 1.14.0 | `HT-BETA` | plain SemVer, as above |

**Exception (owner, 2026-11-05).** 1.9.0-alpha is MINOR although it removed `pixi run '@cgs'`
and `examples/molonari.cgs`, because the `-alpha` command line was not yet declared public.

**Exception (owner, 2026-12-01).** 1.14.0 is MINOR although it breaks the public interface:
`POEX.cgs` and `examples/cgs-alpha.cgs` are removed (the workspace is now
`.config/cgs-dev-beta.cgs`), the line moves from `CGS-ALPHA` to `HT-BETA`, the GLYPH becomes the
UniversalKey (`~/.cgs/.ukey/<uid>.ukey`, `ATCGS_UKEYS`, the verb `generate-ukey`, the JSON key
`ukey`), and `@cgs/pixi.toml` is gone. It is the release that leaves the alpha stage; the
owner chose MINOR over `2.0.0`. Every later break is a MAJOR.

## Where the version lives

| File | Field |
|---|---|
| `atcgs/__init__.py` | `__version__`: the single source |
| `pyproject.toml` | `[project].version` |
| `pixi.toml` | `[workspace].version`: what `cgitsync` reads for the commit prefix and the tag |
| `spec/contracts.toml` | the header and `[contract] version` |
| `README.md` | the title, `# atCGS — ComplexGraphSync <version>` |
| `ALPHA.md` | `Inner version:` and the `--version` example |
| `TUTOS/TUTO_1_OPERATE_A_PROJECT.md`, `TUTOS/TUTO_2_OMNISCIENCE.md` | the `**atCGS <version>,` line |

`tests/unit/test_version.py` checks every one of them against `atcgs.__version__`.

## `bump-version`

`pixi run bump-version` runs `.agent/.local/.dev/scripts/bump_version.py`, in this private
mount, so a public-only checkout cannot cut a release. It takes `major`, `minor` or `patch`,
`--pre <stage>`, `--release` (drops a stage alone), and `--dry-run`. It reads and rewrites
every file in memory first and writes them only if each holds the current version where
expected: all or none. Its last line is `<old> -> <new>`, which `cgitsync version bump` reads.

**After it**, write the `CHANGELOG.md` entry (`## <new version>`, what changed for the user,
and for a break what to do). Nothing is generated: there are no PDFs to rebuild.

## The release register and the tag

A release is named by its commit subject, `cgs-<version>`. The owner merges `HT-BETA` into
`main` for a published release; `cgitsync release freeze` tags it when the owner asks.
