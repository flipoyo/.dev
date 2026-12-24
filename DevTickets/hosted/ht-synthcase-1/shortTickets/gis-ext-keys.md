# gis-ext-keys — add the `ext*` keys to the geometry config of testcase-coupled-data-gis, then drop config_geometries_htas.json

*Created: 2026-12-24*

For DEV1. It is point 3 of [SynthcasePocOnHtb1](../archive/20261224_SynthcasePocOnHtb1_DevPlanTicket.md), dropped on 2026-12-24, whose lane LG and decision P3 hold the detail.

1. The owners of `testcase-coupled-data-gis` agree first: they use it in the CI of CaWaQS.
2. A new branch there adds the `ext*` keys to the geometry config, for its owners to merge.
3. Once merged, the twin drops `.config/config_geometries_htas.json`.

If the owners refuse, the file stays and this ticket is closed. M1 and GD do not wait for it.
