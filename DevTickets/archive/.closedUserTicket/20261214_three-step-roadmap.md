# three-step-roadmap — TowardsHTBS in three steps: the pipeline proof, host administration, then the atCGS gate

*Created: 2026-12-14*

The owner's request, said in the session of 2026-12-14, in the owner's words.

> The calendar is very tight. I plan to have a first proof of concept of distributed twin early
> January and need to orchestrate it for the end of the week. We must work on a 2 STEP roadmap.
> Host administration operational first and second the gate atCGS. It means in a first time we
> must manage only ORX, DEVX and USRX, with a unique .cgs install plan that considers only
> project-dev-xxx.cgs as an install. It will rely on private/.distant, private/.local, project.
> There what will be crucial is to manage data properly, data from cgitsync and the encrypted IP
> register. [...] The next step for 2027 will then be the gate.

> RHEL first with AlmaLinux already installed on "HTB1", Ubuntu in every laptop, to come Debian for
> CD on "MOLO1". [...] Drop container proof. [...] HTB1 is installed and DEV2 is already running
> hydrologicalTwin on it managing data with DVC. The priority of the priority is to be able to
> connect cawaqs-viz to it from a laptop and then being able to run a cawaqs pipeline to regenerate
> .bin, and compare the original .bin (Ubuntu) to the AlmaLinux ones. The third step of the
> roadmap deploys an operational atCGS. [...] I want the dependency tickets numbered with 0-X for
> priority ones, 1-Y for adminSys, and 2- for the third step. The already existing project
> DevPlanTickets must be referred to if they need to be updated.

> J'ai oublié de mentionner que HTAS est déployé sur HTB1. Le fait de pouvoir orchestrer cawaqs avec
> HTAS et d'enregistrer les changements d'état de HTAS avec cgitsync, recomposables sur laptop ou
> autre serveur comme MOLO1, est une belle POC HTBS.

> On vise bit à bit d'abord, mais si non réalisé il faudra une mesure d'écart avec un seuil
> d'acceptation d'erreurs d'arrondi. Bit à bit sera « premium twin », sous distance « accepted
> twin », sinon « twin in progress ». HTAS protège les données suivant un déploiement par ORX sur
> serveur. Il faudra bien écrire les .cgs pour que les données sensibles soient sur /var, les
> données de dev sur /data, et les données non sensibles ou utilisateur sur /home/usr. [...] C'est
> un appel au compte ORX qui publie les sorties (.bin sur /data), ce qui fait que usr ne peut pas y
> accéder. HTAS renvoie la réponse API (HTAS) via /home/usr/twin. [...] ORX et DEV1 sont des
> comptes host connus sur HTB1 qui ont accès par ssh. Je dois me créer DEV2. Laptops non
> administrés par adminSys. MOLO1 le sera. HTB1 et MOLO1 sont les IP à cacher dans le dépôt
> git-crypt. Il serait élégant à terme de pouvoir les mobiliser dans l'infrastructure avec la
> commande $HTB1 et $MOLO1. [AsPackageFinal :] abandonner, car trop coûteux et circonvolutif par
> rapport à mes besoins réels. On reviendra aux conteneurs plus tard. [...] Une roadmap en 3
> étapes, 0 et 1 parallèles : 0 (POC pipeline et bit à bit), 1 HostAdmin, 2 finalisation HTBS.

> [L'étape 0 tourne dans la disposition d'adminSys :] oui. [Enregistrement, recomposition et
> classement :] dans HTBS, qui modifie HTAS et synchronise cgitsync pour capturer les changements
> d'état. Une manière de faire est d'utiliser les commandes CLI pixi : on a toujours des séquences
> `pixi run htas` et `htas-dev`, puis `pixi run cgitsync` pour un nouvel état. [Rôles :] DEV1 est
> une autre personne que moi. DEV1 a déjà déployé HTAS sur HTB1 et travaille à la connexion à
> distance cawaqsviz (laptop) – HTAS (HTB1), voire, pour la POC, HTBS et non HTAS.

> Il y a une solution qui consiste à monter un Operating Space secrets au sein d'adminSys, ou de
> sshKeyGen, qui permet d'exploiter la clé git-crypt d'un gitRepo. La gestion des clés
> d'encryption git-crypt pour ComplexGitSync est alors déléguée à sshKeyGen. La POC devra contenir
> la démo de l'encryption de data sur gitRepo, et aussi sur disque connecté à DVC, mais plus tard si
> trop coûteux pour cette dernière. En revanche un gitRepo git-crypt doit être opérationnel pour la
> POC.

> [Le dépôt secrets :] un dépôt à part, monté par défaut à `secrets/`. [La clé :] le mode GPG à
> terme, car il évite les fuites sur l'hôte, pas de traces ; les lourdeurs de gestion des gitRepo
> seront gérées en step 2. Pour la POC, la clé symétrique dans la UniversalKey, plus simple.
> [Démonstration :] aussi les données sensibles de HTBS dans un dépôt git-crypt. [Chiffrement
> DVC sur disque :] étape 2. [Numérotation :] suivre la règle, un ticket de dépendance par
> projet ; nombre minimum de tickets par dépendance.

Asked and answered in the session: adminSys is held by the owner as DEV2; in step 2, atCGS with
ComplexGitSync (DEV3) and sshKeyGen (DEV4) are the owner's, and HTBS stays with DEV1.

*Closed 2026-12-14: carried into the roadmap [TowardsHTBS](../../Roadmap/TowardsHTBS_Roadmap.md),
rewritten in three steps, with the plans HostLevels, HostInventory, HostTakeover, PocCheck,
HostAdminCheck and GateLevels, and one dependency ticket per project and step.*
