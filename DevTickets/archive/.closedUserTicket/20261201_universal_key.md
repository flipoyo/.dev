# universal_key

*Created: 2026-12-01*

The owner, 2026-12-01, in their own words:

> par rapport à la discussion sur les perimètres, le GLYPH appartient à [another party], il doit
> disparaître de sshKeyGen et etre remplacé par UniversalKey

Then, the same day:

> GLYPH doit disparaitre du projet maintenant sans attendre de Ticket, ce sera une major

and, asked whether a rename was enough: a rename is enough. Done the same day with no
ticket: GLYPH became UniversalKey in the code, the commands and the docs, keeping atCGS's
byte layout and on-disk names (AdditionalSpecs §5), released as a major. The plan drafted
first, [UniversalKey](../20261201_UniversalKey_DevPlanTicket.md), was dropped.
GitIdentities keeps its tokens in UniversalKey.
