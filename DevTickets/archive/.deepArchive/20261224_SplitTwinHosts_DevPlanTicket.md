> **Dropped — 2026-12-24, owner's decision.** Never implemented. The demonstration is one GATE at a time:
> MOLO1 serves `htbs tw-connect` (M1), then HTB1 does (GD). A twin across two hosts is not on this road.

# SplitTwinHosts — AdditionalSpecs §8.13 says how one twin runs across two hosts, HTB1 computing and MOLO1 serving

*Created: 2026-12-20*

*Branch: HT-BETA*

*Revised: 2026-12-22 — rank 1-4, moved down one when HostEntry took 1-2 (owner).*

> **Roadmap:** [TowardsHTBS](../Roadmap/TowardsHTBS_Roadmap.md), step 1, role DEV2, held by the
> owner. Ranked 1-3 in DEV2's order of work (1-2 until 2026-12-22, when AccessProfiles took 1-1),
> after CawaqsToolchain and before Htb1Takeover. Ready:
> it waits for nothing. DEV1's `HT-BETA_1-3_DEV1_SynthcaseSplitTwin` waits for it, and so GD
> (2027-01-06).

> **Owner spec — 2026-12-22 (the twin deployment protocol)**, stated in
> [AccessProfiles](../openTickets/HT-BETA_1-1_DEV2_AccessProfiles_DevPlanTicket.md) §0 and binding here.
> `TWX=ht-$TW-$i`, with `i` always given, is the twin's user and group. ORX orchestrates the pipeline
> from `/var/twin/$TWX` with cgitsync, genkey and asys only. DEVX works in `/data/twin/$TWX` with
> `htas-dev` only, and USRX in `/home/$TWX` with `htas` only. The pipeline has four steps, and ORX
> writes each level's `.cgs` once the level before it has executed: **initiate** (ORX); **configure**
> (DEVX, `htas-dev`, reported to ORX); **ask** (USRX, `htas`, sent to DEVX); **register** (ORX,
> cgitsync). Each step can also be done by hand in bash. For this plan:
> - §2 item 2 reads: on HTB1, ORX orchestrates from `/var/twin/$TWX` and never runs `htas` or
>   `htas-dev` itself. The computation is DEVX's level, `htas-dev` run as `$TWX` in
>   `/data/twin/$TWX`. A USRX's request is sent by `htas` to DEVX's HTAS, and the answer goes to ORX,
>   which registers the State.
> - Where the answer lands is a new decision, D5: the spec puts USRX in `/home/$TWX`, not in a
>   per-person place.

> **From** the short ticket
> [split-twin-hosts](../archive/.closedUserTicket/20261220_split-twin-hosts.md) (owner,
> 2026-12-18, answering D1, D5 and D7 of Molo1FirstDemo in MetaDevSpace). Its places table and
> its five questions are this plan's §1 and §5.

> **Owner answers — 2026-12-20**, asked while this plan was written:
> - **Spec only.** This plan writes AdditionalSpecs §8.13 for the split twin and the digest lines.
>   No `asys` code and no test: a declaration that names a host's part in a twin is not on this
>   road before GD.
> - **Rank 1-2**, in a re-rank of pile 1 by order of work: 1-1 CawaqsToolchain, 1-2 this plan, 1-3
>   Htb1Takeover, 1-4 HostAdminCheck, 1-5 PocCheck.

## Abstract — read this first

**The one-line version.** AdditionalSpecs §8.13 describes one twin on one host. The demonstration
of 2027-01-06 (GD) splits ht-synthcase-1 across two hosts: HTB1 computes from private data in
`/var`, MOLO1 holds the public data and the `.bin` and serves the answer. This plan adds
§8.13.8, *One twin on two hosts*: what runs as whom on each host, which key goes between the
twin's two accounts and which way, who deletes HTB1's temporary writes and how that is checked,
and which account writes a USRX's answer on MOLO1.

**What this document is.** The places the owner set (§1), what §8.13.8 must state (§2), the
acceptance (§3), the lanes (§4), the decisions for the owner (§5) and what stays out (§6).

**Why it exists.** DEV1's `HT-BETA_1-3_DEV1_SynthcaseSplitTwin` writes the infrastructure `.cgs`
of the split twin. It must code against a rule adminSys has written, as HTBS did against §8.13.2
(TowardsHTBS §5, *The twin across two hosts*). Without it DEV1 decides adminSys's rules alone.

**Who it is for.** The owner as DEV2, who answers §5 and runs it. DEV1, who reads §8.13.8 before
writing the split `.cgs`. The agents of the `implement SplitTwinHosts` run.

**What you need to do with it.** Pile 1, rank 2, ready. Answer D1 to D4 before wave A. Run it
before 2027-01-05 (the rehearsal), early enough for DEV1.

