# LocalMemoryCleanUp — `genkey local-memory-clean-up` cleans what handling secrets leaves on the machine it runs on: the clipboard, the trash, key files out of place, the agent and the shell history

*Created: 2026-12-16*

*Revised: 2026-12-16 — implemented at G1 in 1.3.0 (six lanes merged); the owner added a requester check (the master password of the UniversalKey here), and G2 red-team rounds hardened the code (section 9); the owner's runs on the owner's machines are pending (fresh agent on throwaway accounts, then the owner on workstation, laptop, HTB1, MOLO1), then archived (D9)*

*Revised: 2026-12-16 — the owner, after G1: "such a tool should require the requester password". A real clean now asks the master password of the UniversalKey on this machine (`--email`); `--explore` and `--dry-run` ask nothing. First built with the operating-system password checked by `sudo`, then changed the same day because the owner's laptop has no `sudo` (AskUserQuestion). Release 1.3.0 not yet committed, so unchanged. Decision D11 below*

*Branch: HT-BETA*

*Landed: 2026-12-16, release 1.3.0. Closed the same day by the owner's decision ("I don't have time to finish now"), before the owner's runs on the real machines (D9) and before the open points of section 9: what remains is carried by the ticket LocalMemoryCleanUpCheck*

> **The request — 2026-12-16** (short ticket `host-memory-clean-up`, from adminSys, made while
> unlocking `secrets/` in its plan Molo1Takeover; closed as
> `archive/.closedUserTicket/20261216_host-memory-clean-up.md`): *genkey should have a
> `host-memory-clean-up` function that cleans the trash, the clipboard memory and the other
> sensitive areas, to be used to clean all the owner's hosts.* The owner had pasted the master
> password from the wallet at genkey's prompt several times, on several machines, and put the
> git-crypt key file of `adminSys-secrets` on disk (`~/safe`) to adopt it into the crypt store. The
> request is outside the roadmap TowardsHTBS and first in sshKeyGen's order of work. It was point 4
> of adminSys's request `genkey-secret-handling` (still to be transferred), whose points 3 and 5
> (`crypt-run`, `bck-up create`) will call it.

> **Owner answers — 2026-12-16**, asked while writing this plan:
> - **Local, not for a host: the command is `local-memory-clean-up`.** It cleans the machine it
>   runs on, nothing else. No fan-out over ssh: to clean a host, log in there and run it.
> - **The trash: key files only by default.** `--full` empties the whole trash (below).
> - **A new card, `TUTOS/06_clean_a_machine.md`**, and `docs/clean-up.md`. GitIdentities' card
>   becomes 07 (that plan changed in the same run).
> - **Nothing is installed for it.** genkey must, for now, clean whatever clipboard the local
>   session uses on **Debian and RHEL**, with the tools already there. It has an **exploring
>   function** that finds the local session and tools, from the environment variables among other
>   signs, and reports what it found.
> - **Clean every file that is not in its proper place**, the clipboard and the trash first. A
>   sealed file in `~/.cgs/.ukey/`, a key in `~/.ssh/`, the key of a repository unlocked on purpose
>   are in their proper place and stay; a copy of any of them elsewhere is cleaned.
> - **Rank 1-1**: before HostLevelKeys (1-2, now release 1.4.0) and GitIdentities (1-3).
> - **The system family is an argument, `--os debian` or `--os rhel`, `debian` by default** (same
>   day, after the plan was written). It is not guessed.
> - **The run ends with two counts and nothing else that could identify a secret:** the number of
>   hidden keys found, and the length of the clipboard history cleaned (its number of entries). No
>   file name, key name, clipboard text or password in those last lines.
> - **`--full` cleans the whole clipboard history and the whole trash** (same day). Without it, only
>   what looks like a secret goes. **`--dry-run` shows the paths of the key files**, so the user can
>   check them; the real run shows counts only (D10 answered).

