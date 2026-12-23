# final-cleanup-and-temp-gpg — finish the leftovers of the last releases: a cleanup patch, the erase of a leftover archive, and temporary GPG keys

*Created: 2026-12-23*

The owner's words, in the session of 2026-12-23, after the TempKeys release (2.5.0):

> oui ecris le ticket si necessaire pour finaliser

and, asked which leftovers go into the new ticket (each one a separate piece of work), the owner chose:

> Cleanup patch, D10: erase a leftover archive, Temporary GPG keys

**What is asked of sshKeyGen.** The leftovers the 2.4.0 and 2.5.0 releases listed:

- **A cleanup patch:** a typed flag on the git-crypt error in place of the string match that chooses the tmpfs fallback of the GPG unlock;
  a direct import of the wallet names in `__init__.py` in place of a `try/except ImportError`; one sentence in the specs and in
  `docs/secrets.md` that `identity` means an e-mail with its master password, never a git identity (the command `genkey identity list`
  keeps its name).
- **D10:** a flag on `genkey local-memory-clean-up` that erases a leftover archive file once the user says it is in the wallet.
- **Temporary GPG keys:** wave 2 of TempKeys (`archive/20261223_TempKeys_DevPlanTicket.md`, section 7): temporary GPG keys per name that end
  at a date.

**Not asked.** Anything with a wallet call, any vocabulary of another project, any step that waits for the owner by hand.

Planned on 2026-12-23 as `HT-BETA_1-1_FinalCleanup` (the cleanup patch and D10) and `HT-BETA_1-2_TempGpgKeys` (temporary GPG keys): see `openTickets/`.
