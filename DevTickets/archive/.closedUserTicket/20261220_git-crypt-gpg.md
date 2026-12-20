# git-crypt-gpg — git-crypt in GPG mode, so that no key is left on a host

*Created: 2026-12-14*

*From: adminSys, roadmap TowardsHTBS, step 2 (2027)*

## What is needed

**1. git-crypt in GPG mode.**

- For the proof of concept, genkey keeps each symmetric git-crypt key in a crypt store beside the
  UniversalKey (`genkey crypt-init`, `crypt-add`, `crypt-unlock`, `crypt-lock`, sshKeyGen 1.1.0,
  request `git-crypt-keys`). On a host, the key sits in `.git/git-crypt/` until `crypt-lock`, and
  the sealed files stay in `~/.cgs/.ukey/` until removed by hand. At term, use git-crypt's GPG mode: each person and
  each twin account is a GPG user of the repository, and no shared key file ever exists on a host
  (owner, 2026-12-14: *"it avoids leaks on a host, no traces"*).
- genkey manages those GPG keys: making them, keeping them in the UniversalKey, adding a user to a
  repository (`git-crypt add-gpg-user`), removing one by rotating the key, and moving the
  repositories of the proof of concept from the symmetric key in the crypt store to GPG.
- The heavier management of the encrypted repositories (who is a user of which, rotation, the
  list per twin) belongs here too.
- **Done when** HTBS's sensitive-data repository and the secrets repository are unlocked on HTB1 by
  GPG users only, and no symmetric key of them remains on a host or in a shared place.

**2. Profiles pro and perso: an `id` class (added 2026-12-16).**

- Owner, 2026-12-16: strengthen the separation of pro and perso across the infrastructure. Add clearly an `id` class in genkey that carries
  `pro` or `perso` as a flag. One human person's UniversalKey may mix pro and perso keys; each key
  it holds (ssh key, git-crypt key, later GPG key) carries its profile.
- Seen today: the owner's ssh keys mix a pro e-mail (servers, forges) and personal ones (a laptop
  key, an older key), and nothing says which may be used where.
- What hosts and Operating Spaces need from genkey: a profile they can check **without trusting
  the user's word**. A key comment can be edited by anyone. To decide with atCGS (its request
  `htbs-on-atcgs`, point 4): an ssh certificate whose principals or extension carry the profile, or
  the profile published with the public key in atCGS's register.
- `genkey create --profile pro|perso`, the profile shown by `list` and by the help to move between
  identities (request `genkey-secret-handling`, point 6), and a way to give a profile once to each
  key made before this class.
- *Done when* every key genkey makes or holds has a profile, and a host or a gate can check it.

## Why

A symmetric key that passes through a host can be copied there. GPG mode keeps each person's
private key in their own UniversalKey.

## Which adminSys ticket needs it, and whether it waits

adminSys's GateLevels (2027) may list the GPG users of a twin with its persons. Point 2 is
needed by adminSys's short ticket `identity-profiles` (step 2), through atCGS. Nothing waits for it
before step 2.

*Transferred 2026-12-20 to sshKeyGen: `sshKeyGen_HT-BETA`, `DevTickets/shortTickets/git-crypt-gpg.md` (`transfer ticket`, from MetaDevSpace).*
