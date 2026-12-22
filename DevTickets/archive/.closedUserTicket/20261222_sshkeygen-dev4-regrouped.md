# sshkeygen-dev4-regrouped — sshKeyGen regrouped its plans around DEV4's tickets: the roadmap TowardsHTBS should name the new ones, and what left sshKeyGen

*Created: 2026-12-20*

For the roadmap TowardsHTBS (ORX). Nothing in adminSys's code has to change, and no sshKeyGen work waits
for this ticket.

**What changed in sshKeyGen, 2026-12-20 (owner's decision).** Six open plans became four. DEV4 now holds,
in its own tickets, every step its roadmap tickets needed first:

| Was | Now | Status for the roadmap |
|---|---|---|
| `HT-BETA_1-5_DEV4_GenkeySecretHandling` (step 1), and sshKeyGen's own WalletArchive (1-1), which it waited for | `HT-BETA_1-1_DEV4_GenkeySecretHandling`, step 1: one sealed archive of the whole store, to a file or to the wallet (the snap `bw` repaired), a git-crypt key and the master password from the wallet with no file, relock by default and `crypt-run`, `genkey identity list` (the identity help) | `ready` |
| `HostLevelKeys` (step 2), and sshKeyGen's own UkeyHostDeploy (1-2) | `HT-BETA_1-2_DEV4_HostKeys`: the index of Host records, `genkey deploy`, `adopt`, one key one name, and `--level NAME`, an **opaque label** per (server, label): genkey checks its shape (1 to 16 lower case letters and digits) and knows no vocabulary of levels, roles or profiles, so nothing waits for G7 or for another project's spelling | `ready` (both waves), after step 1 (delivered) |
| `HT-BETA_2-1_DEV4_GitCryptGpg` (step 2) | the same name, **GPG mode only** (making and sealing GPG keys, `add-gpg-user`, removal by rotation, `crypt-migrate`); the `pro`/`perso` flag and its proof to a host **left sshKeyGen** (owner, 2026-12-22) and there is no `profile` field in HostKeys | `ready` (step 1 is delivered; it shares `cli.py` with HostKeys) |
| GitIdentities (not on this road) | dropped (owner, 2026-12-22): sshKeyGen is agnostic of git identities, accounts and signing keys, so it is not part of sshKeyGen | — |

**What the roadmap needs.** The DEV4 row of its roles table, the sshKeyGen rows of its tables, the node
`HT-BETA_1-5_DEV4_GenkeySecretHandling` of its graph, its working point on sshKeyGen's order of work (now
GenkeySecretHandling, HostKeys, then GitCryptGpg; GitIdentities is dropped), and point 24 (a level or role in sshKeyGen's
plan names: **sshKeyGen carries none**: HostKeys takes an opaque label and no token constant) name the tickets above. `wallet pull --deploy`, which the
roadmap may quote, becomes `bck-up load --deploy` (`wallet pull --deploy` stays a short form); `wallet push` and `wallet pull` stay as short forms.

**Why it matters.** The roadmap names `HT-BETA_1-5_DEV4_GenkeySecretHandling` and `HostLevelKeys`,
which no longer exist in sshKeyGen's `openTickets/`; a reader following them finds an archived plan.

**Which ticket of the sender needs it.** None waits for it: it keeps the roadmap true about
`HT-BETA_1-1_DEV4_GenkeySecretHandling`, `HT-BETA_1-2_DEV4_HostKeys` and
`HT-BETA_2-1_DEV4_GitCryptGpg`.

**What left sshKeyGen (owner, 2026-12-22).** Part B of the request `git-crypt-gpg`: an `id` class carrying
`pro` or `perso` on every key, its option, its display in `list` and the identity help, and the proof a
host or gate can check without trusting the user's word. sshKeyGen has nothing to do with profiles; the
roadmap's owner of the profile and of its proof, and the gate that reads it, take it. Nothing in
sshKeyGen's plans waits for it, and sshKeyGen will not freeze a `profile` field, a `PROFILES` constant or
a `check_profile` for it.

*Transferred 2026-12-22 to adminSys: `adminSys_HT-BETA`, `DevTickets/shortTickets/sshkeygen-dev4-regrouped.md` (`transfer ticket`, from MetaDevSpace).*
