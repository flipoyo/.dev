# LifecycleTutorials — short tutorial cards, one per lifecycle, so that a newcomer gets going fast

*Created: 2026-12-15*

*Branch: HT-BETA*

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

**What you need to do with it.** `implement LifecycleTutorials`, after GitCryptKeys is archived and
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

## 2. The design

**2.1 The map, `TUTOS/README.md`.** One page: the big picture for dummies (§2.3), then a table, one
row per lifecycle: *you want to…*, the card, the time it takes, the secrets you type. Then **where
things live**: `~/.ssh/` (your keys, in clear but under a passphrase), `~/.ssh/config` (the
shortcuts), `~/.cgs/.ukey/` (the two sealed files), the forge (public keys only), your wallet (a
copy, outside genkey).

**2.2 The cards.** The new files, and what each replaces:

| Card | Lifecycle stages, each one step | Replaces |
|---|---|---|
| `01_first_key.md` | make → register → test → every day → retire (revoke, remove) | 01 |
| `02_universal_key.md` | first universal key → **add a key** (a new one, or an existing one) → see what it holds (`where`, `list`) → use it on another machine (copy, `load` or `export`) → leave that machine | 02, 03 |
| `03_wallet.md` | what goes in the wallet → when to refresh the copy (after every addition) → restore on a new machine → check the restored copy opens | new |
| `04_servers.md` | a server by name → **its address and port** (`--address`, `--port`, or `--hosts-file`) → log in → a deploy key for one repository → revoke | 04, 05 part 4 |
| `05_git_crypt.md` | a new repository (`crypt-init`) → **another repository, already encrypted** (`crypt-add`) → unlock → work → lock → on a host, and what a session leaves | 05 parts 1–3 |

The explanations removed from the cards (the two secrets, why it is safe, its limits, the levels,
scripts with `--password-fd`) go to a new `docs/concepts.md`, which every card links to once, at the
end. Nothing true today is lost: it moves.

**2.3 The template of a card.** Every card has these parts, in this order, and nothing else:

1. A title: *what you get*, in five words or fewer.
2. **The abstract, compact** (DOCSTYLE §1): its five answers in one line each, with *You need* (the
   cards before it, the secrets) and *Time* (minutes).
3. **The mermaid for dummies**: the lifecycle of this card. Six nodes at most, everyday words
   (*your laptop*, *the sealed file*, *your wallet*, *GitHub*), at most one path, `YOU ARE HERE` on
   the stage the card starts from. No arrow label longer than three words.
4. **The steps**, one per lifecycle stage: a heading in the imperative, one `bash` block of three
   lines at most, then *You should see:* and the one line that proves it worked.
5. **If it fails**: a table of three rows at most, *message → what to do*.
6. **Next**: one link to the next card, and one to `docs/concepts.md`.

**Budgets** (D5): a card holds 80 lines at most, the map 60. No paragraph is longer than three
lines. A test enforces them (2.5).

**2.4 The CLI aids.** Both are read-only. They write nothing, and they print no secret and no
address.

| Command | Secret | What it prints |
|---|---|---|
| `genkey where` | none | The store's folder (`~/.cgs/.ukey/`, or `$ATCGS_UKEYS`) and each sealed file there: its kind (UniversalKey, crypt store, `.bak`), size, mode and last change. A warning if a mode is not 0600/0700 or if the folder sits in a git work tree (S5). Then **what to copy to your wallet**: the files changed since the date given by `--since`, or all of them. With no file: `none yet`, and the command that makes the first one |
| `genkey list` | master password | As today, one line per key, plus three columns: in `~/.ssh`, the `Host` alias in `~/.ssh/config` that names it, loaded in the agent. The git-crypt names as today. A `--file PATH` option (D3) opens a given copy, a restored one for example, instead of the store, and says whether it opens |

`where` needs no e-mail: it lists every sealed file in the folder, as atCGS's `adopt` does.
`list --file` is how card 03 checks a restored copy before it is trusted.

**2.5 The tutorials are tested.** A new `tests/test_tutorials.py`:

- every card has the parts of 2.3, in order, and keeps its budget;
- every `pixi run genkey …` line in a card parses with genkey's own parser (`_parser()`), so a
  command renamed or an option removed breaks the test, not the reader;
