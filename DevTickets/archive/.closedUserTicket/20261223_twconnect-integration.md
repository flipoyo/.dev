# twconnect-integration — an integration test of `pixi run htbs tw-connect synthcase`, every case, with `ht-synthcase` private

*Created: 2026-12-23*

*From: the owner, in the session of 2026-12-23 (`write DevPlanTicket`).*

## What is needed

In the owner's words: "write a DevPlanTicket to have an integration test for htbs which aim at
mimicking all case for pixi run htbs tw-connect synthcase with ht-synthcase private. Me i own it and
i have all required ukey for the system. simulates a random usr without ukey, with ukey".

So: one integration test that runs the real `pixi run htbs tw-connect synthcase`, with the twin's
repository `gitlab:htas1/ht-synthcase` private, for three personas:

- **the owner**, who owns the twin and holds every key the system needs (a UniversalKey and the
  adminSys-secrets key);
- **a random user with no ukey**;
- **a random user with a ukey**.

## Why

The unit tests fake genkey, ssh, git and cgitsync through the runner. The runs of 2026-12-23 on two
machines found what they cannot: a `Host` block without `HostName`, a `Host molo1` block in lower
case, a uid shown in a genkey error. Only the real chain finds those.

Planned on 2026-12-23 as `openTickets/HT-BETA_1-1_TwConnectIntegration_DevPlanTicket.md`.
