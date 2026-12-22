# Groups, logins and ACLs of the twins on a GATE

This tutorial explains how people reach a twin `TWi` (`ht-<name>-<i>`) on a GATE host, such as MOLO1. It names roles only: ORX, DEV1, DEVj, TWi. The mapping from role to login stays on the host, in a local file with mode 600.

## 1. Model

Logins never join a twin's groups by hand. Each login is given one profile, and the profile carries the rights.

| Profile | Includes | Roles |
|---|---|---|
| `as-orx` | as-devx, as-usrx | ORX |
| `as-devx` | as-usrx | DEV1, DEVj |
| `as-usrx` | none | users |

Linux cannot nest groups, so the inclusion is a **cascade of memberships**: an ORX login is a member of as-orx, as-devx and as-usrx.

Each profile is also a **user** of the same name:
- its password is locked (`passwd -l`), so nobody logs in as a profile;
- its primary group is the profile group;
- the user as-orx is a member of as-devx and as-usrx, and the user as-devx is a member of as-usrx.

Each twin has three groups:

| Group | Members | Gives |
|---|---|---|
| `TWi` | no human login | `/var/twin/TWi`, the sensitive data |
| `devx-TWi` | the account TWi, and the members of as-devx | `/data/twin/TWi`; `tw-connect` in dev mode |
| `usrx-TWi` | the members of as-usrx | `tw-connect` in usr mode |

## 2. ACLs in short

Classic Unix rights give a file one owner and **one** group. An ACL (access control list) gives rights to more named groups as well. That is how one twin directory is opened to as-devx and as-orx at once, with different rights.

```bash
getfacl <dir>                                  # read
setfacl -m g:as-devx:rwX <dir>                 # add a group (X: enter directories only)
setfacl -R -m g:as-devx:rwX <dir>              # the same, for everything inside
setfacl -R -d -m g:as-devx:rwX <dir>           # default ACL, inherited by new files
setfacl -x g:as-devx <dir>                     # remove one entry
setfacl -R -b <dir>                            # remove every ACL
```

A `+` at the end of the mode in `ls -l` (`drwxr-x---+`) shows that an ACL is set.

**Mask.** The group bits shown by `ls -l` are the ACL *mask*: the most any ACL entry can give. Running `chmod 700` on a file therefore cancels its ACLs. That is intended for private keys.

## 3. ACLs of a twin

| Directory | as-orx | as-devx | as-usrx |
|---|---|---|---|
| `/var/twin/TWi` | rX | none | none |
| `/data/twin/TWi` | rwX | rwX | none |
| `/home/TWi` (the directory itself) | via sudo | rX | rX |
| `/home/TWi/*` and `/home/TWi/.config` | via sudo | rwX | rX |
| `/home/TWi/.ssh`, `.gnupg`, `.cgs` | via sudo | none | none |

`/home/TWi/.config` holds the `.cgs` files that `tw-connect` bootstraps or recomposes.

Commands to open `/home/TWi`, run as root:

```bash
H=/home/ht-synthcase-1
setfacl    -m g:as-devx:rX,g:as-usrx:rX  "$H"     # the directory: enter and list, never group write
setfacl -d -m g:as-devx:rwX,g:as-usrx:rX "$H"     # inherited by what the twin creates later
for e in "$H"/* "$H"/.[!.]*; do                   # existing content, except the secrets
  case "${e##*/}" in .ssh|.gnupg|.cgs|.bash_history|.lesshst|.viminfo|'*'|'.[!.]*') continue ;; esac
  setfacl -R -m g:as-devx:rwX,g:as-usrx:rX "$e"
  [ -d "$e" ] && setfacl -R -d -m g:as-devx:rwX,g:as-usrx:rX "$e"
done
for s in .ssh .gnupg .cgs; do [ -e "$H/$s" ] && setfacl -R -b "$H/$s"; done
getfacl -p "$H" "$H/.config"                       # check
```

**Rules:**
- **Never give group write on the home directory itself.** sshd (StrictModes) refuses key logins when a home is group-writable, and the ACL mask counts as group bits.
- **Never put an ACL on `.ssh`, `.gnupg` or `.cgs`.** ssh refuses a private key that others can read, and `.cgs/.ukey` unlocks the secrets.
- **Set ACLs before removing anyone from a group**, so that nobody loses access in between.

## 4. Running as the twin

A profile never gets a shell as TWi. It runs only `tw-serve`, through `/etc/sudoers.d/tw-connect`:

```
%as-devx           ALL=(TWi : devx-TWi) NOPASSWD: /usr/local/lib/tw/tw-serve <name> <i> dev *
%as-usrx, %as-devx ALL=(TWi : usrx-TWi) NOPASSWD: /usr/local/lib/tw/tw-serve <name> <i> usr
```

The user command is `tw-connect <name> <i>` (usr mode) or `tw-connect <name> <i> dev <str>` (dev mode). It interprets `/home/TWi/.config/<name>.cgs` or `<name>-dev-<str>.cgs`.

ORX keeps full sudo.

## 5. Apply and check

One idempotent command applies the whole model on MOLO1:

```bash
sudo ./molo1-groups.sh            # dry run: lists the actions, changes nothing
sudo ./molo1-groups.sh --apply
```

Check the result:

```bash
getent group | grep -E '^(as-|devx-|usrx-|ht-)'
for u in as-orx as-devx as-usrx; do id "$u"; done
getfacl -p /var/twin/TWi /data/twin/TWi /home/TWi | grep -E 'as-'
```

People must log out and back in to see new groups.

## 6. Open points

- `asys apply` still writes `[[person]]` logins into `devx-TWi` and `usrx-TWi`. It must build these groups from the profiles instead.
- With profiles valid for the whole host, a member of as-devx is DEVX on every twin of that host.

Planned on 2026-12-22 as [AccessProfiles](../../openTickets/HT-BETA_1-1_DEV2_AccessProfiles_DevPlanTicket.md) (owner: rank 1-1, host-wide profiles, `[[person]]` refused, asys takes over tw-connect, four asys verbs).
