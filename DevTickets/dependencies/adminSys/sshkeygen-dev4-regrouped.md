# sshkeygen-dev4-regrouped — sshKeyGen regrouped its plans around DEV4's tickets: the roadmap TowardsHTBS should name the new ones

*Created: 2026-12-20*

For the roadmap TowardsHTBS (ORX). Nothing in adminSys's code has to change, and no sshKeyGen work waits
for this ticket.

**What changed in sshKeyGen, 2026-12-20 (owner's decision).** Six open plans became four. DEV4 now holds,
in its own tickets, every step its roadmap tickets needed first:

| Was | Now | Status for the roadmap |
|---|---|---|
| `HT-BETA_1-5_DEV4_GenkeySecretHandling` (step 1), and sshKeyGen's own WalletArchive (1-1), which it waited for | `HT-BETA_1-1_DEV4_GenkeySecretHandling`, step 1: one sealed archive of the whole store, to a file or to the wallet (the snap `bw` repaired), a git-crypt key and the master password from the wallet with no file, relock by default and `crypt-run`, `genkey identity list` (the identity help) | `ready` |
| `HostLevelKeys` (step 2, waiting for G7), and sshKeyGen's own UkeyHostDeploy (1-2) | `HT-BETA_1-2_DEV4_HostKeys`: wave 1, the index of Host records, `genkey deploy`, `adopt`, one key one name; wave 2, the keys per (host, level), still waiting for G7 and for atCGS's spelling of the tokens | wave 1 `ready` after step 1; wave 2 `waiting` (G7) |
| `HT-BETA_2-1_DEV4_GitCryptGpg` (step 2) | the same name: GPG mode and the `pro`/`perso` flag, which now uses the `profile` field HostKeys freezes | `waiting` for `HT-BETA_1-1_DEV4_GenkeySecretHandling` and HostKeys' wave 1 |
| GitIdentities (not on this road) | `HT-BETA_1-3_GitIdentities`, still not on this road | — |

**What the roadmap needs.** The DEV4 row of its roles table, the sshKeyGen rows of its tables, the node
`HT-BETA_1-5_DEV4_GenkeySecretHandling` of its graph, its working point on sshKeyGen's order of work (now
GenkeySecretHandling, HostKeys, GitIdentities, then GitCryptGpg), and point 24 (the role in sshKeyGen's
plan names: HostKeys now carries it too) name the tickets above. `wallet pull --deploy`, which the
roadmap may quote, becomes `bck-up load --deploy`; `wallet push` and `wallet pull` stay as short forms.

**Why it matters.** The roadmap names `HT-BETA_1-5_DEV4_GenkeySecretHandling` and `HostLevelKeys`,
which no longer exist in sshKeyGen's `openTickets/`; a reader following them finds an archived plan.

**Which ticket of the sender needs it.** None waits for it: it keeps the roadmap true about
`HT-BETA_1-1_DEV4_GenkeySecretHandling`, `HT-BETA_1-2_DEV4_HostKeys` and
`HT-BETA_2-1_DEV4_GitCryptGpg`.
