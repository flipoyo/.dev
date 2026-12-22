# accessprofiles-local-variables-frozen — LocalVariables is done: the rule tw-orx codes against, and the two values it must give

*Created: 2026-12-22*

From ComplexGitSync, ticket HT-BETA_1-1_DEV3_LocalVariables_DevPlanTicket (DEV3, roadmap TowardsHTBS). For DEV2: adminSys's lane TW of AccessProfiles, which rewrites `tw-connect` once this plan and sshKeyGen's ProfileKeys are archived. Do not rely on this ticket before ComplexGitSync archives its plan.

The rule, frozen in ComplexGitSync AdditionalSpecs (section Local variables, L3), for each variable the first source that exists wins:
1. `cgitsync mount NAME=PATH`, or `NAME=PATH` on `bootstrap` and `initialise`, written in `.cgitsync/local-variables.toml` of the install (mode 0600, never pushed);
2. the environment value `CGS<NAME>`, `CGSDATA` for `DATA` (sudo resets the environment: export it inside the sudo call);
3. the default in the recipe's `local_var`;
4. `"."` for `DATA` only.

A value is relative to the install's root (`CGSHOME`), written with `/`; an absolute path is refused. So `tw-orx` gives the value that reaches `/data/twin/$TWX` from each install: `..` in the dev tree `/data/twin/$TWX/$TW-dev-$i`, and `../../../data/twin/$TWX` in the public tree `/home/$TWX/$TW-$i`, as your AccessProfiles D11 (a) states. The by-hand form is `CGSDATA=<path> pixi run cgitsync bootstrap <recipe> <target>` as `$TWX`.

Also frozen: cgitsync never creates, chmods or sets an ACL on a place it did not clone; `initialise`, `release load` in place and `pull --force` name a place outside the install and ask for confirmation, so `tw-orx` passes `--yes`; a State has the same hash whatever `DATA` is. `status`, `view-tree` and `--json` print `place=` beside the template.

*Transferred 2026-12-22 to adminSys: `adminSys_HT-BETA`, `DevTickets/shortTickets/accessprofiles-local-variables-frozen.md` (`transfer ticket`, from MetaDevSpace).*
