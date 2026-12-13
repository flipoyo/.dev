# cawaqs-on-gitlab — a DEVX session reaches cawaqs on GitLab at its tag

*Created: 2026-12-13*

*From: adminSys, roadmap TowardsHTBS (step 3 of the note Road to HTBS)*

## What is needed

- HTBS cannot run without its forward model, `gitlab:cawaqs/cawaqs` (private, tag
  `cawaqs-4.4.3`). atCGS installs deploy keys on GitHub only: `ownerinit.deploy_keys` skips every
  repository that does not start with `github:`.
- **Choose and build one way**: GitLab deploy keys installed by atCGS, as for GitHub, or a
  documented manual key per grant (then say which tool makes that key).
- **Done when** a DEVX session on the GATE clones cawaqs at its tag through the session agent.

## Why

It is step 3 of atCGS's own note Road to HTBS. Steps 5 and 6 (USRX proven on HTBS, ht-synthcase-1
bit for bit) cannot run without it.

## Which adminSys ticket needs it, and whether it waits

The ORX ticket TowardsHtbsCheck waits for it. Nothing in adminSys's code waits for it. Start it
after HTBS has its atCGS gate (step 2) and after RolesClarification has merged, since both
touch the owner initialisation.
