# htas-release-tag — HT-BETA announces HydrologicalTwinAlphaSeries-1.2.4 but no tag holds it

> **Dropped — 2026-12-09, owner's decision.**

*Created: 2026-12-09*

From HTBS's bootstrap check (2026-12-09), written for the Operating Space of HydrologicalTwinAlphaSeries (HTAS).

HTAS `HT-BETA` `75e2300` is titled `HydrologicalTwinAlphaSeries-1.2.4`, and its `pyproject.toml`/`pixi.toml` say 1.2.4. The remote's only
tag is `vCGS1`. HTBS wants to take HTAS as a pixi dependency pinned by tag, not as a moving private mount (HTBS short ticket
htbs-version-skew-and-pixi-rebalance). It needs `HydrologicalTwinAlphaSeries-1.2.4`, and the tag of each later release, pushed.
The gitlink to ComplexGitSync `99d6272` (8.14.2), already reported in htas-stray-gitlink, should go first.
