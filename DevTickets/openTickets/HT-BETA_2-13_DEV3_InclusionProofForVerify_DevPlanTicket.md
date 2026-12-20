# InclusionProofForVerify — verify one State of an Operating Space by its inclusion proof, and restrict an install to the identity profiles it admits

*Created: 2026-12-20*

*Branch: HT-BETA*

> **From the owner** (short ticket [inclusion-proof-for-verify](../archive/.closedUserTicket/20261220_inclusion-proof-for-verify.md),
> sent by adminSys, roadmap TowardsHTBS, step 2, DEV3, no deadline). On the roadmap, so it carries the role `DEV3`.
> Point 1 can start now. Point 2 waits for atCGS's request `htbs-on-atcgs`, point 4, and cannot start before it.

## Abstract — read this first

**The one-line version.** `verify` answers for one repository of an Operating Space from `OperatingSpace.inclusion_proof`
(RFC 9162, already in `MerkleRoot`), so a node checks one State without the whole ledger; and an install that admits only some
identity profiles uses only their keys for git access.

**What this document is.** The plan for the two points of the short ticket: P1, the verify command over the proof that exists;
P2, the `identity_profile` of an install; then the acceptance, the lanes and the owner's decisions.

**Why it exists.** The first HTBS release must be verifiable before it is cited. atCGS routes `verified` through
`InclusionProof` and `omniscience verify` before an HTBS State is published, and needs the ComplexGitSync side. Since
2026-12-16 the owner also wants pro and perso separated across the infrastructure.

**What you will find.** §1 what exists today. §2 P1. §3 P2. §4 acceptance. §5 lanes. §6 decisions for the owner.

**Who it is for.** DEV3, the ORX, and the orchestrator of the `implement` run.

**What you need to do with it.** Ask §6 before the first edit. Start P1 now. Hold P2 until atCGS's point 4 has landed.

```mermaid
graph LR
    T["short ticket<br/>inclusion-proof-for-verify"] --> P1["P1 verify by proof<br/>free to start"]
    T --> P2["P2 identity_profile<br/>waits for atCGS point 4"]
    P1 -->|"unblocks"| HOA["htbs-on-atcgs point 3<br/>(atCGS)"]
    ATP4["htbs-on-atcgs point 4<br/>(atCGS declares the profiles)"] -->|"waits for"| P2
    P2 -->|"read by"| IDP["identity-profiles<br/>(adminSys)"]
    HOA -->|"waits for"| TH["TowardsHtbsCheck<br/>(ORX)"]

    classDef here fill:#1565C0,color:#fff,stroke:#111,stroke-width:2px;
    class P1,P2 here;
```

---

## 1. What exists today

| Piece | State |
|---|---|
| `MerkleRoot.inclusion_proof(leaves, relative_path)` | Done, tested in `tests/unit/test_merkle_proofs.py`. |
| `OperatingSpace.inclusion_proof(repo_id)` | Done, but its docstring says *Private: no command uses it yet*. Only `tests/integration/test_operating_space_integrity.py` calls it. |
| `cgitsync verify check` and `repair` | They check the memory ledger chain only. They know no State and no proof. |
| `cgitsync omniscience proof` and `verify` | They prove the registration of a State in the shared register (the global index), not a repository in a State's tree. |
| `identity_profile` | Does not exist. `profile` in `status` is the tree profile (`dev`), a different word. |

So P1 is not already satisfied: no command shows the proof. The short ticket's escape clause (close with the command that
shows it) does not apply.

## 2. P1 — verify one State by its inclusion proof

1. A new `verify` subcommand takes a repository of the Operating Space, builds its proof with `OperatingSpace.inclusion_proof`,
   checks it against the `H_GITTREE` root of the tree, and prints the verdict (the root, the index, the size, held or not held).
2. The proof is checked on its own: given the leaf, the proof and the root, a node answers without reading the other leaves.
3. It reads only and writes nothing. `--json` gives the same answer to a script, with the same exit code (0 held, 1 not).
4. `InclusionProof` keeps its path private (merkle_root.py): the command prints the verdict and the root, never the nodes,
   unless D1 says otherwise.
