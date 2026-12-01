# as_package

*Created: 2026-12-01*

The owner, 2026-12-01, in their own words:

> Prépare l'Operating Space de dev de adminSys (nom Projet) et commande CLI as. Monte
> l'agentic dans as-dev-beta.cgs et adapte ce qui doit l'être. Comment adapter la
> philosophie d'installation à un Package python à base de classe. Ce serait plus facile
> que de passer par des commandes shells, mais du coup moins intuitif. Quelle solution
> pourrais-tu proposer sachant que les identités seront gérées par sshKeyGen et atCGS. Je
> vois un niveau admin FS sur serveur ORX (/var,/dat,/home) DEV (/data,/home), et USR
> (/home) qui est un miroir des profils gitRepo ORX, DEVX, USRX de atCGS ou GX4G. adminSys
> doit gérer l'installation des GATE harware qui sont des serveurs distants qui servent de
> GATE dans l'infrastructure digitalTwin, ces GATE hardware accueille des TWIN qui sont
> eux-mêmes des OperatingSpace avec une GATE atCGS. L'UniversalKey de sshKeyGen est à la
> frontiere du hardware et des OperatingSpace

Acted on the same day: the Operating Space `.config/as-dev-beta.cgs` was bootstrapped and
its agentic mounts adapted; the proposal is
[AsPackage](../../openTickets/HT-BETA_1-1_AsPackage_DevPlanTicket.md).
