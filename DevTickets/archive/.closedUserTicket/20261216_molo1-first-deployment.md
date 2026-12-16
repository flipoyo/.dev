i want to be sure that HTB1 won't be destroyed by an implementation of the ticket. It is already partitioned and DEV1 built up its twin there. I can do wathever on MOLO1. So it may be wise to think this ticket as a first deployment test on MOLO1, mimicking ht-synthcase-1 in there with the proper distribution between ORX,DEVX and USRX among /var, /data, /home which are already in place on MOLO1. The partitioning was done before, so that some steps of adminSys may already be done. Update the HostTakeOver ticket to that objective and chek if it is compatible with the roadmap. You can change whatever you want in step 1 of the roadmap but not step0, for which we have to communicate with DEV1 who is in charge of it

Answers in the session, 2026-12-16:
- HTB1: split into its own ticket. HostTakeover = MOLO1 only, plus a read-only asys plan of HTB1 at the end as evidence; a new DEV2 ticket applies on HTB1 later, with only additive changes and DEV1 signing every line.
- MOLO1, partitioned by hand: survey, then apply. Every ~ line is written down as a finding for the HTB1 ticket, then applied.
- The mimic: i want to use ht-synth-case-1 on branch MOLO1 on which we will prototype the .cgs deployable on MOLO1 that mimics what was done on HTB1 but adapted to the user access rights. It will either step-up step0 afterwards or serve as a conformity check between step0 and step1

> **Closed — 2026-12-16.** HostTakeover is split and archived. Molo1Takeover (step 1, DEV2) is the
> first deployment test on MOLO1. Htb1Takeover (step 1, DEV2) takes HTB1 over later, with DEV1's
> agreement. ht-synthcase-1's branch `MOLO1` is the dependency ticket synthcase-molo1-cgs. The
> roadmap's step 1 is updated; step 0 is unchanged.
