# XosCommit — one `xos` command commits, and pushes on the owner's word, everything one Operating Space holds in the tree; one status says whether anything is left

*Created: 2026-12-20*

*Branch: HT-BETA*

*Decisions (owner, 2026-12-20): D1 extend `xos status`; D2 `cawaqs` mounted first; D3 `--commit`; D4 keep `members commit` one minor.*

*From: owner, short ticket [xos-commit](../archive/.closedUserTicket/20261220_xos-commit.md)
(MetaDevSpace session of 2026-12-18, after closing Molo1FirstDemo)*

*Reads: `.dev/scripts/xos.py` at `xos (MetaDevSpace) 0.4.0` (root `pixi.toml` says 0.4.1);
[MetaDevSpace-dev.md](../../MetaDevSpace-dev.md) step 8; [MetaDevSpace.md](../../../.localSpec/MetaDevSpace.md) §2–§3;
`cgitsync commit --help`, `cgitsync push --help` (ComplexGitSync `HT-BETA`).*

## Abstract — read this first

**The one-line version.** Add `pixi run xos commit <OSp> -m "<message>" [--push]` to `xos.py`. It
commits everything one Operating Space holds in the tree, with that space's one message, and refuses
a message that breaks step 8. Extend `pixi run xos status` so that it answers "is everything
committed and pushed?" for the whole tree, grouped by Operating Space.

**What this document is.** The plan: the command's frozen interface, the decisions it still needs,
its lanes and waves, and when it is done.

**Why it exists.** Closing Molo1FirstDemo took two commit tools and plain `git` by hand:
- `cgitsync commit` does not reach `.xos/` worktrees or members;
- `xos transfer --apply` prints commands with an `<OSp-x.y.z>` placeholder to fill in;
- `cgitsync status`, `xos status` and `xos members status` each see only a part of the tree.

The owner asked: "est-ce que j'ai tout committé. C'est pas hyper facile d'utilisation".

**Who it is for.** The owner, who runs the command, and the agent who implements it.

**What you need to do with it.** Answer D1 to D4 before the first edit. Then `implement
HT-BETA_1-1_XosCommit` runs the waves below.

**Choices already made (owner, 2026-12-20).**
- **Priority 1.**
- **One Operating Space per call.** The run is repeated once per space touched, and step 8 stays as
  it is.
- **In `xos.py`.** For MetaDevSpace's own repositories, it calls `cgitsync`, so the pair gate and the
  message check of `cgitsync commit` still apply. No member is touched: this is MetaDevSpace's own
  work.

```mermaid
graph TD
    D["D1–D4 answered"] --> W0["W0 · orchestrator freezes the interface<br/>MetaDevSpace.md §2.1"]
    W0 --> LX["LX · xos.py<br/>commit, status, transfer --commit"]
    W0 --> LT["LT · .dev/tests/<br/>scratch repos, root test task"]
    W0 --> LD["LD · README, MetaDevSpace-dev.md,<br/>audit.md, digest.md"]
    LX --> G1{{"G1 · tests pass, compile, dry runs,<br/>agentic --check, status errors=0"}}
    LT --> G1
    LD --> G1
    G1 --> W2["W2 · orchestrator: bump-version minor,<br/>record, one message"]

    classDef ready fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    classDef waiting fill:#E0E0E0,color:#222,stroke:#777,stroke-width:1px;
    class D ready;
    class W0,LX,LT,LD,G1,W2 waiting;
```

*State of 2026-12-20. Blue: can start now. Grey: waiting.*

---

## 1. What the command does (to be frozen in W0)

### 1.1 `xos commit <OSp> -m MSG [--push] [--dry-run]`

**Which repositories `<OSp>` means.** Each comes from `xos.toml` and `.config/protoTw.cgs`, never
guessed from a folder name:

