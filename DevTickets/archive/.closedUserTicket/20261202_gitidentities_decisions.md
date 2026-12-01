# gitidentities_decisions

*Created: 2026-12-02*

The owner's answers to GitIdentities' open decisions, 2026-12-02, in their own words. The
plan carries them: [GitIdentities](../../openTickets/HT-BETA_1-1_GitIdentities_DevPlanTicket.md) §6.

> D7: quel est le risque de charger l'universalKey en mémoire. Quelle securisation envisager
> avec un hash intermédiaire. Il me semble dangeureux de charger la clé

(then, shown the risk and a separate public index: *Index public séparé*)

> D10: In cgitsync DevTickets includes one folder roadmap that aims at coordinating human
> teams. Here it aims at coordinating multiple workers for the implementation of a
> DevPlanTicket. Is it what you implemented in DevSpecs?

(then: *Couloirs seulement*; the answer to the question was no, and DevSpec §4.3 was corrected)

> D1: j'avais une option pro or perso dans ma version initiale. ce serait bien de pouvoir
> maintenir ce distingo. il faudrait etre capable de gerer n adresses pour chaque. Cela
> préparera la separation de la PI entre employeur si start-up, et plusieurs adresses
> perso. [the current addresses: one pro, two perso]

> D2: [which projects are pro, which stay perso]

Then, 2026-12-02: *les tickets doivent etre anonymes: pas d'adresse ni de compte; ce seront
des questions lors de l'execution.* The values were removed from every ticket, and are asked
at execution.

> D6: si tee, interface codeberg permet de gérer ensuite un git privé type forgeo alors les
> trois, sinon github et gitlab

D8 and D9: *second fichier*, *découper*. D1 (default address, per-repository choice), D3 (keep `Host github.com`), D4 (separate signing key) and D5
(marked blocks with a backup): the options the owner chose from.
