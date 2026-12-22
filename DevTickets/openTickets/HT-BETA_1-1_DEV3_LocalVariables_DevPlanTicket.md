# LocalVariables — a .cgs declares local variables such as DATA, a repository's relative_path uses them, and each install sets their values with cgitsync mount, CGSDATA being "." by default

*Created: 2026-12-22*

*Branch: HT-BETA*

> **From the owner** (short ticket [cgs-local-variables](../archive/.closedUserTicket/20261222_cgs-local-variables.md),
> sent by MetaDevSpace on 2026-12-22, `merge request ... following roadmap TowardsHTBS`). On the roadmap
> TowardsHTBS (adminSys), step 1, so it carries the role `DEV3`.

> **Owner answers — 2026-12-22**, asked while this plan was written:
> - **Rank 1-1**, first in pile 1, and on the roadmap TowardsHTBS. CGS-ALPHA_1-7 LinkAtCGS keeps its
>   number: a rank is compacted only at a ticket review (TICKETLIFECYCLE §2.1).
> - **adminSys waits for this plan to be archived.** The lane TW of adminSys's AccessProfiles rewrites
>   `tw-connect` once this plan and sshKeyGen's ProfileKeys are both archived. Their run on MOLO1 is
>   on the road to GD (2027-01-06).

> **Owner spec — 2026-12-22 (the twin deployment protocol)**, stated in adminSys's AccessProfiles §0
> and binding here. `TWX=$PREFIX-$TW-$i` (`PREFIX=ht`, `i` always given) is the twin's user and group.
> A twin has two recipes: `$TW-dev-$i.cgs`, the dev tree, in `/data/twin/$TWX` (DEVX, `htas-dev`),
> and `$TW-$i.cgs`, the public tree, in `/home/$TWX` (USRX, `htas` only). ORX orchestrates the pipeline
> from `/var/twin/$TWX` and writes each level's recipe once the level before it has executed. ORX
> **initiates** and installs the dev tree for DEVX. DEVX **configures** with `htas-dev`, and ORX
> installs the public tree for USRX. USRX **asks** with `htas`. ORX **registers** the state. **cgitsync
> is ORX's alone:** it installs at the first two steps and records the State at the last, run as
> `$TWX` through adminSys's `tw-orx`, never by a DEVX or USRX session. Both trees are installed with
> `DATA=/data/twin/$TWX`. Every step can also be done by hand in bash. For this plan:
> - **Source 2 is the by-hand form.** `CGSDATA=<path> cgitsync bootstrap ...` gives the same install
>   and the same State as `bootstrap ... DATA=<path>` (row 11).
> - **Two trees share one `DATA`.** Which of them clones a `$DATA` entry is D8.

## Abstract — read this first

**The one-line version.** A `.cgs` may write `local_var = { DATA = "../../data/twin/" }` and place a
repository at `$DATA/ht-synthcase-1/gis`. Each install gives the variable its own value with
`cgitsync mount DATA=<path>`, or with the environment value `CGSDATA`. Without either, the `.cgs`
default holds, and `DATA` is `"."` when the `.cgs` declares nothing. The `.cgs` and the State keep
`$DATA/...` as written, so one recipe and one State serve every host, and only the install knows where
`$DATA` lands.

**What this document is.** What exists today (§1), the design (§2), how it meets adminSys and genkey
(§3), the acceptance (§4), the lanes, waves and gates (§5), the decisions for the owner (§6) and what
stays out (§7).

**Why it exists.** On a host administered by adminSys, a twin's account keeps its recipe and its
install in its home, and its data under `/data/twin/<account>` (adminSys AdditionalSpecs §8.13.2,
§8.16). A `.cgs` can place a repository only by a path written once for every machine, so the recipe
cannot put its data in the host's data place without a link in a home, which the levels refuse.
ht-synthcase-1's `.cgs` already writes `local_var` and `$DATA`, and cgitsync 9.6.0 cannot read it.

**Who it is for.** The lead, orchestrator and workers of `implement LocalVariables`. DEV3 on the
roadmap TowardsHTBS. DEV2 (adminSys), whose `tw-connect` sets the value. DEV1, who writes the twins'
recipes.

