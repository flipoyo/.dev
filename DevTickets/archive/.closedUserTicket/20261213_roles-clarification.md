# roles-clarification — machine levels, repository roles and the Owner

*Created: 2026-12-02*

## The owner's request (verbatim)

> Roles are slightly different between atCgS and adminSys. It must be clarified if there is a
> need to distinguish FS role for physical machines and the ones for GitRepos. It would be
> more complex but an insurance for avoiding dataleaks and clarify who does what. For a server
> that is a GATE ORX, DEVX and USRX would be the various level of writing and executing on a
> machine among /var,/data,/home, while OPX,DEVX,USRX are credentials for gitRepo access. PUB
> has no execution writes only read public reports. It may also clarify or not the Key
> management and the various ids. At the end the owner of GitRepos are the most important,
> and may be related to ORX profiles not OPX. This profile was missing at the time of atCGS
> first implementation

## Abstract — the agent's opinion, a draft spec

**Yes, distinguish them: two axes and one root, not one ladder.** A repository role says what
someone may do to the *history* of a twin; a machine level says what someone may do to the
*files and processes* of a GATE. They protect different things, are enforced by different
systems (git remotes and deploy keys vs Unix accounts and ACLs) and are revoked differently.
One name for both is how data leaks: a GATE hosts several twins, and a level derived from "the
highest role on any hosted twin" gives the DEV of twin A write access to the data of twin B.
Above both sits the **Owner**, who is not a level at all: the key that signs every grant on
both axes.

```mermaid
graph TD
    OWN["Owner<br/>the pinned key (spec/opx.toml)<br/>signs grants, holds none by definition"]
    OWN -->|"signs the twin registers"| R["Repository axis — atCGS<br/>OPX · DEV · USR · PUB<br/>per twin, per repository"]
    OWN -->|"signs the GATE declarations"| M["Machine axis — adminSys<br/>ORX · DEVX · USRX<br/>per GATE, per twin directory"]
    R -.->|"derives, never widens:<br/>twin role → that twin's directory only"| M
    ID["one identity: UID (login + password → IDSEED)"] --> R
    ID --> M
    UK["UniversalKey: one key per (repo, role)<br/>and one per (host, level)"] --> R
    UK --> M
```

## 1. The vocabulary