| `<OSp>` | Repositories committed | How |
|---|---|---|
| `MetaDevSpace` (also `protoTw`) | the root, and `.agent/.local/{.dev,.localSpec,.claude}` and `.omniscience` | `cgitsync commit -m MSG --all`, which keeps the pair gate, its message policy and its branch check. The memory stays `cgitsync`'s own. |
| a `[spaces]` key that is also a member (adminSys, sshKeyGen, atCGS, ComplexGitSync, HydrologicalTwinAlphaSeries, HydrologicalTwinBetaSeries) | the member on `HT-BETA`, and every dirty `.xos/<repo>/<OSp>/` worktree of that space | `git add -A` and `git commit`, as `members commit` does now. An alias such as `HTAS` resolves to its canonical key. |
| a `[spaces]` key with no member (`cawaqs`) | refused | It must first be mounted in MetaDevSpace as a member, like the others (D2, owner 2026-12-20; short ticket `cawaqs-mount`). Until then the command says so and writes nothing. |
| a `[hosted]` member (cawaqsviz, ht-synthcase-1) | refused | Its tickets are MetaDevSpace's `.dev`, so the command says to use `MetaDevSpace`. The member itself is never written. |

**Checks, before any commit.** If one check fails, nothing is committed in any repository.
1. Every repository is on its expected branch: `HT-BETA` for a member, `<project>_HT-BETA` for a
   worktree.
2. No repository is in the middle of a rebase or a merge.
3. `tree_integrity.py --repo <repository>` passes in each repository about to be committed
   (AgentConduct §4.5). This closes [audit.md](../../../.localSpec/audit.md)'s "`xos members commit`
   stages with `git add -A`".
4. The message holds no `'`, `"`, backtick or `$`, has at most three lines, and starts with
   `<project>-<version> `, where:
   - `<project>` is the space's project name (`[spaces]` value: `cgs` for atCGS);
   - `<version>` is the version in its member's `pixi.toml` (`[workspace]` or `[project]`), or in the
     root `pixi.toml` for MetaDevSpace.

   This closes audit.md's "a member's commit message is checked by nobody".

**After the checks.** Each repository is committed and its short hash is printed. A clean
repository is skipped and named.

**`--push`, only on the owner's word.** An agent never passes it.
- Members and worktrees: `pull --rebase` (today's `pull_rebase`, generalised to any repository and
  branch), then push. On a conflict, that repository is left as it was and named. The others still
  go.
- MetaDevSpace: `cgitsync push --all`.

**`--dry-run`.** It runs every check and prints the plan, and writes nothing.

### 1.2 `xos status`, extended (D1)

Today `xos status` shows only the three planning mounts and their worktrees. Extended, it shows one
block per Operating Space:
- each repository of that space (root and mounts, members, worktrees);
- for each: its branch, changed files, commits to push and commits to pull (after a `fetch`).

It ends with one line: `everything committed and pushed: yes`, or the spaces that are not. When the
answer is no, it exits 1, so a script can use it.

### 1.3 `xos transfer --apply --commit` (D3)

A transfer writes two spaces with one message (AgentConduct §4.4 step 5), and that message must not
take in the other files of either repository. With `--commit`:
1. `xos` fills in the version, so there is no `<x.y.z>` placeholder left.
2. It commits only the transfer's own paths, `git commit -m MSG -- <paths>`, in both worktrees.
3. `--push` then works as in §1.1.

Without `--commit`, the printed commands are complete, with no placeholder.

## 2. Decisions for the owner

Ask these before the first edit (`implement` step 2).

| | Question | Recommended |
|---|---|---|
| **D1** | Where is the one status: is `xos status` extended (§1.2), or is there a new `xos commit --status`? | **Extend `xos status`.** It is the command the owner already runs. Its output changes (minor bump). `members status` stays as it is. |
| **D2** | A space with no member in the tree (`cawaqs`) has no `pixi.toml` to read a version from. How is its message checked? | **Answered (owner, 2026-12-20): `cawaqs` must first be mounted in MetaDevSpace as a member, like the other projects.** `xos commit cawaqs` is refused until then; the mount is its own short ticket, outside this plan. |
| **D3** | The transfer: `--commit` on `xos transfer` (§1.3), or stage only as today, leaving the owner to run `xos commit` per side? | **`--commit`.** Without it, `xos commit MetaDevSpace` would sweep a transfer's closed ticket into MetaDevSpace's own message, which is exactly the mix that happened on 2026-12-18. |
| **D4** | Does `xos members commit` stay, or become an alias of `xos commit <member>`? | **Stay one minor version, printing that `xos commit` replaces it, then be removed.** The README, MetaDevSpace-dev.md and CLAUDE.md name it today. |

## 3. Lanes