**What you need to do with it.** Pile 1, rank 1, ready. Answer D1 to D8 in wave 0, then run it. Its
archiving unblocks adminSys's lane TW (AccessProfiles).

```mermaid
graph LR
    C[".cgs<br/>local_var = { DATA = ... }<br/>relative_path = '$DATA/x'"] --> P["cgs_format<br/>parse, keep the template"]
    M["cgitsync mount DATA=path<br/>(this install)"] --> V["LocalVariables<br/>YOU ARE HERE"]
    E["environment CGSDATA"] --> V
    P -->|".cgs default, else '.'"| V
    V -->|"resolve"| T["GitTree<br/>absolute path of each repository"]
    P -->|"template only"| S[".gts / State<br/>'$DATA/x', same hash on every host"]
    A["tw-orx initiate, publish, ORX<br/>(adminSys)"] -.->|"sets DATA for the account"| M

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class V here;
```

---

## 1. What exists today (9.6.0)

- `tree/cgs_format.py` parses the `.cgs` with `tomllib` (PARSE → NORMALIZE → VALIDATE). A
  `relative_path` is kept as written and normalized as a POSIX path. Nothing reads a variable, and an
  unknown top-level key is not a refusal.
- `tree/git_tree.py` builds each repository's id from its `relative_path` (`make_repo_id`) and its
  absolute path below CGSHOME. The `.gts` (`tree/gts_document.py`) records the `relative_path` of
  each entry, and the State hash covers it.
- No rule refuses a `relative_path` that climbs out of the root with `..`. Only `nested_config` is
  checked for escaping its repository (`tree/discovery.py`). `.gitignore` sync
  (`orchestre/gitignore_sync.py`) writes each mount's path into its parent's `.gitignore`, and a path
  outside the parent has no line there.
- `cgitsync mount` does not exist. `memory mount` and `omniscience mount` do: they mount one
  repository. The word stays free at the top level.
- **ht-synthcase-1's `.config/ht-testcase-coupled-hydro.cgs`** writes
  `local_var = { DATA="../../data/twin/",  # if commented DATA="." }`. TOML 1.0 refuses a comment and a
  trailing comma inside an inline table, so `tomllib` refuses the file before cgitsync reads it. Its
  third data entry is `$DATA/twin/ht-synthcase-1/forcing`, and the two others are
  `$DATA/ht-synthcase-1/...`. With `DATA = "../../data/twin/"` that is `/data/twin/twin/...`. Both are
  DEV1's, in ht-synthcase-1, and are told to DEV1, not fixed from here (§7).

## 2. The design

### 2.1 The declaration

```toml
local_var = { DATA = "../../data/twin" }

repos = [
    { repository = "gitlab:cawaqs/gtest/testcase-coupled-data-gis", relative_path = "$DATA/ht-synthcase-1/gis", private = true },
]
```

