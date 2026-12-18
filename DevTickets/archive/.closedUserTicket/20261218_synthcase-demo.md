# synthcase-demo — build up protoTw to manage the joint development of the ht-synthcase-1 demo

*Created: 2026-12-18*

*Closed: 2026-12-18. Its plans SynthcaseDemo and RoadmapMove were dropped the same day (see archive/); what it asked last is done by `.localSpec/MetaDevSpace.md` and `scripts/xos.py`.*

The owner's words, in the session of 2026-12-18:

> I want to build up protoTw github repo for working on my demo of ht-synthcase-1 on jan 6th. It
> must be ready next tuesday. For that build up the meta project based on the adminSys roadmap
> @HT-BETA in this meta project from which i want to be able to manage with my agentic mounting
> using cgitsync, the joint dev of all the repos involved. I want you to configure this repo
> without committing anything final anywhere so that i can bootstrap it and efficiently work on
> this objective. First configure the current repo with a .config/protoTw.cgs from which you'll be
> able to bootstrap and write a DevPlanTicket for reaching my goal. As DEV1 is working on adminSys
> Roadmap, propose an updating protocol of the new protoTw roadmap towards adminSys roadmap, at
> least include in the DevPlanTicket a warning message to DEV1

Then, the same day, on the first version of the plan (branch `HT-BETA`, mounts on `protoTw_HT-BETA`):

> be smart and try to adjust the .cgs to the ultimate goal of the roadmap step2. I don't think the
> branch you set up are right, cause it will create confusion. is it clear that the repo protoTw
> won't contain the parent adminSys, cawaqsviz, etc... It must remain light. The branch shouldn't
> be HT-BETA to avoid confusion. It should be protoTw in every repo, memories. create a bare
> protoTw in my github and rework the set up. No commit allowed until i say so. As an IT
> professionnal, also evaluate my strategy of using a global protoTw repo to finalise the demo for
> jan 6th

Done: `github:flipoyo/protoTw` created private and empty; the root on `main` and light; every
other mount, the memory included, on `protoTw` (private, writable, nested install); atCGS and
ComplexGitSync mounted for step 2. No commit made. The plan was renamed
`main_1-1_SynthcaseDemo_DevPlanTicket.md`, and its §8 holds the step-2 map and the guardrails of
the review.

Then, the same day, after the review of the strategy:

> ok, so you convinced me that it isn't the right way for jan 6th. I would then say that the
> roadmap should move from adminSys towards HTBS, which would make more sense. This is lightly
> achievable within the current protoTw OperatingSpace. So the only interest of the protoTw space
> on branch HT-BETA will be to allow inter OperatingSpace agentic work that by-pass the dependency
> ticket rule and will ease the work. Does it make sense from an ORX point of view that will drive
> the HTBS roadmap not from HTBS but from protoTw ?

> protoTw is a metaDevSpace

Done: SynthcaseDemo dropped and archived; protoTw defined as a metaDevSpace (`.localSpec/MetaDevSpace.md`,
the reading of AgentConduct §4.4 and TICKETLIFECYCLE §1.2 inside it); plan
[RoadmapMove](../../openTickets/main_1-1_ORX_RoadmapMove_DevPlanTicket.md) written; drafts for adminSys
and HTBS in `.seed/outbox/`. The branch stays `protoTw` (RoadmapMove D5).

Then, the same day:

> en fait c'est pas la peine de perdre du temps sur le transfer de adminSys vers HTBS, c'est pas
> idéal mais DEV1 est habitué donc pas besoin de changer de pratique. Corrige. Dans le même ordre
> d'idée, nous sommes habitués à travailler sur la branche HT-BETA donc on y reste. Il n'y a donc plus
> qu'à préparer la gestion des transferts de tâches inter-OperatingSpace, ce qui est l'objectif
> principal de protoTw: fluidifier les développements interOperatingSpace avec la gestion de
> MetaDevSpace. Je pense que les Merge request seront ingérables, je souhaiterais plutôt utiliser les
> cgitsync merge

> ou des commandes cgitsync d'arbre directement, pas merge car on ne change pas de branche

> on peut aussi peut-être s'appuyer sur la commande agentic transfer ticket avec une commande merge
> request interne de protoTw qui assurerait le transfer depuis dependency vers l'OperatingSpace
> d'arrivée dans shortTicket qui enchaîne ensuite la commande writeDevPlanTicket from shortTicket
> following roadmap YYYY

Done: RoadmapMove dropped and archived (TowardsHTBS stays in adminSys). The tree is the project
`HT-BETA` on `main`: every member on its own `HT-BETA`, worked with the tree commands, no merge,
no branch switch. The owner command `merge request <FROM> <TO> <NAME> following roadmap <GOAL>`
(`.localSpec/MetaDevSpace.md` §3) chains `transfer ticket` and `write DevPlanTicket`; its mechanics
are `scripts/xos.py`, tested on a scratch clone of `.dev` (nothing pushed).

Then:

> n'allons nous pas droit à un conflit avec le projet ComplexGitSync branche HT-BETA. Il vaut mieux
> que le projet s'appelle MetaDevSpace et qu'il soit sur la branche HT-BETA

Done: the project is `MetaDevSpace` on `HT-BETA` (its own branches `MetaDevSpace_HT-BETA`, memory
`ComplexGitSync_MetaDevSpace_HT-BETA`; a project `HT-BETA` would have filed its memory on
`ComplexGitSync_HT-BETA`, ComplexGitSync's own). Members stay on their own `HT-BETA`: cgitsync can
only write another project's repository on `MetaDevSpace_HT-BETA`, so they are mounted read-only for
cgitsync and written by `pixi run xos members` (git, `HT-BETA` only, never a branch switch).
