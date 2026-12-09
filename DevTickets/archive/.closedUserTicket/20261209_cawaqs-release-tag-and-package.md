# cawaqs-release-tag-and-package — HT-BETA announces cawaqs-4.4.1 untagged; a pixi build would replace 19 mounts

> **Dropped — 2026-12-09, owner's decision.**

*Created: 2026-12-09*

From HTBS's bootstrap check (2026-12-09), written for the Operating Space of cawaqs.

cawaqs `HT-BETA` `e72d460` is titled `cawaqs-4.4.1`, and its `pixi.toml` says 4.4.1. The remote's latest tag is `cawaqs-4.4.0`. HTBS needs
the 4.4.1 tag to pin cawaqs. The libraries hold `cawaqs_HT-BETA`, identical to their `main`, so that is fine.
Question for cawaqs: could it ship a pixi/conda build of the model, by tag? If so, HTBS would declare it in `pixi.toml` and stop
mounting cawaqs and its 18 libraries as read-only sources. If not, HTBS keeps one mount pinned by `tag`.
