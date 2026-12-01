# .dev

*Created: 2026-12-01*

How adminSys's work gets done: the before-committing checklist with this
project's commands (`as-dev.md`), how it numbers and releases
(`Versioning.md`, with the release script in `scripts/bump_version.sh`), and
the planning surface (`DevTickets/`, with its own `README.md`).

This branch, `adminSys_HT-BETA`, was seeded from ComplexGitSync's
(`ComplexGitSync_CGS-ALPHA`) on 2026-12-01 and adapted: ComplexGitSync's
tickets, its checklist (`cgitsync-dev.md`) and its Python release script stay
on that branch.

This project's own, private and writable (`private = true, writable =
true`), unlike `dev-sync` (`DevSpec`), which is shared, read-only, and the
same for every project. Each document here fills in a shared pattern and
opens with a `*Fills in:*` line naming it; the shared one holds the rule.
