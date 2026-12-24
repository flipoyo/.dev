# ht-synthcase-1-cgs-local-variables — write the twin recipe in valid TOML with the local variable DATA, and correct its third data path

*Created: 2026-12-22*

From ComplexGitSync, ticket HT-BETA_1-1_DEV3_LocalVariables_DevPlanTicket (DEV3, roadmap TowardsHTBS).
For DEV1, who writes the twins recipes. cgitsync 9.7.0 reads `local_var` and `$DATA`; the file below cannot be read by any cgitsync.

What is asked of ht-synthcase-1, in `.config/ht-testcase-coupled-hydro.cgs`:
- `local_var = { DATA="../../data/twin/",  # if commented DATA="." }` is not valid TOML: TOML 1.0 refuses a comment and a trailing comma inside an inline table, so the file is refused before cgitsync reads it. Write `local_var = { DATA = "../../data/twin" }` on one line, and the comment on its own line.
- Its third data entry is `$DATA/twin/ht-synthcase-1/forcing`, and the two others are `$DATA/ht-synthcase-1/...`. With `DATA = "../../data/twin/"` that is `/data/twin/twin/...`. Write `$DATA/ht-synthcase-1/forcing`.
- A value is a path relative to the install's root, without `$`, never absolute. A `$DATA` may stand only as the first folder of a repository's `relative_path`.
- Only the dev recipe (`$TW-dev-$i.cgs`) declares `$DATA` entries; the public recipe (`$TW-$i.cgs`) declares none.
- The value of `DATA` is not in the recipe's concern: each install gives it with `cgitsync mount DATA=PATH`, `bootstrap ... DATA=PATH` or the environment value `CGSDATA`. Tutorial 9 of ComplexGitSync shows it.

*Moved 2026-12-24 from MetaDevSpace's own shortTickets to ht-synthcase-1's hosted pile, unchanged above. Checked that day: both errors are still in the recipe on `HT-BETA`. SynthcaseMolo1Cgs is dropped; SynthcaseCawaqsHtBeta still uses the recipe.*
