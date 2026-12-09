# htbs-version-skew-and-pixi-rebalance — the dev tree was built by cgitsync 8.14.2, and pixi should carry the read-only dependencies

*Created: 2026-12-09*

*Raised from the owner's request in conversation (bootstrap of `htbs-dev-beta.cgs` in `~/.cgs/HydrologicalTwinBetaSeries-20261209105802`). Not decided; nothing is to be built until the owner says so.*

**What was seen.** `pixi.lock` on `HT-BETA` pinned `complexgitsync` at `99d6272` = **8.14.2** (2026-11-25), though `pixi.toml`
asks for `branch = "HT-BETA"` (then at 9.5.1) and both `.cgs` files are written for 9.x (`default_branch` only, 9.0.0 branch rule,
derived `<Project>_HT-BETA` names). The bootstrap, `branch create` and the two `.gts` it wrote all carry `CGS_VERSION = "8.14.2"`.
So the 18 cawaqs libraries were given the pre-9.0.0 target `HT-BETA` (their remote holds `cawaqs_HT-BETA`, equal to `main`).
`checkout HT-BETA` then failed with `pathspec 'HT-BETA'` midway: `.omniscience`, `.dev`, `.localSpec` and `.claude` moved, the libraries
did not. `pixi update` raised the tool to 9.5.1, but it reloads the same 8.14.2 `.gts`, so the second checkout failed the same way.
HTAS's `HT-BETA` gitlink to ComplexGitSync is the same `99d6272`. The stale pin probably came from pixi's git cache.

**Also out of step in HTBS:**
- `origin/main` (`0c5dc27`) and `origin/HT-BETA` (`8abf29f`) each made a different edit of the cawaqs entry. On `HT-BETA`, `htbs.cgs` says
  `fallback_branch = "HT-BETA"` with the comment "on 4X". `htbs-dev-beta.cgs` says `fallback_branch = "main"`. The header comments still say
  "CaWaQS 4X" and "cawaqs_4X".
- `03d5517` is titled `HydrologicalTwinBetaSeries-0.1.0`, but no tag exists on the remote.
- The bootstrap's own hint (`branch create HT-BETA && checkout && push`) leaves out the `--private` that `htbs-dev-beta.cgs` prescribes.
- The bootstrap left `.gitignore` (`+.cgitsync/.memory`) and `pixi.lock` modified in the root.
- **The agentic mounts were seeded with ComplexGitSync's content.** `htbs-dev-beta.cgs` gives `.dev`, `.localSpec` and `.claude`
  `fallback_branch = "ComplexGitSync_HT-BETA"` (D8). With no HTBS branch on their remotes, the install cloned ComplexGitSync's branch and
  created `HydrologicalTwinBetaSeries_HT-BETA` on the same commit: 415 ComplexGitSync ticket files and their history, under HTBS's name.
  On 2026-12-09 the three branches were rebuilt locally without history, with HTBS content only, adapted from HTAS's. Once they are
  pushed, the fallback should stop naming another project's working branch.

**What the owner asks: rebalance environment management against GitTree management.** A read-only, versioned, installable
dependency belongs in `pixi.toml`, pinned by **tag**, not as a private/distant mount:
- `ComplexGitSync`: already the `dev` pypi dependency. Drop its `.cgs` mount, which runs a second copy that is not tied to the first.
  Pin `tag = "ComplexGitSync-9.5.1"` once that tag exists (see dependencies/ComplexGitSync).
- `htas` (Python package 1.2.4): a pypi git dependency by tag, once tagged (dependencies/HTAS).
- `cawaqs` and its 18 libraries: a pixi/conda build of cawaqs by tag would remove 19 mounts, if cawaqs offers one (dependencies/cawaqs).
  Otherwise keep the single mount, pinned by `tag` (TagPin, 9.4.0).
- Keep in the GitTree what HTBS writes or must read as files: root, `.memory`, `.omniscience`, `.agent/.local/*`, and the `.agent/.distant`
  specs (documents, not packages).
The tree would drop from 30 repositories to about 9. That makes it faster, ends the split-branch cases above, and lets
`pixi.lock` be the one record of dependency versions.

**Recovery meanwhile:** commit the 9.5.1 `pixi.lock` on `HT-BETA`, reconcile `main` with `HT-BETA` on the cawaqs entry, and bootstrap
a fresh workspace with 9.5.1. The current one's `.gts` carries the 8.14.2 branch rule. The three rebuilt `HydrologicalTwinBetaSeries_HT-BETA` branches
(`.dev`, `.localSpec`, `.claude`) can be pushed from this tree, before the fresh bootstrap, so that it finds them.
