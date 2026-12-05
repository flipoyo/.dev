# MerkleRelease — a release tag `<project>-M.m.p` is linked to the project's MerkleRoot, seeded by its name, and a pin is checked against it

*Created: 2026-12-05*

*Branch: HT-BETA*

> **Implemented — 2026-12-05 (`cgitsync-9.5.0`), by three workers (lanes ROOT, FREEZE and PIN) under one launched
> orchestrator; every decision was answered before the first edit.** MR1 prefix, MR2 lightweight component tags, MR3 a nested
> project is one component of its parent, MR4 a tag with no root installs with an unverified warning, MR5 the `.gts` records
> `pinned_root` in schema 1.4, MR6 and MR7 never typed and only in a release tag, MR8 MINOR by a **fourth** owner exception.
> The core spec is `MerkleCore.md` of the local specification. Changed from the plan during the run, by the orchestrator at M0:
> `ReleaseLink.problems` takes `os_id` and a `claimed` set; a component's path comes from `absolute_path`; a nested project
> is recognised by its verified `pinned_root`; `tree/release_link.py` and `orchestre/pin_verifier.py` are the two new modules.
> Defects found by the orchestrator and fixed before each merge: FREEZE's after-check gave a false alarm for a repository the
> release does not list (B1); PIN's live rows ignored a nested pin root (D1) and used `private` rather than
> `effective_private` (D2); the merged whole lacked the freeze-against-`OperatingSpace` test for a nested pin root (G1). The
> clone of a tag brings its annotated tag object, so `fetch_tags` was not needed. Not done, left to the owner: whether
> `cawaqs-4.4.0` carries a release root on CaWaQS's remote (HtbsReady §1.2); a `release load` in place of a pinned dependency
> is not re-verified by `PinVerifier`.


> **From the owner, 2026-12-05** (short ticket [merkle-release-tag](.closedUserTicket/20261205_merkle-release-tag.md)),
> as an update of 9.4.0 (TagPin): *"the tag for a release freeze is compose of a MerkleRoot of the project seeded by it own
> name as a Merkle seed and calculated from the MerkleRoot of each gitRepo. This is the main spec of a gts and the
> cryptocraphic backbone of cgitsync. Add it has a coor spec and correct the current Ticket from this main spec."* Asked
> before writing: *"the tag doesn't change `<project-name>-M.m.p`. It links `<project-name>-SemVer` with MerkleRoot, at the
> project and each component (gitRepo) scale"*; a repository's MerkleRoot is **its Git commit**; the backbone is a **local
> spec file of its own**; the plan is **`HT-BETA` 1-4, DEV2** (owner, 2026-12-05: first, before
> [SharedMainFollowUps](../openTickets/HT-BETA_1-5_DEV2_SharedMainFollowUps_DevPlanTicket.md) and [HtbsReady](../openTickets/HT-BETA_1-6_ORX_HtbsReady_DevPlanTicket.md)).
> It corrects and closes the short ticket [merkleroot-pin](.closedUserTicket/20261205_merkleroot-pin.md) (§3).

## Abstract — read this first

**The one-line version.** `release freeze` keeps its tag `<project>-M.m.p` and writes into it the project's **release
root**: a Merkle root seeded by the project's name over the commit of every repository it releases. `release load` and a
pinned dependency (TagPin, 9.4.0) recompute that root from the commits they hold, and refuse to accept a release whose
commits do not hash to it.

**What this ticket is.** The plan that makes the MerkleRoot the written core of `cgitsync`, and that adds the one link the
core lacks: from a human release name (SemVer) to a hash anyone can recompute from the remotes alone.

