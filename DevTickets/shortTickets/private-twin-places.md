# private-twin-places — public and private twins: where a private twin keeps its key material and its declaration

*Created: 2026-12-16*

Owner, 2026-12-16, answering D1 and D7 of Molo1Takeover. The idea of a private and a public host or
twin is not introduced yet; step 1 works on public twins only.
- D1: the declaration of a public twin's host lives in the git-crypt repository mounted at
  `secrets/` (encrypted for security anyway). A private twin's declaration would live in a private
  declarations repository, mounted by the install.
- D7: `/home/<account>/.cgs/.ukey` is `0700` for public twins, as genkey sets it. A private twin's
  key material would sit under `/home/<account>/.cgs/.private`, `0700`. Is that wise? Needs specs:
  what makes a twin private, who may declare it, and how genkey finds the place.