> **Owner answers — 2026-12-16 (implementation run)**, asked before the first edit; each is in §4:
> - **D1** one confirmation, `Clean these N items? [y/N]`, plus `--yes`; no terminal and no `--yes`:
>   refused, nothing changed.
> - **D2** the whole home (skipping `~/.cache`, `node_modules`, `.pixi`, `.git/objects`, files over
>   1 MiB, symbolic links) **plus** the user's own files in `/tmp` and `$XDG_RUNTIME_DIR`.
> - **D3** the store's `.bak` files are cleaned by default; the store itself stays.
> - **D4, changed from the proposal.** Default: only the history lines that carry a secret (patterns
>   of 2.5), shown masked, one yes or no for all, only those lines removed. **With `--full`: every
>   history file (bash, zsh, fish, python) is emptied**; the confirmation names the number of files,
>   never their content. The proposal's rule *never a whole history* becomes *never a whole history
>   except with `--full`* (2.1, 2.5, 2.7 and the digest line follow).
> - **D5** overwrite once, then unlink; the report says SSD and copy-on-write blocks may survive.
> - **D6** exit 0 when nothing *could not clean*, else 1.
> - **D7** wallet data never touched, listed as *kept*: KeePassXC `*.kdbx`, `~/.password-store`,
>   GNOME keyrings (`~/.local/share/keyrings`), the data folders of Bitwarden, 1Password, Proton Pass.
> - **D8** a manager's history file when it is not running: without `--full` reported (*on disk only,
>   N entries: use --full*); with `--full` removed.
> - **D9** archived after G2: a fresh-agent G2 on throwaway accounts, then the owner runs it locally on
>   the workstation, the laptop, HTB1 and MOLO1 and reads each report.
> - **D10** (earlier) `--dry-run` shows the paths of the key files; the real run and its confirmation
>   give counts only.
> - Fixed earlier: `--os debian|rhel`, `debian` by default, never guessed; the run **always** ends with
>   exactly the two count lines of 2.6; `--full` also covers the whole clipboard history and the whole
>   trash; nothing is installed.

## Abstract — read this first

**The one-line version.** `genkey local-memory-clean-up --explore` says what this machine has (the
session, the clipboard and its manager, the trashes, the key files out of place, the agent, the
shell histories). `genkey local-memory-clean-up --dry-run` lists what would be cleaned.
`genkey local-memory-clean-up` cleans it and reports each place as *cleaned*, *not found* or
*could not clean*, then what it never promises.

**What this document is.** The request and the owner's answers (above), what exists today (§1), the
design (§2), the lanes, their frozen interfaces, the wave and its gates (§3), the decisions for the
owner (§4), acceptance (§5), the release (§6) and what is out of scope (§7).

**Why it exists.** A secret typed once leaves copies: in the clipboard and its manager's history, in a
key file left in `~/safe` or `~/Downloads`, in the trash, in a `.bak`, in an agent, in a shell
history. None of them is cleaned today, and the owner cannot tell which ones exist on each machine.

**Who it is for.** The owner, and the agents who implement it.

**What you need to do with it.** `implement LocalMemoryCleanUp`, first in pile 1. Ask §4 first.

```mermaid
graph LR
    E["--explore<br/>session, tools, places"] --> D["--dry-run<br/>the list, nothing changed"]
    D --> C["clean<br/>one confirmation"]
    C --> CB["clipboard<br/>selections, manager history"]
    C --> T["trash<br/>key files; --full: all"]
    C --> F["key files out of place<br/>~/safe, ~/Downloads, copies"]
    C --> A["agent, unlocked repos,<br/>shell history lines"]
    C --> R["report: cleaned, not found,<br/>could not clean, never promised"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class E here;
```

---

## 1. What exists today (1.2.0)

- **Nothing cleans.** `crypt-lock` takes the git-crypt keys out of the repositories under a folder and
  lists what remains; card 02 tells a user leaving a machine to run `ssh-add -D` and remove the
  sealed files by hand.
