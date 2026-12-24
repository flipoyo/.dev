# htbs-tw-connect-gate — what `pixi run htbs tw-connect NAME` needs from asys on a GATE

*Created: 2026-12-23*

*From HydrologicalTwinBetaSeries, ticket TwConnect (§2.4), wave 0. For adminSys, by `transfer ticket`.*

## Abstract — read this first

**What this document is.** The request HTBS sends to adminSys: what asys must do on a GATE so that
the local client `htbs tw-connect NAME` is served.

**Why it exists.** `tw-connect` is understood by asys (owner, 2026-12-23): asys consumes NAME and
serves TWX. HTBS only sends `tw-connect NAME` over ssh and reads the answer. It never runs asys.

**Who it is for.** adminSys's planner, who turns it into a plan (HostEntry, AccessProfiles).

**What you need to do with it.** Plan each item below, and freeze the answer I2 so HTBS can drop its
fake.

```mermaid
sequenceDiagram
    participant X as htbs (X)
    participant U as as-usrx
    participant O as as-orx
    X->>U: ssh GATE tw-connect NAME
    U->>O: asys tw-connect NAME, whereis NAME
    O->>O: cgitsync records ht-NAME-i.gts, release freeze i, i++
    O-->>U: delivers /home/TWX
    U-->>X: I2, one TOML document
```

---

## The requests

1. **The forced command.** as-usrx's `authorized_keys` runs `asys tw-connect` for a registered key.
   It reads `SSH_ORIGINAL_COMMAND`, accepts only `tw-connect NAME` with NAME matching
   `^[a-z][a-z0-9]*$`, and refuses everything else.
2. **`whereis NAME`.** asys asks as-orx where the twin lives: `/var/.cgs/htbs-TS/TW`, with
   `TW = PREFIX-NAME` (`ht-synthcase`).
3. **The place** `/var/.cgs/htbs-TS/TW`, made once at the install of the pipeline on the host. TS is
   `htbs-YYYYMMDDhhmmss`.
4. **STATE and its counter.** STATE is `$PREFIX-$NAME-$i.gts` (`ht-synthcase-1.gts`): the GitTree State
   of the twin, identified by its Merkle root. `i` counts every `.gts` emitted, whatever the branch,
   and only grows: `cgitsync release freeze` of `i`, then `i++`. as-orx keeps the counter and writes
   STATE in `.cgitsync/.memory`. The release tag of that freeze is the pipeline record's `state`, so
   it leads to the GitTree State.
5. **The deliveries.** TWX (`NAME-i`) to as-usrx, on `/home/TWX`. as-devx and `/data/TWX` are a later
   wave (TwConnect D7).
6. **Registration by public key**, for HostEntry's `asys register`. With no registered key, the
   GATE refuses, and htbs prints the registration request (HostEntry I1, `kind = "tw-connect"`).
7. **The answer I2**: one TOML document on stdout (TwConnect D3), with the keys `tw`, `twx`, `i`,
   `branch`, `pipeline`, `local`, `cgs`, `home`, `host_ts`, `state` (the STATE file name),
   `merkle_root` (64 hex) and `gts`, the STATE's text in a multi-line string, so one ssh call carries
   it. htbs checks with ComplexGitSync's `GtsDocument` that every stored hash recomputes and that the
   STATE's Merkle root is `merkle_root`. `pipeline`, `local` and `cgs` are `provider:owner/repository`,
   as a `.cgs` writes them. The fake HTBS codes against is TwConnect §5.2.
8. **The registration request I1.** htbs prints it as TOML with `kind = "tw-connect"`, `name`, `gate`
   (X's alias of the GATE) and `public_keys` (every public line of X's UniversalKey), TwConnect §5.3.
   `asys register` reads it, or HostEntry freezes another form and HTBS follows.

Until adminSys freezes I2, HTBS codes against a fake of it, in `tests/unit/`.

*Transferred 2026-12-24 to adminSys: `adminSys_HT-BETA`, `DevTickets/shortTickets/htbs-tw-connect-gate.md` (`transfer ticket`, from MetaDevSpace).*
