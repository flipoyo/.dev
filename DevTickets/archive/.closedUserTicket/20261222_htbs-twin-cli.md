# htbs-twin-cli — HTBS's command `pixi run twin`: host-connect, then instantiate or reach, interact and request, and `twin deploy manual` from ht-synthcase-1's test 12

*Created: 2026-12-22*

*From: MetaDevSpace, the owner's request said in a session on 2026-12-22, for the roadmap TowardsHTBS
(adminSys). Line owner of HTBS: DEV1, who agreed that this request be planned in HTBS (owner,
2026-12-22).*

## Abstract — read this first

**What this document is.** A request from the owner to HydrologicalTwinBetaSeries (HTBS): give HTBS a
command line, `pixi run twin`, through which a person reaches a twin. The person first connects to a
host, then either instantiates a twin or reaches one, interacts with it, and makes requests. The
command also gives the manual, bash deployment of a twin, taken from ht-synthcase-1's test 12.

**Why it exists.** HTBS is the twins' execution environment. adminSys's AccessProfiles §0 (roadmap
TowardsHTBS) states the twin deployment protocol, and its four steps are HTBS's commands.

**Who it is for.** DEV1, who plans and implements it in HTBS; ORX, who reads it with the roadmap.

**What you need to do with it.** Plan it in HTBS with `write DevPlanTicket`.

```mermaid
graph LR
    L["login"] -->|"twin host-connect HOST"| H["administered host<br/>(adminSys at its latest version)"]
    H -->|"1. twin instantiate TW i<br/>(ORX)"| T["TWX = ht-TW-i<br/>file system, groups, ACLs"]
    H -->|"2. twin reach TW i<br/>(HTBS register)"| R["/home/TWX/README.md"]
    R -->|"3. twin interact TW i"| O["a pipeline request for ORX"]
    R -->|"4. twin request TW i"| Q["htas (USRX), htas-dev (DEVX)"]
    M["twin deploy manual<br/>(test 12's bash)"] -.->|"by hand"| T

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class H here;
```

---

## The owner's words (2026-12-22)

> The README shows the twin's four steps; the dev section of adminSys shows the four install steps.
> Note for twin deployments that the script of ht-synthcase-1 test 12 has a deployment bash that must
> land in HTBS as a method `pixi twin deploy manual`. HTBS is HydrologicalTwinBetaSeries, a python
> project based on DevSpecs, with a CLI `pixi run twin`. Steps are commands: 1. instantiate, or
> 2. reach, 3. interact, 4. request.
>
> A login must first connect to the HOST: the `host-connect` command.
>
> On an administered host (adminSys deployed at its latest version; adminSys must have an `update`
> command for updating a host to the latest asys version):
> - **instantiate** requires connecting to a server as `<login>`. asys recognizes the login and
>   allocates a profile. If it is unknown, it asks for registration. No registration, no access to
>   the server. The lowest registration level is USRX. ORX instantiates `$TWX`: file system creation,
>   and the groups' allowance to the file system, that is the ACLs.
> - **reach `$TWX`** searches the HTBS register directly, finds the host, and initiates or reaches
>   `/home/$TWX/README.md`.
> - **interact** is a pipeline request for ORX.
> - **request** is `htas` for USRX and `htas-dev` for DEVX.

## Owner answers (2026-12-22)

- **Registration.** `twin host-connect HOST`, refused for an unknown login, prints a registration
  request (login, public key, host). The person sends it to ORX, who runs `asys register LOGIN` on that
  host. The login enters as USRX, the lowest level. Nothing unauthenticated is open on the host.
- **instantiate is ORX's.** On the host it needs as-orx. A DEVX or USRX who runs it gets a request for
  ORX printed, as for registration.
- **adminSys's side is a new plan there**, HostEntry (asys update, login recognition, asys register).
  The twin's side is AccessProfiles §0 and its wave D (`tw-orx`, `tw-connect`).

## What is asked

1. **`pixi run twin`**, a command line of the HTBS package (DevSpecs: one class per concept, its
   `__all__`, through pixi).
2. **`twin host-connect HOST`**: the login connects to the host, and the host tells its profile; an
   unknown login gets the registration request above.
3. **`twin instantiate TW i`**: ORX instantiates `$TWX`; anyone else gets a request for ORX.
4. **`twin reach TW i`**: the HTBS register gives the host of `$TWX`; the command connects and opens
   `/home/$TWX/README.md`.
5. **`twin interact TW i`**: a pipeline request for ORX (AccessProfiles §0.3: initiate, configure,
   ask, register).
6. **`twin request TW i`**: `htas` for USRX, `htas-dev` for DEVX, in the twin's tree.
7. **`twin deploy manual`**: test 12's deployment bash (`tools/deploy.sh` of ht-synthcase-1, on its
   `HT-BETA`), in HTBS, for any twin: the by-hand path of AccessProfiles §0.4.
8. **The HTBS register**: which host holds which twin.

What HTBS codes against is adminSys's: AccessProfiles §0 and wave D, and HostEntry. HTBS never writes
in adminSys, genkey or cgitsync.

*Transferred 2026-12-22 to HydrologicalTwinBetaSeries: `HydrologicalTwinBetaSeries_HT-BETA`, `DevTickets/shortTickets/htbs-twin-cli.md` (`transfer ticket`, from MetaDevSpace).*