- **The proper places** are known to genkey: `~/.ssh/` (keys and config), `~/.cgs/.ukey/` (or
  `$ATCGS_UKEYS`: the sealed files, S5), and `.git/git-crypt/` of a repository unlocked with
  `crypt-unlock` until `crypt-lock` (S10). `KeyGen.store_files()` lists the store.
- **Recognisable key material.** An OpenSSH private key (`-----BEGIN OPENSSH PRIVATE KEY-----`), a
  git-crypt key file (its header `\0GITCRYPTKEY`), a sealed file (magic `CGSG`), a `.ukey` or `.bak`
  name.
- **The owner's workstation on 2026-12-16:** an X11 MATE session, no clipboard manager running (the
  selection lives in the program that copied it until another copy replaces it or that program
  exits), 714 files in the trash, a git-crypt key at `~/safe/adminsys-secrets.key`.

## 2. The design

**2.1 One command, local.** `genkey local-memory-clean-up` acts on the machine it runs on, for the
user running it. Options:

| Option | Does |
|---|---|
| `--explore` | prints what it finds (2.2); changes nothing; asks no secret |
| `--dry-run` | prints the full list of what would be cleaned, place by place; changes nothing |
| `--full` | cleans the **whole** clipboard history of every manager, the **whole** trash and **every shell history file** (emptied: bash, zsh, fish, python), instead of the entries and lines that look like a secret and the key files only |
| `--file PATH` (repeatable) | a file to clean even if genkey does not recognise it as key material |
| `--repo DIR` (repeatable) | runs `crypt-lock` on `DIR`, as `genkey crypt-lock DIR` does |
| `--os debian` \| `--os rhel` | the system family, `debian` by default: it chooses the tool names and the install hints (2.2) |
| `--yes` | no confirmation (for scripts; D1) |

It asks no master password: nothing it does needs the store opened. A real clean asks the master password first, checked against this machine's UniversalKey (D11). Without `--dry-run` or
`--explore` it shows the list, asks one confirmation (D1), then cleans, in the order of 2.3.

**2.2 The exploring function.** `explore() -> LocalEnv`, read-only, used by every other part, and
printed by `--explore`. It uses no new dependency and works the same on Debian and RHEL. The
family is the `--os` argument (`debian` by default), never guessed; it words the install hints.

| What | Found from |
|---|---|
| the session | `XDG_SESSION_TYPE`, `WAYLAND_DISPLAY`, `DISPLAY`, `XDG_CURRENT_DESKTOP`, `DESKTOP_SESSION`; `SSH_CONNECTION` or no display: a session with no clipboard |
| the clipboard tools | on `PATH`: `xsel`, `xclip` (X11), `wl-copy` (Wayland); the managers' own clients (`gpaste-client`, `copyq`, `cliphist`, `greenclip`, `qdbus`/`dbus-send` for Klipper, `xfce4-clipman-history`) |
| the clipboard managers | running: process names read from `/proc/*/comm` of the user's processes; on disk: their history files (GPaste, CopyQ, Clipit, Parcellite, Diodon, Klipper, xfce4-clipman, cliphist, greenclip) |
| the trashes | `~/.local/share/Trash` (`XDG_DATA_HOME`), `.Trash-<uid>` and `.Trash/<uid>` at each mount point of `/proc/self/mounts` the user can write |
| key files out of place | 2.4 |
| the agent | `SSH_AUTH_SOCK`, and `ssh-add -l` (count only) |
| the shell histories | `HISTFILE`, `SHELL`, `~/.bash_history`, `~/.zsh_history`, `~/.local/share/fish/fish_history`, `~/.python_history` |

`--explore` prints one line per finding, then what is missing, e.g.
`clipboard: X11, no manager running, no xsel or xclip: could not clean (apt install xsel)`, or `(dnf install xsel)`
with `--os rhel`.
The hint is printed, never run: genkey installs nothing.

**2.3 The places, in order.**

