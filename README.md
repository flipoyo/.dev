# .dev

*Created: 2026-09-22*

## Abstract — read this first

How atCGS's work gets done: the before-committing checklist with this project's commands
([atcgs-dev.md](atcgs-dev.md)), how it numbers releases ([Versioning.md](Versioning.md), with
the script in `scripts/bump_version.py`), the spec-tree check (`scripts/check_spectree.py`), the contract check (`scripts/contract_check.py`), the owner-command check (`scripts/agentic.py`), and
the planning surface ([DevTickets/](DevTickets/README.md)).

This mount is the project's own, private and writable, on the branch `cgs_HT-BETA`. Each
document fills in a shared pattern of `.agent/.distant/` and opens with a `*Fills in:*` line
naming it; the shared one holds the rule.

```mermaid
graph LR
    R[".dev"] --> C["atcgs-dev.md<br/>checklist"]
    R --> V["Versioning.md<br/>+ scripts/bump_version.py"]
    R --> S["scripts/check_spectree.py<br/>contract_check.py · agentic.py"]
    R --> T["DevTickets/"]
```
