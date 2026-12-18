> **Dropped — 2026-12-18, owner's decision.** TowardsHTBS stays in adminSys: DEV1 is used to it, so the practice does not change. The branch stays HT-BETA. protoTw keeps one job, the inter-Operating-Space tasks, through the owner command `merge request` (`.localSpec/MetaDevSpace.md` §3).

# RoadmapMove — TowardsHTBS leaves adminSys for the metaDevSpace protoTw, where ORX drives the whole road to HTBS's first release

*Created: 2026-12-18*

*Branch: main* (the light protoTw root; every member, `.dev` included, works on `protoTw`)

*From: owner, short ticket [synthcase-demo](../.closedUserTicket/20261218_synthcase-demo.md)
(its third and fourth requests); replaces the dropped plan
[SynthcaseDemo](../20261218_SynthcaseDemo_DevPlanTicket.md)*

*Reads: adminSys's TowardsHTBS, `.dev` on `adminSys_HT-BETA` at `b923da6` (2026-12-17). Rule:
[MetaDevSpace](../../../../.localSpec/MetaDevSpace.md).*

> ### ⚠ Warning to DEV1 — to be sent before anything is pushed to your repositories (owner, 2026-12-18)
>
> DEV1, the roadmap **TowardsHTBS leaves adminSys**. It moves into **protoTw**
> (`github:flipoyo/protoTw`, private), a new kind of Operating Space, a **metaDevSpace**: it holds no
> product, it mounts the repositories of the road as members, and the owner drives the road from it
> as ORX. Its rules are in protoTw's `.localSpec/MetaDevSpace.md`. What it means for you:
>
> 1. **Your four repositories are asked to become members**: ht-synthcase-1, HTAS, cawaqsviz, HTBS.
>    A member is written from protoTw by agents, **directly, without dependency tickets**, but only
>    on one branch named `protoTw`, made from your live line (`10-synthcase-poc-htb1`, `HT-BETA`,
>    `main`, `HT-BETA`). Your lines are never written from protoTw.
> 2. **Your consent becomes the merge request.** Nothing reaches your lines unless you merge a merge
>    request from `protoTw`; it names the ticket and the roadmap row it serves. You may refuse or
>    postpone it. Releases, versions and tags of your repositories stay yours, in your own spaces.
> 3. **Nothing is pushed to your repositories before you agree in writing.** If you decline, your
>    repositories stay read-only in protoTw and are reached by dependency tickets, as today.
> 4. **Where you edit the roadmap changes.** Your updates of TowardsHTBS (as on 2026-12-16) go to
>    protoTw's `.dev`, branch `protoTw`, `DevTickets/Roadmap/TowardsHTBS_Roadmap.md`. adminSys's copy
>    is archived with a pointer. HTBS's own `DevTickets/README.md` registers the roadmap and says
>    where it is.
> 5. **The demonstration of 2027-01-06 does not depend on protoTw.** It runs as test 10 did, from
>    ht-synthcase-1's own `.cgs` on the hosts. HTB1 stays under adminSys's rule: no `asys apply`
>    before Htb1Takeover and your signed plan.
> 6. **Three requests stop waiting for `transfer ticket`** once your repositories are members:
>    `cawaqsviz-to-htbs`, `synthcase-poc-on-htb1`, `htbs-poc-on-htb1`, and `synthcase-readiness`
>    dissolves, since ht-synthcase-1 receives its work in protoTw. Two facts to confirm: cawaqsviz's
>    `139-poc-server-mask` is merged in `main` (`3fd819c`, 2026-12-16); test 10 answered points 2, 3,
>    4, 6, 7 and the laptop half of 5 of `synthcase-poc-on-htb1`.

## Abstract — read this first

**The one-line version.** Move the roadmap TowardsHTBS out of adminSys into protoTw's `.dev`, make
the road's eight repositories members of the metaDevSpace, and turn the dependency tickets between
members into protoTw short tickets, so that ORX drives the road from the one place that sees every
repository. The 2027-01-06 demonstration is not on this plan's path: it runs in each Operating Space.

**What this document is.** The plan of that move: where each of TowardsHTBS's rows goes, what is
written in adminSys and HTBS (by the owner, in their own spaces), the decisions it needs, and its
lanes.

