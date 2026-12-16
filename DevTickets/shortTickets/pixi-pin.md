# pixi-pin — the pixi resource must pin its version or accept an existing binary

*Created: 2026-12-16*

Found on the first root plan on MOLO1 (Molo1Takeover). A pinned `/usr/local/bin/pixi` 0.65.0 exists,
but the `pixi` resource of `base` is planned as `+` because `/etc/profile.d/pixi.sh` is absent. An
apply would install the latest pixi and replace the pinned binary.

Wanted: the resource takes a version (a setting of the declaration or of `packages.ini`), or counts
an existing executable at the path as present when its version matches. Decide which, then change
`src/adminsys/` and its test. Until then, on a host with a pinned pixi, read the `+` line of pixi
in the plan and do not apply it blindly.
