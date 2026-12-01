# git_identities

*Created: 2026-12-01*

The owner, 2026-12-01, in their own words:

> J'ai plein de clés partout et je m'embrouille dans les identités. Il faut donc un projet de
> configuration des clés et des tokens pour l'usage de git et de mes OperatingSpaces. C'est
> tout à fait le rôle de sshKeyGen dans adminSys. Est-ce que la frontière des horaires
> auxquels les commits sont faits peut être pertinente. En journée --> id employeur, en
> soirée --> myself. Il faudrait alors que sshKeyGen me permette de propager mes clés vers
> mon identité ou les GitRepo directement. Comme cela je pourrai le coupler avec
> ComplexGitSync au sein du projet atCGS à termes.

Answered the same day: the identity follows the **repository**, not the hour (the hour
decides nothing about ownership, and an hour-based switch would write misleading
metadata). The owner then asked for the ticket.

Acted on by: [GitIdentities](../../openTickets/HT-BETA_1-1_GitIdentities_DevPlanTicket.md).
