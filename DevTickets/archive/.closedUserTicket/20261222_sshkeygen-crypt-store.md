# sshkeygen-crypt-store — sshKeyGen 1.1.0 writes a second sealed file beside the UniversalKey, and atCGS must not open or rewrite it

*Created: 2026-12-14*

For atCGS's record only: nothing in atCGS has to change for this to work, and nothing waits for it.

**What is new.** sshKeyGen 1.1.0 (ticket GitCryptKeys) keeps the git-crypt keys of the user's repositories in a file of its own,
`~/.cgs/.ukey/<UID>.crypt.ukey` (or `$ATCGS_UKEYS/<UID>.crypt.ukey`). Its bytes follow the UniversalKey's layout (magic `CGSG`,
version 1, 12-byte nonce, ChaCha20-Poly1305, the same five levels), but it is sealed under its own key,
`HKDF(IDSEED, "gk/crypt/v1")`, and its payload is a list of `{name, key}`, not of ssh keys.

**What atCGS needs to know.**

- It never opens this file: under the UniversalKey's key it fails the authentication, as it must. `adopt`, which tries every
  `*.ukey` of a folder and skips one that does not open, skips it. `reseal` rewrites only the UniversalKey, never this file.
- The compatibility contract C3 now says the HKDF purposes **include** `passphrase`, `ssh` and `crypt`, instead of listing two.
  atCGS never derives `crypt`. The release is a `MINOR` of sshKeyGen, so C1 to C6 are unchanged and no `MAJOR` of both is needed.
- If atCGS lists `*.ukey` files for some other purpose, it should expect a name ending in `.crypt.ukey` that is not a UniversalKey.

**Why it matters.** A change in atCGS that tried to read every `*.ukey` as ssh keys, or that deleted a file it could not open,
would erase the user's git-crypt keys.

**Which ticket of the sender needs it.** GitCryptKeys, in sshKeyGen. It does not wait for atCGS.

*Transferred 2026-12-22 to atCGS: `cgs_HT-BETA`, `DevTickets/shortTickets/sshkeygen-crypt-store.md` (`transfer ticket`, from MetaDevSpace).*
