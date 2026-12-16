# group-members-same-run — a member list of a group made in the same run is planned as a change

*Created: 2026-12-16*

Found on the first root plan on MOLO1 (Molo1Takeover). The `members of devx-<account>` and
`members of usrx-<account>` lines show `~` although the groups are made by `+` lines of the same
plan: the query finds no group and reports a difference. Cosmetic: the apply order is right. Wanted:
the plan shows `+` (or a note) when the group does not exist yet, so the first plan of a host has no
false change. Touches `src/adminsys/resources/` (group members) and its test.
