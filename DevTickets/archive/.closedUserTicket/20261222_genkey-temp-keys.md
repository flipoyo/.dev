# genkey-temp-keys — genkey makes temporary keys per label for the repositories of a twin, and gives them to a session through an agent for a lifetime

*Created: 2026-12-22*

The owner's words, in a MetaDevSpace session, 2026-12-22:

> write a devPlan for genkey that orx organises the deployment of local GPG keys or ssh KEy that are
> temporay for as-orx, as-devx and as-usrx to be used on the private/distant gitRepo, private/local
> gitRepo and project-name (or ht-$TW-$i) gitRepo (by default gitProvider=github.com, owner or group
> = "htas1"), respectively.

and, once it was withdrawn and asked again:

> the genkey-temp-keys are crucial because on a HOST no user (X) do anything. Only as-orx, as-devx and
> as-usrx work. Knowing X just permits the proper profile allocation. [...] The profiles are removed
> from sshKeyGen but we can use flag NAME there, so that asys can send DEVX, USRX as descriptive only.

**What is asked of sshKeyGen.** sshKeyGen knows no profile, no twin and no host level. It is asked for:

- **Temporary keys per label.** `genkey` makes an ssh key (GPG as a later wave, as in 2.4.0) for a **label**: the opaque short word of HostKeys's `--level NAME` (lower case letters and digits,
  1 to 16 characters, no meaning to genkey), with a **descriptive name** that genkey only prints (the flag's spelling is DEV4's: `--name` or another). adminSys will pass
  `orx`, `devx` or `usrx` there, and `ht-$TW-$i` as the owner of the keys; genkey checks the shape and nothing else.
- **For which repositories.** The key is made for the repositories given on the command line, by default `github.com`, owner or group `htas1` (both overridable).
- **Where.** In a directory the caller gives (`--dir PATH`), one folder per name and label, mode `0700`: adminSys makes the empty places, genkey fills them.
- **It ends.** A key has a lifetime: `expire` removes what has run out, `revoke` removes one before, `list` shows name, label, repositories and end, as text and `--json`.
- **An agent gives it to a session.** `genkey` starts an ssh agent that holds the keys of the labels asked (one or several) for a lifetime, and prints the socket. The session never holds the private key in its
  home; a label not asked is not served.
- **By hand.** Every command has `--dry-run`, which prints the plain bash it would run (`ssh-keygen`, `ssh-agent`, `ssh-add -t`). A key made by hand in the same layout is read by `list` and the agent.

**Not asked.** A level vocabulary, a cascade between labels, an account name rule, a login: all of it stays in adminSys (its lane `tw-keys`), which maps a profile to labels.

**Why.** adminSys gives each twin of a host its account and three host-wide profiles. Nobody works as a person on a host: only the profile's account works, and a person's ukey only lets `asys` allocate the
profile. That account must reach its repositories with a key that says which profile asked, that a person never holds, and that does not outlive its use.

**Who waits for it.** adminSys's plan AccessProfiles (`DPT_AS_AccessProfiles`), wave D, and its lane `tw-keys`; then the run of a twin on MOLO1 in the roadmap TowardsHTBS (milestone M1). Role DEV4. The first wave
is enough for adminSys: ssh keys, the agent, `list`, `revoke`, `expire`, `--dry-run`. Open for the plan: whether genkey also registers the public key on the provider as a deploy key, or prints it for ORX.

*Closed 2026-12-22: planned as [HT-BETA_1-1_TempKeys_DevPlanTicket.md](../../openTickets/HT-BETA_1-1_TempKeys_DevPlanTicket.md) (wave 1 ssh keys, D5 print and D6 ssh first, answered by the owner).*
