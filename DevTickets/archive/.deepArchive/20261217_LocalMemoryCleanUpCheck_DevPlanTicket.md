# LocalMemoryCleanUpCheck — what remains of LocalMemoryCleanUp: the owner's runs on the real machines, four open questions and two small changes

*Created: 2026-12-16*

*Branch: HT-BETA*

*Revised: 2026-12-17 — the owner's runs are reduced to the laptop (done: `--explore`, section 2.1); MOLO1 and HTB1 are dropped. The four decisions are answered (§4): D1 narrow, D2 a warning line, D3 confine, D4 keep. What remains is one small code lane, release 1.3.1*

*Revised: 2026-12-17 — field report: the owner ran a real clean (1.3.0, D1 not yet in) on the laptop. It reported `hidden keys found: 237` (key files only: history lines are not counted in that line). Found deleted afterwards: about 84+ throwaway keys of the genkey test suite in `/tmp/pytest-of-<user>`; TLS test keys shipped inside Python installations (CPython's `test/keycert.pem`, `ssl_key.pem`, tornado's `test/test.key` in several environments); the old pre-1.0.0 folder `~/.cgs/.glyph` emptied; at least one file in `~/Downloads`. Intact: `~/.ssh`, the three sealed files in `~/.cgs/.ukey`, the wallet, the GitHub login. It is exactly the case D1 answers: implement D1 before any other real clean*

*Revised: 2026-12-17 — implemented (lane L1, one worker) and passed by the orchestrator: D1, D2 and D3 landed in release 1.3.1; a replay in a mount namespace hiding the whole real `/home` showed a TLS key, a PGP key and an RSA key without `.pub` kept (also in the trash with `--full`), the ssh, git-crypt and sealed copies removed, `--file` removing a named TLS key, and a clipboard history behind a linked folder kept. The final check is the owner's, on the laptop and on MOLO1 (see the owner answers)*

*Landed: 2026-12-17, release 1.3.1*

> **Owner answers — 2026-12-17** (AskUserQuestion; the owner first meant to close the ticket, then asked
> for the decisions):
> - **D1: ssh and git-crypt keys only.** By default a real clean overwrites and deletes only ssh
>   private keys, git-crypt keys and copies of the sealed files found out of place; any other private
>   key (TLS, PGP, another project's) is listed by `--dry-run` as `not touched: other private key` and
>   removed only when named with `--file`.
> - **D2: keep unloading the agent, warn in the card.** `ssh-add -D` unloads the keys from the agent's
>   memory (no key file is touched); card 06 and `docs/clean-up.md` say that over `ssh -A` this also
>   unloads the keys of the machine you came from. No code change.
> - **D3: confine to home.** A clipboard manager's history folder outside the real home is reported,
>   never removed, even with `--full`.
> - **D4: keep the strict check.** `crypt-lock` and `--repo` keep skipping a repository whose own git
>   config runs a program; the owner checks their repositories and names any harmless setting to allow.
> - **The final check (2026-12-17, implementation run):** it runs on the laptop and on MOLO1 only,
>   not on HTB1 and not on the workstation, with `--dry-run` first, then a real clean with 1.3.1.
>   This is the recommended next step, after the archive: the table of 2.1, steps 2 and 3.
> - **The machines:** the laptop `--explore` run is enough (36 key files out of place, no `xsel` or
>   `xclip`, no clipboard manager, `nothing changed`); MOLO1 (installed the day before, used by nobody)
>   and HTB1 (not to be cleaned) are dropped.

> **The request — 2026-12-16** (said in the session; closed with the request `LocalMemoryCleanUp`,
> archived as `archive/20261216_LocalMemoryCleanUp_DevPlanTicket.md`): *close the ticket and replace
> it by what remains only, so that I can start over with a fresh ticket. I don't have time to finish
> now.* Everything else of `genkey local-memory-clean-up` is built, tested and released in 1.3.0
> (six lanes, two rounds of fresh-agent testers, two red-team rounds); this ticket carries nothing
> but the rest.

## Abstract — read this first

**The one-line version.** Run `genkey local-memory-clean-up` yourself on the four machines and read
each report; answer four questions; then (only if the answers ask for it) make two small code changes.

**What this document is.** What remains of LocalMemoryCleanUp (§1), what to do and in which order
(§2), the lanes (§3), the decisions for the owner (§4), acceptance (§5), the release (§6) and what is
out of scope (§7).

**Why it exists.** The command was tested only on throwaway accounts and with fake clipboard tools.
Its clipboard commands for GPaste, CopyQ, cliphist, greenclip and Klipper were written from memory and
never ran on a real desktop. The owner had no time to finish the check on the real machines.

**Who it is for.** The owner, and the agents who implement it.

**What you need to do with it.** Do §2 step 1 on each machine, at any time, with no agent. When you have
the four reports, say `implement LocalMemoryCleanUpCheck`: the agent asks §4 first, then does §3 only
for the decisions that need code.

```mermaid
graph LR
    O["1 · your runs<br/>explore, dry-run, clean<br/>on 4 machines"] --> R["the four reports"]
    R --> D["2 · §4 decisions<br/>asked at implement"]
    D -->|"a change is wanted"| L["3 · one code lane<br/>release 1.3.1"]
    D -->|"none wanted"| A["archive<br/>nothing to release"]
    L --> A

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class O here;
```

---

## 1. What exists (1.3.0)

The command, its card (`TUTOS/06_clean_a_machine.md`), `docs/clean-up.md` and rule S11 are in the
tree. In short: `genkey local-memory-clean-up [--explore | --dry-run] [--full] [--file PATH]...
[--repo DIR]... [--os debian|rhel] [--yes] [--email E] [--password-fd N]`. A real clean asks the
master password of the UniversalKey on that machine, shows one confirmation, and ends with
`hidden keys found: <N>` and `clipboard history cleaned: <M> entries`. The decisions and the tests
are in the archived ticket.

## 2. What remains

**2.1 The owner's runs: done (2026-12-17).** Reduced by the owner to the laptop, `--explore` only (see the
owner answers); MOLO1 and HTB1 are dropped. The table below stays as the way to check a machine later:

