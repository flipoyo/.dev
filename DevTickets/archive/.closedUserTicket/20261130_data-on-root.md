A repository can declare `data = { backend = "dvc" }`, and the State records it, but not when that repository is the root. There, `data` is accepted and then dropped without an error.

Seen on `gitlab:htas1/ht-synthcase-1` (branch `twin-launch`), which keeps its results under DVC in its root. Its `.cgs` declares `data` on `relative_path = "."`, but its four States of 2026-11-25 (8.14.2) declare `integrity_schema = 1` and hold no `data`. The same happens on 8.16.2, in memory: with `data` on the root only, the root's entry has none and the schema is 1. With `data` on a child only, it is kept and the schema is 2.

The cause: the root's entry is filled in by `_apply_repo_identity` (`tree/git_tree.py`), which does not copy `data`. The data tests that were looked at only declare it on children.

Asked:
- Keep the root's `data`, and test it from `.cgs` to State and back with the `.cgs` deleted, on the root as well as on a child.
- The same function reads the root entry of a nested `.cgs` (`tree/discovery.py`). Decide what happens when the parent and the nested `.cgs` declare different `data` for one repository. Suggested: refuse, and name both files. Decide as well what happens when only one of them declares it, so that neither declaration is dropped silently.
- States already written stay valid and keep their names. A Git-only tree is unchanged byte for byte.

Needed before step A2 of DvcBackend: otherwise the DVC work in DvcBackend and DataRoundTrip skips this twin's data. The data itself is safe, since Git and DVC still track it and the States pin the root's commit. Restoring one of those old States still needs `dvc pull` by hand.

Found by DEV1 on 2026-11-30. For ORX to place on the HTBS roadmap.