| Lane | Owns (no other lane touches these files) | Done when |
|---|---|---|
| **LX** code | `.agent/.local/.dev/scripts/xos.py`: `cmd_commit`, the extended `cmd_status`, `transfer --commit`, a shared `check_message`, a `pull_rebase` generalised to any repository and branch, the help text and the module docstring | compiles; dry runs of `xos commit <each kind>`, `xos status` and `xos transfer` print what §1 says |
| **LT** tests | `.agent/.local/.dev/tests/test_xos_commit.py`, its fixtures; the root `pixi.toml` task `test-xos` (the only line of `pixi.toml` this lane writes) | one test per check of §1.1, and for `--dry-run`, status's exit code and transfer's commit restricted to its own paths. Each test runs on scratch repositories in a temporary directory, with a bare remote, no network, and no member of the tree. Closes audit.md's "no test suite" for `xos` |
| **LD** docs | the root `README.md` (*Commands* table); [MetaDevSpace-dev.md](../../MetaDevSpace-dev.md) (*Commands*, *Where a change may land* "Written with" column, step 3, step 8); [audit.md](../../../.localSpec/audit.md) (the two gaps closed, the suite gap narrowed); [digest.md](../../../.localSpec/digest.md) (any line citing the commit tools); [CLAUDE.md](../../../.claude/CLAUDE.md) *Layout* "Written by" column and *The boundary* | every place that names `cgitsync commit`, `xos members commit` or `git -C <worktree> commit` as the way to commit names `xos commit` instead, or says why not |

**The frozen interface.** In W0, before any lane starts, the orchestrator writes it into
[MetaDevSpace.md](../../../.localSpec/MetaDevSpace.md) as a new §2.1, *Committing from the tree*. It
holds:
- §1.1's table and checks, the exit codes, and the output lines a test may match;
- §1.2's last line;
- §1.3's flag.

LX codes against that section, LT tests against it, and LD cites it. No lane edits MetaDevSpace.md.

**Why three lanes.** Each lane writes its own files: `xos.py`, `.dev/tests/`, and the prose. LT
writes one line of the root `pixi.toml`, and W2's `bump-version` writes that file only after G1.
CLAUDE.md is LD's alone. `pixi run agentic --check` runs at G1, since this adds no owner command.

**Waves and gates.**

| Wave | Who | Gate that closes it |
|---|---|---|
| W0 | orchestrator | MetaDevSpace.md §2.1 written; D1–D4 answered in it |
| W1 | LX, LT, LD in parallel, no isolation, in the main tree ([MetaDevSpace-dev.md](../../MetaDevSpace-dev.md), *The pair rule*) | **G1:** `pixi run test-xos` passes; `python3 -I -m py_compile .agent/.local/.dev/scripts/*.py`; dry runs of `xos commit` for MetaDevSpace, one member, and `cawaqs` and a hosted member (both refused); `xos status`; `pixi run agentic --check`; `cgitsync status` `errors=0`; `xos members status` all on `HT-BETA` |
| W2 | orchestrator | `pixi run bump-version minor` (xos moved: a new command and a changed output), which realigns `xos.py`'s `__version__` with `pixi.toml`; `tree_integrity.py` in every repository touched; the record with `cgitsync self-history add`; the ticket archived with its deep copy; one message, `MetaDevSpace-0.5.0 ...` |

No member is written and no `.xos/` worktree is opened by this plan. The first real use of
`xos commit` comes after it lands, on the owner's word.

## 4. Done when

- `pixi run xos commit <OSp> -m MSG` commits every dirty repository of that space, or refuses before
  committing anything, for MetaDevSpace, each member and an alias, and refuses `cawaqs` until it is mounted;
- `pixi run xos status` says, in one last line, whether the whole tree is committed and pushed;
- `xos transfer` leaves no `<x.y.z>` placeholder, and with `--commit` commits only its own paths;
- MetaDevSpace.md §2.1, MetaDevSpace-dev.md, CLAUDE.md, the README and audit.md agree with it;
- `pixi run test-xos` passes;
- nothing committed or pushed without the owner's word.

## 5. Commit message (made only on the owner's word)

```
MetaDevSpace-0.5.0 xos commit OSp -m MSG commits every repository one Operating Space holds in the tree, root and mounts through cgitsync, members and .xos worktrees with git, after tree_integrity and a message check
xos status answers for the whole tree whether everything is committed and pushed; xos transfer --commit commits only its own paths with its version filled in
First test suite for xos in .dev/tests, pixi run test-xos
```