| # | Place | Cleaned how | Default |
|---|---|---|---|
| 1 | **Clipboard selections** | X11: `CLIPBOARD`, `PRIMARY`, `SECONDARY` emptied with `xsel` or `xclip`; Wayland: `wl-copy --clear` and `--primary --clear`. With none of them: *could not clean*, and the hint of 2.2 | yes |
| 2 | **Clipboard manager histories** | by default, the entries that look like a secret (key material, a token such as `ghp_` or `glpat-`, a single word of 16 characters or more with no space, which is how a pasted password looks), removed one by one through the manager's own client (CopyQ `remove`, GPaste `delete`, cliphist `delete`); a manager that cannot remove one entry says *could not clean selectively: use --full*. With `--full`: the whole history (GPaste `empty`, CopyQ, Klipper over D-Bus, cliphist `wipe`, greenclip `clear`), and the history file of a manager not running removed (D8). Each manager says *running*, *on disk only*, or *not found* | the secret-like entries; `--full`: all |
| 3 | **Trash** | in every trash of 2.2, the entries whose file is key material (2.4) and its `.trashinfo`; with `--full`, every entry | key files only; `--full`: all |
| 4 | **Key files out of place** | 2.4 | yes, listed first |
| 5 | **The store's `.bak`** | the `.bak` files of `~/.cgs/.ukey/` (D3) | D3 |
| 6 | **Unlocked repositories** | `--repo DIR`: `GitCrypt.lock_all(DIR)`, its report kept | only with `--repo` |
| 7 | **The agent** | `ssh-add -D` | yes |
| 8 | **Shell history** | 2.5 | the secret lines, shown masked; `--full`: every history file emptied |

**2.4 Key files out of place.** genkey walks the user's home (D2 for the limits), never following a
symbolic link, never inside a proper place (2.1 of §1) or a `.git/` object store, never in a wallet's
data (D7), and lists each file that is:

- an OpenSSH private key, a git-crypt key file, a sealed file, or a `*.ukey` / `*.ukey.bak` name,
  **anywhere but** its proper place: a key whose twin sits in `~/.ssh` is still a copy;
- named with `--file`.

A file that git tracks (`git ls-files --error-unmatch` succeeds, run through the runner seam) is never removed, with or without `--full`: it is reported `kept`, detail `tracked by git`, and not counted as a hidden key; an untracked key file inside a work tree stays in scope (owner, 2026-12-16). The list shows the path, the kind and the size, never the content. A file is removed by overwriting
it once and unlinking it (D5); the report says that on an SSD or a copy-on-write filesystem the old
blocks may survive.

**2.5 The shell history.** By default, in each history file of 2.2, the lines that carry a secret
on the command line (D4: `--password`, `password=`, `-p<word>` after `mysql`/`sshpass`, tokens such as
`ghp_`, `glpat-`, `AKIA`, a line holding `PRIVATE KEY`, a `git-crypt` key path given as an argument;
the exact patterns are frozen in AdditionalSpecs §2.3). Each line is shown **masked**
(`--password=****`) in the list before the one confirmation, the user answers for all of them at once
(D1, D4), and only those lines are removed, the file rewritten atomically with its mode kept. **With
`--full`, every history file of 2.2 (bash, zsh, fish, python) is emptied** (size 0, mode kept): the
confirmation names the number of files, never their content, and no line is listed. Without `--full`
a whole history is never removed. The running shells keep their own memory: the report says to type
`history -c` in each open terminal.

**2.6 The report.** One line per place: `cleaned`, `not found`, `could not clean: <why>`, or
`kept: in its proper place` (for the list of `--explore`). Then the **never-promised** lines, always
printed: the swap; the memory of other processes; the blocks of a file already deleted (SSD,
copy-on-write, journal); a clipboard manager genkey does not know; the shells still open; the wallet,
never touched. Exit 0 when nothing *could not clean*, 1 otherwise (D6).

**The run always ends with exactly two lines**, after the never-promised ones, with counts only:

```
hidden keys found: <N>
clipboard history cleaned: <M> entries
```

