# cawaqs-readme-toolchain — the README at cawaqs-4.4.3 names the conda-forge gcc 13 and version 4.4.2, which pixi.toml no longer says

*Created: 2026-12-18*

*From: adminSys, roadmap TowardsHTBS, step 0. Owner, 2026-12-18, from the short ticket
`cawaqs-dependencies`, found while adminSys's plan CawaqsToolchain was written. For DEV2, held by
the owner (toolchain work, owner, 2026-12-18).*

*Repository: `gitlab.com:cawaqs/cawaqs`, line `HT-BETA` (and `4X`).*

## Why

adminSys checked whether cawaqs's README was wrong to say that its build toolchain comes from pixi.
It is not wrong: `pixi.toml` declares it, and `pixi run install` and `pixi run build` use it. Two of
its details are out of date, and a reader on a host without compilers relies on exactly that
paragraph.

## What is needed

1. **The toolchain versions.** *CGSInstall* says conda-forge `gcc` 13 and `gfortran` 13. Since
   4.4.1 (ModernGcc), `pixi.toml` declares `gcc >=15` and `gfortran >=15`. Write what `pixi.toml`
   says, or name `pixi.toml` as the reference and write no number.
2. **The version.** At `cawaqs-4.4.3` the README says the SemVer in `pixi.toml` is `4.4.2`. Make
   the bump rewrite that copy, or drop the number.
3. **The pixi path from a parent tree.** HTBS and ht-synthcase-1 mount cawaqs and build it with
   `pixi run -m <path to cawaqs> build`. Say once that this path also needs no system compiler, and
   that `./install.sh` or `make_Cawaqs_fromCGS.sh` called directly uses the host's.

## Waits for, and unblocks

Waits for nothing. Nothing on adminSys's road waits for it.

*Transferred 2026-12-20 to cawaqs: `cawaqs_HT-BETA`, `DevTickets/shortTickets/cawaqs-readme-toolchain.md` (`transfer ticket`, from MetaDevSpace).*
