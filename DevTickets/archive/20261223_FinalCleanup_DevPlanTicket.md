# FinalCleanup — a typed error flag, direct imports of the wallet names, one sentence on the word identity, and a flag of local-memory-clean-up that erases a leftover archive once the user says it is in the wallet

*Created: 2026-12-23*

*Branch: HT-BETA*

> **The request.** The short ticket [final-cleanup-and-temp-gpg](../archive/.closedUserTicket/20261223_final-cleanup-and-temp-gpg.md),
> the owner's words of 2026-12-23: *oui ecris le ticket si necessaire pour finaliser*, and, of the leftovers listed by the 2.4.0 and 2.5.0
> releases, *Cleanup patch, D10: erase a leftover archive, Temporary GPG keys*. This plan is the first two; the third is
> `HT-BETA_1-2_TempGpgKeys`, which comes after it.

## Abstract — read this first

**The one-line version.** Three small fixes of how genkey is built (a typed flag where a string is matched, direct imports where an
`ImportError` could hide a name, one sentence where a word misleads), and one option, `genkey local-memory-clean-up --archive-in-wallet FILE`,
that removes a leftover backup archive only when the user names it and the master password opens it.

**What this document is.** The request (above), what exists today (§1), what must hold (§2), the design (§3), the lanes, interfaces, waves
and gates (§4), the decisions with a proposed answer each (§5), acceptance (§6), the release (§7) and what is out of scope (§8).

**Why it exists.** The 2.4.0 review left two weaknesses on a list: `secret.py` chooses the tmpfs fallback by looking for the words `stdin` in
an error text, and `__init__.py` still has a `try/except ImportError` around the wallet names, the block that hid names in wave 1 of
GenkeySecretHandling. And a finding of this plan's reading: **the clean-up already removes a leftover `*.bck.ukey` by default** (its name ends
`.ukey`, so the walk takes it for a sealed-file copy), and a backup archive is **not** a copy of a store file: it may be the only backup.

**Who it is for.** The lead and the orchestrator of `implement FinalCleanup`, and the owner.

```mermaid
graph TD
    A1["GitCryptError.stdin_unsupported<br/>(A1)"] --> S["secret.py tmpfs fallback"]
    A2["direct imports of the wallet names<br/>(A2)"] --> I["__init__.py"]
    A3["one sentence: identity = e-mail + master password<br/>(A3)"] --> SP["AdditionalSpecs 2.4, docs/secrets.md"]
    B["--archive-in-wallet FILE (B)"] --> V["opens with the master password?"]
    V -->|"yes"| E["overwritten once, then unlinked"]
    V -->|"no"| K["kept, said"]
    W["an archive found by the walk,<br/>no flag"] --> KEPT["kept: not touched"]
```

## 1. What exists today (sshKeyGen 2.5.0)

- `secret._unlock` calls `GitCrypt.unlock` and, on a `GitCryptError` whose lower-cased text holds `stdin` or `standard input`, falls back to
  `_unlock_with_file` (a 0600 file in a fresh 0700 folder on a tmpfs, S10). **Both installed git-crypt versions (0.6.0, 0.8.0) read `unlock -` from standard input and never say those words**, so the fallback is dead code today; a wrong key whose text happened to hold the word would take it, and a git-crypt that worded its refusal differently would not (G0, 2026-12-23).
- `__init__.py` imports the wallet names (`WALLETS`, `BitwardenAdapter`, `WalletAdapter`, `WalletError`, `get_adapter`) inside
  `try: ... except ImportError: pass`; every newer module is imported directly. A test already checks that every name of `__all__` resolves.
- `cleanup/files.py` recognises key material by content and by name. **A name ending `.ukey` is `store-named file`**, found by the walk and removed by
  default in a real clean (S11: "a sealed-file copy"). A backup archive `<TS>-<uid>.bck.ukey` made by `bck-up create` matches it. The store folder
  is a proper place and is never touched; the wallet is never touched and never asked.
