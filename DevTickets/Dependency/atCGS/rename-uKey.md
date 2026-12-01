# rename-uKey — atCGS renames its key store to ukey, as genkey 1.0.0 did

*Created: 2026-12-01*

*For: atCGS (`flipoyo/atCGS`), from sshKeyGen*

## Abstract — read this first

**The one-line version.** genkey 1.0.0 calls the sealed file of a user's ssh keys a
**UniversalKey (ukey)**, keeps it at `~/.cgs/.ukey/<uid>.ukey` and lets `ATCGS_UKEYS` move
it. atCGS still uses `~/.cgs/.glyph/<uid>.glyph` and `ATCGS_GLYPHS`, so the two tools no
longer find each other's file. atCGS must make the same rename, keeping the bytes.

**What this document is.** A request from sshKeyGen to atCGS: what changed in genkey, what
atCGS must change, what must not change, and the decisions that are atCGS's owner's. It is
written to be copied into atCGS's own tickets (`local/.dev/.ticket/`) and planned there.

**Why it exists.** The owner decided on 2026-12-01 that the name GLYPH belongs to FLiPOYO and
must leave sshKeyGen, replaced by ukey. genkey and atCGS share one identity and one key
file (sshKeyGen's AdditionalSpecs §3, C1–C6): a rename on one side only breaks the sharing.

**Who it is for.** atCGS's owner and the agent who plans it in atCGS.

**What you need to do with it.** Answer §4, then do §3 in one atCGS release.

```mermaid
graph LR
    G["genkey 1.0.0<br/>~/.cgs/.ukey/&lt;uid&gt;.ukey<br/>ATCGS_UKEYS"] -->|"same bytes,<br/>different place"| X["no longer shared"]
    A["atCGS 1.13.2-alpha<br/>~/.cgs/.glyph/&lt;uid&gt;.glyph<br/>ATCGS_GLYPHS"] --> X
    A -->|"this ticket<br/>YOU ARE HERE"| A2["atCGS, renamed<br/>~/.cgs/.ukey/&lt;uid&gt;.ukey"]
    A2 -->|shared again| G

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class A2 here;
```

---

## 1. What genkey 1.0.0 changed (2026-12-01)

| Before (genkey 0.4.3, atCGS today) | genkey 1.0.0 |
|---|---|
| `~/.cgs/.glyph/<uid>.glyph` | `~/.cgs/.ukey/<uid>.ukey` |
| `ATCGS_GLYPHS` | `ATCGS_UKEYS` |
| `<file>.glyph.bak` (genkey's backup) | `<file>.ukey.bak` |
| GLYPH, `GlyphError`, `glyph_*` | UniversalKey, `UniversalKeyError`, `universal_*` |

genkey no longer looks in `~/.cgs/.glyph/`. Its CHANGELOG tells the user to move the file once:
`mkdir -p ~/.cgs/.ukey && mv ~/.cgs/.glyph/<uid>.glyph ~/.cgs/.ukey/<uid>.ukey`.

genkey 1.0.0 also opens and writes every level atCGS does (0 to 4, the length names the
level, a file grows and never shrinks), and its tests open files written by atCGS
1.13.2-alpha at levels 0 and 1 (`tests/fixtures/` in sshKeyGen).

## 2. What must not change

These are bytes inside every file and every identity. Changing one makes every existing file
unreadable; a new value would be a new version, with the old one still read.

- `GLYPH_INFO = b"atCGS/glyph/v1"`, the HKDF info of the sealing key (`atcgs/identity.py`).
  genkey keeps it as `UNIVERSAL_KEY_INFO`, same value.
- The magic `CGSG`, the version byte 1, the 12-byte nonce, the 16-byte tag, the level sizes
  (`atcgs/glyph.py`).
- The identity derivation: salt `atCGS/id/v1/<profile>/<login>`, Argon2id costs, NFC
  (C1, C2), and `tests/vectors.toml`'s vectors (C6).

## 3. What atCGS changes

| Where (atCGS 1.13.2-alpha) | Change |
|---|---|
| `atcgs/commands.py` (`GLYPHS_ENV`, the default path) | `ATCGS_UKEYS`, `~/.cgs/.ukey/<uid>.ukey` |
| `atcgs/glyphgen.py` (`*.glyph` glob), `atcgs/credential.py`, `atcgs/ownerinit.py`, `atcgs/onboard.py`, `atcgs/session.py` | the `.ukey` suffix and place, and the user-facing word |
| `tests/` (`ATCGS_GLYPHS` in five test files), `scripts/identity_demo.py`, `scripts/local_remote.py` | `ATCGS_UKEYS`, `.ukey` |
| `TUTOS/`, `README.md` | the path and the word |
| A migration | The first atCGS command that needs the file and finds only `~/.cgs/.glyph/<uid>.glyph` says so and prints the `mv` above, or moves it, per §4 D3 |
| A cross-test | A file sealed by genkey 1.0.0 (sshKeyGen's `tests/fixtures/`, made with the `test` profile and the public vector of `tests/vectors.toml`) opens in atCGS, as atCGS's files open in genkey |

## 4. Decisions for atCGS's owner

- **D1 — How far the rename goes in atCGS.** In atCGS the GLYPH is also a picture
  (`to_pbm`, `glyphgen`, the 256-pixel side) and a contract envelope (`spec/contracts.toml`,
  `[glyph]`). Only the key store becomes ukey, or every GLYPH, the picture included? If the
  picture is FLiPOYO's, it may stay GLYPH there.
- **D2 — The Python names** (`atcgs.glyph`, `GlyphError`, `seal`, `open_glyph`): renamed to
  match genkey's (`UniversalKeyError`, `universal_*`), or kept, with only the file and the
  variable renamed.
- **D3 — Existing files.** atCGS moves `~/.cgs/.glyph/<uid>.glyph` itself, or only says how.
- **D4 — Version.** The place and the variable change for every user: a major of atCGS, or a
  minor while it is in alpha, by atCGS's own Versioning.

## 5. Acceptance

- With atCGS renamed, `genkey --universal` on one machine and an atCGS session on the same
  machine use the same `~/.cgs/.ukey/<uid>.ukey`, with no copy and no setting.
- `ATCGS_UKEYS` moves the folder for both tools.
- The cross-test of §3 passes in atCGS; genkey's fixture tests still pass in sshKeyGen.
- Nothing of §2 changed: atCGS's own `tests/vectors.toml` and C6 still pass.
