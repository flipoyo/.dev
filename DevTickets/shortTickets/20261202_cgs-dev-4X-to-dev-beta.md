Owner, 2026-12-02, in conversation (filed as said): "cawaqs-dev-4X.cgs should become cawaqs-dev-beta.cgs and rely on ComplexGitSync HT-BETA. No need for HT-BETA-v9.0.2 anymore." The 4X line is closed after the merge into main, so the development workspace spec follows the ComplexGitSync HT-BETA line, not a release branch pin.

Touches `.config/cawaqs-dev-4X.cgs` (rename), the `cgs` environment pin (pixi.toml, pixi.lock), `install.sh`, the README install tables and every `-s -dev-4X` mention. To be planned with `write DevPlanTicket`.