- `local_var` is a top-level table, written before the first `[table]` header, as `project` is.
- A name is `^[A-Z][A-Z0-9_]*$`. A value is a string path, relative to CGSHOME (the install's root),
  without `$`. An absolute value is D2.
- `DATA` is built in: a `.cgs` may write `$DATA` without declaring it, and it is then `"."` (the
  owner's `$CGSDATA = "."` by default). Every other name must be declared, with a default.
- A reference is `$NAME` or `${NAME}`, as the **first segment** of a `relative_path` only (D3). An
  undeclared name, a reference anywhere else, or a reference in the root entry (`.`) is refused by
  `validate`, naming the entry.

### 2.2 The value, per install

For each name, the first that exists wins (D1):

| # | Source | Where it lives | Written by |
|---|---|---|---|
| 1 | `cgitsync mount NAME=PATH` | `.cgitsync/local-variables.toml` of this install, mode `0600`, ignored by git, never in a State, never pushed, never in the memory | `mount`, `bootstrap`, `initialise` |
| 2 | the environment value `CGS<NAME>` (`CGSDATA` for `DATA`) | the caller's environment | the caller (adminSys's `tw-orx`, or ORX by hand) |
| 3 | the `.cgs` default | `local_var` | the recipe's author |
| 4 | `"."` | built in, for `DATA` only | — |

A repository's place is then `CGSHOME / value / rest`, normalized. Changing a value after the
repositories under it are cloned is D4.

### 2.3 What is recorded

- **The `.cgs` round trip** keeps `$DATA/...` and the `local_var` table as written (`to_authoring_dict`,
  `to_toml`). A value of source 1 or 2 never enters a `.cgs` that cgitsync writes.
- **The `.gts` and the State** record the template `$DATA/...`, never the resolved place. A repository's
  id is built from the template. So a State frozen on MOLO1 has the same hash on HTB1 and on a laptop,
  and a restore resolves `$DATA` with the restoring install's own value. The `.gts` schema gains the
  table of names and defaults (D6).
- `status`, `view-tree` and `--json` print the template and, beside it, the resolved place.

### 2.4 Outside the root

A resolved place may lie outside CGSHOME **only through a variable**. A literal `..` that climbs out of
the root stays refused, and that refusal is new (it was silent). For a repository placed outside:
- `.gitignore` sync writes no line for it (it is in no parent's work tree);
- the stray-repository guard and `mount_guard` check its own place, as for any mount;
- a destructive command (`clean`, `release load`) names the outside place before it acts, and asks;
- the memory (`.cgitsync/.memory`) and the root stay below CGSHOME: `$DATA` cannot place them (D3).

### 2.5 The class `LocalVariables`

`tree/local_variables.py`, Ring 0 (pure, offline, no Git):

```python
class LocalVariables:
    @classmethod
    def from_document(cls, document: CgsDocument, cgshome: Path, environ: Mapping[str, str]) -> LocalVariables: ...
    def value(self, name: str) -> str                          # the winning value, §2.2
    def source(self, name: str) -> Literal["mount", "env", "cgs", "default"]
    def resolve(self, relative_path: str) -> Path              # CGSHOME / value / rest
    def is_outside(self, relative_path: str) -> bool
    def with_mounted(self, name: str, value: str) -> LocalVariables
    def problems(self) -> list[str]                            # undeclared, bad name, bad value
    def to_file(self, path: Path) -> None; @classmethod from_file(cls, path: Path) -> dict[str, str]
```

The environment is read in one place, `from_document`, and passed in, so the tests inject it.

### 2.6 The command

```
cgitsync mount                               list each variable: name, value, source, resolved place
cgitsync mount DATA=../../data/twin          set it for this install
cgitsync bootstrap recipe.cgs NAME DATA=../../data/twin   set it before anything is cloned
cgitsync initialise recipe.cgs DATA=...      the same, nested
```

- `mount` is a plain word, and `NAME=PATH` a positional argument (DevSpecs *CLI Grammar*). It mirrors
  one client method, `ComplexGitSyncClient.mount_variables` (AdditionalSpecs, *The CLI mirrors the
  Python API*).
- `mount NAME=PATH` writes source 1, then prints each repository whose place moved and what to run.
  It moves no repository itself (D4).
- `bootstrap` and `initialise` accept the same `NAME=PATH` arguments and write them before the first
  clone. adminSys's tw-orx uses that form, or `CGSDATA` (§3).
- It is a new command: it needs its row and verdict in the Minimalism map, its tier (D5), and
  `test_cli_grammar.py` passing.

## 3. How it meets adminSys and genkey

- **adminSys owns the places, cgitsync only fills them.** `/data/twin/<account>` is made by `asys`,
  with its mode `2770` and its ACLs (adminSys AdditionalSpecs §8.16). cgitsync never makes, chmods or
  sets an ACL on a place it did not clone. A clone under a directory with a default ACL inherits it, as
  `git clone` does.
- **tw-orx sets the value.** In 0.7.0, adminSys's `tw-serve` bootstrapped at each connection. From
  adminSys's wave D (AccessProfiles §0.3), ORX does it as `$TWX`. `tw-orx initiate $TW $i` bootstraps
  `$TW-dev-$i.cgs` in `/data/twin/$TWX` (initiate, for DEVX). Once DEVX's `htas-dev` has executed,
  `tw-orx publish $TW $i` bootstraps `$TW-$i.cgs` in `/home/$TWX` (for USRX). `tw-orx register` records
  the cycle's State with cgitsync, and its hash does not depend on `DATA` (row 4). It exports `CGSDATA` (sudo resets the environment) with the value that reaches
  `/data/twin/$TWX` from each install (AccessProfiles D11). A session (`tw-connect`) never runs
  cgitsync. The rule it codes against is §2.2, frozen by F0.
- **genkey keeps the keys.** cgitsync never reads, copies or chooses a key (roadmap TowardsHTBS §5,
  *The git-crypt keys*). It uses the ssh alias the `.cgs` names and whatever `GIT_SSH_COMMAND` or
  `~/.ssh/config` its caller set. So ORX's two installs reach git with the three keys of
  `tw-orx`'s agent, in genkey's deploy mode (sshKeyGen's ProfileKeys).
- **One pair of recipes for every host.** With `$DATA`, the only host-specific value left in
  ht-synthcase-1's two recipes (`synthcase-dev-1.cgs` and `synthcase-1.cgs`) is the ssh alias of the
  data store, as SynthcaseMolo1Cgs asks.
- **By hand.** The protocol asks that every step can be done in bash. For cgitsync, that is
  `CGSDATA=<path> pixi run cgitsync bootstrap <recipe> <target>` as `$TWX`: source 2, with no command
  of this plan needed (row 11).

## 4. Acceptance

| # | Row | Evidence | Lane |
|---|---|---|---|
| 1 | A `.cgs` with `local_var` and `$DATA/...` parses, validates and round-trips with the template unchanged; a bad name, an undeclared name, a reference outside the first segment or in the root entry are refused, each naming its entry | `tests/unit/test_local_var_format.py` | PARSE |
| 2 | The value follows §2.2 in order: mount, then `CGS<NAME>`, then the `.cgs` default, then `"."` for `DATA` | `tests/unit/test_local_variables.py` | LV |
| 3 | `.cgitsync/local-variables.toml` is `0600`, ignored by git, and absent from every State, `.gts`, memory record and push | tests; `git status` and `git check-ignore` in a scratch install | LV, TREE |
| 4 | A State frozen with `DATA = A` and one frozen with `DATA = B` have the same hash; a restore with `DATA = B` clones under B | `tests/unit/test_gts_document.py`, an integration test | TREE |
| 5 | A literal `..` out of the root is refused; a place outside the root through `$DATA` is installed, gets no `.gitignore` line, and is named before any destructive command acts | `tests/unit/test_mount_guard.py`, `tests/unit/test_local_var_tree.py` | TREE |
| 6 | `cgitsync mount` lists names, values, sources and places; `mount NAME=PATH` writes source 1 and names what moved, moving nothing; `bootstrap` and `initialise` take `NAME=PATH` before the first clone | `tests/unit/test_mount_command.py`, `tests/unit/test_cli_grammar.py` | CLI |
| 7 | A tree with no `local_var` and no `$` behaves byte for byte as 9.6.0: same `.gts`, same hash, same output | the whole suite, unchanged | all |
| 8 | AdditionalSpecs (the new section, the `.cgs` and `.gts` contracts, the Minimalism row), the digest and the README say what §2 says | the diff | F0, DOC |
| 9 | A tutorial installs ht-synthcase-1's shape in a scratch place: recipe in a home, data in another directory, through `DATA` | `tutorials/`, run by the orchestrator | DOC |
| 10 | The eight steps: lint, test, `check-tickets`, `check-spectree`, ceilings, `cgitsync status` `errors=0`, `tree_integrity.py` | the orchestrator's quote | orchestrator |
| 11 | **By hand**: `CGSDATA=<path> cgitsync bootstrap` and `bootstrap ... DATA=<path>` give the same places and a State of the same hash; two trees installed with one `DATA` follow D8 | an integration test; the tutorial of row 9 shows the bash form | TREE, DOC |

## 5. Lanes

**Nobody writes outside this tree**: lead, orchestrator and workers. This is repeated in every launch
prompt. ht-synthcase-1 and adminSys are told by dependency tickets, never written.

| Wave | Lane | Waits for | Owns | Delivers |
|---|---|---|---|---|
| 0 | the lead | — | nothing in the repository; asks D1 to D8 with `AskUserQuestion` | the answers |
| F0 | the orchestrator | wave 0 | `.agent/.local/.localSpec/AdditionalSpecs.md` (new section *Local variables (LocalVariables)*, the `.cgs` authoring contract, the `.gts` formal snapshot contract, the Minimalism map's row), `.agent/.local/.localSpec/digest.md` | row 8 (spec part); the interfaces below, frozen |
| A | **LV** the class | F0 | new `src/ComplexGitSync/tree/local_variables.py`, new `tests/unit/test_local_variables.py` | rows 2, 3 (file part) |
| A | **PARSE** the `.cgs` | F0 | `src/ComplexGitSync/tree/cgs_format.py`, new `tests/unit/test_local_var_format.py` | row 1 |
| A | **TREE** places and records | F0 | `src/ComplexGitSync/tree/git_tree.py`, `src/ComplexGitSync/tree/gts_document.py`, `src/ComplexGitSync/tree/mount_guard.py`, `src/ComplexGitSync/orchestre/gitignore_sync.py`, `src/ComplexGitSync/orchestre/installer.py`, `tests/unit/test_gts_document.py`, `tests/unit/test_mount_guard.py`, new `tests/unit/test_local_var_tree.py`, one new integration test under `tests/integration/` | rows 3 (State part), 4, 5 |
| A | **CLI** the command | F0 | new `src/ComplexGitSync/cli/mount_command.py`, `src/ComplexGitSync/cli/__init__.py`, `src/ComplexGitSync/cli/help_text.py`, `src/ComplexGitSync/cli/minimalist.py` (the `NAME=PATH` of `bootstrap` and `initialise`), `src/ComplexGitSync/orchestre/client.py` (`mount_variables` only), new `tests/unit/test_mount_command.py`, `tests/unit/test_cli_grammar.py` | row 6 |
| B | **DOC** | Gate A | `README.md` (the command row, a paragraph on `$DATA`), a new tutorial in `tutorials/` (name set by F0) | rows 8 (docs part), 9 |

**Interfaces frozen by F0**, which two lanes share:
- `LocalVariables` as §2.5, the file `.cgitsync/local-variables.toml` and its one table `[values]`
  (LV → PARSE, TREE, CLI). Each lane codes against a stub of it until LV merges.
- `CgsDocument.local_variables -> dict[str, str]` (the declared names and defaults) and the rule that
  `repos[i]["relative_path"]` keeps the template (PARSE → LV, TREE).
- The `.gts` key for the names and defaults, and its schema version (TREE; D6).
- `ComplexGitSyncClient.mount_variables(assignments: dict[str, str]) -> MountReport` and the lines it
  prints, word for word (CLI → TREE: TREE gives the list of moved places).
- The `NAME=PATH` parser, one function in `local_variables.py` (`parse_assignment`), used by both
  `mount` and `bootstrap` (LV → CLI).

**Files two lanes would both edit.** `local_variables.py` is LV's only: CLI calls `parse_assignment`,
it never edits it. `client.py` is CLI's only: TREE delivers `GitTree` methods, CLI wires them.
`installer.py` is TREE's: CLI's `minimalist.py` passes the parsed values in and does not edit the
installer. `pixi.toml` and `scripts/ceiling_baseline.json` belong to no lane: the orchestrator raises a
ceiling only with the owner's word (D7), at Gate A.

**Gates.**
- *Gate A*: lint, the whole suite, `check-tickets`, `check-spectree`, the ceilings; rows 1 to 7.
  Release proposed: **minor** (9.7.0), a new command and a new `.cgs` key.
- *Gate B*: rows 8 to 10; every link resolves; every command named in a document exists. Release:
  patch if Gate A shipped alone. This plan is archived, the roadmap row turns `done`, and adminSys's
  AccessProfiles loses it from its lane TW's *Waits for*.

**What waits outside.** Nothing of this plan waits for another Operating Space. Two requests leave it,
written by the lead at Gate B as dependency tickets: ht-synthcase-1's `.cgs` written in valid TOML,
its third data path corrected (DEV1, hosted in MetaDevSpace); and adminSys told that §2.2 is frozen
(DEV2), for its lane TW.

## 6. Decisions for the owner

Asked with `AskUserQuestion` in wave 0, before F0.

- **D1 — The order of the sources.**
  - (a) mount, then `CGS<NAME>`, then the `.cgs` default, then `"."` (§2.2).
  - (b) `CGS<NAME>`, then mount, then the `.cgs` default: the environment always wins, as `CGSHOME`
    does.

  *Recommendation: (a). A value set by `mount` is a decision about this install, written down, and
  an environment left over from another shell should not move a data place silently.* **Blocks:**
  LV.
- **D2 — May a value be absolute** (`DATA=/data/twin/ht-synthcase-1`)?
  - (a) No: relative to CGSHOME only, as the owner wrote (`relative_str`).
  - (b) Yes, and `mount` prints it relative when it can.

  *Recommendation: (a). A relative value survives a move of the whole home, and the State never sees
  it anyway.* Note: a relative value counts from CGSHOME, so it depends on where the install lands.
  `bootstrap` puts a standalone install in `$HOME/.cgs/<name>-<timestamp>` unless `--cgs-path` is
  given, and from there `../../data/twin` is `/home/data/twin`, not `/data/twin`. adminSys's
  tw-orx therefore gives the value that matches its own install place: with AccessProfiles D11 (a),
  `..` in the dev tree `/data/twin/$TWX/$TW-dev-$i` and `../../../data/twin/$TWX` in the public tree
  `/home/$TWX/$TW-$i`, two constants, written as is by hand.
  **Blocks:** LV, PARSE.
- **D3 — Where a reference may stand.**
  - (a) The first segment of a non-root `relative_path` only.
  - (b) Any segment, and also `data.service.path`.

  *Recommendation: (a). One base place per variable is what the owner's example needs, and the DVC
  store path is the alias's, on another host.* **Blocks:** PARSE, TREE.
- **D4 — `mount NAME=PATH` after the repositories are cloned.**
  - (a) It writes the new value, names every repository whose place moved, and moves nothing; the
    next `pull` refuses until each is moved by hand or `mount --move` is run.
  - (b) It moves them itself (`git` work trees are plain directories), after a check that each is
    clean.

  *Recommendation: (a) for 9.7.0, with `--move` as a later short ticket. A move across file systems
  (`/home` to `/data`) is a copy, and a data repository can be large.* **Blocks:** CLI, TREE.
- **D5 — The tier of `mount`.** In `cgitsync --help`'s grouping: Minimalist (with `bootstrap`,
  `status`), Expert, or Configuration. *The owner chooses; a recommendation is not the answer.*
  **Blocks:** CLI.
- **D6 — The `.gts` schema.** The table of names and defaults enters the `.gts`:
  - (a) as a new optional table, schema 1.5 unchanged for a tree without variables;
  - (b) as schema 1.6 for every tree.

  *Recommendation: (a). Row 7 asks a tree without variables to stay byte for byte.* **Blocks:** TREE.
- **D7 — Ceilings.** `cgs_format.py` (821 lines) and `git_tree.py` may pass their ceilings. Raise them
  with this plan, or move the new code to `local_variables.py` only. *The owner's call.* **Blocks:**
  Gate A.
- **D8 — Two trees on one `DATA`** (the owner spec of 2026-12-22: the dev and the public tree of a twin
  are both installed with `DATA=/data/twin/$TWX`).
  - (a) Only the dev recipe declares `$DATA` entries; the public recipe declares none, and `validate`
    says nothing of it. The public tree's `htas` reads the data as `$TWX`, through its own
    configuration.
  - (b) A `$DATA` entry already holding a clone of the same repository at the recorded ref is adopted,
    not cloned again; any other content there is refused, naming both trees.

  *Recommendation: (a). One tree owns each clone, the dev tree that DEVX works in, and nothing new is
  coded. (b) can follow if a public recipe ever needs its own data entry.* **Blocks:** TREE.

## 7. Out of scope

- Writing ht-synthcase-1's `.cgs`: DEV1's, by dependency ticket (§5).
- Making `/data/twin/<account>` or any ACL: adminSys's.
- Choosing or holding a key: sshKeyGen's ProfileKeys.
- Variables in other keys than `relative_path` (D3), a variable inside a variable, and `--move` (D4).
- The data workstream (DataWorkspace, DataPublication, DataAcceptance): this plan places a data
  repository, it changes nothing of what DVC does inside it.
