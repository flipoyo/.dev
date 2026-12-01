# UniversalKey — sshKeyGen's own store for keys on every machine, replacing the GLYPH

*Created: 2026-12-01*

*Branch: HT-BETA*

> **Dropped — 2026-12-01, owner's decision.** The owner chose a rename instead, done the same day with no ticket: GLYPH became UniversalKey in the code, the commands and the docs, keeping atCGS's byte layout and on-disk names, released as a major. The real replacement this plan describes is not wanted now.

## Abstract — read this first

**The one-line version.** The GLYPH belongs to FLiPOYO (owner, 2026-12-01). It leaves
sshKeyGen, and level 2 of genkey, a key for every machine, is rebuilt on **UniversalKey**,
a store sshKeyGen owns.

**What this document is.** A plan, not built. §1 what the GLYPH does in sshKeyGen today.
§2 what UniversalKey must do. §3 the decisions for the owner. §4 the work. §5 acceptance.

**Why it exists.** The owner's perimeter decision: a format FLiPOYO owns must not be
written, read or documented by sshKeyGen as if it were sshKeyGen's.

**Who it is for.** The owner, who answers §3, and the agent who implements it.

**What you need to do with it.** Answer §3 before M1. Pile 1, rank 2; GitIdentities M2 and
M4 wait for it.

```mermaid
graph LR
    G["GLYPH<br/>FLiPOYO's format"] -.->|"leaves sshKeyGen"| X["FLiPOYO / atCGS"]
    U["UniversalKey<br/>sshKeyGen's store<br/>YOU ARE HERE"] --> L2["genkey --universal,<br/>make-universal, load,<br/>export, list"]
    U --> GI["GitIdentities<br/>tokens (M2, M4)"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class U here;
```

---

## 1. The GLYPH in sshKeyGen today (0.4.3)

- `KeyGen.glyph_seal`, `glyph_open`, `glyph_add`, `glyph_keys`, `glyph_path`, `find`,
  `GlyphError`, `GLYPH_BYTES`, the `CGSG` layout and `~/.cgs/.glyph/<UID>.glyph`, the
  `ATCGS_GLYPHS` variable: about 50 lines of `keygen.py` mention it.
- The commands `--universal`, `make-universal`, `load`, `export`, `list` read or write it.
- About 50 test lines (S8's attacker tests among them), TUTOS 02 and 03, the README's level
  2, the security reminder hook, and AdditionalSpecs §3 (layout) and §4 (S1, S5, S7, S8).
- What it stands on: the IDSEED derivation (C1, C2) and `HKDF(IDSEED, "gk/…")` (C3), shared
  with atCGS.

## 2. What UniversalKey must do

The same promise to the user as level 2 today: one login and one master password give the
same keys on any machine, nothing on disk on a machine you do not own (S4), and the store
is a private file that holds up if stolen (S1, S5, S8). The command names already say
*universal* and can stay.

## 3. Decisions for the owner

- **D1 — What FLiPOYO owns.** Only the GLYPH file format, or also the identity derivation
  (IDSEED, C1, C2) and atCGS's contract? If the derivation is FLiPOYO's too, UniversalKey
  needs its own KDF and salt, and C1–C6 end for sshKeyGen (a break, with atCGS).
- **D2 — UniversalKey's format.** A new sshKeyGen format (own magic, own path such as
  `~/.config/sshKeyGen/universal/<UID>.key`, own version byte), or an existing standard
  (an OpenSSH key file with a derived passphrase per key, an `age` file)?
- **D3 — Existing GLYPHs.** Users, the owner first, have keys in GLYPH files. Proposed: one
  last release that reads a GLYPH once to move its keys into UniversalKey
  (`genkey make-universal --from-glyph`), then the GLYPH code is removed. Or: no
  migration in sshKeyGen, FLiPOYO's tool exports the keys.
- **D4 — Where FLiPOYO lives.** Which repository receives what leaves (the GLYPH code, its
  tests, the S8 attacker tests), so nothing is lost.
- **D5 — atCGS.** Whether atCGS will still use sshKeyGen (C4, C5) for keys, through
  UniversalKey, or keep the GLYPH through FLiPOYO only.

## 4. The work

| Milestone | Delivers | Needs |
|---|---|---|
| **M1 Store** | A `UniversalKey` class in `keygen.py` (or its own module if it needs one): seal, open, add, list; S1, S5, S8 tests on it | D1, D2 |
| **M2 Commands** | `--universal`, `make-universal`, `load`, `export`, `list` on UniversalKey; TUTOS 02 and 03, README level 2 | M1 |
| **M3 Migration** | What D3 decides | D3 |
| **M4 Removal** | Every GLYPH line, test and mention removed from sshKeyGen; AdditionalSpecs §3–§4, the digest, the hook and `.gitignore` rewritten; what leaves goes to D4's repository | M2, M3, D4 |

A file an older release wrote (a GLYPH) stops being read after M4: that is a break,
released as a `MINOR` while the version is `0.x`, with the CHANGELOG saying what to do.

## 5. Acceptance

- No `glyph`, `GLYPH`, `CGSG` or `ATCGS_GLYPHS` remains in `src/`, `tests/`, `TUTOS/`,
  `docs/` or the README, except a CHANGELOG line saying it left and where to.
- `genkey --universal` on one machine and `genkey load` on another give the same keys,
  with nothing on disk on the second (S4, tested).
- S1, S5, S6, S8, S9 each have a test on UniversalKey.
- A key the owner keeps in a GLYPH today ends in UniversalKey by D3's route, checked by
  its fingerprint.
- AdditionalSpecs, the digest and audit A4 say the same as the code.
