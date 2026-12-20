# HtbsOnAtcgs — cawaqs reached through the gate, a USRX proven on HTBS, HTBS States verified before they are published, identity profiles at the gate

*Created: 2026-12-20*

*Branch: HT-BETA*

> **Source.** Short ticket `htbs-on-atcgs` (from adminSys, roadmap TowardsHTBS, step 2, role DEV3),
> carried here without change of meaning; it is closed in the same change. Its four points are
> the plan's four points. The roadmap's cycle with `htbs-gated-release` was cut by the owner on
> 2026-12-20: the gate (point 1 of `htbs-gated-release`) is now its own plan in HTBS and comes
> first; the release part comes after this plan.

## Abstract — read this first

**The one-line version.** HTBS needs four things from atCGS. 1: cawaqs, a private GitLab
repository, must be reachable through deploy keys. 2: a person holding USR on HTBS must be proven
to read and not write. 3: an HTBS State must verify through atCGS before it is published or
cited. 4: an Operating Space must be able to admit the `pro` profile, the `perso` profile, both,
or a custom set, and adminSys must be able to read what a twin admits.

**Why now.** Step 2 of TowardsHTBS has no deadline, but G9 and G10 and the adminSys ticket
identity-profiles wait for this plan.

**What you will find.** §1 the four points. §2 what it waits for, and what is free to start. §3
the graph. §4 the lanes. §5 the waves. §6 decisions for the owner. §7 refusals. §8 acceptance.

**Who it is for.** The lead and the orchestrator of the `implement HtbsOnAtcgs` run, and each
lane's worker.

## 1. The four points

