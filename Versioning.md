# Versioning — how sshKeyGen numbers what it releases

*Created: 2026-12-01*

*Fills in: ../../.distant/dev-sync/Versioning.md*

## Abstract — read this first

**The one-line version.** sshKeyGen uses SemVer, measured against the public interface of
AdditionalSpecs §2, with no build counter. `pixi run bump-version <level>` writes the
version into its four files at once; the orchestrator chooses the level.

**What this document is.** The fill-in of the shared versioning rule: the scheme, where the
version lives, the command, what to write after it, and the tag.

**Why it exists.** The shared rule names no file and no command; these are sshKeyGen's.

**Who it is for.** The worker, the orchestrator who chooses the level, the owner.

**What you need to do with it.** After a change that is released, run the bump, write the
CHANGELOG entry, then the commit message ([sshKeyGen-dev.md](sshKeyGen-dev.md) step 3 and 6).

```mermaid
graph LR
    C["a change to src/,<br/>genkey.sh or a pixi task"] --> V["pixi run bump-version<br/>patch at least<br/>YOU ARE HERE"]
    V --> L["CHANGELOG.md entry"]
    L --> M["commit message<br/>sshKeyGen-&lt;new version&gt;"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class V here;
```

---

## The scheme

**SemVer**, `MAJOR.MINOR.PATCH` with an optional `-alpha|beta|rc.N`, because genkey makes
keys people rely on and atCGS will depend on its API. The public interface is
[AdditionalSpecs.md](../.localSpec/AdditionalSpecs.md) §2: the `genkey` command, the
`sshKeyGen` Python API, and the files it writes.

| Level | Here, when |
|---|---|
| **MAJOR** | A command, option or exported name is removed or renamed; a file an older release wrote can no longer be read; C1–C6 change (with atCGS) |
| **MINOR** | A command, option, exported name or use case is added, compatibly |
| **PATCH** | A fix, a changed message, a doc-only change to what a command prints, with nothing added |

A break is a `MAJOR`, and its CHANGELOG entry says what breaks and what to do. The owner
chose `1.0.0` on 2026-12-01 for the renames (`gk` to `sshKeyGen`/`genkey`, GLYPH to
UniversalKey); before it, while the version was `0.x`, a break was released as a `MINOR`.

**Exception (owner, 2026-12-01).** The ukey place (`~/.cgs/.ukey/`, `ATCGS_UKEYS`), the
UniversalKey levels and the fixes of KeyGenPackage's quote came after `1.0.0` was bumped but
before anything was committed. They are released in `1.0.0` itself, not in a new version
(shared `Versioning.md` §5, first case, does not apply to this one release).

**No build counter.** The shared rule makes it optional; one package with one manifest
version needs none (chosen when this fill-in was written, 2026-12-01; the owner may ask
for one). So every released change moves the release version directly.

## Where the version lives

| File | Field |
|---|---|
| `pyproject.toml` | `[project].version`: the reference |
| `pixi.toml` | `[workspace].version`: what `cgitsync` reads for the commit prefix and the tag |
| `src/sshKeyGen/keygen.py` | `__version__` |
| `README.md` | the title, `# genkey v<semver>` |

`tests/test_sshkeygen.py::test_version_is_single_sourced` checks the first three agree.

## `bump-version`

`pixi run bump-version` runs `.agent/.local/.dev/scripts/bump_version.py`, in this private
mount, so a public-only checkout cannot cut a release. It takes `major`, `minor` or
`patch`, `--pre <alpha|beta|rc>` (alone, advances a pre-release; with a level, starts one at
`.1`), `--release`, and `--dry-run`. It reads and rewrites the four files in memory first
and writes them only if all four hold the current version where expected: all or none. Its
last line is `<old> -> <new>`, which `cgitsync version bump` reads, so
`pixi run cgitsync version bump <level>` from the tree's root runs it too.

**After it**, write the `CHANGELOG.md` entry (`## <new version>`, what changed for the
user). Nothing else embeds the version: there are no PDFs to rebuild.

## The release register and the tag

A release is tagged `sshKeyGen-<version>` by `cgitsync release freeze` (the `.cgs` names
the project `sshKeyGen`), which also writes the release row in the ledger. Older tags
(`genkey-x.y.z`, `gk-x.y.z` in commit messages) stay as they are. The owner merges
`HT-BETA` into `main` for a published release.
