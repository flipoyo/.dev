# genkey-profile-keys — ORX deploys temporary local ssh or GPG keys for as-orx, as-devx and as-usrx, each for its kind of repository

*Created: 2026-12-22*

The owner's words, in a MetaDevSpace session, 2026-12-22:

> write a devPlan for genkey that orx organises the deployment of local GPG keys or ssh KEy that are
> temporay for as-orx, as-devx and as-usrx to be used on the private/distant gitRepo, private/local
> gitRepo and project-name (or ht-$TW-$i) gitRepo (by default gitProvider=github.com, owner or group
> = "htas1"), respectively.

And, asked which repositories each profile's key reaches (the literal map, or the nested one where
as-orx also holds what as-devx and as-usrx hold): *the two logic are the same if not reconcile for
the implementation* (owner, 2026-12-22).

What is asked of sshKeyGen:
- ORX, with `genkey`, makes and deploys on a host **local, temporary** keys, ssh or GPG, one set per
  twin and per profile;
- the profile `as-orx` gets a key for the twin's **private/distant** repositories (private, read-only
  for the twin), `as-devx` a key for its **private/local** repositories (private and writable), and
  `as-usrx` a key for the twin's **own project repository**, named after the project or its account
  `ht-$TW-$i`;
- by default the provider is `github.com` and the owner or group is `htas1`;
- a temporary key ends: it expires, and it can be revoked before.

Why: adminSys (`asys`, 0.7.0) gives each twin of a host its account and three host-wide profiles,
`as-orx` ⊃ `as-devx` ⊃ `as-usrx`. A person reaches a twin only through `tw-connect`, which runs as the
twin's account in usr or dev mode. That account must reach its repositories with a key that says which
profile asked, that a person never holds, and that does not outlive its use. Today the twin's account
has only its own genkey key, the same whatever the mode.

Who waits for it: adminSys's plan AccessProfiles (DPT-AS-DEV2-AccessProfiles, roadmap TowardsHTBS,
step 1). Its lane TW rewrites `tw-connect` once this plan and ComplexGitSync's local-variables plan
are both archived (owner, 2026-12-22). adminSys makes the empty places (`/var/lib/twin-keys/<account>`,
AdditionalSpecs §8.16 of adminSys); genkey fills them. Rank 1-1 in sshKeyGen's pile, role DEV4, on the
roadmap TowardsHTBS (owner, 2026-12-22).

*Transferred 2026-12-22 to sshKeyGen: `sshKeyGen_HT-BETA`, `DevTickets/shortTickets/genkey-profile-keys.md` (`transfer ticket`, from MetaDevSpace).*