- `AdditionalSpecs.md` 2.4 A6 and `docs/secrets.md` use the word `identity` for what `genkey identity list` shows: one e-mail with its master password.

## 2. What must hold

- **No wallet call, ever, in the clean-up** (S11: the wallet is never touched). "The user says it is in the wallet" is the flag and nothing else:
  genkey cannot know, and says so.
- **Every rule of S11 stays**: nothing outside the places of its list, no symbolic link followed, no file tracked by git (or whose tracking it
  cannot tell), a `--file` parent resolved with `realpath`, a path outside home, `/tmp` and the runtime folder is `could-not`, no proper place, no
  secret or path printed (a path only under `--dry-run`), one confirmation, a file overwritten once then unlinked, the two last lines and the option
  names unchanged, `--explore` and `--dry-run` change nothing.
- **A backup archive is never removed by default.** It is kept and the text says how to name it.
- **A file is erased as an archive only if it opens as one** with this machine's master password (the requester check already read it), so a wrong
  file, another person's archive or a damaged one is never removed on a typo.
- **The typed flag is set in one place**, where git-crypt's own answer is read; no other module matches a word of an error text.
- **`keygen.py` imports none of the new things; `cleanup/` imports `keygen` and `gitcrypt`, never `archive`** (`archive` imports `cleanup.report`):
  the archive check reaches `cleanup/` as a function the command line passes in.
- No new dependency; the UniversalKey, crypt store, index and GPG file bytes never change; no `gk/…/v1` string moves.

## 3. The design

**A1, the typed flag.** `GitCryptError` gains `stdin_unsupported: bool = False` (a keyword of its constructor, kept when it is re-raised). `GitCrypt.unlock`
(`gitcrypt.py`) sets it when `git-crypt unlock -` fails **because the tool cannot read a key from standard input**, decided in one small function that
looks at the tool's own refusal (exit status and the text it gives for that case, taken from the real tool at G0). `secret._unlock` tests the attribute and
nothing else. Any other failure (a wrong key, a locked tree, a missing tool) leaves it `False` and is raised as before.

**A2, direct imports.** `__init__.py` imports the wallet names directly, like every other module. The existing test that every name of `__all__` resolves
stays and also checks that `sshKeyGen.wallet` names are the objects of `sshKeyGen.wallet`.

**A3, one sentence.** In AdditionalSpecs 2.4 A6 and in `docs/secrets.md`: *identity here means an e-mail with its master password, never a git identity*.
The command `genkey identity list`, its module and its output keep their names (owner).

**B, the leftover archive.** `genkey local-memory-clean-up ... --archive-in-wallet FILE` (repeatable; a real clean only: with `--explore` it is a usage
error, exit 2; with `--dry-run` it is planned and asks nothing):
1. **By default**, a `*.bck.ukey` file the walk finds outside the store is **kept**, one item `kept`, detail `backup archive: not touched (name it with
   --archive-in-wallet once it is in your wallet)`, not counted in `hidden keys found`, never overwritten, with or without `--full`. This changes what S11
   says about "a sealed-file copy": a backup archive is no copy.
2. **With the flag**, each FILE is judged like a `--file` (a regular file, not a link, a parent resolved with `realpath` under home, `/tmp` or the runtime
   folder, not in a proper place, not tracked by git) **and** its name must end `.bck.ukey`, **and** it must **open as an archive**: the command line passes
   `cleanup/` a function `check_archive(path) -> str` that returns `""` when `archive.archive_info(kg, sealed)` accepts the file with the requester's
   master password and e-mail, else the reason. A file that does not open is `kept`, detail `backup archive: not opened by this master password: kept`, and
   the run goes on. One that opens is `would clean` and, in a real run, overwritten once and unlinked, counted as one hidden key (a named file counts).
3. **`--dry-run`** asks no password, so it cannot open the file: the plan says `would clean (a real run opens it with your master password first)`.
4. The confirmation gains one line, `<A> backup archive(s) you say are in your wallet`, only when `<A>` is not zero. The wallet is still listed
   `never touched` in the `not promised` block and the two last lines are unchanged.

