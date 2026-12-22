# MOLO1 : partitions, droits d'écriture et niveaux de sécurité

Ce mapping ne cite que des rôles et des profils. TWi = `ht-<name>-<i>`.

## Partitions

Les deux disques sont en miroir RAID1 (mdadm), et chaque partition est en XFS, sans quotas.

| Point de montage | Taille | Contenu | Options actuelles |
|---|---|---|---|
| `/` | 147 G | système, `/etc`, `/usr/local` | rw, relatime |
| `/boot`, `/boot/efi` | 5 G, 0,5 G | démarrage | rw ; vfat pour l'EFI |
| `/var` | 782 G | `/var/twin` (sensible), `/var/lib/twin-keys`, journaux | rw, relatime |
| `/home` | 781 G | dossiers personnels des logins, des profils et des twins | rw, relatime |
| `/data` | 2,0 T | `/data/twin` (développement) | rw, relatime |
| `/tmp` | 16 G (tmpfs) | temporaire | nosuid, nodev |

## Niveaux de sécurité

N0 est le niveau le plus protégé. Le tableau indique qui peut écrire, puis qui peut lire en plus.

| Niveau | Zone | Partition | Écriture | Lecture en plus | Mécanisme |
|---|---|---|---|---|---|
| **N0 système** | `/etc`, `/etc/sudoers.d`, `/usr/local/bin`, `/usr/local/lib/tw`, `/boot` | `/`, `/boot` | root (ORX par sudo) | tous, sauf `sudoers.d` (root) et `orx-deploy-keys` (as-orx) | droits Unix |
| **N1 secrets du twin** | `/home/TWi/.ssh`, `.gnupg`, `.cgs` | `/home` | TWi | personne | 700, aucune ACL |
| **N2 données sensibles** | `/var/twin/TWi` | `/var` | TWi | as-orx (rX) | 750 + ACL |
| **N3 échange de clés** | `/var/lib/twin-keys/TWi` | `/var` | TWi | as-orx | 2750, groupe as-orx |
| **N4 développement** | `/data/twin/TWi` | `/data` | TWi, devx-TWi, as-devx, as-orx | — | 2770 + ACL |
| **N5 espace opérationnel du twin** | `/home/TWi` (dont `.config/*.cgs`) | `/home` | TWi, as-devx (le contenu, pas le dossier lui-même) | as-usrx | 700 + ACL |
| **N6 personnel** | `/home/<login>`, `/home/as-*` | `/home` | son propriétaire | personne | 700 |
| **N7 public** | `/tmp` | tmpfs | tous | — | 1777 |

## Qui atteint quel niveau

| Profil | N0 | N1 | N2 | N3 | N4 | N5 | N6 |
|---|---|---|---|---|---|---|---|
| ORX (as-orx + sudo) | écriture (sudo) | sudo | lecture | lecture | écriture | sudo | le sien |
| as-devx (DEV1, DEVj) | lecture | — | — | — | écriture | écriture du contenu | le sien |
| as-usrx | lecture | — | — | — | — | lecture | le sien |
| TWi (compte) | lecture | écriture | écriture | écriture | écriture | écriture | — |

Un profil n'agit sous l'identité TWi que par `tw-connect`, c'est-à-dire par sudo limité à `tw-serve`, et jamais par un shell.

## Durcissements proposés (non appliqués)

- **`/home` et `/data` :** ajouter les options de montage `nosuid,nodev`. `/data` reçoit du code de développement : `noexec` y est à évaluer.
- **`/var/twin` :** à isoler sur une partition propre, ou dans un volume chiffré (LUKS), si les données sensibles l'exigent.
- **Quotas XFS par twin :** sur `/data` et `/home` (aujourd'hui `noquota`), pour qu'un twin ne puisse pas remplir la partition commune.
- **Sauvegardes :** le RAID1 protège d'une panne de disque, mais pas d'une erreur ni d'un effacement. Il faut une sauvegarde hors de l'hôte pour N1, N2 et N5.

Planned on 2026-12-22 as [AccessProfiles](../../openTickets/HT-BETA_1-1_DEV2_AccessProfiles_DevPlanTicket.md) (owner: rank 1-1, host-wide profiles, `[[person]]` refused, asys takes over tw-connect, four asys verbs).
