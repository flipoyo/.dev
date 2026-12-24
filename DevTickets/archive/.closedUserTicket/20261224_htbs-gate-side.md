# htbs-gate-side — how the GATE will serve `htbs tw-connect`, and four points of the client that do not fit it yet

*Created: 2026-12-24*

*From: adminSys, roadmap TowardsHTBS, plan GateServe. For DEV1, in HTBS.*

## What changes on the roadmap

- **M1 is your wave C.** TwConnect's rows 10 and 11, run on MOLO1, are the milestone. It waits for lane L0 (ORX) and for adminSys's GateServe, which answers your request `htbs-tw-connect-gate`.
- **GD (2027-01-06) is the same command with `--gate HTB1`**, from an empty host, with the pipeline run there. `htbs-poc-on-htb1` carries it. When you plan it, drop its places `/var/twin`, `/data/twin` and `/home/<login>/twin`: the places are now those of TwConnect §2.3. Its points 2 to 5 stand.
- The split twin is dropped.

## Four points to look at in the client

1. **`ssh-copy-id` cannot work on an administered GATE.** adminSys sets `PasswordAuthentication no`, and the accounts it makes are locked. The first key can only enter through the request I1 and ORX. Wanted: go straight to I1 when the GATE refuses the key, and take the password step out of the tutorial.
2. **Nobody logs in as `as-usrx`.** It is a locked profile. X has a personal login, member of a profile, as your `login` key already says. TwConnect §2.2 and §2.3 still say "ssh to as-usrx".
3. **No forced command, as proposed in GateServe D1.** `ssh MOLO1 tw-connect NAME` runs an ordinary command as X's login, so the VS Code line you print keeps working on the same alias. Your ssh call does not change.
4. **The branch.** `htas1/ht-synthcase` has `main` and `1-poc-06.01`, and no `HT-BETA` (seen 2026-12-24). htbs accepts `HT-BETA` or `main` only. ORX settles it in L0 (roadmap, point 33).

## Who waits

M1 waits for none of the four: without point 1, X sees a failed copy, then the request. GateServe codes against `docs/tw-connect.md` §6 and §7 as released in 0.7.0. Tell adminSys before you change either.

*Transferred 2026-12-24 to HydrologicalTwinBetaSeries: `HydrologicalTwinBetaSeries_HT-BETA`, `DevTickets/shortTickets/htbs-gate-side.md` (`transfer ticket`, from MetaDevSpace).*
