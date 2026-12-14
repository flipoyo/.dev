# inclusion-proof-for-verify — verify an Operating Space State by its inclusion proof

*Created: 2026-12-13*

*From: adminSys, roadmap TowardsHTBS, step 2 (2027): step 7 of atCGS's note Road to HTBS*

## What is needed

- atCGS will route `verified` through `InclusionProof` and `omniscience verify` before an HTBS
  State is published (atCGS's own request `htbs-on-atcgs`, point 3). On the ComplexGitSync side:
  `verify` answers from `OperatingSpace.inclusion_proof` (RFC 9162, already in `MerkleRoot`), so a
  node checks one State without the whole ledger.
- If this already works as atCGS needs it, close this request with the command that shows it.

## Why

The first HTBS release must be verifiable before it is cited. atCGS's note lists this as partial
verification on a node (its *Order of work*, step 4), which can run in parallel with the rest.

## Which adminSys ticket needs it, and whether it waits

The ORX ticket TowardsHtbsCheck waits for it, through atCGS. Nothing in adminSys's code waits for
it. It can start now.
