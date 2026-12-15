# UkeyErgonomics — genkey and its tutorials made obvious: lifecycle cards, `genkey use`, `where` and the guards, so that a newcomer gets going fast

*Created: 2026-12-15*

*Branch: HT-BETA*

*Landed: 2026-12-15, release 1.2.0; the G2 check by fresh testers (D6) passed the same day, its findings fixed*

*Renamed: 2026-12-15 — from LifecycleTutorials, the owner's word, before its first commit of the revisions below; the closed short ticket `tutos-pedagogy` still names it LifecycleTutorials*

*Revised: 2026-12-15 — the owner, the same day, after a failed push: "all we are talking about must be in the DevPlanTicket because the ergonomy is complicated and even I is lost". The owner's session becomes §1.1, the field report every card and CLI aid answers; cards 01–03, the CLI aids (2.4), D8–D10 and the G2 replay (§5) follow from it*

*Revised: 2026-12-15 — the owner, on F4: "it must be automated, no edit by hand". genkey gains `genkey use NAME` (2.4), which points the right `Host` block to a key and tests it; no card asks the user to edit `~/.ssh/config`. The rule *an existing `Host` block is never changed* becomes *never changed silently*: `use`, or a yes to the prompt of `create`, `export` and `make-universal`, changes it, after a backup. D10–D12 follow*