Three words today mean two things each: `OPX` (the Owner and a project's operator), `DEV`/`USR`
(adminSys uses them for both axes), `DEVX`/`USRX` (the request uses them for both axes). The
proposal gives each token one meaning:

| Axis | Token | Means | Defined by | Enforced by |
|---|---|---|---|---|
| — | **Owner** | the root of trust: owns the GitHub repositories and the GATEs, signs every grant | atCGS pin (`spec/opx.toml`) | signatures checked by atCGS and adminSys |
| repository | **OPX** | operates a twin: bootstrap, release, admit/revoke in *that* twin's register | atCGS twin register | deploy keys, `cgitsync` through `@cgs` |
| repository | **DEV** | writes the twin's repositories (add, commit, push, branch, merge) | atCGS twin register | write deploy keys |
| repository | **USR** | reads the twin's repositories (status, fetch, pull) | atCGS twin register | read-only deploy keys |
| repository | **PUB** | no grant: reads what is published (`.omniscience`, public repositories, public reports) | absence of a grant | nothing to enforce |
| machine | **ORX** | runs a GATE: `/var`, services, the twin accounts; root through `sudo` | GATE declaration | Unix group, sudoers |
| machine | **DEVX** | writes and executes in one twin's working area on a GATE (`/data/<twin>`, `/home`) | GATE declaration, or derived (§3) | Unix group per twin, ACLs |
| machine | **USRX** | logs in and reads one twin's area and reports (`/home`, `/data/<twin>` read-only) | GATE declaration, or derived (§3) | Unix group per twin, ACLs |
| machine | *(none)* | PUB has no account on a GATE: it reads published reports, served from outside it | — | no account exists |

**The X suffix marks the machine axis, and only it.** The repository roles keep the names atCGS
already publishes (OPX, DEV, USR, PUB are its public interface since 1.14.0: renaming them is a
MAJOR, for no gain). So the request's "OPX, DEVX, USRX are credentials for gitRepo access" becomes
**OPX, DEV, USR**; DEVX and USRX are machine levels only. adminSys's table (ORX/DEV/USR) moves to
ORX/DEVX/USRX. This answers adminSys AsPackage D3.

## 2. The Owner is not ORX, and not OPX either

The request says the owner of the GitRepos "may be related to ORX profiles not OPX". The opinion
here goes one step further: **the Owner is neither level; it is what signs the levels.**

- In atCGS today the Owner *is* the pinned OPX key, and `OPX init PROJECT` also makes it OPX of
  each project. That merges two things: the trust root (one, forever, append-only pin) and an
  operator of a twin (many, revocable). A project OPX who is not the Owner already exists (TUTO 1),
  which shows the split is real.
- `pin.py` already states the principle: *the pin cannot be a line of the register: the register is
  verified against it*. The same holds on the machine side: a GATE declaration that grants ORX must
  be signed by something that is not itself a grant on that GATE.
- So: **Owner** = the pinned key; it *usually also holds* ORX on every GATE and OPX on every twin,
  each as an ordinary grant it signed for itself, and revocable like any other. Losing an ORX or an
  OPX is then an incident; losing the Owner key is a re-pin (the procedure the pin history exists
  for).
- In code, the word `OPX` stays the twin role; the Owner gets its own name in atCGS's specs and
  messages (`OPX init` keeps its command name, since it is public, but its documentation says "makes
  you the Owner, and OPX of the workspace").

## 3. How the two axes relate: derived, never widened

A machine level may be *derived* from a repository role, so that a person admitted to a twin can
work on the GATE that hosts it without a second request. The derivation is **per twin**:

| Role on twin T (atCGS) | Gives on a GATE hosting T (adminSys) |
|---|---|
| OPX | DEVX on T's area, plus the right to restart T's services; **not** ORX |
| DEV | DEVX on T's area (`/data/<T>`) |
| USR | USRX on T's area |
| PUB | nothing |

- **ORX is never derived.** It is granted explicitly, in the GATE declaration signed by the Owner.
  This replaces adminSys's "the highest profile wins", which is the leak the request fears: the
  highest role across *all* hosted twins, applied to the *whole* GATE.
- A GATE's directories are split per twin (`/data/<twin>`, one Unix group per twin and level), so
  DEVX on T is enforceable by a group, not by a promise.
- adminSys reads the roles from atCGS; it never writes them. atCGS needs a read interface for that
  (the JSON of `user-credential` is close: one verdict per repository and role).

## 4. Identities and keys

- **One identity per person**: the UID atCGS derives from login and password (IDSEED, shared with
  genkey). The Unix account name on a GATE is a readable name, bound to that UID in the GATE
  declaration; the UID is what is checked.
- **One key per (resource, level), never shared across axes.** Repository access uses one deploy key
  per (repository, role), as today; machine access uses one ssh key per (host, level), as
  `genkey --server` already writes. Both live in the UniversalKey. A leaked key then opens one
  repository at one role, or one host at one level, never both.
- adminSys installs **public** keys only (AsPackage §3.4); atCGS and sshKeyGen keep the private
  halves in the UniversalKey. Nothing changes there.

## 5. Where it is specified

The vocabulary spans atCGS, adminSys and sshKeyGen, so it needs one home that the other two cite:

- **atCGS** owns the identity and the role vocabulary of both axes (it already owns the pin and the
  registers): a new section in AdditionalSpecs, and the roles as data in `spec/contracts.toml`.
- **adminSys** owns the machine levels' *contents* (which directories, groups, ACLs) and cites atCGS
  for the names and the derivation.
- **sshKeyGen** owns the key naming per (host, level).

## 6. Consequences for atCGS

- No role is renamed; nothing breaks. The additions are MINOR: the Owner as a named concept, the
  machine-axis tokens in `spec/contracts.toml`, a read interface for adminSys.
- `OPX init` would stop granting the Owner OPX on a project implicitly, or keep it and say so: that
  is a behaviour change and a decision (D3).
- The registers stay per twin and hold repository roles only. Machine grants live in GATE
  declarations, signed by the Owner, outside atCGS's registers.

## 7. Decisions for the owner

- **D1 — Two axes or one.** Distinguish machine levels and repository roles (recommended here), or
  keep one ladder for both.
- **D2 — Spelling.** Repository OPX/DEV/USR/PUB unchanged and machine ORX/DEVX/USRX (recommended),
  or the request's spelling with DEVX/USRX on the repository side (a MAJOR of atCGS).
- **D3 — The Owner.** A distinct concept that signs grants (recommended), or the Owner *is* ORX.
  And whether `OPX init PROJECT` keeps granting the Owner OPX implicitly.
- **D4 — Derivation.** Per-twin derivation with ORX never derived (recommended), adminSys's "highest
  profile wins", or no derivation at all (every machine grant explicit).
- **D5 — Home of the spec.** atCGS (recommended), a new shared repository, or DevSpec.

## 8. Found while writing this

- adminSys AsPackage §3.3 writes `/dat` for ORX and `/data` for DEV: one of them is a typo.
- GX4G's own definitions of ORX, DEVX and USRX were not read here (not mounted in this tree); the
  proposal must be checked against them before it is planned.

*Closed 2026-12-13: planned as openTickets/HT-BETA_1-2_RolesClarification_DevPlanTicket.md.*
