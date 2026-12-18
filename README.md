# .dev — taki2026-essd

*Created: 2026-12-18*

How the work on the paper *Hydrological pathways* gets done (branch
`anonymous-2` of this repository, the alias of an anonymous project):

- [DevTickets/](DevTickets/README.md): the planning surface, private.
- `scripts/agentic.py`: `python3 -I .agent/.local/.dev/scripts/agentic.py` lists the owner commands,
  and `--check` compares them with the orders in CLAUDE.md.
- `config/taki2026-essd.cgs`: the Operating Space, and `config/exclude`, the
  block for the root's `.git/info/exclude`. Both live here, never in the
  paper (PaperSpec R3).

The rules are in `.agent/.local/.localSpec/PaperSpec.md`.
