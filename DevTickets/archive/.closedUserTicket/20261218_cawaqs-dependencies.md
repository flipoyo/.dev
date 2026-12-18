adminSys didn't install cawaqs dependencies : gcc 13, gfortran 13, make, bison, flex.

It may be a flaw of cawaqs README.md that states that they are pixi dependencies. But the system needs to have them if used with a manual install or maybe the compilation is not handled by pixi itself so it relies on the host own tools. We may want to add pixi run make-cawaqs as a shell launched with conda dependencies

> **Closed — 2026-12-18** by `write DevPlanTicket`: the plan HT-BETA_1-7_DEV2_CawaqsToolchain (the rule, and the `build` role on MOLO1 as the safety net of GD), and the dependency tickets `0-6 synthcase-cawaqs-ht-beta` (ht-synthcase-1) and `0-7 cawaqs-readme-toolchain` (cawaqs).
