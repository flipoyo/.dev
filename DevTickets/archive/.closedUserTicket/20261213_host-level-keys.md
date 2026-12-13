# host-level-keys — one ssh key per (host, level), named with the machine tokens

*Created: 2026-12-13*

*From: atCGS, plan RolesClarification (HT-BETA 1-2)*

## What is needed

- `genkey --server` already writes one key per host. Name it per **(host, level)**, with the
  machine-level tokens **ORX, DEVX, USRX** that atCGS publishes as of 2.1.0 (table `[roles]` of
  its `spec/contracts.toml`).
- A machine key is **never** the same key as a repository deploy key (one per repository and
  role: OPX, DEV, USR). Both stay in the UniversalKey, under separate names.
- Nothing else changes: the UniversalKey bytes, IDSEED and the UID stay as they are.

## Why

A leaked key must open one repository at one role, or one host at one level, never both.

## Which atCGS ticket needs it, and whether it waits

RolesClarification (HT-BETA 1-2). It does not wait for this ticket.