5. The docstring of `OperatingSpace.inclusion_proof` stops saying no command uses it. The command is documented in the
   `verify` help and in `AdditionalSpecs.md`.

## 3. P2 — the identity profile of an install

**Waits.** It follows atCGS's point 4 (`htbs-on-atcgs`), which defines where an Operating Space declares the profiles it admits
(`pro`, `perso`, both, or customised). Until that is delivered nothing in P2 can be written; what is free today is only the
name, `identity_profile` (owner, 2026-12-16), because `profile=dev` already names the tree profile in `status`.

1. `bootstrap`, `pull` and `push` use only keys of an admitted profile for git access.
2. A key of another profile is refused with a message that names the profile.
3. `status` shows the identity profile of the install.
4. *Done when* an install that admits `pro` only refuses to push with a `perso` key.

## 4. Acceptance

- P1: a test builds a tree of five repositories, and the command answers held for each and not held for a changed leaf; `verify
  check` and the ledger commands answer as before.
- P2: the test above (pro only, perso key, push refused with the profile named), and an install with no declaration behaves as
  today, byte for byte.
- `pixi run lint` and `pixi run test` pass; the version is bumped as the dev checklist says; adminSys's `identity-profiles` is
  told by a dependency ticket when P2 has landed.

## 5. Lanes

| Lane | Points | Owns (alone) |
|---|---|---|
| **PROOF** | P1 | `operating_space/operating_space.py`, `cli/expert.py` (`_register_verify`, `_handle_verify`), `orchestre/client.py` (the new verify method), `json_render.py` (verify), the tests of P1 |
| **PROFILE** | P2 | `git_repo/git_runner.py` and `git_repo/network_address.py` where the key is chosen, `tree/operations/push.py`, `tree/operations/fetch.py`, `orchestre/installer.py`, `status_render.py`, `orchestre/reporting.py`, a new `tree/identity_profile.py`, the tests of P2 |

The PROFILE file list is a first reading: the orchestrator confirms it in W0 once atCGS's declaration exists.

**Shared interfaces**, frozen in `AdditionalSpecs.md` before any lane starts: the verdict shape of P1 (root, index, size, held),
which adminSys and atCGS read; and the profile names and where the declaration is read (atCGS's point 4), which PROFILE reads.

**Waves and gates.**

| Wave | What | Gate |
|---|---|---|
| W1 | PROOF alone: it can start now | lint, test, the P1 acceptance, `status` errors=0 |
| W2 | PROFILE, after atCGS's point 4 has landed | lint, test, the P2 acceptance |

Two lanes would edit `cli/expert.py` (PROOF the verify parser, PROFILE the push and pull parsers) and `orchestre/client.py`,
so the waves are sequential and no file is edited by two lanes at once. PROOF and PROFILE are not one lane because they have
no other file in common and P1 must not wait for P2.

Work for another Operating Space is not a lane: atCGS's point 4 and adminSys's `identity-profiles` are dependency tickets.

## 6. Decisions for the owner

| # | Question | Recommendation |
|---|---|---|
| D1 | Which command carries P1: `verify inclusion <repo>`, or a flag on `verify check`? | A new `verify inclusion <repo>`: `check` keeps meaning the ledger. |
| D2 | Does the output carry the audit path, so a node can check offline? | Yes, behind `--proof`: by default the verdict only, as `InclusionProof` keeps its path private. |
| D3 | P2 is blocked by atCGS's point 4: start P1 alone and ship it first? | Yes: P1 is the HTBS need (`htbs-on-atcgs` point 3), P2 follows. |
| D4 | An install with no declared profiles: admit everything, or refuse? | Admit everything: nothing changes until the owner declares. |
| D5 | Does `status` show the profile only when declared, or always? | Always, `identity_profile=all` when undeclared. |