**Why it exists.** TowardsHTBS lands only in adminSys, the project that administers the hosts, while
its goal is HTBS's release. Its only channel to the six other projects is a dependency ticket, and
nine of them wait for `transfer ticket`. The owner decided (2026-12-18) that the roadmap leaves
adminSys and that protoTw is a metaDevSpace from which ORX drives it.

**Who it is for.** The owner, as ORX in adminSys (archiving) and in protoTw (receiving); DEV1, through
the warning above.

**What you need to do with it.** Answer D1 to D5. Send the warning. Run the lanes after protoTw's
install (its `README.md`), in the order of the graph.

```mermaid
graph TD
    D["D1–D5 answered<br/>warning sent"] --> I["protoTw installed<br/>status READY"]
    I --> LM["LM · MetaDevSpace.md into .localSpec<br/>CLAUDE.md points to it"]
    I --> LR["LR · TowardsHTBS copied into protoTw<br/>§5, §6 rewritten"]
    LR --> LT["LT · member requests become<br/>protoTw short tickets"]
    LR --> LA["LA · adminSys: TowardsHTBS archived<br/>with a pointer (owner, adminSys tree)"]
    LR --> LH["LH · HTBS: README registers the roadmap<br/>(DEV1 or owner, HTBS tree)"]
    A1{{"DEV1 agreed to membership"}} --> LT
    LM --> G{{"G-move: one roadmap, in protoTw;<br/>adminSys and HTBS point to it"}}
    LT --> G
    LA --> G
    LH --> G

    classDef ready fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    classDef waiting fill:#E0E0E0,color:#222,stroke:#777,stroke-width:1px;
    class D ready;
    class I,LM,LR,LT,LA,LH,G,A1 waiting;
```

*State of 2026-12-18. Blue: can start now. Grey: waiting.*

---

## 1. Where each row of TowardsHTBS goes

The rule ([MetaDevSpace](../../../../.localSpec/MetaDevSpace.md) §7): the road's tickets come here; a
plan already open in a member's own space stays there and is cited; done rows keep their links to
where they were archived.