*Hidden keys* are the key files found out of their proper place (2.4), in the trash included, plus
those named with `--file`. *Entries* is the length of the clipboard managers' histories removed, all
managers summed, plus the selections emptied. These lines, and every line of the report, hold no file
name, key name, clipboard text or password (S11); `--dry-run` ends with the same two lines, as
*would be cleaned*. `--dry-run` alone also lists the path of each key file found, for the user to check
(D10); the real run and its confirmation give counts only.

**2.7 A rule added: S11.** `local-memory-clean-up` removes nothing outside the places of 2.3; never
follows a symbolic link; never touches a proper place or the wallet's data; empties a whole history file only with `--full`; prints no
secret (key content, a history line unmasked, a clipboard's text); asks nothing for `--explore` and `--dry-run` and, for a real clean only, the master password (D11); and with
`--dry-run` or `--explore` changes nothing (tested by comparing the tree before and after).

**2.8 The modules.** A new package `src/sshKeyGen/cleanup/` that imports `keygen` and `gitcrypt`,
never the reverse, so atCGS can still vendor `keygen.py` whole:

| Module | Holds |
|---|---|
| `cleanup/report.py` | `CleanItem`, `CleanReport`, `LocalEnv` (I1) |
| `cleanup/explore.py` | `explore()` |
| `cleanup/clipboard.py` | places 1 and 2 |
| `cleanup/files.py` | places 3, 4 and 5 |
| `cleanup/history.py` | place 8 |
| `cleanup/__init__.py` | `clean_up(env, options) -> CleanReport`, the order of 2.3, places 6 and 7 |

`clean_up` is the entry point that `crypt-run` and `bck-up create` (adminSys's request
`genkey-secret-handling`, points 3 and 5) will call at their end, with `yes=True` and no history step.

## 3. Lanes

### 3.1 The interfaces the orchestrator freezes at G0

| Interface | Frozen | Who needs it |
|---|---|---|
| **C1 — the report** (frozen text: AdditionalSpecs §2.3, named LC1 there, since §3 already holds atCGS's C1–C6) | `CleanItem(place: str, target: str, status: "cleaned" \| "not-found" \| "could-not" \| "kept" \| "would-clean", detail: str)`; `CleanReport(items: list[CleanItem], never_promised: list[str], hidden_keys: int, clipboard_entries: int)` with `.exit_code` and `.summary() -> list[str]` (the two last lines of 2.6); `LocalEnv` (frozen dataclass: `os_family` ("debian" \| "rhel", from `--os`), `session` ("x11" \| "wayland" \| "tty" \| "ssh"), `desktop`, `clipboard_tools: list[str]`, `managers_running: list[str]`, `managers_on_disk: dict[str, Path]`, `trashes: list[Path]`, `histories: list[Path]`, `agent: bool`) | every lane |
| **C2 — the place functions** | `clipboard.clean(env, dry_run, full) -> tuple[list[CleanItem], int]` (the items, the entries removed); `files.trash(env, dry_run, full) -> list[CleanItem]`; `files.out_of_place(env, extra: list[Path], dry_run) -> list[CleanItem]`; `files.store_backups(dry_run) -> list[CleanItem]`; `history.find(env) -> list[HistoryHit]` and `history.remove(hits) -> list[CleanItem]`; `HistoryHit(path, line_no, masked)`; each takes a replaceable runner (`run(argv) -> CompletedProcess`) and a `proc_root`/`home` so tests use fakes | L2–L5 |
| **C3 — the command** | the options of 2.1; the confirmation text; the output lines of `--explore`, `--dry-run` and the report (2.6); the exit codes | L5 writes it; L6 shows it |

The orchestrator also writes at G0: AdditionalSpecs §1 (the package), §2 (the command), §4 (S11),
the digest lines, and the proper places as a list in §2.

### 3.2 The lanes

**Lane brief rule.** Each lane's first command, before it reads or writes anything, is
`git merge --ff-only HT-BETA` in its own worktree (on 2026-12-15 five worktrees started from an old
commit); the lead writes it at the top of every lane brief, and a lane that cannot fast-forward stops
and reports. Each lane is one worker in its own worktree, brought to the tip of `HT-BETA` that way. It alone
owns its files. No lane touches the version files, the CHANGELOG's version heading, this ticket or
the specs. Every test runs in a temporary `$HOME`, with fake tools on `PATH` and a fake `/proc`; none
touches the real clipboard, trash, home, history or agent.

| Lane | Holds | Owns | Waits for |
|---|---|---|---|
| **Orchestrator** (not a lane) | G0: C1–C3 and the spec lines. Then quotes each lane, then the whole; runs the command on a throwaway account (explore, dry-run, clean); bumps; CHANGELOG; one record per lane; archives after G2 | specs, this ticket | §4 answered |
| **L1 explore** | 2.2, `report.py` (C1 as frozen) | new `cleanup/report.py`, `cleanup/explore.py`, `tests/test_cleanup_explore.py` | G0 |
| **L2 clipboard** | 2.3 places 1–2, the managers' clients and history files | new `cleanup/clipboard.py`, `tests/test_cleanup_clipboard.py` | G0; C1 stubbed until L1 merges |
| **L3 files** | 2.3 places 3–5, 2.4 | new `cleanup/files.py`, `tests/test_cleanup_files.py` | G0; C1 stubbed |
| **L4 history** | 2.5 | new `cleanup/history.py`, `tests/test_cleanup_history.py` | G0; C1 stubbed |
| **L5 cli** | `clean_up`, places 6–7, the command, the confirmation, the report, `__all__` | new `cleanup/__init__.py`, `src/sshKeyGen/cli.py`, `src/sshKeyGen/__init__.py`, `tests/test_cli_cleanup.py` | G0; C2 stubbed until L1–L4 merge |
| **L6 docs** | card 06 in the card template, `docs/clean-up.md` (what is guaranteed and what is not, the managers known, Debian and RHEL hints), the map row, one README line, card 02 step 6 pointing to card 06, CHANGELOG prose | new `TUTOS/06_clean_a_machine.md`, new `docs/clean-up.md`, `TUTOS/README.md`, `TUTOS/02_universal_key.md`, `README.md` | G0 (C3) |

**Why six lanes.** Each place is its own module and test file; `cli.py` and `__init__.py` are edited by
L5 only; `report.py` by L1 only.

### 3.3 The wave and its gates

| Step | What | Gate |
|---|---|---|
| **G0** | The orchestrator, after §4 is answered | C1–C3 and S11 in AdditionalSpecs; the digest lines; `cgitsync status` `errors=0` |
| **W1** | L1 to L6 at once | per lane: lint, its tests; the orchestrator quotes each |
| **G1** | The lead merges L1, L2–L4, then L5 with its stubs out, then L6 | the whole suite, `tests/test_tutorials.py` included; S11 tested (a tree compared before and after `--dry-run` and `--explore`); the command run on a throwaway account; release (§6) |
| **G2** | The owner, on the real machines (D9) | the *Done when* of §5 |

```mermaid
graph LR
    D["§4 decisions"] --> G0["G0 · orchestrator<br/>C1–C3, S11"]
    G0 --> L1["L1 explore"]
    G0 --> L2["L2 clipboard"]
    G0 --> L3["L3 files"]
    G0 --> L4["L4 history"]
    G0 --> L5["L5 cli"]
    G0 --> L6["L6 card 06, docs"]
    L1 & L2 & L3 & L4 & L5 & L6 --> G1["G1 · merge, quote<br/>release 1.3.0"]
    G1 --> G2["G2 · owner<br/>workstation, laptop,<br/>HTB1, MOLO1"]

    classDef ready fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    classDef waiting fill:#E0E0E0,color:#222,stroke:#777,stroke-width:1px;
    class D ready;
    class G0,L1,L2,L3,L4,L5,L6,G1,G2 waiting;
```

*Blue: can start now. Grey: waits for what points to it. 2026-12-16.*

## 4. Decisions for the owner (asked before the first edit)

| # | Question | Proposed | Owner's answer (2026-12-16) |
|---|---|---|---|
| D1 | Without `--dry-run`: one confirmation listing everything, then clean; or clean with no question | one confirmation (`Clean these N items? [y/N]`); `--yes` for scripts; no terminal and no `--yes`: refuse, nothing changed | **Answered:** one confirmation + `--yes`; no terminal and no `--yes`: refuse, nothing changed |
| D2 | How far the search for key files out of place goes | the whole home, skipping hidden caches (`~/.cache`, `~/.local/share/Trash` handled apart, `node_modules`, `.pixi`, `.git/objects`), files over 1 MiB, and symbolic links; plus `/tmp` and `$XDG_RUNTIME_DIR` files the user owns | **Answered:** whole home (skips as proposed) plus the user's own files in `/tmp` and `$XDG_RUNTIME_DIR` |
| D3 | The `.bak` files of `~/.cgs/.ukey/` | cleaned: they are an older copy of the store, and card 03 already says never to keep them in the wallet. The store itself stays | **Answered:** cleaned by default; the store stays |
| D4 | Shell history: which lines, and how to confirm | the patterns of 2.5, shown masked, one answer for all the lines found; never the whole file | **Answered, changed from the proposal:** the secret patterns, shown masked, one answer for all, only those lines; **and `--full` empties every history file** (bash, zsh, fish, python; the confirmation names the number of files). The proposal said *never the whole file* |
| D5 | Removing a key file: overwrite once then unlink, or unlink only | overwrite once then unlink, and say in the report that SSD and copy-on-write blocks may survive | **Answered:** overwrite once, then unlink; the report says SSD and copy-on-write blocks may survive |
| D6 | The exit code | 0 when nothing *could not clean*, 1 otherwise, so a script can tell | **Answered:** 1 if anything *could not clean*, else 0 |
| D7 | The wallet's data, never touched: which paths | KeePassXC databases (`*.kdbx`), `~/.password-store`, the data folders of Bitwarden, 1Password, Proton Pass and GNOME Keyring (`~/.local/share/keyrings`): listed as *kept* | **Answered:** the known list, listed as *kept* |
| D8 | A clipboard manager's history file when the manager is not running | without `--full`: reported (*on disk only, N entries: use --full*), since its entries cannot be removed one by one safely; with `--full`: removed | **Answered:** reported without `--full`; removed with `--full` |
| D10 | Paths of the key files found | **answered (owner, 2026-12-16):** shown by `--dry-run`, for checking; the real run and its confirmation give counts only (`4 key files out of place, 1 in the trash. Clean them? [y/N]`) | **Answered earlier** (see D10 in the proposal column) |
| D9 | When the ticket is archived | after G2: the command run by the owner on the workstation, the laptop, HTB1 and MOLO1 (locally on each), each report read | **Answered:** after G2: a fresh-agent G2 on throwaway accounts, then the owner runs it locally on workstation, laptop, HTB1 and MOLO1 and reads each report |
| D11 | **Added after G1 (owner, 2026-12-16): the requester's password.** Which password, and for which runs | **answered:** the master password of the UniversalKey on this machine, with `--email`, read with `getpass` or `--password-fd N` and checked by opening the store; asked only for a real clean, before the plan; `--explore` and `--dry-run` ask nothing. Changed from the operating-system password (checked by `sudo`) because the owner's laptop has no `sudo`. A machine with no UniversalKey for that e-mail cannot run a real clean: clean it before deleting the sealed file there (cost accepted) |

## 5. Acceptance

- `--explore` with `--os debian` (the default) and `--os rhel`, each on its system (CI containers, or
  two throwaway machines), names the session, the clipboard tools present and missing, the managers
  running and on disk, the trashes, the histories, and an install hint worded for that family; it
  changes nothing (tested).
- `--dry-run` lists every place of 2.3 and changes nothing: the home, the trashes, the histories and
  the agent compared before and after (tested).
- A clean on a throwaway account with: a git-crypt key in `~/safe`, a copy of a sealed file in
  `~/Downloads`, a private key in the trash, an unrelated file in the trash, a `.bak` in the store,
  two history lines with a password, a fake clipboard manager with a history file, a key in the agent.
  After it: the key files, the copy, the trashed key, the `.bak`, the two lines, the history file and
  the agent key are gone; the unrelated trashed file, the store, `~/.ssh` and every other history line
  stay; the report has one line per place and ends with `hidden keys found: 3` (the `~/safe` key, the copy, the trashed key) and
  `clipboard history cleaned: <M> entries`, M being the fake history's length plus the selections
  (tested); no line of the output holds a path given in the setup, a key or a password (tested).
- `--dry-run` prints the path of each key file found; the real run's output and confirmation hold
  no path (tested).
- Without `--full`, a fake manager history of five entries, two of them secret-like, keeps three and
  the count says 2; with `--full` it is emptied and the count says 5; the unrelated trashed file goes
  only with `--full` (tested).
- Nothing outside the places is removed; a symbolic link out of the home is not followed; no output
  holds a key, an unmasked history line or a clipboard's text (S11, tested).
- `tests/test_tutorials.py` passes with card 06; every command it shows runs as written.
- `pixi run lint`, `pixi run test`, `cgitsync status` with `errors=0`.

**Done when** (G2, the owner): on the workstation, the laptop, HTB1 and MOLO1, run locally,
`--explore` then the clean each report what they cleaned and what they could not, a `--dry-run`
changed nothing, and `docs/clean-up.md` says what is guaranteed and what is not.

## 6. Release

`MINOR`: 1.2.0 → **1.3.0**. A command, a package and a rule are added; nothing else changes.
HostLevelKeys then ships 1.4.0.

## 7. Out of scope

- Cleaning another machine over ssh: run the command there (owner, 2026-12-16).
- Installing a clipboard tool: genkey only says which one would help.
- Wiping swap, another process's memory, free disk blocks; the wallet.
- `crypt-run` and `bck-up create`: adminSys's request `genkey-secret-handling`, which will call
  `clean_up` once transferred and planned.
- macOS and Windows.

## 9. G2 result - 2026-12-16

**Round 1: three fresh agents (hands-on, cold read, red-team).** They found card wording defects and 16
data-loss or leak defects in the code. All were fixed (a path given with `--file` resolved first, the
trash and `--repo` confined, links and hard links never followed or overwritten, a re-check against the
plan, git called with literal pathspecs and failing closed, every printed name made safe, a `HISTFILE`
kept inside home, new history patterns, `1 entry` and `N entries`).

**Round 2.** The hands-on retest passed. The red-team retest found that every first-pass defect held and
found four new ones (D1 to D4): a real run's plan named a store file or `.bak`; `--password-fd` accepted a
number out of range; a repository whose local git config runs a program could be locked by `--repo` and
`crypt-lock`; the trash was emptied through a path that could be swapped. All four are fixed
(`GitCrypt.config_refusal`, `safe_env`, trash emptied by held directory descriptors, a range check) and
were not re-run by a fresh agent.

**Known design risk.** Any file in home that starts with `BEGIN ... PRIVATE KEY` is overwritten and
deleted by default, and `--dry-run` lists it. The owner was asked whether to narrow this to ssh keys
and git-crypt keys; the question is carried by LocalMemoryCleanUpCheck.

**Incident of 2026-12-16.** A red-team tester ran in a sandbox that did not hide the rest of the disk and
locked the owner's real adminSys secrets repository with `--repo /`. Recovery: `genkey crypt-unlock`.
Fixed by D11 (`--repo` must be a real folder under the real home) and by `config_refusal`; testers now
run in a mount namespace with their own home.

**Still pending.** The owner's runs on the workstation, the laptop, HTB1 and MOLO1 (D9), including the
check of the clipboard client arguments from memory (GPaste, CopyQ, cliphist, greenclip, Klipper).
The ticket was archived on 2026-12-16 anyway, at the owner's request; these runs and the open points are carried by LocalMemoryCleanUpCheck.
