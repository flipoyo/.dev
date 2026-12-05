# stray-gitlink-message — the refusal asks for a `.gitignore` line that is already there

*Created: 2026-12-04*

From the owner, in the session (2026-12-04), after `cgitsync commit --all` was refused on the 9.3.0 release: *"I don't
understand the hook and so on. i just want cgitsync and it doesn't work."* and *"write a shortTicket for the misleading
message"*.

**What happened.** `.cgitsync/.memory` had held `.self-history` as a gitlink since `c76178f` (2026-11-23), committed
before its `.gitignore` gained the line `.self-history` (8.10.0). CommitIntegrity's guard (9.3.0) rightly refused the
commit, but told the owner:

> `.memory's .gitignore lacks the line '/.self-history/'. Run 'git rm --cached .self-history' in .memory, then add
> '/.self-history/' to its .gitignore.`

The line was already there. Only `git -C .cgitsync/.memory rm --cached .self-history` was needed (done by hand on
2026-12-04). A message that asks for a change already made leaves a person unsure what is wrong.

**What to change.** `StrayRepositoryGuard._gitlink_message` (`tree/operations/stray_repository_guard.py`), for a repository
the `.cgs` declares, asks Git whether the path is already ignored (`git check-ignore --no-index -q`: without `--no-index` a
tracked path is never reported as ignored) and, when it is, says so: the path is ignored but was recorded before it was,
and the one command is `git rm --cached <path>` in that repository. Only when the line is really missing does the message
ask for it. The same holds for the `status` warning, which shares the wording. A test reproduces the memory case: a
declared nested repository, ignored, with its gitlink already committed.

**Also worth a look when this is planned:** whether `cgitsync` itself, when it installs or repairs a memory, should remove
such a stale gitlink of `.self-history` from `.memory`'s index, since the memory never meant to hold one.