| Row of TowardsHTBS (2026-12-17) | Kind | Destination |
|---|---|---|
| PocCheck, HostAdminCheck, TowardsHtbsCheck | ORX's checks, adminSys `openTickets/` | **move** to protoTw `openTickets/` as `main_1-N_ORX_<Name>` (TowardsHtbsCheck `main_2-N`); adminSys archives them as moved |
| `0-2 cawaqsviz-to-htbs`, `0-3 synthcase-poc-on-htb1`, `0-4 htbs-poc-on-htb1`, `1-1 synthcase-molo1-cgs` | dependency tickets to members of DEV1 | **become protoTw short tickets** once DEV1 agreed (D3); else stay dependency tickets, transferred from protoTw |
| `1-4 genkey-secret-handling`, `2-4 git-crypt-gpg` (sshKeyGen), `2-2 htbs-on-atcgs` (atCGS), `2-3 inclusion-proof-for-verify` (ComplexGitSync), `2-1 htbs-gated-release` (HTBS) | dependency tickets to members | **become protoTw short tickets** (HTBS's: after D3) |
| `synthcase-readiness` | adminSys short ticket, to allocate | **dissolved**: its first item is met by membership; its adminSys half (`docs/06` worked example, `TUTOS` *Step 6*, `genkey where` as the twin's account) becomes a protoTw short ticket on member adminSys |
| Htb1Takeover, GateLevels, `identity-profiles` | adminSys's own plans (DEV2) | **stay in adminSys**, cited by name (D2) |
| RolesClarification, `omniscience-identities-main` (atCGS), HostLevelKeys (sshKeyGen) | plans in members' own spaces | **stay there**, cited |
| HtbsPixiRebalance, htas-remote-merge, git-crypt-keys, HostLevels, HostInventory, secrets-first-unlock, HostTakeover, Molo1Takeover | done | rows kept, links to their archives in their own spaces |
| Gates G1–G10, §5 shared files, open points 1–20 | roadmap content | copied; open point 1 (transfers) closed by this move for members; open point 18 closed with `synthcase-readiness` |

## 2. Decisions for the owner

| | Question | Recommended | Blocks |
|---|---|---|---|
| **D1** | When: now (after protoTw's install, before 2027-01-06), or after the demonstration? | now, if DEV1 agrees by Sun 20 Dec: it lifts the three step-0 transfers DEV1 waits for; otherwise 2027-01-07, and the demo goes on in each space | the install |
| **D2** | adminSys's DEV2 plans (Htb1Takeover, GateLevels, `identity-profiles`) stay in adminSys? | yes: they are adminSys's own design, written against its specs; the roadmap cites them | LR |
| **D3** | DEV1's four repositories as members; if DEV1 declines, which of them stay read-only at the border? | members; fallback read-only for any DEV1 declines | LT, the `.cgs` |
| **D4** | The roadmap keeps its name, TowardsHTBS? | yes: every ticket and commit already cites it | LR |
| **D5** | The branches stay `protoTw` in every member (you wrote "protoTw space on branch HT-BETA" on 2026-12-18; HT-BETA for the root would put every member back on `protoTw_HT-BETA`) | `protoTw`, as decided earlier that day; the metaDevSpace serves the HT-BETA stage of the ecosystem without carrying its name | — |

## 3. Lanes

| Lane | Member / space | Owns | Done when |
|---|---|---|---|
| **LM** rule | protoTw `.localSpec`, `.claude` | `.localSpec/MetaDevSpace.md` (from `.seed/`); `.claude/CLAUDE.md`'s session entry: an agent reads MetaDevSpace §2–§6 before writing a member | an agent's session entry names the rule |
| **LR** roadmap | protoTw `.dev` | `DevTickets/Roadmap/TowardsHTBS_Roadmap.md`: adminSys's text at `b923da6`, a first block *Moved 2026-12-xx from adminSys (owner, RoadmapMove)*; §1 (roles) unchanged; §2 names adapted (`main_` prefix); §5 and §6 rewritten from MetaDevSpace §2–§4; links to adminSys's files rewritten as names (TICKETLIFECYCLE §2.2); `DevTickets/README.md` §3 registers it | the roadmap reads from protoTw alone |
| **LT** tickets | protoTw `.dev` | `shortTickets/` from §1's table; ORX's three checks in `openTickets/`, re-ranked | each §1 row has its place |
| **LA** adminSys | adminSys's own tree, by the owner | in adminSys's `.dev`: TowardsHTBS stamped and moved to `archive/<YYYYMMDD>_TowardsHTBS_Roadmap.md` with its deep copy and a first line *Moved to protoTw*; its `dependencies/` to members closed in `archive/.closedUserTicket/` with *moved to protoTw*; `DevTickets/README.md` §4 points to protoTw. Draft: `.seed/outbox/adminSys/` | adminSys holds no live roadmap |
| **LH** HTBS | HTBS's own tree, by DEV1 or the owner with DEV1's agreement | HTBS's `DevTickets/README.md` §2.1 *Roadmaps*: the line of `.seed/outbox/HydrologicalTwinBetaSeries/` | HTBS's README points to the roadmap |

**Why five lanes.** Each writes in one place: protoTw's `.localSpec`/`.claude`, protoTw's `.dev` (two
lanes, split by directory: `Roadmap/` and `README.md` for LR, `shortTickets/` and `openTickets/` for
LT), adminSys's `.dev`, HTBS's `.dev`. LA and LH write outside protoTw: they run in those spaces, on the
owner's word, as the owner would `transfer ticket`.

## 4. Done when

- one live TowardsHTBS, in protoTw's `.dev`; adminSys's archived with a pointer; HTBS's README
  points to it;
- no dependency ticket left between members; the border ones (cawaqs, gis, `.omniscience` `main`)
  still in `dependencies/`;
- DEV1's written agreement quoted in the roadmap's first block, or the read-only fallback in the
  `.cgs`;
- nothing committed or pushed without the owner's word.

## 5. Commit messages (made only on the owner's word)

```
protoTw-0.1.0 RoadmapMove: TowardsHTBS moved from adminSys into the metaDevSpace protoTw (read at adminSys .dev b923da6); MetaDevSpace rule in .localSpec; member requests turned into short tickets
```
```
adminSys-0.6.6 TowardsHTBS moved to the metaDevSpace protoTw (RoadmapMove): roadmap archived with a pointer, dependency tickets to members closed as moved; no script, no version bump
```
