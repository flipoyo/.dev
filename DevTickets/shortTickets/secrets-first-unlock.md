# secrets-first-unlock — mount, unlock and prove adminSys-secrets once the owner has pushed it

*Created: 2026-12-14*

*From: owner, after HostInventory (adminSys 0.5.0)*

## What is needed

The owner created adminSys-secrets on 2026-12-14. **The real addresses and the hosts are not
written yet** (owner, 2026-12-14). What remains, to close the rows HostInventory could not prove
on fakes:

0. In a clone where `git-crypt init` has run and the key is exported outside the repository:
   write HTB1 and MOLO1 (address, port, login, family) in `hosts.toml`, and their
   `hosts/HTB1.toml` and `hosts/MOLO1.toml`; `git-crypt status -e` lists them as encrypted;
   only then commit and push. No address in a commit message.
1. `cgitsync bootstrap` mounts the repository at `secrets/`; `cgitsync status` shows it `locked`.
2. `git-crypt unlock ~/safe/adminsys-secrets.key` on the admin's own machine; `status` shows it
   `unlocked`.
3. A clone made without the key shows only `\0GITCRYPT` blobs for `hosts.toml` (HostInventory row 1).
4. `asys hosts list` prints HTB1 and MOLO1 with their families and no address.
5. `asys hosts env --write`, then the `.bashrc` line
   `[ -f ~/.config/adminsys/hosts.env ] && . ~/.config/adminsys/hosts.env`.
6. `ssh $HTB1 true` and `ssh $MOLO1 true` reach their hosts (HostInventory row 3), quoted without
   the addresses.
7. Confirm the forge URL `github:flipoyo/adminSys-secrets` matches the repository created.
8. The key is backed up outside the repository and never on a host.

## Why

HostTakeover needs `$HTB1` and `$MOLO1`; rows 1 and 3 of HostInventory are the only ones not
proven.

## Which ticket needs it

HostTakeover (waits for it), then HostAdminCheck.