```mermaid
graph LR
    subgraph LAP["laptop"]
        U["USRX"]
    end
    subgraph M1["MOLO1 (serves)"]
        SP["request spool<br/>(DEV1's)"]
        HS["HTAS server<br/>account: D4"]
        ST["/data/twin/ACCOUNT<br/>dvc-store, .bin, DEVX only"]
        PUB["public inputs<br/>(place: DEV1's)"]
        ANS["/home/USRX/twin/ACCOUNT<br/>2770"]
    end
    subgraph H1["HTB1 (computes)"]
        ORX["ORX"]
        AC["twin account"]
        VAR["/var/twin/ACCOUNT<br/>private, never leaves"]
        TMP["/data/twin/ACCOUNT<br/>temporary, deleted: D2, D3"]
    end
    U -->|"ssh molo1"| SP
    ORX -->|"fetches the request: D1"| SP
    ORX -->|"calls"| AC
    AC --> VAR
    AC --> TMP
    AC -->|"genkey key of the account,<br/>alias molo1 (owner D7)"| ST
    ST --> HS
    PUB --> HS
    HS -->|"writes"| ANS
    U -->|"reads"| ANS

    classDef priv fill:#B71C1C,color:#fff,stroke:#111,stroke-width:2px;
    class VAR priv;
```

---

## 1. The places, as the owner set them (2026-12-18)

`<account>` is `ht-synthcase-1`, the same account name on both hosts.

| Place | Host | Holds | Who |
|---|---|---|---|
| `/var/twin/<account>` | HTB1 | the private data: the models' parametrisation, in a git-crypt repository unlocked by genkey | the twin's account, called by ORX; never DEVX, never USRX; it never leaves HTB1 |
| `/data/twin/<account>` | HTB1 | the run's temporary writes, HTAS's temporary files among them | DEVX only, during the run; deleted after it |
| RAM | HTB1 | the hypercubes | never written to disk |
| `/data/twin/<account>` (the DVC store) | MOLO1 | the published output `.bin` and the releases | DEVX only, never USRX |
| public inputs | MOLO1 | the inputs that are not private | where they sit is DEV1's, in `HT-BETA_1-3_DEV1_SynthcaseSplitTwin` |
| `/home/<usrx>/twin/<account>` | MOLO1 | the answer to that USRX | the USRX reads; the writer is D4 |

