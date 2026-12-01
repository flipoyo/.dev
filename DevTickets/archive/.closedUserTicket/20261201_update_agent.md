# update_agent

*Created: 2026-12-01*

The owner, 2026-12-01, in their own words:

> ajoute la commande update agent in my agentic environnement that will be understood by all
> projects that will inherit from the modification. For instance if a cgitsync status
> identify a private distant for which local is behind, the command update agent
> recalculate the SpecTree and update the necessary local files

> je veux que cette commande update soit integrée à un private distant so that i'll be able
> to update all my projects

Acted on the same day: `update agent` is defined once in the shared DevSpec, `SpecTree.md`
§7 (and §6: a session entry states the orders of every owner command), so every project
that mounts DevSpec inherits it. sshKeyGen's `CLAUDE.md` states it as orders with
`cgitsync status --json`, `cgitsync pull` and `git log/diff`; the digest cites it.
