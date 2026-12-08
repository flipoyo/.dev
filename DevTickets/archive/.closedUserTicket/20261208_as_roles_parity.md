# as_roles_parity — what AsPackage left undone, to make `asys` replace `bin/sys base`

*Created: 2026-12-08*

*Written by the orchestrator at gate B of AsPackage (0.3.0), from what the work could not
do. It is a request for the owner to confirm, not the owner's own words.*

## Abstract — read this first

**What this document is.** The list of what AsPackage delivered only on fake machines, or
not at all, and what has to be done before a `bin/sys` command can be retired (D2).

**Why it exists.** AsPackage 0.3.0 has the roles `base`, `build`, `ssh-harden`, `gate` and
`twin-host`, tested on fakes. Parity with `bin/sys base` is not proven on any family, no
container ever ran, and the root-owned `/opt/adminSys` path has never run as root.

**What you will find.** Six work items and four checks, then the order.

**Who it is for.** The owner, who decides whether to open a planning ticket; the agent that
then writes it.

**What you need to do with it.** Say `write DevPlanTicket as_roles_parity` (or change the
list). Nothing here is started.

```mermaid
graph TD
    R["resources: system upgrade,<br/>index refresh, extra repositories"] --> P["Base reaches parity<br/>with sys base"]
    F["file resource:<br/>intrusion-guard jail"] --> P
    M["tolerate a missing package"] --> P
    H["harness installs adminsys<br/>in the container"] --> V["parity test runs on<br/>AlmaLinux and Debian"]
    P --> V
    V --> D["retire sys base<br/>(D2)"]
    O["verify .omniscience layout"] --> T["AuthorizedKey from the ledger"]
    X["run /opt/adminSys as real root"] --> D
    N["clean old config names<br/>in the private specs"]
```

---

## Work

1. **Resources for the system upgrade, the package index refresh and the extra
   repositories.** `OsFamily` already has `upgrade_cmd`, `pkg_refresh_cmd` and
   `extra_repos_cmds`; each resource wraps one, with a `check` that does not need to run it.
   `Base` lists them first, as `common/base.sh` does (`os_upgrade`, `os_extra_repos`).
2. **A file resource** (path, content, mode, owner) for the intrusion-guard jail file
   (`write_fail2ban_jail` of `lib/common.sh`); `Base` then writes it before the service.
3. **Tolerate a missing package**: `bin/sys base` reports a package absent from a release
   and goes on; the role fails the apply. Add `Package(..., optional=True)` or an
   equivalent, and report the skipped ones.
4. **Install the `adminsys` package inside the container** (`tests/containers/harness.py`,
   `run_asys`), so `tests/parity/test_parity_base.py` can run, then run it on a fresh
   AlmaLinux 10 and a fresh Debian 12 container.
5. **`--undo` and the confirmation of `ssh-harden`**, if parity with `sys ssh-harden` is
   wanted: a resource that removes a drop-in, and a decision on whether the plan is the
   confirmation.
6. **Retire the `bin/sys` commands whose role has parity** (D2), one at a time, with
   `README.md`, `CLASSIFICATION.md` and `docs/` updated in the same change.

## Checks that need a machine

- **The root-owned path.** `/opt/adminSys` installed as root from `.config/asys.cgs`, then
  `sudo bin/sys apply` run as real root: does `pixi install -e py` as root leave a tree the
  check of `bin/sys` accepts; does a second run change nothing?
- **The `.omniscience` layout.** `read_public_keys` assumes identity = first folder under
  the ledger root, or the file stem; confirm it against the real ledger (atCGS,
  sshKeyGen). A mismatch becomes a ticket in `dependencies/` for that Operating Space.
- **Debian on a live machine**, which has only run on fakes.
- **A real second `apply`** changes nothing, on both families.

## Housekeeping

- The old names `as.cgs` and `as-dev-beta.cgs` still stand in the private specs
  (`CLAUDE.md`, `AgenticManifest.md`, `as-dev.md`, `audit.md`, `DevTickets/README.md`) and
  in the old entries of `CHANGELOG.md` (history, left as written). The public README and
  TUTOS name the new files.
- `audit.md` has no entry yet for the findings of AsPackage that remain open.

---

Closed 2026-12-08: carried into the plan `AsPackageFinal` (open ticket), which owns each item of this request.
