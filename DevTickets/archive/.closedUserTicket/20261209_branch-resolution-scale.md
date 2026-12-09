# branch-resolution-scale — derived branches and pins, reconciled for a nested project the tree only reads

*Created: 2026-12-09*

From the owner, in the session (2026-12-09): *"Write DevPlanTicket from "Branh resolution issue. Various categories of
GitRepos : public, private. The resolution of each gitRepo branch is done by cgitsync, but it is not as convenient as with
tags and direct MerkleRoot. The latest is the gts philosophy that isn't branch dependent and can discover it and recreate a
branch afterwards but it has to be interpretable at the parent repo scale, which is not the case today, for
complexGitProjects as htbs. There cawaqs is a parent and the discovery of a branch version of cawaqs is predated by the
project-name (ht). On the otherhand this predating strategy is the one that works for agentic mount of cgitsync where memory
of the twin has to be preserved. This is contradicting when cawaqs is private.distant. Strategy specifically distinguish
agentic, data, computo mounts for their treatment as public, private/local/distant. I don't see another solution. It will be
to my opinion the only way for maintaining the branch compiling manual strategy of cawaqs. But the cost is very high in terms
of dev and MAJOR release again. Another strategy is to force htbs to be based not on a branch strategy but pin only
(MerkleRoot of projects with the discovery following exactelly a .gts. This is lighter and what is expected in 1-7. Maybe
there can be a light approach for reconcrealing both approach that is what you must answer in the DevPlanTicket and position
after 1-7 as an option"*

**The request.** A plan, placed after FinalHTBSReady as an option, that answers whether a light approach reconciles the two
strategies: mount categories (agentic, data, computo) crossed with public, private/local and private/distant, which keeps
CaWaQS's hand-compiled branch lines but costs a MAJOR release; and pin only (a MerkleRoot, discovery following a `.gts`),
which FinalHTBSReady already expects.

**The owner's answers when it was planned (2026-12-09):** pile 2, rank 2-13, on no roadmap; the design is the Parent-scale
follow, frozen into a pin later; the rule applies by default with no opt-in key, and is released as MINOR because the 9.x
series is very transient.

Closed 2026-12-09: planned as ParentScaleBranch (HT-BETA, pile 2, rank 2-13): what the tree only reads under a nested Parent is named at that Parent scale, recorded by commit, frozen into a tag pin later.