Every place already exists in §8.13.2 with its owner, group and mode. The split changes **what
each holds on which host**, not the places: `asys` makes the same tree on both hosts (Htb1Takeover
replays MOLO1's layout). Nothing in §8.13.1 to §8.13.7 is amended except the paragraph *What runs
as whom*, which gets a pointer to §8.13.8.

## 2. What §8.13.8 states (written in wave A)

1. **The two parts.** A twin may run on a *computing* host and a *serving* host. For GD, HTB1
   computes and MOLO1 serves. Both hosts declare the same `[[twin]] account`; neither declaration
   says its part (no code, owner 2026-12-20), so §8.13.8 says it in prose and the infrastructure
   `.cgs` carries it.
2. **What runs as whom, per host.**
   - HTB1: ORX fetches a request and calls the twin's account (`sudo -iu`, as §8.13.2); the
     pipeline reads `/var/twin/<account>`, writes only to `/data/twin/<account>` and to RAM, and
     pushes its outputs to MOLO1. No DEVX or USRX login is needed on HTB1 for a run.
   - MOLO1: the DVC store receives the push; the HTAS server serves from it and from the public
     inputs, as the account of D4; a USRX only sends requests and reads `/home/<usrx>/twin/<account>`.
   - The laptop: the USRX's SSH to `molo1`, nothing else.
3. **The keys, and their direction.** HTB1's account pushes with a genkey key of that account,
   through the alias `molo1`, and the key is authorised on MOLO1 for the twin's account only, never
   for a person (owner, D7). What goes the other way is D1. No key of a person is used by a run.
4. **The temporary writes.** What counts as temporary (D3), who deletes HTB1's
   `/data/twin/<account>` after a run, and the check that it is empty (D2).
5. **The answer.** Where it lands (D5: `/home/$TWX`, as AccessProfiles §0.3's ask stage says, or
   `/home/<usrx>/twin/<account>`, `<login>:<account>`, `2770`), which account writes it on MOLO1, and
   so what the HTAS server runs as (D4).
6. **What never moves.** `/var/twin/<account>` never leaves HTB1: neither the push nor the spool
   carries any file of it. The `.bin` are data: DEVX only, on both hosts.

The digest gets one line per `MUST`/`NEVER` of items 3 and 6, and of D1 to D4 as answered.

## 3. Acceptance

| # | Row | Evidence |
|---|---|---|
| 1 | §8.13.8 exists, states items 1 to 6 of §2, and cites the places of §8.13.2 rather than repeating them | the section, quoted |
| 2 | §8.13.2 *What runs as whom* points to §8.13.8 for a twin on two hosts | the diff |
| 3 | D1 to D4 are written as answered, with their date | §8.13.8 and §5 here |
| 4 | Each new `MUST`/`NEVER` has one line in digest.md, citing §8.13.8 | the diff of digest.md |
| 5 | Roadmap TowardsHTBS §5 row *The twin across two hosts* cites §8.13.8, and §7 point 22 drops what this plan settles | the diff |
| 6 | Nothing outside this tree is written; what DEV1 must change is a ticket in `dependencies/ht-synthcase-1/` | the report |
| 7 | The eight steps, the integrity guard clean, `cgitsync status` `errors=0` | the orchestrator's quote |

## 4. The lanes

**One lane.** Everything this plan writes sits in one file, `AdditionalSpecs.md` §8.13, and the
digest lines are derived from it: two lanes would both edit §8.13.2 and §8.13.8.

| Wave | Lane | Waits for | Owns | Delivers |
|---|---|---|---|---|
| 0 | the lead | — | nothing: asks D1 to D4 with `AskUserQuestion` | the answers |
| A | **S** spec | wave 0 | `.agent/.local/.localSpec/AdditionalSpecs.md` (§8.13.2 pointer, §8.13.8), `.agent/.local/.localSpec/digest.md`, `DevTickets/Roadmap/TowardsHTBS_Roadmap.md` (§5 row, §7 point 22) | rows 1 to 6 |

**Interfaces shared.** §8.13.8 is the interface DEV1's split `.cgs` codes against. It is frozen
when this plan is archived; a later change goes into a ticket in `dependencies/ht-synthcase-1/`.

**Gate.** Rows 1 to 7 quoted by the orchestrator. Release proposed: patch (spec only). This plan is
archived and the roadmap updated in the same change: its row turns `done`, and DEV1's
`HT-BETA_1-3_DEV1_SynthcaseSplitTwin` loses this plan from its *Waits for*.

## 5. Decisions for the owner

Asked with `AskUserQuestion` in wave 0, before the first edit.

- **D1 — What MOLO1 may do on HTB1.** How a request reaches HTB1:
  - (a) nothing: HTB1 fetches. ORX on HTB1 reads MOLO1's spool through `molo1`, and no key of
    MOLO1 is authorised on HTB1;
  - (b) MOLO1's account holds a key authorised on HTB1 to drop a request into a spool there.

  *Recommendation: (a). The host with the private data opens no door: only outbound SSH leaves
  HTB1, and a compromise of MOLO1 gives no access to `/var`.* **Blocks:** §2 items 2 and 3.
- **D2 — Who deletes HTB1's `/data/twin/<account>` after a run, and how it is checked.**
  - (a) the twin's account, as the last step of the run, and ORX checks that the place is empty
    (`find /data/twin/<account> -mindepth 1` prints nothing) before it accepts the next request;
  - (b) ORX deletes it after each run, as root.

  *Recommendation: (a). The account wrote it, so deleting it needs no root; ORX's check is the
  evidence, and a failed check stops the next run.* **Blocks:** §2 item 4.
- **D3 — Do the run's outputs and the DVC cache count as temporary writes until the push?**
  - (a) yes: they sit in HTB1's `/data/twin/<account>/.dvc-cache/` until the push to MOLO1
    succeeds, then are deleted with the rest (D2); a failed push keeps them, and ORX is told;
  - (b) no: the cache stays on HTB1 between runs, to speed the next one.

  *Recommendation: (a). The owner's D1 puts the `.bin` on MOLO1 only; a cache kept on HTB1 is a
  second copy outside the store.* **Blocks:** §2 item 4.
- **D4 — The account the HTAS server runs as on MOLO1.** It decides who writes
  `/home/<usrx>/twin/<account>`, `<login>:<account>`, `2770`:
  - (a) the twin's account. It writes the answer through the group, as §8.13.2 already allows. DEVX
    restarts it at a release as that account (`sudo -iu`, GateLevels' rule);
  - (b) a DEVX login. Then the answer place needs an ACL for that login, which §8.13.2 does not
    give, and the server stops when the person leaves.

  *Recommendation: (a). No mode changes and the server does not hang on a person.* **Blocks:** §2
  item 5.
- **D5 — Where the answer lands** (owner spec of 2026-12-22, AccessProfiles §0.3, the ask stage: USRX works
  in `/home/$TWX`).
  - (a) `/home/$TWX`, in the public tree, read by `usrx-$TWX`, and by ORX at the register step. The
    per-person place `/home/<usrx>/twin/<account>` leaves §8.13.2, and AccessProfiles D3 is asked
    again.
  - (b) `/home/<usrx>/twin/<account>`, `<login>:<account>`, `2770`, as §8.13.2 says today.

  *Recommendation: (a). It is where the spec puts USRX, with one place per twin instead of one per
  person, and ORX registers the answer without reading a person's home.* **Blocks:** §2 item 5, and
  PocCheck row 2.

## 6. Out of scope

- The infrastructure `.cgs` and the request spool: DEV1's, in
  `HT-BETA_1-3_DEV1_SynthcaseSplitTwin`, never written from this tree.
- Where the public inputs sit on MOLO1: DEV1's, same plan.
- A declaration key or role that names a host's part in a twin, and any `asys` code: not before GD
  (owner, 2026-12-20). If it is wanted after GD, it is a short ticket.
- Calling the pipeline as the account, and keys per level: GateLevels.
- Private twins, and the `.private` place: the short ticket private-twin-places.
- The worked example in `docs/06`: the short ticket synthcase-docs.
