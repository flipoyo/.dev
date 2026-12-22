# Ticket adminSys : architecture login / groupe / ACL des twins

Hôte : MOLO1. Ce ticket ne cite que des rôles (ORX, DEV1, DEVj, $TW-$i). La correspondance avec les logins reste en local.

## Objet

Prendre en compte dans la spec adminSys (`asys apply`, déclaration GATE) l'architecture appliquée sur MOLO1 le 21/12/2026.

## Architecture

- Trois profils emboîtés : as-orx ⊃ as-devx ⊃ as-usrx. Chacun est à la fois un utilisateur, avec un mot de passe verrouillé, et un groupe.
- `devx-$TW-$i` contient le compte TWi et les membres d'as-devx.
- `usrx-$TW-$i` contient les membres d'as-usrx.
- `$TW-$i` ne contient aucun login humain.
- Les accès aux dossiers sont donnés aux profils par ACL. Voir `tuto-groups-logins-acl.md` et `mapping-partitions-securite.md`.

## Demandé

- [ ] Réserver les noms `as-orx`, `as-devx` et `as-usrx`, comme utilisateurs et comme groupes.
- [ ] Faire produire par `asys apply` les membres de `devx-TWi` et `usrx-TWi` à partir des profils, et non plus des lignes `[[person]]`.
- [ ] Poser les ACL de `/home/TWi` : as-devx en lecture-écriture, as-usrx en lecture. Le dossier lui-même n'est jamais ouvert en écriture de groupe, et `.ssh`, `.gnupg` et `.cgs` restent sans ACL.
- [ ] Décider si `/home/as-devx` et `/home/as-usrx` s'ouvrent aux membres de leur groupe.
- [ ] Retirer de la spec les comptes de test DEVX et USRX, supprimés de MOLO1.
- [ ] Ajouter le tuto et le mapping de sécurité aux TUTOS adminSys.

## Clôture

- Un nouvel `asys apply` sur MOLO1 ne modifie ni les groupes ni les ACL.
- La simulation de `molo1-groups.sh` ne propose plus aucune action.

Planned on 2026-12-22 as [AccessProfiles](../../openTickets/HT-BETA_1-1_DEV2_AccessProfiles_DevPlanTicket.md) (owner: rank 1-1, host-wide profiles, `[[person]]` refused, asys takes over tw-connect, four asys verbs).
