# verify-before-publishing — HTBS States verified through atCGS, and a pinned gate release

*Created: 2026-12-13*

*From: adminSys, roadmap TowardsHTBS (step 7 of the note Road to HTBS)*

## What is needed

- Before any HTBS State is published or cited, route `verified` through ComplexGitSync's
  `InclusionProof` and `omniscience verify`.
- Tag atCGS releases with a release root, so that the gate HTBS mounts is pinned.
- **Done when** `omniscience verify` on an HTBS State answers through atCGS, and HTBS mounts a
  tagged atCGS release.

## Why

It is step 7 of atCGS's own note Road to HTBS, and the last step before the first HTBS release
the goal TowardsHTBS aims at. The ComplexGitSync side is asked of ComplexGitSync separately
(`inclusion-proof-for-verify`).

## Which adminSys ticket needs it, and whether it waits

The ORX ticket TowardsHtbsCheck waits for it. Run it after ht-synthcase-1 is resimulated bit for
bit on the GATE (step 6).
