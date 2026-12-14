# git-crypt-gpg — git-crypt in GPG mode, so that no key is left on a host

*Created: 2026-12-14*

*From: adminSys, roadmap TowardsHTBS, step 2 (2027)*

## What is needed

- For the proof of concept, genkey keeps a symmetric git-crypt key and writes it to a temporary
  file to unlock (request `git-crypt-keys`). At term, use git-crypt's GPG mode: each person and
  each twin account is a GPG user of the repository, and no shared key file ever exists on a host
  (owner, 2026-12-14: *"it avoids leaks on a host, no traces"*).
- genkey manages those GPG keys: making them, keeping them in the UniversalKey, adding a user to a
  repository (`git-crypt add-gpg-user`), removing one by rotating the key, and moving the
  repositories of the proof of concept from the symmetric key to GPG.
- The heavier management of the encrypted repositories (who is a user of which, rotation, the
  list per twin) belongs here too.
- **Done when** HTBS's sensitive-data repository and the secrets repository are unlocked on HTB1 by
  GPG users only, and no symmetric key of them remains on a host or in a shared place.

## Why

A symmetric key that passes through a host can be copied there. GPG mode keeps each person's
private key in their own UniversalKey.

## Which adminSys ticket needs it, and whether it waits

adminSys's GateLevels (2027) may list the GPG users of a twin with its persons. Nothing waits for it
before step 2.