- every relative link in `TUTOS/`, `docs/` and `README.md` resolves;
- every mermaid block has six nodes at most in a card.

Running the commands for real stays the orchestrator's job at G1, in a temporary `$HOME`, as in
GitCryptKeys.

## 3. Lanes

### 3.1 The interfaces the orchestrator freezes at G0

| Interface | Frozen | Who needs it |
|---|---|---|
| **I1 — the file map** | the five new file names of 2.2, `docs/concepts.md`, and for each old file the card that replaces it; the section headings of `docs/concepts.md` | every docs lane links to it; L2 checks it |
| **I2 — the template** | 2.3 written into AdditionalSpecs as the tutorial contract: the parts, their order, the budgets (D5) | the card lanes write it; L2 enforces it |
| **I3 — the CLI aids** | `genkey where [--since YYYY-MM-DD]`, its output lines (fields, order, the warning lines); `genkey list` columns and `--file PATH` (D3); `KeyGen.store_files() -> list[StoreFile]` with `path`, `kind`, `size`, `mode`, `mtime` | L1 writes it; L2 parses it; the cards show it |

The orchestrator also writes, at G0: AdditionalSpecs §2 (the two command changes), the digest line
for the tutorial contract, and `sshKeyGen-dev.md` step 5 reworded to *a use case gets a step in its
lifecycle card*.

### 3.2 The lanes

Each lane is one worker in its own worktree (AgentConduct §4.3) and alone owns its files. No lane
touches the version files, the CHANGELOG's version heading, this ticket or the specs. Each card lane
deletes the old files its cards replace (I1) and repairs the links to them inside its own files.

| Lane | Holds | Owns | Waits for |
|---|---|---|---|
| **Orchestrator** (not a lane) | G0: freezes I1–I3 and the spec lines of 3.1. Then quotes each lane, then the whole; runs every card command as written in a temporary `$HOME` at G1; bumps; CHANGELOG; one record per lane; archives after G2 | specs, this ticket | §4 answered |
| **L1 cli** | 2.4: `where`, `list`'s columns and `--file`; `store_files()` | `src/sshKeyGen/cli.py`, `src/sshKeyGen/keygen.py` (read-only helpers only: no byte of a sealed file changes), `src/sshKeyGen/__init__.py`, new `tests/test_cli_where.py` | G0 |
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

| # | Question | Proposed |
|---|---|---|
| D1 | The old tutorial files: delete them, or leave a three-line stub that points to the new card | delete them, repair every link in the tree, and say in the CHANGELOG where each went. Links from outside (atCGS, issues) are checked by the orchestrator and listed |
| D2 | What card 03 tells the user to keep in the wallet | the two sealed files (`<uid>.ukey`, `<uid>.crypt.ukey`) in the wallet's file storage, refreshed after every addition. The master password is **not** stored next to them: kept in memory, or in a separate entry under another lock. The `.bak` is never copied |
| D3 | How a restored copy is checked: `genkey list --file PATH`, or a command of its own (`genkey check PATH`) | `list --file`: one command less to learn, and it shows what the copy holds |
| D4 | `genkey where --since DATE`, which names the files changed since the last backup, or no date at all | `--since`: the user writes the date of the copy in the wallet entry; without the option, every file is listed |
| D5 | The budgets: 80 lines per card, 60 for the map, three lines per paragraph, three lines per `bash` block, six nodes per card graph | as proposed |
| D6 | Who does the G2 check, and when the ticket is archived | a person (or a fresh agent session given only the README) who has not read the old tutorials, on a clean account; archived after G2, the orchestrator's records written at G1 |
| D7 | The language of the cards | English, as all of genkey's documents |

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

The tester notes every place they stopped to think. Each note becomes a fix before archiving, or an
item of a new short ticket.

**And at G1:**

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

`MINOR`: 1.1.0 → **1.2.0**. A command and an option are added, `list` prints more, and the
tutorials are replaced. Nothing is removed from the command line, and no file genkey writes changes.

## 7. Out of scope

- **Connecting a wallet** (an API, a CLI of a password manager): WalletConnector, pile 2.
- The tutorials of HostLevelKeys (a section *a key per level* in card 04) and of GitIdentities (a new
  card 06): written by those plans, in this template.
- Translations of the cards.
- Any change to the UniversalKey, the crypt store or the ssh config that genkey writes.
