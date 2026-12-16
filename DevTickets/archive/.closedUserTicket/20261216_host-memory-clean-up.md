# host-memory-clean-up — a genkey command that cleans what handling secrets leaves on a machine: the clipboard, the trash, leftover key files and the other sensitive places

*Created: 2026-12-16*

*From: adminSys, owner's remark of 2026-12-16, made while unlocking `secrets/` (plan Molo1Takeover).
**Outside the roadmap TowardsHTBS, and first in sshKeyGen's order of work**: the owner implements it
before the current cycle goes on. It was point 4 of the request `genkey-secret-handling`, which now
points here.*

## What happened

The owner copied the master password from the wallet and pasted it at genkey's prompt several times,
on several machines, and put the git-crypt key file of `adminSys-secrets` on disk (`~/safe`) to adopt
it into the crypt store. The owner wants one command, run on each machine used, that cleans what
these sessions may have left.

## What is needed

- Owner: genkey should have a `host-memory-clean-up` function that cleans the trash, the clipboard
  memory and the other sensitive areas, to be used to clean all the owner's hosts.
- **The clipboard.**
  - Clear the X11 selections (`CLIPBOARD`, `PRIMARY`, `SECONDARY`), or the Wayland ones.
  - Clear the history of each clipboard manager it knows: GPaste, CopyQ, Clipit, Parcellite,
    Diodon, Klipper, xfce4-clipman, cliphist, greenclip.
  - Say which manager it found running and which it found only on disk. Observed on the owner's
    workstation on 2026-12-16: an X11 MATE session with no clipboard manager running, so the
    selection lives only in the program that copied it, until another copy replaces it or that
    program exits.
- **The trash.**
  - Empty the freedesktop trash of the home (`~/.local/share/Trash`) and of each mount
    (`.Trash-<uid>`).
  - Option `--trash-match` limits it to the key files it recognises, so a user can keep the rest.
    The owner's workstation held 714 files in its trash on 2026-12-16.
- **Leftover key material.**
  - A git-crypt key file it can recognise: its header, or a name given with `--file`, such as the
    owner's `~/safe/adminsys-secrets.key`.
  - The `.bak` files of `~/.cgs/.ukey`.
  - On a machine that is not the user's own (a host, as on a twin's account), the sealed
    `<uid>.ukey` and `<uid>.crypt.ukey` after `crypt-lock`.
  - The key of each unlocked repository it is told about (`crypt-lock`).
  - `ssh-add -D`.
- **The shell history.** The lines that carry a secret on the command line. It shows them and asks
  before removing them. It never removes a whole history.
- **What it must not promise.** It cannot wipe the swap, the memory of other processes, the disk
  blocks of a file already deleted (on an SSD, a copy-on-write or a journalled filesystem,
  `shred` does not reach them), or a history kept by a manager it does not know. It says so, line
  by line, in its report: cleaned, not found, could not clean.
- **How it is run.**
  - `genkey host-memory-clean-up` on the user's own machine; `--dry-run` lists without changing.
  - The same command over `ssh <host>` on each host the user names, so all the owner's hosts are
    cleaned in one go. It runs the host side only (no clipboard on a server).
  - Called at the end of `crypt-run` and of `bck-up create` (request `genkey-secret-handling`,
    points 3 and 5).
  - It never touches the wallet, never deletes outside the places it names, and asks nothing it
    can infer.
- **Done when** one command, on the owner's workstation and laptop and over ssh on HTB1 and
  MOLO1, reports for each place what it cleaned and what it could not, a `--dry-run` changes
  nothing, and `docs` says what is guaranteed and what is not.

## Which adminSys ticket needs it, and whether it waits

None waits for it. Molo1Takeover goes on once the owner has run it on the machines used. adminSys's
`docs/06-data-on-a-host.md` may cite it for the sealed files that stay on a host after `crypt-lock`.

> **Transferred — 2026-12-16** to sshKeyGen, `~/.cgs/sshKeyGen-20261214165330/.agent/.local/.dev/DevTickets/shortTickets/host-memory-clean-up.md`.