*Revised: 2026-12-15 — implemented at G1 (six lanes merged, orchestrator's quote done, released as 1.2.0), pending the G2 check by a fresh tester (D6); archive after G2. Accepted deviations, now in AdditionalSpecs §2.1: `create` keeps its older `an ssh key already exists` message (only `export` has the new one); `list --public --file` writes its `file:` and `opens:` lines to stderr; `use` tells a deploy key's alias only when its block exists; a yes to the switch offer does not change the exit status of `create`, `export` or `make-universal`. Known and outside this ticket: `crypt-init` and `crypt-add` need git-crypt 0.7 or later (`export-key -`), and a closed standard input at a `crypt-*` second password prompt ends in a stack trace*

> **The request — 2026-12-15** (said in the session; written down and closed as
> `archive/.closedUserTicket/20261215_tutos-pedagogy.md`): *the tutos are too verbose and must be
> more straightforward. They must be clearer on lifecycles such as generation of keys, universalKey,
> git-crypt on a host, how to store it in your own secured wallet (external, not part of the system
> for security reason, maybe later connected with wallets API), edition of ukey for addition, host
> ip's, git-crypt additional gitRepo. It is not didactic enough yet. Write a priority DevPlanTicket
> for the pedagogy with a fast appropriation target.* Just before, the owner was doing Tutorial 2 and
> could not find where the UniversalKey had been saved.

> **Owner answers — 2026-12-15**, asked while writing this plan:
> - **Lifecycle cards, plus a map.** `TUTOS/README.md` becomes a one-page map of every lifecycle,
>   and each lifecycle gets one short card. The explanations move to `docs/`. **Every card opens with
>   a "mermaid for dummies"**: a picture of the lifecycle in everyday words.
> - **The wallet: docs now, the API later.** A card says what to keep in your own wallet, when to
>   refresh the copy and how to restore it. genkey stays outside the wallet. The wallet API is a
>   separate stand-by ticket, WalletConnector (pile 2).
> - **Docs, plus small CLI aids.** Small read-only commands that show where each lifecycle stands
>   are added. They need a release.
> - **Rank 1-2**: implemented right after GitCryptKeys, which waits only for the owner's check on
>   the real machines (its D7). This plan comes **before** HostLevelKeys (now 1-3) and GitIdentities
>   (now 1-4). Both plans were changed in the same run: their tutorials become a section of a card,
>   or a new card, written in this plan's template.

> **Owner answers — 2026-12-15 (implementation run)**, asked by the lead before the first edit:
> - D1 delete the old tutorial files and repair the links. D2 sealed files only in the wallet, the master password never beside them, the `.bak` never copied.
> - **D3 changed:** `genkey list --file [PATH]` with PATH optional; with no PATH it opens the user's own UniversalKey `~/.cgs/.ukey/<uid>.ukey` (or `$ATCGS_UKEYS`) for the given e-mail. Say it very clearly in `--help`, in every card that shows it and in AdditionalSpecs.
> - D4 `genkey where --since DATE`: yes.
> - **D5 changed, looser:** a card 100 lines at most, the map 80, a paragraph 3 lines, a `bash` block 5 lines, a card diagram 8 nodes.
> - D6 a fresh tester at G2, archive after G2, records at G1. D7 English. D8 new-store guard: ask, refuse under `--password-fd` without `--new-store`. D9 `list --public`. D10 the switch offer on `create`, `export`, `make-universal`, no question under `--password-fd` (print the `use` command). D11 `export` of a key already in `~/.ssh` refused before any secret, with the message of F8. D12 `genkey use NAME` with the `ssh -T` test.

## Abstract — read this first

**The one-line version.** Replace the five tutorials by a one-page map and five short cards, one per
lifecycle: *your first key*, *your UniversalKey*, *your wallet copy*, *a server*, *a git-crypt
repository*. Each card is a picture, then a few commands, each with what you should see. Add
`genkey where` and a richer `genkey list`, so that "where is my key, and what does it hold?" takes one
command.

**What this document is.** The request and the owner's answers (above), what exists today (§1), the
design (§2), the lanes, their frozen interfaces, the wave and its gates (§3), the decisions for the
owner (§4), acceptance with the fast-appropriation target (§5), the release (§6) and what is out of
scope (§7).

**Why it exists.** The tutorials are organised by feature, run up to 160 lines, and mix commands
with explanations. The lifecycles a user lives through (make, add, carry, back up, restore, retire)
are scattered across them. Some are not written at all: the wallet copy, adding a key or a repository
later, a host's address. A user doing Tutorial 2 could not tell where the UniversalKey was.

**Who it is for.** The owner, and the agents who implement it.

**What you need to do with it.** `implement UkeyErgonomics`, after GitCryptKeys is archived and
before HostLevelKeys. Ask §4 first.

```mermaid
graph LR
    U["a newcomer"] --> M["TUTOS/README<br/>the map: one picture,<br/>every lifecycle"]
    M --> C1["01 first key"]
    M --> C2["02 UniversalKey<br/>make, add, carry"]
    C2 --> C3["03 wallet copy<br/>back up, restore"]
    M --> C4["04 a server<br/>address, deploy key"]
    M --> C5["05 git-crypt<br/>init, add, unlock, lock"]
    C1 & C2 & C4 & C5 -.->|"why? limits?"| D["docs/concepts.md"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class M here;
```

---

## 1. What exists today (1.1.0)

| File | Lines | Organised by | What is missing for a lifecycle |
|---|---|---|---|
| `TUTOS/README.md` | 41 | an index of five | no picture of what lives where (`~/.ssh`, `~/.cgs/.ukey/`, the forge, the wallet) |
| `01_key_for_this_machine.md` | 126 | make, register, test | retiring a key (revoke, remove) |
| `02_key_for_every_machine.md` | 125 | the two secrets, then use | where the file is, made visible; adding a key later; the backup; the reasons fill a third of it |
| `03_make_a_key_universal.md` | 83 | one command | it is one stage of the UniversalKey's lifecycle, not a tutorial |
| `04_deploy_key_on_a_server.md` | 102 | deploy key | a host by name, address and port (`--address`, `--port`, `--hosts-file`) is only in 05 |
| `05_unlock_a_git_crypt_repository.md` | 160 | parts 1–4 | a second repository added later (`crypt-add`) is not a step of its own |

**The commands.** `list` (asks the master password) names the keys and the git-crypt names. Nothing
says, without a password, where the sealed files are, whether a backup copy is due, or whether a key
of the store is also in `~/.ssh`, in `~/.ssh/config` or in the agent.

### 1.1 The field report — the owner's session of 2026-12-15

What the owner, who designed genkey, did and could not do. Each row is a lifecycle stage that must
become obvious; the last column says what answers it in this plan.

| # | What happened | Why | Answered by |
|---|---|---|---|
| F1 | Doing Tutorial 2, could not tell where the UniversalKey was saved | the path is given once, mid-paragraph; no command shows it | the map's *where things live*; `genkey where` |
| F2 | Two UniversalKeys sit in `~/.cgs/.ukey/`, made a day apart | a different e-mail or master password silently starts a new store, and each command then sees only the one its credentials open | card 02's rule *one e-mail, one master password, always*; the new-store guard (D8); `where` counts the stores |
| F3 | An existing forge key was made universal (`make-universal`), yet `git push` still failed | `~/.ssh/config` had a `Host github.com` block naming the Tutorial-2 key, never registered on the forge; `IdentitiesOnly yes` hid the agent's other keys; ssh said only `Permission denied (publickey)` | `genkey use NAME` (2.4, D12): one command points `Host github.com` to the key and tests it; card 01's step *change which key a forge uses* shows it; `list`'s alias column names the key each block uses (D10) |
| F4 | No genkey command switches that block | by design: genkey never rewrites an existing `Host` block (ssh obeys the first). `create` and `export` print the line to change, among other lines; `make-universal` prints nothing | `genkey use NAME` changes the block, after a backup (D12). `create`, `export` and `make-universal` see a provider block naming another key and offer to switch it, running `use` on a yes (D10). The owner said: *it must be automated, no edit by hand* |
| F5 | Did not know how to show a key's public line from the UniversalKey | today: `cat ~/.ssh/NAME.pub`, or `genkey load` then `ssh-add -L` | card 02's step *show a public key*; `genkey list --public` (D9) |
| F6 | Thought `load` would write the ssh config on a new machine | `load` writes nothing (agent only, S4); `export` writes the key and the block | card 02's table *export or load* |
| F7 | Did not know how to save the updated UniversalKey to the wallet | which file (the one changed today), which entry, what never to store beside it | card 03; `where --since` |
| F8 | Tried `genkey export --name <forge key>` to point `github.com` to it; typed the master password and the key passphrase twice, then got *an ssh key already exists* | `export` checks the file only after asking every secret, and its message says neither that the key is already usable nor what to do instead. Even if it had run, the existing `Host github.com` block would have stayed unchanged (F4) | `export` checks the file and the block **before** asking any secret, and says: *already in `~/.ssh`, nothing to export; to make `github.com` use it: `genkey use NAME`* (D11); card 01's step of F3 |

## 2. The design

**2.1 The map, `TUTOS/README.md`.** One page: the big picture for dummies (§2.3), then a table, one
row per lifecycle: *you want to…*, the card, the time it takes, the secrets you type. Then **where
things live**: `~/.ssh/` (your keys, in clear but under a passphrase), `~/.ssh/config` (the
shortcuts), `~/.cgs/.ukey/` (the two sealed files), the forge (public keys only), your wallet (a
copy, outside genkey).

**2.2 The cards.** The new files, and what each replaces:

| Card | Lifecycle stages, each one step | Replaces |
|---|---|---|
| `01_first_key.md` | make → register → test → every day → **change which key a forge uses** (`genkey use NAME`, F3–F4) → retire (revoke, remove). *If it fails* holds `Permission denied (publickey)`: `ssh -G github.com` shows the key ssh offers; `genkey use NAME` with a registered key, or register the one it offers | 01 |
| `02_universal_key.md` | the rule first: *one e-mail and one master password, always*, or you start a second store (F2) → first universal key → **add a key** (a new one, or an existing one) → see what it holds (`where`, `list`) → **show a public key** (F5) → use it on another machine, with a two-row table *`export`: key and ssh config written, your machine / `load`: agent only, nothing written, a machine not yours* (F6) → leave that machine → two stores already? move each key into one (`export` from one, `make-universal` into the other) | 02, 03 |
| `03_wallet.md` | which file (`where` names it, F7) → what goes in the wallet entry (the file, the e-mail it opens with, the date; never the master password) → when to refresh the copy (after every addition) → restore on a new machine → check the restored copy opens (`list --file`) | new |
| `04_servers.md` | a server by name → **its address and port** (`--address`, `--port`, or `--hosts-file`) → log in → a deploy key for one repository → revoke | 04, 05 part 4 |
| `05_git_crypt.md` | a new repository (`crypt-init`) → **another repository, already encrypted** (`crypt-add`) → unlock → work → lock → on a host, and what a session leaves | 05 parts 1–3 |

The explanations removed from the cards (the two secrets, why it is safe, its limits, the levels,
scripts with `--password-fd`) go to a new `docs/concepts.md`, which every card links to once, at the
end. Nothing true today is lost: it moves.

**2.3 The template of a card.** Every card has these parts, in this order, and nothing else:

1. A title: *what you get*, in five words or fewer.
2. **The abstract, compact** (DOCSTYLE §1): its five answers in one line each, with *You need* (the
   cards before it, the secrets) and *Time* (minutes).
3. **The mermaid for dummies**: the lifecycle of this card. Eight nodes at most, everyday words
   (*your laptop*, *the sealed file*, *your wallet*, *GitHub*), at most one path, `YOU ARE HERE` on
   the stage the card starts from. No arrow label longer than three words.
4. **The steps**, one per lifecycle stage: a heading in the imperative, one `bash` block of five
   lines at most, then *You should see:* and the one line that proves it worked.
5. **If it fails**: a table of three rows at most, *message → what to do*.
6. **Next**: one link to the next card, and one to `docs/concepts.md`.

**Budgets** (D5): a card holds 100 lines at most, the map 80. No paragraph is longer than three
lines. A test enforces them (2.5).

**2.4 The CLI aids.** `where` and `list` are read-only. They write nothing, and they print no secret
and no address. The new-store guard and the `make-universal` hint change no file genkey writes.

| Command | Secret | What it prints |
|---|---|---|
| `genkey where` | none | The store's folder (`~/.cgs/.ukey/`, or `$ATCGS_UKEYS`) and each sealed file there: its kind (UniversalKey, crypt store, `.bak`), size, mode and last change. A warning if a mode is not 0600/0700 or if the folder sits in a git work tree (S5). Then **what to copy to your wallet**: the files changed since the date given by `--since`, or all of them. With no file: `none yet`, and the command that makes the first one |
| `genkey list` | master password | As today, one line per key, plus three columns: in `~/.ssh`, the `Host` alias in `~/.ssh/config` that names it, loaded in the agent. The git-crypt names as today. A `--file [PATH]` option (D3) opens a given copy, a restored one for example; with no PATH it opens the user's own UniversalKey `~/.cgs/.ukey/<uid>.ukey`, and says whether it opens |

| `genkey list --public` | master password | the public line of each key (`ssh-ed25519 AAAA… comment`), ready to paste on a forge (F5, D9) |
| new-store guard, on `create --universal` and `make-universal` | — | when the e-mail and master password open no UniversalKey but the folder holds others: *no UniversalKey opens with this e-mail and master password; N other(s) exist. A different e-mail or password starts a new one. Start a new UniversalKey? [y/N]*. With `--password-fd` it refuses unless `--new-store` is given (F2, D8) |
| **`genkey use NAME`** | none when `~/.ssh/NAME` exists; otherwise the master password and a key passphrase, to export it first | Finds the `Host` the key belongs to from its name (the provider, the server, or the deploy alias; `--host ALIAS` overrides). If no block exists, appends genkey's block. If one exists, **changes only its `IdentityFile` line**, and adds `IdentitiesOnly yes` if missing; every other line, and every other block, stays byte for byte. Before writing: prints the line before and after, copies the config to `config.bak`, then writes atomically, 0600. Refuses a config that is a symbolic link or sits in a git work tree, printing the command's effect instead. Then tests it: for a forge, `ssh -T` through the alias, and says *authenticated as ACCOUNT*, or *the forge does not know this key: paste this line at URL* with the public line; for a server, says the alias to try. Under `--password-fd` or without a terminal it asks nothing more: `use` is itself the consent (F3, F4, F8, D12) |
| `export`'s early check | — | the key file and the `Host` block are checked before any secret is asked; an existing file is refused with the F8 message, which gives `genkey use NAME` when the provider's block names another key (F8, D11) |
| the switch offer, on `create`, `export` and `make-universal` | — | when the provider's `Host` block names another key: *`Host github.com` uses id_…_laptop. Switch it to this key? [y/N]*; a yes runs `use`. Under `--password-fd`: no question, the block is left, and the `use` command is printed (F4, D10) |

`where` needs no e-mail: it lists every sealed file in the folder, as atCGS's `adopt` does, and
says how many UniversalKeys there are, with *one e-mail and master password per person* when there
are several. `list`'s alias column also says, for a forge key, when the provider's `Host` block
names another key (F3).
`list --file` is how card 03 checks a restored copy before it is trusted.

**2.5 The tutorials are tested.** A new `tests/test_tutorials.py`:

- every card has the parts of 2.3, in order, and keeps its budget;
- every `pixi run genkey …` line in a card parses with genkey's own parser (`_parser()`), so a
  command renamed or an option removed breaks the test, not the reader;
- every relative link in `TUTOS/`, `docs/` and `README.md` resolves;
- every mermaid block has eight nodes at most in a card.

Running the commands for real stays the orchestrator's job at G1, in a temporary `$HOME`, as in
GitCryptKeys.

## 3. Lanes

### 3.1 The interfaces the orchestrator freezes at G0

| Interface | Frozen | Who needs it |
|---|---|---|
| **I1 — the file map** | the five new file names of 2.2, `docs/concepts.md`, and for each old file the card that replaces it; the section headings of `docs/concepts.md` | every docs lane links to it; L2 checks it |
| **I2 — the template** | 2.3 written into AdditionalSpecs as the tutorial contract: the parts, their order, the budgets (D5) | the card lanes write it; L2 enforces it |
| **I3 — the CLI aids** | `genkey where [--since YYYY-MM-DD]`, its output lines (fields, order, the warning lines); `genkey list` columns, `--file [PATH]` (D3, PATH optional) and `--public` (D9); the new-store guard's prompt and `--new-store` (D8); `genkey use NAME [--host ALIAS]`, its block edit, backup, refusals, test and messages (D12); the switch offer (D10); `export`'s early check (D11); `KeyGen.use_key(...)` and `KeyGen.set_identity_file(config_path, host, key_path) -> tuple[str, str]` (the line before and after); `KeyGen.store_files() -> list[StoreFile]` with `path`, `kind`, `size`, `mode`, `mtime` | L1 writes it; L2 parses it; the cards show it |

The orchestrator also writes, at G0: AdditionalSpecs §2 (the command changes, `use` among them, and the ssh config rule reworded to *an existing `Host` block is never changed silently: only `genkey use`, or a yes to the switch offer, changes its `IdentityFile` line, after a backup*), the digest line of that rule, the digest line
for the tutorial contract, and `sshKeyGen-dev.md` step 5 reworded to *a use case gets a step in its
lifecycle card*.

### 3.2 The lanes

Each lane is one worker in its own worktree (AgentConduct §4.3) and alone owns its files. No lane
touches the version files, the CHANGELOG's version heading, this ticket or the specs. Each card lane
deletes the old files its cards replace (I1) and repairs the links to them inside its own files.

| Lane | Holds | Owns | Waits for |
|---|---|---|---|
| **Orchestrator** (not a lane) | G0: freezes I1–I3 and the spec lines of 3.1. Then quotes each lane, then the whole; runs every card command as written in a temporary `$HOME` at G1; bumps; CHANGELOG; one record per lane; archives after G2 | specs, this ticket | §4 answered |
| **L1 cli** | 2.4: `where`, `list`'s columns, `--file` and `--public`; `genkey use` and the switch offer; the new-store guard; `export`'s early check; `store_files()` | `src/sshKeyGen/cli.py`, `src/sshKeyGen/keygen.py` (read-only helpers only: no byte of a sealed file changes), `src/sshKeyGen/__init__.py`, new `tests/test_cli_where.py`, new `tests/test_new_store_guard.py`, new `tests/test_use.py` | G0 |
| **L2 checks** | 2.5 | new `tests/test_tutorials.py` | G0; the commands of I3 are marked expected-to-fail until L1 merges |
| **L3 start** | the map (2.1, its big picture) and card 01 | `TUTOS/README.md`, `TUTOS/01_first_key.md`; deletes `01_key_for_this_machine.md` | G0 |
| **L4 ukey** | cards 02 and 03; the wallet (D2) | `TUTOS/02_universal_key.md`, `TUTOS/03_wallet.md`; deletes `02_key_for_every_machine.md`, `03_make_a_key_universal.md` | G0; shows `where` and `list --file` from I3 |
| **L5 hosts** | cards 04 and 05; the links in the ssh guide | `TUTOS/04_servers.md`, `TUTOS/05_git_crypt.md`, `docs/ssh-git-guide.md`; deletes `04_deploy_key_on_a_server.md`, `05_unlock_a_git_crypt_repository.md` | G0 |
| **L6 concepts** | `docs/concepts.md` (what left the cards, 2.2); the tutorial list and the use-case lines of `README.md`, under 150 lines; CHANGELOG prose (where each old tutorial went) | new `docs/concepts.md`, `README.md` | G0 |

**Why six lanes.** Every card is its own file, so the card lanes never touch the same file. Two
cards a reader goes through in one go (02 and 03; 04 and 05) stay with one writer so that the
voice holds. `cli.py` is edited by L1 only. L2 is apart so that the checks are not written by the
lanes they check.

### 3.3 The wave and its gates

| Step | What | Gate |
|---|---|---|
| **G0** | The orchestrator, after §4 is answered | I1–I3 and the spec lines in place; `cgitsync status` `errors=0` |
| **W1** | L1 to L6 at once, each in its own worktree | per lane: lint, its tests; the orchestrator quotes each |
| **G1** | The lead merges L1, then L2 (expected failures taken out), then L3–L6, into `HT-BETA` | the whole suite, `tests/test_tutorials.py` included; every card command run as written in a temporary `$HOME`, on temporary repositories; no link left to an old file; README under 150 lines; the quote of the whole; release (§6) |
| **G2** | The fast-appropriation check (§5), by someone who has not read the old tutorials (D6) | the targets of §5 |

```mermaid
graph LR
    D["§4 decisions"] --> G0["G0 · orchestrator<br/>freeze I1–I3"]
    G0 --> L1["L1 cli<br/>where, list"]
    G0 --> L2["L2 checks"]
    G0 --> L3["L3 map + 01"]
    G0 --> L4["L4 02 + 03"]
    G0 --> L5["L5 04 + 05"]
    G0 --> L6["L6 concepts<br/>README"]
    L1 & L2 & L3 & L4 & L5 & L6 --> G1["G1 · merge, quote<br/>release 1.2.0"]
    G1 --> G2["G2 · a newcomer<br/>times the cards"]
    G2 --> N["then: implement HostLevelKeys"]

    classDef ready fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    classDef waiting fill:#E0E0E0,color:#222,stroke:#777,stroke-width:1px;
    class D ready;
    class G0,L1,L2,L3,L4,L5,L6,G1,G2,N waiting;
```

*Blue: can start now. Grey: waits for what points to it. 2026-12-15.*

## 4. Decisions for the owner (asked before the first edit)

| # | Question | Proposed | Owner's answer (2026-12-15) |
|---|---|---|---|
| D1 | The old tutorial files: delete them, or leave a three-line stub that points to the new card | delete them, repair every link in the tree, and say in the CHANGELOG where each went. Links from outside (atCGS, issues) are checked by the orchestrator and listed | **Delete** the old files, repair the links. |
| D2 | What card 03 tells the user to keep in the wallet | the two sealed files (`<uid>.ukey`, `<uid>.crypt.ukey`) in the wallet's file storage, refreshed after every addition. The master password is **not** stored next to them: kept in memory, or in a separate entry under another lock. The `.bak` is never copied | **As proposed**: sealed files only in the wallet (`<uid>.ukey`, `<uid>.crypt.ukey`); the master password never beside them; the `.bak` never copied. |
| D3 | How a restored copy is checked: `genkey list --file PATH`, or a command of its own (`genkey check PATH`) | `list --file`: one command less to learn, and it shows what the copy holds | **Changed from the proposal**: `genkey list --file [PATH]`, PATH **optional**. With no PATH it opens the user's own UniversalKey, `~/.cgs/.ukey/<uid>.ukey` (or `$ATCGS_UKEYS`), for the given e-mail. This default is stated very clearly in `--help`, in every card that shows it and in AdditionalSpecs. |
| D4 | `genkey where --since DATE`, which names the files changed since the last backup, or no date at all | `--since`: the user writes the date of the copy in the wallet entry; without the option, every file is listed | **Yes**: `genkey where --since DATE`. |
| D5 | The budgets: 80 lines per card, 60 for the map, three lines per paragraph, three lines per `bash` block, six nodes per card graph | as proposed | **Changed from the proposal, looser**: a card 100 lines at most, the map 80, a paragraph 3 lines, a `bash` block 5 lines, a card diagram 8 nodes. |
| D6 | Who does the G2 check, and when the ticket is archived | a person (or a fresh agent session given only the README) who has not read the old tutorials, on a clean account; archived after G2, the orchestrator's records written at G1 | **As proposed**: a fresh tester at G2, archive after G2, records at G1. |
| D7 | The language of the cards | English, as all of genkey's documents | **English.** |
| D8 | The new-store guard (F2): ask before starting a second UniversalKey, and refuse it under `--password-fd` without `--new-store`; or only print a warning | ask, and refuse in scripts: a second store made by a typo is the trap the owner fell into. atCGS is not affected: it calls no genkey command | **As proposed**: ask, and refuse under `--password-fd` without `--new-store`. |
| D9 | The public line: `genkey list --public`, or a command of its own (`genkey show NAME`) | `list --public`: one command less, and it lists every key at once | **As proposed**: `genkey list --public`. |
| D10 | The switch offer: `create`, `export` and `make-universal` ask to switch a provider block that names another key, and `list` flags it | yes: they are the places the owner looked. Under `--password-fd`, no question: the block is left and the `use` command printed | **As proposed**: the switch offer on `create`, `export` and `make-universal`; no question under `--password-fd`, the `use` command is printed. |
| D11 | `export` of a key already in `~/.ssh`: refused before any secret is asked, with the message of F8; or the same refusal as today | before any secret, with the message: asking three secrets to say no is the trap of F8 | **As proposed**: refused before any secret is asked, with the message of F8. |
| D12 | `genkey use` (the owner asked for it: no edit by hand): its name (`use`, or `switch`), and whether it runs the `ssh -T` test itself | `use`, and it tests: the owner's push failed with no explanation; *authenticated as* or *paste this line at URL* closes the loop. The test needs the network; offline, it says so and the config change stands | **As proposed**: `genkey use NAME`, with the `ssh -T` test. |

## 5. Acceptance

**The fast-appropriation targets** (G2), each timed from the root `README.md`, in a clean `$HOME`:

| Target | Limit |
|---|---|
| a first key, made, registered and tested (card 01) | 5 minutes |
| a first universal key, then a second one added, then `genkey where` names the file to copy | 5 minutes |
| the wallet copy restored in another `$HOME` and checked with `list --file` | 5 minutes |
| a server reached by alias, with its address and port | 5 minutes |
| a git-crypt repository made, a second one added, both unlocked, then locked | 10 minutes |
| *where is my UniversalKey?* answered from the map alone | 30 seconds |
| **the owner's session replayed** (§1.1): a clean `$HOME` set up with two UniversalKeys and a `Host github.com` block naming an unregistered key; the tester, with the cards only and without editing a file, finds why the push fails, fixes it with `genkey use`, shows the public key, and saves the right file to a wallet folder | 10 minutes |

The tester notes every place they stopped to think. Each note becomes a fix before archiving, or an
item of a new short ticket.

**And at G1:**

- every row of §1.1 is answered where its last column says, and the orchestrator quotes each one;
- the new-store guard: with credentials that open nothing and another file present, nothing is written until the answer is yes; under `--password-fd` without `--new-store` it refuses and writes nothing; with no other file it asks nothing (tested);
- `genkey use NAME` on a config whose `Host github.com` names another key changes that one line, adds `IdentitiesOnly yes` if missing, leaves every other byte, writes `config.bak`, and `ssh -G github.com` then names the key; with no block it appends genkey's; a symbolic link or a config in a work tree is refused and nothing is written; the forge test runs against a fake `ssh` (tested). No card asks the reader to edit `~/.ssh/config`;
- `export` of a key already in `~/.ssh` asks no secret, writes nothing, and prints the message of F8 (tested);
- `list --public` prints exactly the `.pub` line `export` would write (tested);

- the five cards and the map exist, the old files are gone, and no link in the tree points to them;
- `tests/test_tutorials.py` passes: template, budgets, every command parses, links resolve;
- every card command runs as written in a temporary `$HOME`;
- `genkey where` lists the sealed files with no password and prints no secret; with a folder in a
  work tree or a wrong mode it warns; with no file it says so;
- `genkey list` shows the three new columns; `list --file` opens a copy and refuses a file that does
  not open, saying so, with no stack trace; it writes nothing (tested);
- `tests/fixtures/` open unchanged, and no byte of a sealed file, HKDF string or C1 parameter moved
  (AdditionalSpecs §5);
- `pixi run lint`, `pixi run test`, `cgitsync status` with `errors=0`.

## 6. Release

`MINOR`: 1.1.0 → **1.2.0**. Two commands (`where`, `use`) and options are added, `list` prints more,
`create`, `export` and `make-universal` offer to switch a block, and the tutorials are replaced.
Nothing is removed from the command line. No sealed file changes; `~/.ssh/config` changes only on
`use` or a yes, never silently.

## 7. Out of scope

- **Connecting a wallet** (an API, a CLI of a password manager): WalletConnector, pile 2.
- The tutorials of HostLevelKeys (a section *a key per level* in card 04) and of GitIdentities (a new
  card 06): written by those plans, in this template.
- Translations of the cards.
- Any change to the UniversalKey or the crypt store. In `~/.ssh/config`, only the `IdentityFile` and
  `IdentitiesOnly` lines of the one block `use` names; never `HostName`, `Port` or `User`.

## 8. G2 result — 2026-12-15

Five fresh agents, given only the README and the cards, on throwaway accounts (two rounds; the second on the fixed cards).

| Task | Round 1 | Round 2 (after the fixes) |
|---|---|---|
| T1 first key | pass, 0 stops | pass, 0 stops, about 3 min |
| T2 UniversalKey, second key, `where`, export or load | pass, 3 stops | pass, 1 stop, about 7 min (limit 5; it also ran steps 5 and 7) |
| T3 wallet copy, restore, check | pass, 2 stops | pass, 0 stops, about 4 min |
| T4 the owner's session replayed | pass, 4 stops | pass, 1 stop, about 6 min |
| T5 where is my UniversalKey (map alone) | pass, about 20 s | pass, about 20 s |
| T6 server, address and port, deploy key | pass, no stops | pass, 0 stops |
| T7 git-crypt, a second repository, unlock, lock | pass, gaps | pass, 1 stop |

Fixed from the findings: the cards (real output quoted, `make-universal` only for a key made without `--universal`, the public key copied to the server before the first login, `--name` for a repository with no origin, a wallet file list that matches what `where` prints, a `chmod`-ready folder, deleting the old store, `crypt-init` before the first commit of the secret files), and four messages (`use` on a missing key, `crypt-unlock` with no key of that name, the empty-store hint, the config hint of `create`, which now says `genkey use NAME`). Left for a later short ticket: `use` on a deploy key with no alias block edits the provider block; a stale `.tmp` after a crashed write makes the next backup fail; `crypt-init` and `crypt-add` ask for the master password twice only the first time; `where` prints `~`, not the full path.
