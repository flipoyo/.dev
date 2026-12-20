# cawaqs-mount — mount cawaqs in MetaDevSpace as a member, like the other projects

*Created: 2026-12-20*

The owner's words, answering D2 of the plan XosCommit, 2026-12-20:

> cawaqs must be first mounted in MetaDevSpace as the other project

Until then `pixi run xos commit cawaqs` is refused: cawaqs has no clone in the tree, no `pixi.toml` to
read a version from, and no entry among the members of `.config/protoTw.cgs`.
