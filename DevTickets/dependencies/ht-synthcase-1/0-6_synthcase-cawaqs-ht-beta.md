# synthcase-cawaqs-ht-beta — ht-synthcase-1 mounts cawaqs on HT-BETA and builds it through cawaqs's own pixi environment, so that a host needs no compiler

*Created: 2026-12-18*

*From: adminSys, roadmap TowardsHTBS, step 0, stage 0a (GD on 2027-01-06). Owner, 2026-12-18, from
the short ticket `cawaqs-dependencies`, answered while adminSys's plan CawaqsToolchain was written.
For DEV1.*

*Repository: `gitlab.com:htas1/ht-synthcase-1`.*

## Why

ht-synthcase-1 mounts cawaqs on `C365`, which is cawaqs 3.65: it has no `pixi.toml` and was never
merged into the 4.x line. Test 10 built it with `./make_Cawaqs_fromCGS.sh gcc`, called directly
against the host's `/usr/bin/gcc` through a `-fpermissive` wrapper. MOLO1, administered by adminSys,
has no compiler: adminSys's GATE recipe does not apply its `build` role, and now never needs to.
cawaqs's `HT-BETA` line (4.4.x) declares its whole toolchain in its own `pixi.toml` (conda-forge
`gcc >=15`, `gfortran >=15`, `make`, `bison`, `flex`). HTBS already builds it that way.

## What is needed

1. **cawaqs on its current line** (owner, 2026-12-18: not `C365`, but the latest `4X`, and now
   `HT-BETA`). Mount `gitlab:cawaqs/cawaqs` on `HT-BETA`, with its own `.config/cawaqs.cgs` as the
   nested config instead of `cawaqs-C365.cgs`. `release freeze` pins the commit. HTBS pins the tag
   `cawaqs-4.4.3`: say whether the twin follows it.
2. **`pixi run make-cawaqs`** (the owner's name). One task runs cawaqs's own build in cawaqs's own
   environment, `pixi run -m COMPUTO/cawaqs build`, so that no toolchain is declared twice. A
   host then needs only git and pixi, and test 10's wrapper `tools/gcc` goes: cawaqs 4.4.1
   (ModernGcc) compiles with any gcc from 13 up, without flags. ht-synthcase-1 has no `pixi.toml`
   at its root today: where the task lives is DEV1's choice.
3. **What the State records.** The `[environment] tools` line of the `.cgs` builds nothing:
   cgitsync records the versions it finds on `PATH` where it runs. Check that the State names the
   compiler that built the binary, the pixi one. Until adminSys's D1, MOLO1 and HTB1 also carry the
   host's gcc 14 (the `build` role, CawaqsToolchain's safety net), which a State read outside the
   pixi environment would name instead.
4. **The binary depends on cawaqs's `.pixi`.** It finds `libgfortran` and `libgomp` through an
   RPATH into `COMPUTO/cawaqs/.pixi/envs/default/lib` (cawaqs README). That folder must stay, and
   be readable by the account that runs the twin: on HTB1, the twin's account called by ORX
   (`0-5`).
5. **What the move from 3.65 to 4.4 changes.** The `.COMM` and the inputs written for 3.65 may need
   porting. The `.bin` will no longer compare with tests 8 to 10 and with the Ubuntu original, so
   the grades need a new original (roadmap open point 6, htbs-poc-on-htb1 point 4). Say whether
   this lands before GD's rehearsal on 2027-01-05. If it does not, GD runs on `C365` with the host
   compilers that adminSys's `build` role leaves on MOLO1 and HTB1.
6. **Tell adminSys (DEV2)** when the twin builds through pixi on both MOLO1 and HTB1: adminSys's
   CawaqsToolchain D1 (the end of the safety net) waits for it.

## Waits for, and unblocks

Waits for nothing. Point 5's run on HTB1 follows G3, like `0-5`. Unblocks the end of the `build`
safety net on MOLO1 and HTB1, and a GD built the same way on both hosts.
