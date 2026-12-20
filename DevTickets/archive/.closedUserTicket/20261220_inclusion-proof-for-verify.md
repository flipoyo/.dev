# inclusion-proof-for-verify — verify an Operating Space State by its inclusion proof

*Created: 2026-12-13*

*From: adminSys, roadmap TowardsHTBS, step 2 (2027): step 7 of atCGS's note Road to HTBS*

## What is needed

**1. Verify by inclusion proof.**

- atCGS will route `verified` through `InclusionProof` and `omniscience verify` before an HTBS
  State is published (atCGS's own request `htbs-on-atcgs`, point 3). On the ComplexGitSync side:
  `verify` answers from `OperatingSpace.inclusion_proof` (RFC 9162, already in `MerkleRoot`), so a
  node checks one State without the whole ledger.
- If this already works as atCGS needs it, close this request with the command that shows it.

**2. The identity profile of an install (added 2026-12-16).** Owner, 2026-12-16: strengthen the separation of pro and perso across the infrastructure. Once
atCGS defines where an Operating Space declares the profiles it admits (`pro`, `perso`, both, or
customised; atCGS's request `htbs-on-atcgs`, point 4), cgitsync uses only keys of an admitted
profile for git access at `bootstrap`, `pull` and `push`, refuses another with a message that names
the profile, and `status` shows it. The word *profile* already names `profile=dev` in `status`,
so the name is `identity_profile` (owner, 2026-12-16). *Done when* an install that
admits `pro` only refuses to push with a `perso` key.

## Why

The first HTBS release must be verifiable before it is cited. atCGS's note lists this as partial
verification on a node (its *Order of work*, step 4), which can run in parallel with the rest.

## Which adminSys ticket needs it, and whether it waits

- Point 2 follows atCGS's point 4 and is read by adminSys's short ticket `identity-profiles`.

The ORX ticket TowardsHtbsCheck waits for it, through atCGS. Nothing in adminSys's code waits for
it. It can start now.

*Transferred 2026-12-20 to ComplexGitSync: `ComplexGitSync_HT-BETA`, `DevTickets/shortTickets/inclusion-proof-for-verify.md` (`transfer ticket`, from MetaDevSpace).*
