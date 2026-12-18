# WalletConnector — genkey hands its sealed files to the user's own wallet, through the wallet's API

*Created: 2026-12-15*

*Branch: HT-BETA*

*Revised: 2026-12-18 — implemented (lanes L1 adapters, L2 cli, L3 docs) and passed by the orchestrator, release 1.4.0: Bitwarden (bw) only (D1), one entry holding every sealed file (D2), push only when asked (D3), pull may replace after the check and keeps the old one as .bak (D4). Rule S12 and AdditionalSpecs 2.4 hold it. Only a fake bw was tested: a real push and pull with bw is the owner's check*

> **The request — 2026-12-15** (said in the session; closed as
> `archive/.closedUserTicket/20261215_tutos-pedagogy.md`): *how to store it in your own secured
> wallet (external, not part of the system for security reason, maybe later connected with wallets
> API).* The owner chose to document the wallet first, in UkeyErgonomics (card 03), and to plan
> the connection apart, in stand-by.

## Abstract — read this first

**The one-line version.** Later, `genkey wallet push` and `genkey wallet pull` copy the sealed files
to and from a password manager through its own command-line tool, so that the backup of card 03
becomes one command. Until then, the user copies the files by hand.

**What this document is.** The request (above), what must hold (§1), a first design (§2), the lanes
(§3), the decisions for the owner (§4), acceptance (§5) and what is out of scope (§6).

**Why it exists.** A copy made by hand is forgotten after the next addition, and a lost UniversalKey
loses every key in it. The owner wants the wallet to stay outside genkey: genkey must never hold the
wallet's secret, nor the wallet the master password next to the files.

**Who it is for.** The owner, when this plan moves to pile 1.

**What you need to do with it.** Nothing now: pile 2, stand-by. Re-read it after UkeyErgonomics
has landed and its G2 testers have used card 03. Its decisions (§4) shape the design and are asked
when it is ranked into pile 1.

```mermaid
graph LR
    S["~/.cgs/.ukey/<br/>two sealed files"] -->|"genkey wallet push"| W["your wallet<br/>its own CLI, its own lock"]
    W -->|"genkey wallet pull"| N["a new machine"]
    N -->|"genkey list --file"| C["checked, then used"]
    M["master password"] -. "never stored here" .- W

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class W here;
```

---

## 1. What must hold

- **genkey never holds the wallet's secret.** It runs the wallet's own tool, which asks for it, or
  uses the session that tool already has open.
- **Only sealed bytes leave the machine.** The files are already encrypted under the master
  password (AdditionalSpecs §3); the master password and the key passphrases are never sent.
- **No wallet is a dependency.** Without the wallet's tool, genkey works as before, and the command
  says which tool it looked for.
- **S5 holds on the way back.** A pulled file is written 0600, atomically, never in a git work tree,
  and checked (`list --file`) before it replaces anything.

## 2. A first design

- `genkey wallet push [--wallet NAME]`: for each sealed file `genkey where` lists, store it as an
  attachment of one wallet entry, named after the file, with the date in a note.
- `genkey wallet pull [--wallet NAME]`: fetch them into `~/.cgs/.ukey/`, check each, keep the old
  copy as `.bak`.
- One small adapter per wallet, in a new module `wallet.py` that imports `keygen.py`, never the
  reverse, so atCGS can still vendor `keygen.py` whole.

## 3. Lanes

| Lane | Holds | Owns |
|---|---|---|
| **Orchestrator** (not a lane) | freezes the adapter interface (`push(name, data: bytes)`, `pull(name) -> bytes`, `available() -> bool`) and the commands in AdditionalSpecs; a new security rule if the design needs one | specs, this ticket |
| **L1 adapters** | one adapter per wallet chosen in D1, tested against a fake tool | new `src/sshKeyGen/wallet.py`, new `tests/test_wallet.py` |
| **L2 cli** | the two commands, their refusals | `src/sshKeyGen/cli.py`, `src/sshKeyGen/__init__.py`, new `tests/test_cli_wallet.py` |
| **L3 docs** | card 03 gains the one-command way, the manual way stays | `TUTOS/03_wallet.md`, `README.md` |

One wave after G0; L2 codes on the frozen adapter interface with a stub.

## 4. Decisions for the owner (asked when ranked into pile 1)

| # | Question |
|---|---|
| D1 | Which wallets first (a password manager with a command-line tool: one, or several) |
| D2 | One entry holding both files, or one entry per file |
| D3 | Whether `push` runs by itself after each addition to the UniversalKey, or only when asked |
| D4 | Whether a pull may replace an existing file, or only fill an empty folder |

## 5. Acceptance

- `push` then `pull` into a clean `$HOME` gives files whose bytes are the same, and `list --file`
  opens them.
- No secret appears in an argument, an environment value, a log line or a file left behind (S6).
- Without the wallet's tool, every other command behaves as in the previous release.

## 6. Out of scope

- A wallet run by genkey itself, or any secret of the wallet kept by genkey.
- Storing the master password anywhere.
