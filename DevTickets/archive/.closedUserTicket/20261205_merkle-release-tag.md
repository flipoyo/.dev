# merkle-release-tag — a release is tagged by the project's MerkleRoot, seeded by its name

*Created: 2026-12-05*

From the owner, in the session (2026-12-05), after TagPin (9.4.0): *"write DevPlanTicket as an update of 9.4.0 the tag
for a release freeze is compose of a MerkleRoot of the project seeded by it own name as a Merkle seed and calculated
from the MerkleRoot of each gitRepo. This is the main spec of a gts and the cryptocraphic backbone of cgitsync. Add it
has a coor spec and correct the current Ticket from this main spec"*, and: *"Is Merkle Root as a backbone a core spec of
cgitsync ?"*

**The request.** The tag `release freeze` writes is computed, not chosen: a MerkleRoot of the project, seeded by the
project's own name, over the MerkleRoot of each Git repository. It is the main spec of a `.gts` and the cryptographic
backbone of `cgitsync`, written as a core spec. The current ticket on pins, `merkleroot-pin`, is corrected from it.

Closed 2026-12-05: planned as [MerkleRelease](../../openTickets/HT-BETA_1-4_DEV2_MerkleRelease_DevPlanTicket.md): the tag keeps `<project>-M.m.p` and links it to a release root seeded by the project name over each repository commit; the core spec becomes `.localSpec/MerkleCore.md` (owner).
