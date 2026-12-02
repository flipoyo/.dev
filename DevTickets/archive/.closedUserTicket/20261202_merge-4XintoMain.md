I forgot to merge the 4X branch into main before my colleagues did it on Main. There was a point of attention with libprint where i should have done it before him. Analyse this library, and see what needs to be done before i use cgitsync merge 4X into main


Owner, 2026-12-02, in conversation (filed as said): "first update agent, as newly integrated in DevSpecs. Then write DevPlanTickets that sync myself as ORX and you as DEV with an associated roadmap as was done for ComplexGitSync HT-BETA. I want to do the cgitsync merge myself to test it on the most complicated Operating Space i have for now"

Answers the same day, through AskUserQuestion:
- libprint: DEV pre-merges `main` into `cawaqs_4X` (4X's API, main's typo fixes), released as libprint 1.26, so the owner's merge fast-forwards libprint.
- The root's conflicts: the owner resolves them during `cgitsync merge 4X --into main --resolve --all-conflicts`, with DEV's resolution guide.
- cgitsync 8.18.1 derives a library's target for `main` as `cawaqs`: a request to ComplexGitSync, and the roadmap gates on its release.
- (update agent) A lane confined to the cawaqs root runs with `isolation: "worktree"`; a lane touching a library or `scripts` never runs in parallel.

Carried into the Merge4XIntoMain roadmap and its tickets LibprintReconcile, MergeRehearsal, CgsPinForMain (DEV1) and Merge4XIntoMain (ORX), and into dependency/CGS/HT-BETA-20261202_SharedMainLine.md.
