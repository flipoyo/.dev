# local-gate-repository — a `.cgs` must be able to name a bare repository that sits on a GATE, reached by ssh alias

*Created: 2026-12-24*

*From: adminSys (GateServe, D7: the owner's answer is to ask ComplexGitSync first). For ComplexGitSync.*

## What is needed

`htbs tw-connect NAME` writes a `.cgs` on the person's machine and runs `cgitsync bootstrap` on it. One of its
repositories is the writable part of the twin, held on the GATE:

```toml
{ repository = "MOLO1:htbs-20261223101500/ht-synthcase", relative_path = ".local",
  fallback_branch = "main", private = true, writable = true }
```

`MOLO1` is a `Host` alias of `~/.ssh/config`, not a forge, and the path is a bare repository under the
GATE's HTBS space. The spelling is HTBS's (its `docs/tw-connect.md` §5 and §7).

1. Can cgitsync 9.7.0 clone, pull and push such an entry? If it can, say how and since which release.
2. If it cannot: let `provider:path` with a provider that is an ssh alias resolve to `alias:path`, or give
   the spelling that does. adminSys sends this string and HTBS checks it, so a new spelling is told to both.
3. Say what the bare repository on the GATE must be for it: its place relative to the login's home, or an
   absolute path, since `/var/.cgs` is the owner's place for it.

## Why

GateServe cannot be finished, and no person can be served, before `cgitsync bootstrap` accepts this entry.

## Seen on 2026-12-24 (cgitsync 9.6.0, local stand-in remotes; 9.7.0 not tried)

4. `MOLO1:...` is refused: the provider must be `codeberg`, `custom`, `github` or `gitlab`. Is `custom` the
   intended spelling, and how is it written?
5. A private repository the person cannot read makes the whole `bootstrap` exit 1, the tree half made. A
   person served with less access (a USRX has none to `.local`) needs that entry skipped with a warning, or
   another way to say it is optional.
