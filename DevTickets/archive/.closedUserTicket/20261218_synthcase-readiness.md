# synthcase-readiness — make ht-synthcase-1 able to receive a ticket, then transfer synthcase-molo1-cgs

*Created: 2026-12-16*

Owner, 2026-12-16, at the closing of Molo1Takeover: the project ht-synthcase-1 is not ready to
receive a ticket. Prepare a task for that in the roadmap. It should be DEV1's, but it is to be
allocated. The dependency ticket synthcase-molo1-cgs stays in `dependencies/`, and the task takes it
over once ht-synthcase-1 can receive it. MOLO1 readiness is validated: this task is outside
Molo1Takeover, which no longer waits for it.

What it holds:
- make ht-synthcase-1 able to receive a request: its Operating Space and its
  `DevTickets/shortTickets/` ready, and agreement on a branch `MOLO1` (roadmap open points 15 and
  18);
- then transfer synthcase-molo1-cgs (`transfer ticket`), whose D3 and D5 are answered;
- the adminSys half of the former lane C1, once the twin is installed on MOLO1: the worked example
  of ht-synthcase-1 on MOLO1 in `docs/06-data-on-a-host.md`, `TUTOS/Install-a-GATE.md` *Step 6. The
  TWINs* checked on a real twin, the acceptance row 9 of Molo1Takeover (release H1 restored byte for
  byte, nothing in a person's home but `/home/<login>/twin/<account>`, a fresh `asys plan` still
  `0 to add, 0 to change`), and `genkey where` as the twin's account finding `.cgs/.ukey`.

> **Closed — 2026-12-18** by D6 of Molo1FirstDemo (MetaDevSpace): ht-synthcase-1 now receives its
> tickets in MetaDevSpace's hosted space, under DEV1's standing agreement. Its adminSys half goes to
> the short ticket `synthcase-docs`.
