# .dev

*Created: 2026-12-01*

## Abstract — read this first

How sshKeyGen's work gets done: the before-committing checklist with this project's
commands ([sshKeyGen-dev.md](sshKeyGen-dev.md)), how it numbers releases
([Versioning.md](Versioning.md), with the script in `scripts/bump_version.py`), and the
planning surface ([DevTickets/](DevTickets/README.md)).

This mount is the project's own, private and writable, on the branch `sshKeyGen_HT-BETA`.
Each document fills in a shared pattern of `.agent/.distant/` and opens with a
`*Fills in:*` line naming it; the shared one holds the rule.

```mermaid
graph LR
    R[".dev"] --> C["sshKeyGen-dev.md<br/>checklist"]
    R --> V["Versioning.md<br/>+ scripts/bump_version.py"]
    R --> T["DevTickets/"]
```
