# memory-branch-drift — a push right after `memory branch` can see the memory as drifted

*Created: 2026-12-03*

*Raised by the orchestrator of PairGateOwnerBypass (cgitsync 9.1.0), not by the owner. Not decided; nothing is to be built until the owner says so.*

The branch-drift guard (`BranchDrift.guard`, called first by `commit`, `push`, `merge`, `tag` and `release freeze`) checks every
repository, `.memory` and `.self-history` included. `MemoryBranchGuard.settle` checks out the new memory branch after
`cgitsync memory branch` without writing a snapshot. A `push` right after it may then see the memory as drifted, and the refusal
would say the branch was changed outside cgitsync, which is wrong.

It was not reproduced: the probe fixture had no remote, so it is unproven. It is recoverable (`branch adopt --apply` works once the
memory branch is pushed). Two tests of `test_twin_memory_merge` switch the guard off at exactly this boundary.

Two ways out, for the owner to choose: `memory branch` rewrites the snapshot, or a test proves it already does.