**Why it exists.** Since 8.0.1 every hash already goes through one door, `MerkleRoot` (`merkle/merkle_root.py`): a State is
named by `H_STATE` over `H_GITTREE`, a Merkle tree of each repository's leaf. That backbone is real, but it is one section
of a 2000-line `AdditionalSpecs.md`. And a release tag links to it only indirectly: its body carries a State whose leaves
hold branch names and sync states, not something a person can recompute from the commits alone. TagPin (9.4.0) pins a
dependency by such a tag and trusts it: a tag moved to another commit, by hand or by force, installs silently.

**What you will find.** §1 the core spec, what exists and what is added. §2 the steps. §3 what this corrects in TagPin
and in merkleroot-pin. §4 acceptance. §5 lanes. §6 decisions for the owner. §7 risks.

**Who it is for.** DEV2, who implements it, its orchestrator, and ORX, who sees HtbsReady wait for it (gate G12).

**What you need to do with it.** Ask §6 before the first edit, then follow §5's waves.

```mermaid
graph TD
    N["project name"] -->|"NFC, SHA-256"| OS["os_id: the seed"]
    C1["repo 1: its commit<br/>(Git's own Merkle root)"] --> CT["H_COMPONENTS<br/>RFC 9162 tree, by path"]
    C2["repo 2: its commit"] --> CT
    CN["repo n: its commit"] --> CT
    OS --> R["H_RELEASE<br/>the release root"]
    CT --> R
    R -->|"written in the root's annotated tag"| T["tag project-M.m.p<br/>(name unchanged)"]
    T -->|"release load, a pin:<br/>recompute, refuse a mismatch"| V["verified"]
    R -.->|"recorded for a pinned project"| G[".gts"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class R here;
```

---

## 1. The core spec

### 1.1 What already exists, and becomes the core spec as it is

