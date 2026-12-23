# poc-twin — the TWX POC: X runs `pixi run htbs tw-connect synthcase`, a GATE on MOLO1 serves the twin, from the refusal of an unregistered X to a state recorded by cgitsync

*Created: 2026-12-23*

The owner's words, a short ticket written in MetaDevSpace on 2026-12-23 (`shortTickets/poc-twin.md`, moved here unchanged):

> This is a TWX POC. A GATE serves TWX that corresponds to NAME requested by X
>
> workflow HTBS:
>
> X installs the pipeline git@github.com:flipoyo/HydrologicalTwinBetaSeries
>
> htbs is the pixi CLI of HydrologicalTwinBetaSeries
>
> in X.env 
> > cd HydrologicalTwinBetaSeries
>
> > pixi run htbs tw-connect NAME
>
> local results $HOME/.cgs/htbs-TS/{.config,.cgitsync,env.toml,name.cgs}
>
> name.cgs defines .pipeline=private/distant, .local=private/local, .cgs=project (almost name)
>
> whois(X) configuartes the three part of .cgs. 
> it is held in X/.ukey
>
> htbs tw-connect refers to asys tw-connect --> as-devx or as-usrx
> htbs resolves whereis NAME with asys --> as-orx 
>
> as-yyy are distant opx running on the HOST that holds asys pipeline
> as-orx holds /var/.cgs/ where every tw-connect request are handle within the pipeline cgitsync
>
> distant results of the command emitted by X.env
>
> /var/.cgs/htbs-TS/TW where TW is $PREFIX-$NAME
>
> pipeline are pixi task in an env
> each pipeline has a NAME,ALIAS,PREFIX,STATE
> PREFIX=pipeline.prefix
> for htbs PREFIX='ht'
>  TW =pipeline.prefix-$NAME 
>
>  STATE defines the branch that is written in .cgs. fallback_branch='main', default_branch="devx"
>
> pour la poc devx=HT-BETA
>
> as-orx delivers to as-devx /var/.cgs/htbs-TS/TW/.cgs/TWX mounted on /data/TWX in distant
>
> as-devx interact with TW through the pipeline htas-dev (HTAS backend on /var/ of TWX)
> TWX is the operating space recorded in /var/.cgs/htbs-TS/TW/.cgitsync/.memory as a name-$i.gts i is the conter of requests ie a conter of htbs commands that chang its state, ie running cgitsync from as-orx
>
> as-orx also delivers to as-usrx /var/.cgs/htbs-TS/TW/.cgs/TWX mounted on /home/TWX in distant
> as-usrx interact with TW trough htas (HTAS backend on /var/ of TWX)
>
> the environnement of execution is pixi. execution are driven with CLI only pixi run pipeline
>
> pipeline asys orchestrates how HOST deploys cgitsync on /var for as-orx, which deploys htbs on /var,/data,/home for as-devx, which deploys, htas on /home for as-usrx
>
> The POC will be the following 
> 1. configure gitRepo synthcase
> 2. DEV1 is USRX without ukey, DEV2 is ORX ukey managing MOLO1
> 3. the POC must go through pixi run htbs tw-connect 'synthcase' emitted by USRX, at both HOST level, and gitRepo level

**Owner answers — 2026-12-23**, asked while the request was written:

- **The plan is HTBS's.** `pixi run htbs tw-connect NAME` is the highest priority plan of this POC, role DEV1, in HTBS. It supersedes the plan TwinCli (`pixi run twin`), which is archived when this one is planned; what fits (the registration request, the by-hand bash) is carried over.
- **The twin's names.** `TW = PREFIX-NAME` (`ht-synthcase` for HTBS, `PREFIX = "ht"`); `TWX` is `NAME-$i`, where `i` counts the htbs commands that changed the twin's state, recorded by as-orx as `NAME-$i.gts` in `/var/.cgs/htbs-TS/TW/.cgitsync/.memory`. This replaces `TWX = ht-$TW-$i` with `i` given; the roadmap and the other tickets follow later.
- **TS** is a timestamp, as in `MetaDevSpace-20261221091745`: `htbs-YYYYMMDDhhmmss`, written once, at the first `tw-connect` on the machine of X, and at the install of the pipeline on the host.
- **No ukey.** DEV1, USRX without a ukey, gets a **registration request** for ORX. The POC continues: DEV2, ORX with a ukey managing MOLO1, registers DEV1; DEV1 runs `tw-connect` again and is served by as-usrx on `/home/TWX`; the state change is recorded and pushed. Host level and gitRepo level are both shown.
- **X/.ukey** is the store of sshKeyGen, `~/.cgs/.ukey/`. htbs asks genkey for the public parts only (uid, public key) and never opens a secret. No UniversalKey means no ukey.
- **Reaching the host.** Once registered, the key of X is authorized on as-usrx (or as-devx) with a forced command, `asys tw-connect`; asys asks as-orx `whereis NAME`. X gets the answer and its `/home/TWX`, nothing else.
- **The temporary keys** (sshKeyGen 2.5.0, `genkey temp`): as-orx holds a write deploy key on the private/distant repository and pushes the state; the keys of as-devx and as-usrx are read-only.
- **The gitRepo `ht-synthcase`** is new, on `gitlab.com/htas1` beside ht-synthcase-1, made from ht-synthcase-1 by ORX (DEV2). It is a lane of the HTBS plan, by hand with the bash written there; htbs only reads it.
- **The three parts of name.cgs** for synthcase: `.pipeline` is `htas1/ht-synthcase-pipeline`, private on the provider, written by as-orx (it holds `.cgitsync/.memory` and the `.gts` states); `.local` is a private bare repository on MOLO1, in `/var/.cgs/htbs-TS/TW`, with no provider; `.cgs` is `htas1/ht-synthcase`, the project.
- **The pipeline record**, in the owner's words: "exemple pipeline ComplexGitSync. ComplexGitSync is NAME, cgitsync is alias (ie pixi run pipeline), prefix is cgs, and STATE is on hithub.com:flipoyo/NAME branch main for the default_state. HydrologicalTwinBetaSeries,htbs,ht,flipoyo@github. flipoyo is owner, github is gitProvider". So NAME is the repository, ALIAS the pixi task (`pixi run ALIAS`), PREFIX the twins' prefix, STATE the owner and provider of the repository with its branch.
- **Route.** A merge request: this request is transferred to HTBS and planned there.

**What is asked of HTBS.** The command `pixi run htbs tw-connect NAME`, its local results in `$HOME/.cgs/htbs-TS/`, the name.cgs of three parts, the pipeline record (NAME, ALIAS, PREFIX, STATE), and the POC run on MOLO1 with `synthcase`, at host level and at gitRepo level.

**Not asked of HTBS.** asys on the host (`asys tw-connect`, `whereis`, `register`, the forced command, the profiles) is adminSys's; the keys are sshKeyGen's; the state record is cgitsync's. HTBS calls them; what they lack is a request to their Operating Space.

**Who waits for it.** The roadmap TowardsHTBS (adminSys), milestone M1 on MOLO1. Role DEV1, with DEV2 as ORX for the host side of the run.