## 4. Lanes

### 4.1 The interfaces the orchestrator freezes at G0

| # | Interface |
|---|---|
| F1 | `GitCryptError(..., stdin_unsupported: bool = False)` and the one function in `gitcrypt.py` that sets it; `secret._unlock` reads the attribute |
| F2 | `CleanOptions.archives: tuple[Path, ...] = ()` and `CleanOptions.check_archive: Callable[[Path], str] | None = None`; the item kind `backup archive` (`files.ARCHIVE_KIND`), `files.ARCHIVE_SUFFIX` and the detail texts (`files.ARCHIVE_KEPT_DETAIL`, `files.ARCHIVE_UNOPENED_DETAIL`, `files.ARCHIVE_PLAN_DETAIL`); the confirmation line, where `<K>` no longer counts archives; `--file` never erases an archive; the seam `args.requester_kg` |
| F3 | The option `--archive-in-wallet FILE` of `local-memory-clean-up`, its usage error with `--explore`, its help text |

### 4.2 The lanes

Each lane is one worker in its own worktree and alone owns its files. **No lane touches the specs, the digest, the version files, the CHANGELOG or this
ticket**: the orchestrator writes AdditionalSpecs (A3's sentence, the change of S11, F1 to F3), the digest and, at release, the CHANGELOG. `cli.py` and
`__init__.py` have one owner (L2).

| Lane | Owns, alone | Wave |
|---|---|---|
| **Orchestrator** (not a lane) | G0: freezes F1 to F3 after reading the real git-crypt's refusal (below), writes S11's change and A3's sentence; at release the CHANGELOG, the version, the records, the archive | all |
| **L1 typed flag** | `src/sshKeyGen/gitcrypt.py` (the class `GitCryptError` and the classifier), `src/sshKeyGen/secret.py` (the one check), new `tests/test_gitcrypt_flag.py`, `tests/test_wallet_adopt.py` (only the cases that matched the words) | W1 |
| **L2 cli and exports** | `src/sshKeyGen/cli.py` (the option, the usage error, the `check_archive` function built from the requester check), `src/sshKeyGen/__init__.py` (direct imports), `tests/test_cli_cleanup_archive.py`, `tests/test_exports.py` | W1 |
| **L3 clean-up core** | `src/sshKeyGen/cleanup/files.py`, `src/sshKeyGen/cleanup/report.py`, `src/sshKeyGen/cleanup/__init__.py`, new `tests/test_cleanup_archive.py`, and the cases of `tests/test_cleanup_files.py` and `tests/test_cleanup_run.py` that took an archive for a sealed-file copy | W1 |
| **L4 docs** | `docs/clean-up.md`, `docs/secrets.md` (A3's sentence), `TUTOS/06_clean_a_machine.md` (within the card's budget), `README.md` | W1 |

### 4.3 Waves and gates

| Step | What | Gate |
|---|---|---|
| **G0** | The orchestrator reads, with the real `git-crypt` (0.6.0 and the pixi 0.8.0, in temporary repositories), what `git-crypt unlock -` does and says when it cannot read the key from standard input and when the key is wrong; freezes F1 to F3 and the change of S11 | the spec and digest; `cgitsync status` errors=0 |
| **W1** | L1, L2, L3, L4 at once; L2 codes on F2 with a stub until L3 merges | per lane: lint and its tests |
| **G1** | The lead merges the four lanes | the full suite three times (`env -u SSH_AUTH_SOCK`), fixtures and `tests/vectors.toml` unchanged, `agentic --check`, `tree_integrity.py`, no agent or timer left; the clean-up end-to-end test below; release (§7) |

**The end-to-end test** is code (`tests/test_cleanup_archive.py` through `cli.main`, in a temporary `HOME`, a fake home and runner as in 1.3.0): an archive made by
`bck-up create --out` is kept by a real clean without the flag; with `--archive-in-wallet` and the right master password it is overwritten and removed and counted;
with a wrong password, another person's archive, a file that is not an archive, a link, a git-tracked file or a path in the store it is kept or refused and nothing is
removed; `--explore` with the flag is exit 2; `--dry-run` asks no password; the wallet is never called (a runner that fails on any `bw`).

## 5. Decisions for the owner (asked before the first edit; each with a proposed answer)

| # | Question | Proposed |
|---|---|---|
| D1 | How the typed flag is set: a small table of the tool's own refusal texts in `gitcrypt.py` (one place), or a probe of the tool's version | the table, checked at G0 against the real git-crypt; no other module matches a word |
| D2 | The name of the option: `--archive-in-wallet FILE`, or `--archive FILE` | `--archive-in-wallet`: it says what the user vouches for |
| D3 | A leftover backup archive **without** the flag: kept and said (a change from today, where it is removed as a sealed-file copy), or removed as today | kept: today's default can destroy the only backup |
| D4 | Does a removed archive count in `hidden keys found` | yes, one per file, as a named file does; the two last lines keep their form |
| D5 | Must the archive open with the master password before it is removed | yes: a wrong file, another person's archive or a damaged one is never erased on a typo |
| D6 | The release level | `MINOR` (2.6.0): one option is added; A1 to A3 are patch-level and ride with it |

## 6. Acceptance

- `secret._unlock` takes the tmpfs fallback exactly when `GitCryptError.stdin_unsupported` is true: a test with a fake runner proves a wrong key whose text holds the word `stdin` does **not**, and one with the tool's real refusal does; a test with the real git-crypt where it can be provoked.
- No `try/except ImportError` is left in `__init__.py`; every name of `__all__` resolves; `from sshKeyGen import *` works.
- The sentence of A3 is in 2.4 A6 and `docs/secrets.md`; `genkey identity list` is unchanged.
- The end-to-end test of §4.3 passes; every existing clean-up test passes except the cases that took an archive for a sealed-file copy, which are changed in the same lane and say why.
- S11 holds; the wallet is never called; no path, secret or e-mail beside a uid is printed (S15); the two last lines and the option names are unchanged.
- Fixtures and `tests/vectors.toml` open unchanged; `pixi run lint`, `pixi run test`, `cgitsync status` errors=0; only the owner's own agent runs afterwards.

## 7. Release

One release, **`MINOR` 2.6.0**: `--archive-in-wallet` is a new option and the default for a backup archive changes from removed to kept. The change is safe (it removes less), the option names and the two last lines
of the clean-up are untouched, so it is no `MAJOR`; the CHANGELOG says plainly that a leftover backup archive is now kept unless named.

## 8. Out of scope

A wallet call of any kind; erasing any file the walk does not find; removing an archive from the wallet; changing the name `genkey identity list`; any other git-crypt behaviour; temporary GPG keys
(`HT-BETA_1-2_TempGpgKeys`).

## 9. Delivered (written when the ticket was archived, 2026-12-23)

- **Delivered in release 2.6.0:** A1, the typed `GitCryptError.stdin_unsupported` set in one function of `gitcrypt.py` from a table of git-crypt's own refusal texts (read from the real git-crypt 0.6.0 and 0.8.0, both of which read `unlock -` from standard input, so the file fallback of S10 is now honest and testable but not reached by any installed version); A2, the direct imports of the wallet names; A3, the sentence that identity means an e-mail with its master password, in AdditionalSpecs 2.4 A6 and `docs/secrets.md`; and B, `local-memory-clean-up --archive-in-wallet FILE`, with a leftover backup archive **kept by default** (it was erased as a sealed-file copy until 2.5.0) and erased only when named, opened by the master password and counted as one hidden key. Frozen in AdditionalSpecs 2.8 and S11, S25.
- **Checks:** no step rested on the owner by hand; the end-to-end clean-up tests run through `cli.main` in a temporary `HOME` with a runner that fails on any `bw`.
- **Follow-ups, none started:** the unused twin `CleanOptions` in `cleanup/report.py` could be removed (it carries the same two new fields and no test pins that they stay equal); `cli.py` should import `ARCHIVE_KIND` directly instead of reading it with `getattr`.
