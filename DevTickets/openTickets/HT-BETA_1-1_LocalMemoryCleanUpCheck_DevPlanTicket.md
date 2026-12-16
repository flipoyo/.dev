# LocalMemoryCleanUpCheck — what remains of LocalMemoryCleanUp: the owner's runs on the real machines, four open questions and two small changes

*Created: 2026-12-16*

*Branch: HT-BETA*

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

**2.1 The owner's runs (no agent; this is the check D9 asked for).** On each of the workstation, the
laptop, HTB1 and MOLO1, from the `sshKeyGen` folder, in this order (card 06 shows each line):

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
| **L1 cleanup** | D1 if answered *narrow*; D3; the defects found in 2.3; the card and `docs/clean-up.md` lines that follow | `src/sshKeyGen/cleanup/`, `tests/test_cleanup_*.py`, `TUTOS/06_clean_a_machine.md`, `docs/clean-up.md`, the matching lines of AdditionalSpecs 2.3 and the digest |

A worker first runs `git merge --ff-only HT-BETA` in its worktree. **No test or tester ever runs the
cleaner on a path of the real home or with `--repo` on a real folder**; a red-team tester hides the
whole real `/home` first (an incident of 2026-12-16 came from hiding only `$HOME`).

## 4. Decisions for the owner (asked before the first edit)

| # | Question | Proposed |
|---|---|---|
| D1 | Which files are "key material" by default. Today: any file starting with `-----BEGIN ... PRIVATE KEY-----` anywhere in home, so a TLS key or a PGP backup is deleted too, irreversibly; `--dry-run` lists them first | narrow it to ssh and git-crypt keys (the OpenSSH, RSA, EC and DSA headers and git-crypt key files, plus the sealed files); every other private key is listed by `--dry-run` as `not touched: other private key` and removed only when named with `--file`. Narrower is the safer default for a command that cannot undo |
| D2 | `ssh-add -D` empties the whole agent. Over `ssh -A` on a remote host it also empties the agent of the machine you came from | keep it; add one line to card 06 and `docs/clean-up.md` ("do not run it over a forwarded agent unless you want that"). No code |
| D3 | `--full` may remove a clipboard manager's history folder found through `XDG_DATA_HOME` or `XDG_CACHE_HOME` even when it lies outside your home | confine it to your real home (a one-line change), like every other place |
| D4 | `genkey crypt-lock` (and `--repo`) now skips a repository whose local git config runs a program (a filter other than git-crypt's, an alias, a credential helper, an include, `core.sshCommand`...) and exits 1. Is that acceptable for your own repositories? | keep, after you run `crypt-lock` on your own repositories in the check of 2.1: if one of them is skipped for a reason you consider harmless, name the setting and it is added to the allowed list |

## 5. Acceptance

- The owner has run 2.1 on the four machines and each report was read (nothing needs a command).
- Each of D1 to D4 has an answer. If D1 is *narrow*: a test shows a TLS key and a PGP key are listed
  and left alone, an ssh key and a git-crypt key are cleaned, and `--file` still removes the other
  when named; the card and `docs/clean-up.md` say it. If D3 is *confine*: a test shows a folder outside
  home named by `XDG_DATA_HOME` is untouched with `--full`.
- Each clipboard call of 2.3 that failed on a real desktop is fixed with a test using a fake client
  that answers as the real one did.
- `pixi run lint`, `pixi run test`, `cgitsync status` with `errors=0`, `tree_integrity.py` clean in
  every repository touched.

**Done when** the owner has run 2.1, §4 is answered and every resulting change has landed, or the
owner has answered "none" to all four.

## 6. Release

`PATCH`: 1.3.0 → **1.3.1** if any code changes. No release, and the ticket is archived at once, if the
answers ask for no change. HostLevelKeys then ships 1.4.0 as planned.

## 7. Out of scope

- Everything else of the command, which is released and tested (see the archived ticket).
- Cleaning another machine over ssh: run it on that machine.
- Installing a clipboard tool, wiping the swap or other processes' memory, macOS and Windows.
- `crypt-run` and `bck-up create` (adminSys's request `genkey-secret-handling`, still to be planned).
