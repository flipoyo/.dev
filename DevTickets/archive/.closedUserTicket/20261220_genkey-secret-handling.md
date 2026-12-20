# genkey-secret-handling — weaknesses found while adopting the secrets key (the key file on disk, the master password through the clipboard, a lock that stays open), a sealed backup of the store for the wallet, and a help to move between identities

*Created: 2026-12-16*

*From: adminSys, roadmap TowardsHTBS, step 1, plan Molo1Takeover (first unlock of `secrets/`, owner's
remarks of 2026-12-16). Not part of Molo1Takeover: nothing here blocks it.*

*Rank 1-4, chosen so that the number is taken neither in adminSys's step 1 (`1-1`) nor in
sshKeyGen's own pile (`1-2` HostLevelKeys, `1-3` GitIdentities, `2-1` WalletConnector) on
2026-12-16; still free after its re-rank of 2026-12-17 (`1-1` HostLevelKeys, `1-2` GitIdentities). Points 1 and 5 extend sshKeyGen's WalletConnector plan (`genkey wallet push` and
`pull`); they are not a second design of it.*

## What happened

To adopt the git-crypt key of `adminSys-secrets` into the UniversalKey, the owner took the key file
from the wallet, put it in `~/safe` and ran `git-crypt unlock <file>`, then `genkey crypt-add`
(sshKeyGen 1.2.0). The master password was copied from the wallet and pasted at genkey's prompt.
The owner finds three weaknesses in that way of working. They are the owner's words, put in numbered
points.

## What is needed

**1. The key file must not rest on a disk, and adopting it must leave no trace.**
- Owner: downloading the git-crypt key from the wallet to `~/safe` before adopting it under the
  UniversalKey is a risk. The command that includes it in the UniversalKey must erase the file at
  the end, make the space unreadable, and ensure that nothing remains in temporary files or
  memory zones of the host.
- Owner's proposal: a **wallet-connect** class in genkey, to connect to Bitwarden, Proton or another
  wallet, so the key goes from the wallet into the crypt store without being a file the owner makes.
- Notes for the one who specifies it: erasing a file does not make its space unreadable on an SSD,
  a copy-on-write or a journalled filesystem, so the safest design never writes the key to a
  filesystem: it is read from the wallet's command-line tool through a pipe or a file descriptor
  (as `--password-fd` already does for the password), or from a `tmpfs` when a path is unavoidable.
  The same care applies to what `git-crypt unlock` is given. Python cannot zero a `str`: use
  `bytearray` and overwrite it, and say plainly what cannot be guaranteed.

**2. Is it safe to copy the master password in the wallet and paste it at the prompt?**
- Owner's fear: it goes to a memory area or a temporary file.
- Notes: the prompt itself (`getpass`) reads the terminal and writes nothing. The clipboard is the
  weak part: on X11 any program of the session can read it, a clipboard manager may keep a history,
  and a wallet that clears it after some seconds does not clear what a manager already copied.