| # | Point | Done when |
|---|---|---|
| 1 | cawaqs on GitLab: `ownerinit.deploy_keys` skips every repository not starting with `github:`; choose one way: GitLab deploy keys installed by atCGS as for GitHub, or a documented manual key per grant, naming the tool that makes that key | a DEVX session on the GATE clones `gitlab:cawaqs/cawaqs` at tag `cawaqs-4.4.3` through the session agent |
| 2 | A USRX on HTBS: a person holding USR on HydrologicalTwinBetaSeries, on a host other than the GATE, fetches, pulls and reads `status`, and a push is refused; USR is the repository role, USRX the machine level it derives (RolesClarification) | the repository side (through the gate) and the machine side (through the GATE's account) are both recorded with the commands run |
| 3 | Verify before publishing: route `verified` through ComplexGitSync's `InclusionProof` and `omniscience verify`; tag atCGS releases with a release root so the gate HTBS mounts is pinned | `omniscience verify` on an HTBS State answers through atCGS, and HTBS mounts a tagged atCGS release |
| 4 | Identity profiles at the gate: vocabulary (`pro`, `perso`), where an Operating Space declares what it admits, how the gate checks a key profile without trusting the user, the JSON adminSys reads as for `roles show` | a gate admitting `pro` only refuses a `perso` key of the same person, and adminSys can read what a twin admits |

## 2. What it waits for, and what is free now

| Point | Waits for | Free to start |
|---|---|---|
| all | RolesClarification (1-2) merged and atCGS 2.1.0 released (G7) | design and decisions D1 to D6 |
| 1 | the new HTBS plan holding the atCGS gate (point 1 of `htbs-gated-release`, after G8), and RolesClarification, since both touch the owner initialisation | the choice between GitLab keys and manual keys, and a test against a scratch GitLab path |
| 2 | point 1; atCGS 2.1.0 (`roles show`), which adminSys GateLevels reads; G9 (HTBS gated) | the written procedure and the list of commands |
| 3 | `inclusion-proof-for-verify` (ComplexGitSync); a resimulated, graded ht-synthcase-1 on the GATE, which sat in `htbs-gated-release` point 2 and now comes after this plan: see D3 | the atCGS side: release-root tag and verify routing, tested on a scratch twin |
| 4 | `git-crypt-gpg` point 2 (sshKeyGen's `id` class); D4 | the vocabulary and the declaration place |

Unblocks: G9 and G10 (partly), adminSys identity-profiles, the release part of `htbs-gated-release`.

## 3. Graph

```mermaid
graph TD
    RC["RolesClarification 1-2<br/>atCGS 2.1.0 (G7)"] --> W0
    GATE["HTBS gate plan<br/>(point 1 of htbs-gated-release, after G8)"] --> L1
    IP["inclusion-proof-for-verify<br/>(ComplexGitSync)"] --> L3
    GPG["git-crypt-gpg point 2<br/>(sshKeyGen)"] --> L2
    W0["W0 freeze: D1 to D6,<br/>AdditionalSpecs section, profile JSON"] --> L1["L1 gitlab keys"]
    W0 --> L2["L2 profiles"]
    W0 --> L3["L3 verify and release root"]
    L1 --> L4["L4 USRX proof (records, docs)"]
    L2 --> M["merge, whole-suite gate"]
    L1 --> M
    L3 --> M
    M --> L4
    L4 --> OUT["G9 / G10, identity-profiles,<br/>HTBS release part"]
```

## 4. Lanes

Each lane alone owns its files; none touches the version files, the CHANGELOG, this ticket or
another lane's files. The orchestrator writes the AdditionalSpecs section and the digest line in
W0. Exact module names are the orchestrator's to freeze in W0 after reading the tree.

| Lane | Owns | Depends on (frozen) | Lane gate |
|---|---|---|---|
| **L1 gitlab keys** (point 1) | `atcgs/ownerinit.py` (the `deploy_keys` prefix handling) and a new `atcgs/gitlab_keys.py` if D1 picks GitLab keys; `tests/unit/test_deploy_keys.py` | D1; I1 (below) | `github:` behaviour unchanged; a `gitlab:` grant gets a plan, then a key after one `y`; no secret logged; S1 to S9 unchanged |
| **L2 profiles** (point 4) | new `atcgs/profiles.py`, the `profiles` method of `atcgs/gate.py`, its subcommand in `atcgs/cli.py`, the `[profiles]` table of `spec/contracts.toml`, `contract_check.py`; `tests/unit/test_profiles.py`, `tests/integration/test_profiles_cli.py` | D4, D5; I2 | `test_api_mirror` and `test_cli_grammar` pass; a `pro`-only gate refuses a `perso` key; every existing contracts key unchanged |
| **L3 verify** (point 3) | the verify routing of the omniscience layer, the release-root tag script in `.agent/.local/.dev/scripts/`, `tests/unit/test_verify_release.py` | D3; the ComplexGitSync `InclusionProof` interface (read only) | `omniscience verify` answers on a scratch State; a tagged release carries its root; the old verify output unchanged |
| **L4 USRX proof** (point 2, after W1) | `TUTOS/` page and the recorded commands, `README.md` row; no code | L1 merged, `roles show` released | the recorded commands show fetch, pull and `status` pass and the push refused, both sides; `test_docs` passes |

**Interfaces two lanes share.** I1: the grant record that L1 reads is the one RolesClarification
publishes, never a new field. I2: the profile of a key is read by L2 only; L1 and L3 never read it.
**Files two lanes would both edit.** `atcgs/gate.py` and `atcgs/cli.py` (L2 alone here, so none
shared with L1 or L3); `spec/contracts.toml` (L2 alone, `[profiles]` only); `ownerinit.py` (L1
alone: if D4 puts the declaration in the owner initialisation, L2 asks L1 to add it, or the two
are sequenced L1 then L2).

## 5. Waves and gates

1. **W0 — freeze.** After RolesClarification merges. The orchestrator asks D1 to D6 through the
   lead and writes the AdditionalSpecs section and the digest line. *Gate*: `check-spectree`.
2. **W1 — L1, L2, L3 at once** in separate worktrees; L1 waits for the HTBS gate plan only for its
   live test, not for its code. *Gate per lane*: lint, tests, the lane gate.
3. **Merge** L1, L2, L3. *Gate*: whole suite, `check-oo`, `contract-inspect`, `cgitsync status`
   `errors=0`.
4. **W2 — L4**, run with the owner and a USR on another host, after G9. *Gate*: records and
   `test_docs`.
5. **Release.** The orchestrator runs `pixi run bump-version` (a MINOR over 2.1.0, additions
   only), writes the CHANGELOG entry and one record per lane.

## 6. Decisions for the owner

| # | Question | Recommendation |
|---|---|---|
| D1 | Point 1: GitLab deploy keys installed by atCGS, or a manual key per grant | atCGS installs them with the GitLab API, behind the same plan and one `y`, so GitHub and GitLab read alike |
| D2 | Point 2: who is the USR on a host other than the GATE, and which host | the owner names the person and host before W2; a throwaway USR if none |
| D3 | Point 3 waits for a graded resimulation, which belonged to the release part that now follows this plan: cycle again | point 3 waits only for `inclusion-proof-for-verify`, tested on a scratch State; the first real HTBS State is verified in the release part |
| D4 | Point 4: where an Operating Space declares what it admits | in its `.config` Operating Space file, read by the gate, mirrored in `contracts.toml` as vocabulary only |
| D5 | Point 4: how the gate proves a key profile: ssh certificate, or the profile published with the key in the register | the register, signed by the Owner, decided with sshKeyGen (`git-crypt-gpg` point 2); certificates later |
| D6 | What *customised* holds in a custom set (roadmap item 17, open) | a list of named profiles, no wildcards |
| D7 | Does TowardsHtbsCheck wait for point 4 | yes, as the roadmap row says; the owner may relax it |

## 7. Refusals

- No frozen byte moves: AdditionalSpecs §5, register lines, UniversalKey layout and the pin.
- No role is renamed; `roles show` keeps its shape and the profile JSON is a separate answer.
- atCGS never writes machine grants nor host groups; those are adminSys's.
- Nothing outside this Operating Space (AgentConduct §4.4); a need in sshKeyGen or ComplexGitSync
  goes into a ticket under `dependencies/`.

## 8. Acceptance

- A DEVX session on the GATE clones cawaqs at `cawaqs-4.4.3` through the session agent.
- Both sides of the USRX proof are recorded with their commands, the push refused.
- `omniscience verify` answers on an HTBS State through atCGS, and an atCGS release carries its
  root tag.
- A `pro`-only gate refuses a `perso` key of the same person; adminSys reads the admitted set in
  JSON.
- Whole suite, `check-oo`, `check-spectree`, `agentic --check` and `cgitsync status` pass.
