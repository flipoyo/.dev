# ukey_atcgs_defects

*Created: 2026-12-01*

The owner, 2026-12-01, in their own words, two messages:

> Il faut ecrire un ticket pour atCGS dans DevTicket/Dependency/atCGS rename-uKey. Pour
> genkey, on ne fait plus référence à .cgs/.glyph/<uid>.glyph mais à ukey (simple replace.
> ukey stands for universal key)

> une note de 74/100 indique de nombreux defaut à corriger STP

Acted on the same day:

- genkey's file is `~/.cgs/.ukey/<uid>.ukey` and its variable `ATCGS_UKEYS`; the bytes,
  including the HKDF info `atCGS/glyph/v1`, are kept so every file still opens.
- [rename-uKey](../../Dependency/atCGS/rename-uKey.md) asks atCGS for the same rename;
  `Dependency/` is described in the DevTickets README.
- The defects of KeyGenPackage's quote: genkey now reads and writes every level atCGS does
  (it refused any file over 8 KB); files written by atCGS and by genkey 0.4.3 are committed
  test fixtures; a test reads the live process's argv and environment for the secret; the
  stolen-file question is answered in AdditionalSpecs §4 and TUTOS/02. What history cannot
  change (no orchestrator at the time, old commit messages), Windows (A1) and the short
  common-password list (A3) stay as they are, in audit.md.