- Proposed: the wallet-connect class of point 1 passes the master password through
  `--password-fd`, so it never touches the clipboard. Until it exists, `docs` of sshKeyGen say what
  a person should do (type it, or use the wallet's auto-type, never a clipboard manager).

**3. The unlocked state of a repository must be short, and closed by default.**
- Owner: the cycle `crypt-lock` then `crypt-unlock` as it is today is unsafe. A repository must be
  unlocked only when needed and **relocked afterwards by default**. Staying open is the exception,
  asked for with `--remain`: alone it means 5 minutes, and `--remain <minutes>` gives the duration.
- Today (1.2.0): `genkey crypt-unlock` leaves the key in `.git/git-crypt/keys/default` until
  someone runs `genkey crypt-lock`, and the people who use it forget.
- To decide in sshKeyGen's own plan: who does the relock when the process that unlocked has ended
  (a timer, `systemd-run`, or a command that unlocks, runs another command and relocks as it ends,
  for example `genkey crypt-run secrets -- <command>`); what happens to a repository with
  uncommitted changes when the time is up (the rule of `crypt-lock` stays: named, not locked); and
  what a second `--remain` does to a timer already running.
- Seen from adminSys: `asys hosts list` and `asys hosts env` need `secrets/` unlocked for a moment.
  The wrapping command of this point is the way for them to open it, read it and close it.

**4. Moved out (owner, 2026-12-16): `host-memory-clean-up`** is its own request,
`host-memory-clean-up` (transferred to sshKeyGen on 2026-12-16; delivered there in 1.3.0 and 1.3.1 as
`genkey local-memory-clean-up`), outside the roadmap and first in sshKeyGen's order
of work. Points 3 and 5 call it.

**5. A backup of the sealed files for the wallet: `genkey bck-up create` and `genkey bck-up load`.**
- Owner: write a backup mode of the `.ukey` files for a wallet.
  - `genkey bck-up create` makes one encrypted archive `<timestamp>.ukey.tar.gz`, sealed with the
    master password.
  - `genkey bck-up load` asks for the master password of the UniversalKey and puts the `.ukey`
    files back.
  - The archive is added to the wallet by hand by the user today, or directly by wallet-connect
    (point 1), but only under an explicit command of the user, never on its own.
  - It replaces the five steps of card 03 (*Your wallet copy*): attaching each file listed by
    `genkey where` by hand.
- Owner, 2026-12-16, on the shape: **one archive for the whole of `~/.cgs/.ukey`**, not one per
  e-mail, which would soon be unmanageable in a wallet. It is sealed with the master password of
  the owner's main e-mail. genkey asks for a **pseudo**, and without one takes what comes before
  the `@` of the e-mail. The archive is simply named **`<pseudo>.ukey`**, although it is in fact a
  `.tar.gz`.
- `create`, as specified so far:
  - It takes every file `genkey where` lists, of every UniversalKey of `~/.cgs/.ukey`: each
    `<uid>.ukey` and `<uid>.crypt.ukey`. It never takes a `.bak`. A UniversalKey sealed with
    another e-mail and password stays sealed with them inside the archive.
  - It seals the archive as the store is sealed (Argon2id, then ChaCha20-Poly1305, with its own
    HKDF purpose), with the main e-mail and master password. It does not use `gzip` with a
    separate tool. Inside it is a `.tar.gz`, but it is not readable by `tar` before `load` opens it,
    and `docs` says so.
  - The pseudo names the archive only. It **does not replace the `uid`**: the `uid` is
    `sha256(IDPUB)`, where IDPUB is the public key derived from Argon2id(master password, salt =
    `atCGS/id/v1/<profile>/<e-mail>`) (`keygen.py`, `derive` and `uid_of`). It is the only name
    atCGS gives a user, and the file names of the store and atCGS's shared test vectors rest on it.
    A pseudo would also say who the files belong to, which the hash hides.
  - `<pseudo>.ukey` is never written in `~/.cgs/.ukey`: there `genkey where` and `load` would take
    it for a UniversalKey. sshKeyGen decides whether it keeps the owner's name `<pseudo>.ukey`
    outside that folder only, or names it `<pseudo>.bck.ukey` everywhere.
  - Without a timestamp in the name, the wallet keeps the versions. The archive holds its date of
    making, which `load` prints.
  - It writes in the current directory, or `--out PATH`, never inside a git folder (as genkey
    already refuses for a `.ukey`), mode `0600`. With wallet-connect, `--to-wallet <name>` hands
    the archive to the wallet's tool through a pipe and writes no file at all (point 1).
  - It prints the files it holds and the SHA-256 of the archive, so the wallet entry can note it.
- `load`, as specified so far:
  - It asks for the e-mail and the master password, opens the archive, and refuses a changed or
    wrong archive without writing anything.
  - It makes `~/.cgs/.ukey` `0700` if missing and writes each file `0600`, through a temporary file
    in the same directory and a rename.
  - A file already there with other content is kept as `.bak`, or the load stops without
    `--force`. It never overwrites in silence.
  - It ends as `genkey where` does: what is there now. With wallet-connect, `--from-wallet <name>`
    reads the archive through a pipe.
- To decide in sshKeyGen's own plan:
  - Where the pseudo is kept so `create` does not ask it each time (in the archive, in a setting),
    and whether `load` needs it.
  - Whether `create` refuses when the master password does not open the files it would hold.
    Recommended, so a copy never holds files nobody can open.
  - Whether a leftover archive on disk is removed by `host-memory-clean-up` (its own request) once the
    user says it is in the wallet.

**6. A help to find one's way between identities.**
- Owner, 2026-12-16: add simply a help of genkey for moving between identities. The owner has two
  UniversalKeys (two e-mails), one of them with a crypt store, and could not tell which file is
  which, nor which identity holds which ssh key: `genkey where` names files by `uid`, and the card
  *Your wallet copy* asks the user to note by hand which e-mail opens which file.
- What it should answer, for each identity the user can open: its e-mail, its `uid`, its keys
  (name, forge or host, date), whether it has a crypt store and which repositories it holds; and
  for each `<uid>.ukey` of `~/.cgs/.ukey` that the given e-mails and passwords do not open, that it
  belongs to another identity.
- It never stores an index from e-mail to `uid` in clear beside the files, since the hash is there
  to hide who the files belong to.

- **Done when** the key of a repository is adopted from the wallet without ever being a file the
  owner makes; the master password is never on the clipboard; `crypt-unlock` relocks by default and
  `--remain` is the one way to stay open; `genkey bck-up create` makes one sealed archive
  `<pseudo>.ukey` of the whole store, which `genkey bck-up load` restores on a new machine, by hand
  or through wallet-connect on the user's command; a user with several identities sees, in one
  command, which identity holds which key and which crypt store; and `docs` states what is
  guaranteed and what is not.

*Transferred 2026-12-20 to sshKeyGen: `sshKeyGen_HT-BETA`, `DevTickets/shortTickets/genkey-secret-handling.md` (`transfer ticket`, from MetaDevSpace).*
