# git-crypt-keys — genkey keeps the git-crypt keys of the infrastructure, unlocks a repository, and reads a host's address from the secrets repository

*Created: 2026-12-14*

*From: adminSys, roadmap TowardsHTBS, step 0 (the proof of concept, early January 2027), also used
in step 1*

## What is needed

**1. The git-crypt keys in the UniversalKey** (owner, 2026-12-14: *"the management of the git-crypt
keys for ComplexGitSync is delegated to sshKeyGen"*). For the proof of concept, the simple way:
- `git-crypt export-key` gives a symmetric key; genkey stores it in the UniversalKey under the
  repository's name;
- `genkey crypt-unlock <repository>` writes it to a temporary file of mode `0600`, runs
  `git-crypt unlock`, and removes the file, whatever happens;
- `genkey crypt-add <repository>` takes the key of a repository that is already unlocked;
- `genkey crypt-init <repository>` runs `git-crypt init` and stores the new key at once.

ComplexGitSync never unlocks and never handles a key (its contract). It only reports a repository
`locked` or `unlocked` and refuses to push anything in clear, so nothing is needed on its side.

**2. On a host.** The twin's account unlocks its repositories with the UniversalKey loaded into
its `~/.cgs/.ukey` (`genkey load`, the borrowed-machine path). adminSys makes that place, empty.
Say what remains on the host after a session, and how to remove it.

**3. A host's address from the secrets repository.** adminSys keeps the hosts' addresses (HTB1,
MOLO1) in a private git-crypt repository mounted at `secrets/`, in `secrets/hosts.toml` (name,
address, port, login, family). `genkey --server htb1` writes `HostName htb1` today, which only
resolves by hand. Let genkey take the address from that file once it is unlocked, or from an
option, so that the `Host htb1` block it writes reaches the host. The address never goes into a
tracked file. adminSys writes no `Host` block of its own: they stay genkey's.

**4. Order of work.** HostLevelKeys (keys per host and level) is now needed by adminSys only in
2027, in step 2 of its roadmap. GitIdentities waits for HostLevelKeys today (owner, 2026-12-13):
that order may be revisited.

**Done when** the secrets repository and HTBS's sensitive-data repository are each unlocked by
`genkey crypt-unlock` on the owner's machine and, for HTBS, on HTB1 as the twin's account; and
`ssh htb1` reaches HTB1 from a block genkey wrote with the address from `secrets/hosts.toml`.

## Why

The proof of concept must show a git-crypt repository working on a host. Without a keeper of the
keys, each one sits in a password manager and is copied by hand. A copy left on a host is the leak
the owner wants to avoid. The GPG mode, which leaves no key on a host, is asked for 2027
separately (`git-crypt-gpg`).

## Which adminSys ticket needs it, and whether it waits

- adminSys's HostInventory moves the inventory into the secrets repository. It can start with a
  plain `git-crypt unlock` and switches to genkey once points 1 and 3 exist.
- adminSys's PocCheck checks the unlocked repositories on HTB1.
- HTBS's request `htbs-poc-on-htb1` (point 5) waits for points 1 and 2.

*Closed 2026-12-15: implemented in sshKeyGen (owner). Never transferred from here; dropped from dependencies/sshKeyGen/.*
