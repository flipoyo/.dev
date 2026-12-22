# cgs-local-variables — local variables in a .cgs, such as DATA, set per install by cgitsync mount, with CGSDATA = "." by default

*Created: 2026-12-22*

The owner's words, in a MetaDevSpace session, 2026-12-22:

> write a DevPlanTicket for cgitsync, compatible with asys and genkey for allowing local variable in
> the project $CGSDATA requestable by local_var = { DATA="../../data/twin/"} in .cgs and a cgitsync
> class local-variables requestable with pixi run cgitsync mount DATA="relative_str" ,
> $CGSDATA="." by default.

What is asked of ComplexGitSync:
- a `.cgs` may declare local variables, for example `local_var = { DATA = "../../data/twin/" }`, and
  use them in a repository's `relative_path`, as `$DATA/ht-synthcase-1/gis`;
- a class of cgitsync, **local-variables**, holds the value each variable takes in one install;
  `pixi run cgitsync mount DATA="<relative path>"` sets it;
- `$CGSDATA` is `"."` by default, so a `.cgs` that declares nothing installs as it does today;
- it is compatible with adminSys (`asys`) and sshKeyGen (`genkey`): the same twin recipe installs on
  any administered host, its data in that host's data place (`/data/twin/<account>`, AdditionalSpecs
  §8.13.2 of adminSys), and the keys stay genkey's.

Why: on a host administered by adminSys, a twin's account keeps its recipe in its home and its data
under `/data/twin/<account>`. Today a `.cgs` can place a repository only below the install's root,
so the data and the recipe cannot be in their two places without a link in a home, which the levels
refuse. The example is ht-synthcase-1's `.config/ht-testcase-coupled-hydro.cgs`, which already writes
`local_var` and `$DATA` and cannot be read by cgitsync 9.6.0.

Who waits for it: adminSys's plan AccessProfiles (DPT-AS-DEV2-AccessProfiles, roadmap TowardsHTBS,
step 1). Its lane TW rewrites the command `tw-connect`, which installs a twin as its account, once
this plan and sshKeyGen's profile-keys plan are both archived (owner, 2026-12-22). Rank 1-1 in
ComplexGitSync's pile, role DEV3, on the roadmap TowardsHTBS (owner, 2026-12-22).

*Transferred 2026-12-22 to ComplexGitSync: `ComplexGitSync_HT-BETA`, `DevTickets/shortTickets/cgs-local-variables.md` (`transfer ticket`, from MetaDevSpace).*
