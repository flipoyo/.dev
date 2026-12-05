# merkleroot-pin — pin a dependency by the MerkleRoot of a `.gts` State, not by a tag

*Created: 2026-12-04*

From the owner, in the session (2026-12-04, answering TagPin's TD4 and TD5): *"tag is accepted now, we will add the
MerkleRoot later, which is a clear snapshot of a gts"*, *"tag now, MerkleRoot project and repo by repo later, a clear
gts"*, and *"It will be a way to avoid tags"*.

**The request.** A `.cgs` pins a dependency by the MerkleRoot of a `.gts` State instead of a tag, at two levels: a whole
project (HTBS pins `cawaqs` and every repository `cawaqs.cgs` declares by one State hash), and repository by repository
(one entry pinned by its own leaf). The State is a clear snapshot: it names each repository's commit, so no tag has to
exist in the dependency, nobody has to create or push one, and no branch is derived for it.

**What exists to start from.** `release load <State hash>` already loads a State by its hash, detached, and only when its
content still hashes to that name; `initialise` refuses a `.gts` and names `release load <State hash>`. Every hash is
`MerkleRoot`'s (`merkle/merkle_root.py`). TagPin (`HT-BETA_1-4`) pins by tag for now, and its T6 records a pinned
dependency in the `.gts` by tag and commit, with no branch: a State-hash pin would record it the same way, by commit.

**Open, for the owner when this becomes a plan:** how a `.cgs` entry names the hash, where the pinned State is read from
(the dependency's own memory, or a `.gts` file in the tree), whether the tag pin stays once this exists, and the release
level, since it changes what a `.cgs` may say.

Closed 2026-12-05: corrected by and folded into [MerkleRelease](../../openTickets/HT-BETA_1-4_DEV2_MerkleRelease_DevPlanTicket.md) §3.2: a pin keeps its tag name and is checked against the release root its tag carries, not a State hash (owner, 2026-12-05).
