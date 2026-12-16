# identity-profiles — separate pro and perso across the infrastructure: hosts and Operating Spaces restricted to a profile

*Created: 2026-12-16*

Owner, 2026-12-16, in the session of Molo1Takeover: the separation between pro and perso must be
strengthened in the infrastructure. Clearly add an `id` class in genkey that carries `pro` or
`perso` as a flag. A human person's UniversalKey may mix perso and pro, but that means the right
must be managed at the level of the hosts and the Operating Spaces, so that they can be restricted
to one profile, the other, both, or a customised set. Introduce this task in step 2 of the roadmap,
with the dependency short tickets needed.

What adminSys must do in step 2, once atCGS has said what a twin admits and how a key's profile is
checked:
- a host declaration (`secrets/hosts/<NAME>.toml`) says which profiles the host admits, and each
  twin which profiles it admits, within those of its host;
- `asys` installs, for a person's account and a twin's account, only the keys of an admitted
  profile, and refuses a declaration that admits on a twin a profile its host does not;
- `ssh-harden` checks the profile on the host, not only the key (for example certificates and
  their principals, as atCGS decides).

Dependencies written the same day, as points of the step-2 requests: sshKeyGen `git-crypt-gpg`
point 2 (the `id` class), atCGS `htbs-on-atcgs` point 4 (profiles at the gate), ComplexGitSync
`inclusion-proof-for-verify` point 2 (the profile of an install). Whether it becomes part of
GateLevels or a plan of its own is decided when it is planned.

Owner, 2026-12-16: the name is `identity_profile`, and it is handled in step 2, not before.
