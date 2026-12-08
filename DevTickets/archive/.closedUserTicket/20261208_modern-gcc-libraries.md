# modern-gcc-libraries

*Owner, 2026-12-08, in session, after the GitLab CI failed on libgc's
sparse spTest.c with the gcc image now at gcc 15.*

> do the gitlab correction first, then go on the latest .cgs/cawaq and write
> the cleanest option as a Ticket. I'll prefer the cleanest even though it
> implies multiple libraries

Answers given while planning (2026-12-08): the code must compile with gcc 15
and later with no `-std` flag, gcc 13 included, and the gcc 13 pin is lifted
from `pixi.toml` and the CI afterwards. Neither a CI built by pixi nor the
901 `-Wall` warnings belong to this request.

Planned in HT-BETA_1-1_ModernGcc_DevPlanTicket.md.
