# xos-commit — one command to commit and push what a MetaDevSpace change touched, in every repository

*Created: 2026-12-18*

The owner's words, in the MetaDevSpace session of 2026-12-18, after closing Molo1FirstDemo:

> est-ce que j'ai tout committé. C'est pas hyper facile d'utilisation

> ou ecrit un shortTicket

What made it hard, as the session showed it:

- **Two commit tools.** `cgitsync commit` reaches the root and MetaDevSpace's own mounts, but not the
  `.xos/` worktrees of another Operating Space's planning, nor the members. Those took plain `git`, by hand.
- **One message per Operating Space** (MetaDevSpace-dev.md, step 8). The same `.dev` repository held
  files of three messages: the transfer (`adminSys-0.6.6`), the hosted plans and MetaDevSpace's own
  (`MetaDevSpace-0.4.0`). Nothing said which file went with which message.
- **A transfer writes two repositories.** `xos transfer --apply` stages without committing, and prints
  commands with a `<adminSys-x.y.z>` placeholder to fill in by hand.
- **No single place answers "is everything committed and pushed?".** `cgitsync status` does not see
  `.xos/` worktrees; `xos status` and `xos members status` each see a part.

The lead's proposal, to be planned (not decided): `pixi run xos commit "<message>" [--push]`. For each
repository a change touched (root, mounts, `.xos/` worktrees, members), it would run `tree_integrity.py`,
then add, commit and push with the same message, and refuse a message with a quote character. It would
also give one status over all of them. Whether it groups files by Operating Space, and how it knows
which message goes where, is for the plan.