Nothing in this subsection changes a byte. It moves from `AdditionalSpecs.md` (*What a State's name is computed from*,
*Proving one repository is in a tree*) into **`.agent/.local/.localSpec/MerkleCore.md`**, a standalone local spec (the
product's own, no pattern above it), listed in `AgenticManifest.md`. `AdditionalSpecs.md` keeps a pointer.

- **One door.** `MerkleRoot` computes every hash the project records or compares. Ring 0, imports nothing of the package.
  The Merkle tree is never materialised outside it, and an audit path is never shown.
- **The State.** `H_REPO` of each repository's leaf, `H_GITTREE` over the leaves (RFC 9162, CGS domain tags), and
  `H_STATE` over the State payload, which **names** the State (`integrity_schema` 1 and 2).
- **The project's id.** `os_id = SHA256(UTF8(NFC(project_name)))`.
- **The register.** `GLOBAL_SCHEMA = 1` (Omniscience).
- **Immutability.** A released schema never changes. A change is a new schema, the old one still verifiable, pinned by
  golden vectors run on Linux, macOS and Windows. A reader that meets a higher schema refuses by name before hashing.

### 1.2 What is added: the release root (`RELEASE_SCHEMA = 1`)

```
H_COMP       = SHA256( b"CGS:COMP:v1\x00"    || canonical_json({"relative_path": p, "commit": c}) )
H_CNODE      = SHA256( b"CGS:CNODE:v1\x00"   || raw(H_LEFT) || raw(H_RIGHT) )
H_COMPONENTS = RFC 9162 tree of H_COMP, ordered by relative_path as UTF-8 bytes, inner nodes H_CNODE
H_RELEASE    = SHA256( b"CGS:RELEASE:v1\x00" || raw(os_id) || raw(H_COMPONENTS) )
```

- **The component.** A repository's MerkleRoot is its Git commit (owner, 2026-12-05): Git's own Merkle root of the
  repository's content. Its path in the tree (`.` for the root, POSIX) places it. Nothing else: no branch, no sync state,
  no provider. So anyone recomputes `H_RELEASE` from the remotes, without a `.gts`.
- **The seed.** The project's name, through `os_id` (owner: *"seeded by its own name"*). Two projects that release the
  same commits have two different roots (§6 MR1 has the alternative construction).
- **The set.** The repositories the release's State lists: the tree without its private repositories, as `release freeze`
  already writes it (`project_tree`). A nested project's place in the set is §6 MR3.
- **New domain tags.** `COMP`, `CNODE` and `RELEASE` are new. No existing digest moves: every State name, `os_id`,
  `H_GITTREE` and register hash stays byte for byte. Golden vectors in `tests/unit/test_merkle_release.py`.

### 1.3 The link: `<project>-M.m.p` ↔ `H_RELEASE`

- **The name does not change** (owner, 2026-12-05). `release freeze` still tags `<project>-<suffix>` (`--force-tag`, the
  version, else the next number).
- **Project scale.** The root's annotated tag body, `[cgitsync_release]`, gains `release_schema = 1` and
  `release_root = "<64 hex>"`. The State tables already in that body hold each component's path and commit, so the body
  alone lets anyone recompute the root.
- **Component scale.** Each component repository holds the same tag name on its own commit (as today). How a component
  shows its link without the root repository is §6 MR2.
- **Checked where a release is read:**
  - `release load <tag>`: before anything moves, the body's commits must hash to its `release_root`. After the load, the
    live commits must too. A mismatch names the component and refuses (or, after moving, reports and leaves the tree
    detached as loaded, never repaired).
  - **A pinned dependency** (TagPin's `pinned_tag`): after the clone or checkout of a pinned project at its tag, its root
    repository's tag body is read (`GitRunner.tag_records`) and the project's commits must hash to its `release_root`,
    seeded by the *nested* project's name. A mismatch refuses by name, before the install says `READY`.
  - `release list` shows the first 12 hex of each release's root.
- **No new `GitRunner` method.** `tag_records` reads a tag body and `create_annotated_tag` writes one;
  `git_runner.py` is at 1989 of its 2000 lines.

## 2. Steps

- **M0. The core spec, before any lane** (orchestrator). Write `MerkleCore.md` (§1.1 moved, §1.2 and §1.3 frozen with the
  interfaces of §5), its entry in `AgenticManifest.md`, a pointer in `AdditionalSpecs.md`, and the `MUST`/`NEVER` lines in
  `digest.md`. `pixi run check-spectree` passes.
- **M1. The hash** (ROOT). `MerkleRoot.RELEASE_SCHEMA`, `component_hash`, `release_root(seed_hex, components)`, with
  golden vectors; `OperatingSpace.release_root` over the tree's released set; `ReleaseLink` (§5) reads and checks a
  release table.
- **M2. The freeze and the load** (FREEZE). `release freeze` writes the two keys; `release load` checks before and after;
  `release list` shows the root.
- **M3. The pin** (PIN). A pinned project is checked after clone and checkout, and its root is recorded in the `.gts`
  (§6 MR5).
- **M4. The documents** (lead, after the merge). User guide (*Releases* and *Pinning a dependency by a tag*: how to check a
  release by hand), `AdditionalSpecs.md` (*Tagged entries (TagPin)* gains F7, pointing to `MerkleCore.md`), CHANGELOG, PDFs.

## 3. What this corrects

### 3.1 In TagPin (9.4.0, archived)

TagPin stays as it is. It gains a check:

- A pin is still typed `tag = "cawaqs-4.4.0"` (the SemVer name). It is now a pin by **name and root**: the tag names the
  release, and its `release_root` proves which commits it holds.
- A tag moved on the remote is caught: the new commits do not hash to the root the `.gts` recorded (§6 MR5), or to the
  one typed in the `.cgs` (§6 MR6).
- A tag with no root, released before this ticket or by hand, is §6 MR4. **HtbsReady's `cawaqs-4.4.0` may be such a
  tag**: nobody has yet checked how it was made.

### 3.2 In merkleroot-pin (short ticket, closed by this plan)

It asked for a pin by *"the MerkleRoot of a `.gts` State, not by a tag"*. Corrected from the core spec:

- **The pin keeps the tag name, and the root is the proof.** The owner keeps `<project>-M.m.p`, and links it to the
  root.
- **The root is `H_RELEASE`, not the State hash.** `H_STATE` hashes branch names, sync states and the freeze manifest, so
  it cannot be recomputed from the commits alone. `H_RELEASE` can.
- **The root is read from the dependency's own root tag**, not from its memory or a `.gts` file in the tree.
- **The release level is §6 MR8.**
- **Repository by repository** is the component scale of §1.3: one component is proven in a release by its path and
  commit against `H_RELEASE`.

## 4. Acceptance

- Golden vectors for `H_COMP`, `H_COMPONENTS` and `H_RELEASE`:
  - an empty set;
  - one component;
  - three components given out of order;
  - two projects with the same commits and different names give two roots.

  Every existing golden vector is unchanged.
- **`release freeze`** against local bare remotes:
  - the root tag is still `<project>-M.m.p`;
  - its body's `release_root` equals `H_RELEASE` recomputed from each remote's tagged commit, by a test that opens no
    `.gts`.
- **`release load <tag>`** after the body's root was edited, or after one component's tag was moved: the load refuses
  and names the component. Nothing moves when the body itself is inconsistent.
- **A pinned nested project** (TagPin's integration fixture):
  - it installs `READY` when its tag's root holds;
  - it is refused by name when one library's tag was force-moved on its remote;
  - the `.gts` records the root (MR5), and a second `bootstrap` from that `.gts` refuses the moved tag even if the tag
    body was rewritten to match.
- `release list` shows a 12-hex root, and an empty cell for an older release.
- `pixi run lint`, `pixi run test` (the six merge-strategy failures known on `HT-BETA` excepted), `check-ceilings`,
  `check-spectree`, and `cgitsync status` with `errors=0`.

## 5. Lanes

| Lane | Wave | Steps | Owns (alone) |
|---|---|---|---|
| **ROOT** | 1 | M1 | `merkle/merkle_root.py`, `merkle/__init__.py`, `operating_space/operating_space.py`, `git_repo/git_repo.py` (the one field `WorkingRepo.pinned_root`, amended at M0), a new `tree/release_link.py` (`ReleaseLink`), `tests/unit/test_merkle_release.py`, `tests/unit/test_release_link.py`, the release cases of `tests/unit/test_operating_space.py` |
| **FREEZE** | 2 | M2 | `orchestre/release_commands.py`, `cli/release_command.py`, their tests (`tree/operations/push.py` is **not** edited: MR2 is *lightweight*) |
| **PIN** | 2 | M3 | `orchestre/installer.py`, `orchestre/running_install.py`, `orchestre/discovery_commands.py`, `tree/registry.py`, `tree/snapshot_schema.py` (MR5 adds the key `pinned_root`, schema 1.4), their tests |

`scripts/ceiling_baseline.json` is the lead's, after each merge (no lane edits it). Approved raises (owner, 2026-12-05):
`installer.py` 753 to about 775, `release_commands.py` 364 to about 400, `operating_space.py` 281 to about 305,
`discovery_commands.py` and `registry.py` a few lines each; `tree/release_link.py` joins `ring0_modules`.

**Interfaces two lanes share**, frozen by the orchestrator in `MerkleCore.md` at M0, before any worker starts:

**Frozen at M0, exactly, in [MerkleCore.md](../../../.localSpec/MerkleCore.md) §4** (signatures, tuple shapes, key names, and the
error and warning texts the lanes and their tests share). In short, as amended at M0:

- `MerkleRoot.RELEASE_SCHEMA`, `MerkleRoot.nested_value(root) -> str`, `MerkleRoot.component_hash(relative_path, value) -> str`,
  `MerkleRoot.release_root(seed_hex, components: Sequence[tuple[str, str]]) -> str`; a component is `(path, commit)` or
  `(path, "release:" + nested root)` (MR3).
- `WorkingRepo.pinned_root: str | None` (ROOT, `git_repo/git_repo.py`).
- `OperatingSpace.release_root(scope=RepoScope.PROJECT) -> str`.
- `ReleaseLink` (`tree/release_link.py`, ring 0): `table`, `has_root`, `short`, `components(rows, root)`, and
  `problems(os_id, table, components, claimed=None)`.

  It reads no Git and no file. FREEZE and PIN read tag bodies through the existing `ReleaseCommands.parse_release` and
  `GitRunner.tag_records`.

**Amendments made at M0 (orchestrator, 2026-12-05), after reading the code:**

1. **`problems` takes the seed, `os_id`, not the project name.** `OperatingSpace.id_of` is Ring 2; a Ring 0 module cannot
   import it. Callers compute `OperatingSpace.id_of(name)`.
2. **`problems` takes a fourth argument, `claimed`.** A release table holds only the root, so a line *per differing
   component* needs the commits the release itself lists (its body's State rows). Without `claimed` it can say only that the
   commits do not hash to the root.
3. **A component's path is not the `relative_path` key of a `[[repo_state]]`.** That key is the path from the repository's
   *parent* (not unique for a nested `.cgs`). The path is read from `absolute_path` (`$CGSTREE/...`) and made relative to
   the project's root. `ReleaseLink.components(rows, root)` is the one place that does it, and the one that collapses a
   nested project (MR3), so FREEZE, load and PIN cannot differ.
4. **A nested project is recognised by `pinned_root`**, the key MR5 adds on a pin root: the tree holds no name for a nested
   project (a repository entry's `project_name` is its provider-side name), and a nested `.cgs` that is not pinned has no
   tag and so no root. A pinned project's seed is the `project` key of its tag body, accepted only with the tag-prefix rule.
5. **`WorkingRepo.pinned_root` is ROOT's**, in `git_repo/git_repo.py`, because `OperatingSpace.release_root` (wave 1)
   reads it before PIN (wave 2) exists. PIN owns reading and writing it in `registry.py`. `OperatingSpace` adds the key to the
   rows itself, so ROOT is testable alone.
6. **FREEZE computes the root from the document it writes** in `_annotation`, not through `OperatingSpace`, so the body is
   consistent by construction whether or not PIN has merged; the lead's merged-whole test checks that it equals
   `OperatingSpace.release_root()`.
7. **A pinned tag's body must be readable after the clone.** `clone --branch <tag> --single-branch` should bring the
   annotated tag, but PIN's integration test must prove it, and falls back to `GitRunner.fetch_tags` (no new method).
8. **The `.gts` schema is written `1.4` by every snapshot**, as `1.3` was, and not only when a pin is present.
9. **`scripts/ceiling_baseline.json` is the lead's**: three lanes touching one JSON file would not be disjoint.

**Waves and gates.**

1. **Wave 0**, the orchestrator, M0. Gate: `check-spectree` passes and the interfaces are frozen.
2. **Wave 1**, ROOT alone. Gate: the golden vectors are frozen and the orchestrator passes the lane. It is merged, and its
   worktree and branch are removed.
3. **Wave 2**, FREEZE and PIN in parallel, both started from the merged ROOT. Each is quoted, merged, and its worktree and
   branch removed.
4. **Wave 3**, the lead does M4, and the orchestrator quotes the merged whole and makes the release call.

No two lanes edit one file: `release load` is in `release_commands.py` (FREEZE), the pin check in `installer.py` and
`discovery_commands.py` (PIN).

**Order in the pile** (owner, 2026-12-05). First, rank 1-4, as soon as TagPin is archived (it is). Before
[SharedMainFollowUps](../openTickets/HT-BETA_1-5_DEV2_SharedMainFollowUps_DevPlanTicket.md), whose REPORT lane edits
`orchestre/installer.py` after PIN, and before [CiOnDemand](../openTickets/HT-BETA_2-10_CiOnDemand_DevPlanTicket.md), whose PUSH lane edits
`tree/operations/push.py`.

## 6. Decisions for the owner

**Answered 2026-12-05 (owner), and frozen in [MerkleCore.md](../../../.localSpec/MerkleCore.md):** MR1 (a) prefix; MR2 (a)
lightweight; MR3 (b) nested, one component, its leaf `release:<its H_RELEASE>` under its own domain tag; MR4 (a) a named
`unverified` warning, refusal for the next MAJOR; MR5 (a) `pinned_root`, schema 1.4; MR6 (b); MR7 (b); MR8 MINOR, 9.5.0. The
table below keeps the question and the options as they were asked.

| # | Decision | Options | Recommendation |
|---|---|---|---|
| MR1 | How the name seeds the root | (a) prefix: `H_RELEASE = SHA256(tag ‖ os_id ‖ H_COMPONENTS)`; (b) `os_id` as leaf 0 of the component tree | **(a)**: the seed stays out of the tree, so one component's inclusion proof never contains the project's id |
| MR2 | The link at the component scale | (a) the component tags stay lightweight, and a component is proven by its path and commit against the root's body; (b) each component's tag is annotated with the project, `release_root` and its own inclusion proof | **(a)**. (b) needs `release freeze` in two passes (every commit first, then every tag), because the root is known only after the last commit. That changes how freeze resumes by its root tag, and adds `push.py` to FREEZE |
| MR3 | A nested project in a parent's release | (a) flat: each of its repositories is a component of the parent; (b) nested: the nested project's own `H_RELEASE` (its seed, its components) is one component of the parent | **(b)**: HTBS's root then contains `cawaqs-4.4.0`'s root, checked as one unit |
| MR4 | A pinned tag with no root (made before this, or by hand) | (a) installs with a warning, *unverified*; (b) refused, naming `release freeze` to remake it | **(a)** now, so HtbsReady's `cawaqs-4.4.0` still installs; **(b)** from the next MAJOR |
| MR5 | The `.gts` records a pinned project's root | (a) yes: a key of the pinned entry, derived from hashed commits and so not hashed itself, `.gts` schema 1.4; (b) no, read from the tag every time | **(a)**: it is what catches a tag moved together with its body, and it makes the `.gts` the main spec the owner named |
| MR6 | The root typed in the `.cgs` | (a) optional `release_root = "<hex>"` beside `tag` on a pinned entry; (b) never typed, the `.gts` holds it | **(b)** for now: the `.cgs` stays hand-written and short |
| MR7 | The tree's own root in its `.gts` | (a) `[tree_integrity].release_root` on every State, derived and not hashed; (b) only in a release tag | **(b)**: a State is not a release |
| MR8 | The release level | MINOR (9.5.0): a new key in the tag body that older builds ignore, a new refusal on load and pin, `.gts` 1.4 if MR5 (a) | **MINOR** |

A ceiling raise (`installer.py`, `release_commands.py`, `operating_space.py`, `merkle_root.py`) is asked with its estimate
at `implement`, as always.

## 7. Risks

- **The tamper evidence is inside the CGS model.** The spec already says so for the State. A root proves that a tag's
  commits are the ones it names. It does not prove *who* named them: anyone who can rewrite a tag can rewrite its body.
  Only a root kept elsewhere (MR5's `.gts`, MR6's `.cgs`) catches that. Signing (GPG or SSH-signed tags) is out of scope.
- **A Git repository in SHA-256 mode** has 64-hex commits. The leaf hashes the commit as a string, so both formats work.
  A test covers one of each.
- **`release freeze` already resumes by its root tag.** MR2 (a) keeps that unchanged; (b) does not.
- **HtbsReady** pins `cawaqs-4.4.0`. Whether that tag has a body is checked at M3 on CaWaQS's remote, and the answer goes
  into HtbsReady §1.2.
