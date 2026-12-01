# project_naming

*Created: 2026-12-01*

The owner, 2026-12-01, in their own words, three messages in a row:

> pour etre homogène avec ComplexGitSync, on peut utiliser soit genkey, soit gk pour les
> commit. oui adapte le fonctionnement agentic avant.

> project-name = genkey. GitRepo ssh GenKey, CLI cmd gk (pixi run gk)

> ce n'est pas homogène avec ComplexGitSync. On devrait plutôt avoir project-name
> sshKeyGen, CLI CMD genkey. gk n'existerait plus

The last one decides. Acted on the same day: the distribution and the Python package are
`sshKeyGen`, the command `genkey`, and `gk` is gone except in the frozen HKDF info strings
(AdditionalSpecs §5). The agentic mounts were rewritten for sshKeyGen: `CLAUDE.md`, the
`.localSpec` documents, `sshKeyGen-dev.md`, `Versioning.md` and `scripts/bump_version.py`.
