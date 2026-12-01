# parallel_workers

*Created: 2026-12-01*

The owner, 2026-12-01, in their own words:

> verifie que tu as optimisé l'orchesttation du DevPlanTicket avec des taches parallèles

> implement de claude doit integrer possiblement plusieurs workers en parallèle. Il faudrait
> que cela soit configuré sur un private distant pour que tout mes projets se mettent à
> jour.

Acted on the same day: GitIdentities §5 is split into lanes, waves and gates, with D8–D10.
The rule for several workers under one orchestrator is in the shared DevSpec,
`AgentConduct.md` §4.3 and §4.1 step 6, so every project that mounts DevSpec gets it;
sshKeyGen's `CLAUDE.md` states it as orders, naming the Agent tool with
`isolation: "worktree"`, and the digest and `sshKeyGen-dev.md` follow.
