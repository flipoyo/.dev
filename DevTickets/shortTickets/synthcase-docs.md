# synthcase-docs — document ht-synthcase-1 on MOLO1 as adminSys's worked example of a real twin

*Created: 2026-12-18*

Owner, 2026-12-18, answering *Ex-lane C1* of Molo1FirstDemo (MetaDevSpace): the adminSys half of
the short ticket synthcase-readiness, closed the same day by D6, becomes a short ticket of its own.
For DEV2. It is not part of `split-twin-hosts`.

It is the former lane C1 of Molo1Takeover. It starts once DEV1's `1-1 synthcase-molo1-cgs` has
installed ht-synthcase-1 on MOLO1 as the twin's account. What it holds:
- the worked example of ht-synthcase-1 on MOLO1 in `docs/06-data-on-a-host.md`;
- `TUTOS/Install-a-GATE.md` *Step 6. The TWINs* checked on a real twin;
- Molo1Takeover's acceptance row 9: the twin's `.cgs` puts each mount where AdditionalSpecs §8.13.2
  says, the release restored byte for byte, nothing in a person's home but
  `/home/<login>/twin/<account>`, and a fresh `asys plan` after the install still ends
  `0 to add, 0 to change`;
- `genkey where` run as the twin's account, finding `/home/<account>/.cgs/.ukey`.
