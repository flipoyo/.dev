# drop-three-plans — drop SynthcaseMolo1Cgs, SynthcasePocOnHtb1 and SynthcaseSplitTwin; keep SynthcaseCawaqsHtBeta and the gis keys

*Created: 2026-12-24*

*From: adminSys, roadmap TowardsHTBS, the owner's decision of 2026-12-24. For DEV1, in MetaDevSpace's hosted ht-synthcase-1.*

## What is asked

Archive three plans with the banner `> **Dropped — 2026-12-24, owner's decision.**`. Nothing is deleted.

| Plan | Why it is dropped |
|---|---|
| `HT-BETA_1-1_DEV1_SynthcaseMolo1Cgs` | A GATE now delivers the twin, from the repository `ht-synthcase`. No recipe is written per host |
| `HT-BETA_1-2_DEV1_SynthcasePocOnHtb1` | GD is HTB1 serving `htbs tw-connect synthcase`. Its point 5 is done (test 11) |
| `HT-BETA_1-3_DEV1_SynthcaseSplitTwin` | A twin across two hosts is not on the road any more |

**Two things are kept:**
- the `ext*` keys of `testcase-coupled-data-gis` (SynthcasePocOnHtb1, point 3) become a short ticket;
- `HT-BETA_1-4_DEV2_SynthcaseCawaqsHtBeta` stays, for M2. It no longer feeds SynthcaseSplitTwin: HTBS's `htbs-poc-on-htb1` waits for it. Which repository gets the change, `ht-synthcase-1` or `ht-synthcase`, is point 30 of the roadmap.

## Why

HTBS 0.7.0 is the twin API on the client side: a person types `htbs tw-connect NAME`, and the GATE does the rest. The three plans deployed the twin by hand, host by host.

Nothing already done in the repository ht-synthcase-1 is undone: its tests 8 to 12 and release T10 stay, and `ht-synthcase` was made from it.

*Done 2026-12-24: the three plans archived with their deep copies, gis-ext-keys written, SynthcaseCawaqsHtBeta annotated.*

*Correction 2026-12-24: the last line above says `ht-synthcase` was made from ht-synthcase-1. That is TwConnect's plan (lane L0), not verified: the tips of its two branches are not commits of ht-synthcase-1.*
