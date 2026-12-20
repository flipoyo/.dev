# htbs-on-atcgs — cawaqs reached through the gate, a USRX proven on HTBS, and HTBS States verified before they are published

*Created: 2026-12-13*

*From: adminSys, roadmap TowardsHTBS, step 2 (2027): steps 3, 5 and 7 of atCGS's note Road to
HTBS*

*Merged 2026-12-14 (owner: one request per project and step) from the requests `cawaqs-on-gitlab`,
`usrx-on-htbs` and `verify-before-publishing`.*

## What is needed

**1. cawaqs on GitLab (step 3).** HTBS cannot run without its forward model,
`gitlab:cawaqs/cawaqs` (private, tag `cawaqs-4.4.3`). atCGS installs deploy keys on GitHub only:
`ownerinit.deploy_keys` skips every repository that does not start with `github:`. Choose and
build one way: GitLab deploy keys installed by atCGS, as for GitHub, or a documented manual key per
grant (then say which tool makes that key). *Done when* a DEVX session on the GATE clones cawaqs at
its tag through the session agent.

**2. A USRX on HTBS (step 5).** No USR has logged in to a real twin yet. Prove it on HTBS: a person
holding USR on HydrologicalTwinBetaSeries, on a host other than the GATE, fetches, pulls and reads
`status`, and a push is refused. Name the profile in the vocabulary of RolesClarification: USR is
the repository role, USRX the machine level it derives on the GATE. Record both outcomes, the
repository side through the gate and the machine side through the GATE's account. *Done when*
both are recorded with the commands that were run.

**3. Verify before publishing (step 7).** Before any HTBS State is published or cited, route
`verified` through ComplexGitSync's `InclusionProof` and `omniscience verify`. Tag atCGS releases
with a release root, so that the gate HTBS mounts is pinned. The ComplexGitSync side is asked of
ComplexGitSync separately (`inclusion-proof-for-verify`). *Done when* `omniscience verify` on an
HTBS State answers through atCGS, and HTBS mounts a tagged atCGS release.

**4. Identity profiles at the gate (added 2026-12-16).** Owner, 2026-12-16: strengthen the separation of pro and perso across the infrastructure. A person's
keys carry a profile, `pro` or `perso` (sshKeyGen's `id` class, its request `git-crypt-gpg`,
point 2), and one person may hold both. An Operating Space must be able to admit one profile, the
other, both, or a customised set. atCGS defines it: the vocabulary, where an Operating Space
declares what it admits, how the gate checks a key's profile without trusting the user's word (an
ssh certificate, or the profile published with the key in the register, decided with sshKeyGen),
and the JSON adminSys reads, as for `roles show`. *Done when* a gate admitting `pro` only refuses
a `perso` key of the same person, and adminSys can read what a twin admits.

## Why

These are steps 3, 5 and 7 of atCGS's own note Road to HTBS. The goal TowardsHTBS needs cawaqs
reachable, readers of a released HTBS who cannot write to it, and States that verify before they
are cited.

## Which adminSys ticket needs it, and whether it waits

- Point 4 is needed by adminSys's short ticket `identity-profiles` (step 2), which restricts a host to
  the profiles of its twins.

- adminSys's TowardsHtbsCheck waits for every point.
- Point 1 starts after HTBS has its atCGS gate and after RolesClarification has merged, since both
  touch the owner initialisation.
- Point 2 runs after point 1 and after atCGS 2.1.0 (`roles show`), which adminSys's GateLevels reads
  to give a USR on HTBS the USRX level of that twin only.
- Point 3 runs after ht-synthcase-1 is resimulated on the GATE and graded (htbs-gated-release,
  point 2).

*Transferred 2026-12-20 to atCGS: `cgs_HT-BETA`, `DevTickets/shortTickets/htbs-on-atcgs.md` (`transfer ticket`, from MetaDevSpace).*