| Step | Command | Write down |
|---|---|---|
| 1 | `pixi run genkey local-memory-clean-up --explore` | which clipboard manager it names (running, on disk only, none); the session type; the hint lines; anything it names wrongly |
| 2 | `pixi run genkey local-memory-clean-up --dry-run` | the key files it lists (are they really out of place? any you want to keep?); the history lines it would remove; whether anything surprises you |
| 3 | `pixi run genkey local-memory-clean-up --email <you>` and answer `y` | the two last lines; the exit status; every `could not clean`; whether the clipboard really is empty afterwards (paste somewhere harmless) |
| 4 | optional: the same with `--full` | what it emptied; whether you lost something you wanted |

On a host that is not yours, clean **before** you delete your sealed file there: the command checks
your master password against it.

**2.2 Your repository `adminSys/secrets`.** A red-team tester locked it by accident on 2026-12-16
(`--repo /`, since fixed). Unlock it again with `pixi run genkey crypt-unlock`. This is not work for an
agent.

**2.3 The clipboard clients, on a real desktop.** The calls below were written from memory and only ran
against fakes: GPaste (`history --oneline`, `get N`, `delete N`, `empty`), CopyQ (`count`, `read N`,
`remove N`, `eval`), cliphist (`list`, `decode`, `delete`, `wipe`), greenclip (`print`, `clear`),
Klipper (`qdbus ... getClipboardHistoryItem`, `clearClipboardHistory`). Step 3 above, on a machine that
runs one of them, is the test. A call that does not do what the code says is a defect, fixed by the
lane of §3.

## 3. Lanes

Only after §4 is answered, and only if a decision or a finding asks for a change. **One lane**: every
change lands in `src/sshKeyGen/cleanup/` and two files would be edited by two lanes (`files.py` for D1
and D3, `clipboard.py` for D3 and 2.3), so a single worker owns the package, its tests and the matching
card and spec lines; the orchestrator freezes nothing new (no interface changes).

| Lane | Holds | Owns |
|---|---|---|
| **Orchestrator** (not a lane) | quotes the change against S11 and §5 of AdditionalSpecs; runs it on a throwaway account in a mount namespace that hides the whole real `/home`; bumps; CHANGELOG; the record; archives | specs, this ticket |
| **L1 cleanup** | D1 (narrow: ssh and git-crypt keys only); D3 (confine to home); D2 (the warning line in card 06 and `docs/clean-up.md`); the card and `docs/clean-up.md` lines that follow | `src/sshKeyGen/cleanup/`, `tests/test_cleanup_*.py`, `TUTOS/06_clean_a_machine.md`, `docs/clean-up.md`, the matching lines of AdditionalSpecs 2.3 and the digest |

A worker first runs `git merge --ff-only HT-BETA` in its worktree. **No test or tester ever runs the
cleaner on a path of the real home or with `--repo` on a real folder**; a red-team tester hides the
whole real `/home` first (an incident of 2026-12-16 came from hiding only `$HOME`).

## 4. Decisions for the owner (asked before the first edit)

| # | Question | Proposed |
|---|---|---|
| D1 | Which files are key material by default | **answered: ssh and git-crypt keys only** (OpenSSH, RSA, EC, DSA private-key headers, git-crypt key files, sealed-file copies); every other private key is listed as `not touched: other private key` and removed only with `--file` |
| D2 | `ssh-add -D` over a forwarded agent | **answered: keep unloading; one warning line** in card 06 and `docs/clean-up.md`; no code |
| D3 | A clipboard history folder outside home with `--full` | **answered: confine to the real home**: reported, never removed |
| D4 | `crypt-lock` skipping a repository whose git config runs a program | **answered: keep**; the owner checks their own repositories |

## 5. Acceptance

- D1: a test shows a TLS key and a PGP key are listed
  and left alone, an ssh key and a git-crypt key are cleaned, and `--file` still removes the other
  when named; the card and `docs/clean-up.md` say it. D3: a test shows a folder outside home named by
  `XDG_DATA_HOME` is untouched with `--full`. D2: card 06 and `docs/clean-up.md` carry the warning line.
- The clipboard calls of 2.3 stay untested on a real desktop (no manager on the laptop): a known limit.
- `pixi run lint`, `pixi run test`, `cgitsync status` with `errors=0`, `tree_integrity.py` clean in
  every repository touched.

**Done when** D1, D2 and D3 have landed in 1.3.1 and the orchestrator has passed them.

## 6. Release

`PATCH`: 1.3.0 → **1.3.1** if any code changes. No release, and the ticket is archived at once, if the
answers ask for no change. HostLevelKeys then ships 1.4.0 as planned.

## 7. Out of scope

- Everything else of the command, which is released and tested (see the archived ticket).
- Cleaning another machine over ssh: run it on that machine.
- Installing a clipboard tool, wiping the swap or other processes' memory, macOS and Windows.
- `crypt-run` and `bck-up create` (adminSys's request `genkey-secret-handling`, still to be planned).
