# fail2ban-nftables — on Debian 13 fail2ban bans through nftables, which base does not install

*Created: 2026-12-16*

Found on MOLO1 (Molo1Takeover, Gate A). Debian 13 sets `banaction` to nftables in
`jail.d/defaults-debian.conf`. `base` installs fail2ban only, nftables is absent, so the jail runs
and counts bans but a ban may not be enforced. The owner checks with the fail2ban journal (errors
mentioning nft) and `iptables -S` (a `f2b` chain).

Wanted: nftables in the Debian `security` group of `os/debian/packages.ini`, or a `banaction` that
the host has; then a test that the group lists it. Check the RHEL group for the same gap.

**Confirmed on MOLO1, 2026-12-16 (owner-run, Debian 13).** Before: `nftables` inactive and no `nft`
command, no `f2b` chain in `iptables -S`, while the jail had counted one ban. Then
`apt-get install -y nftables` by hand and a restart of fail2ban: a test ban of the documentation
address 192.0.2.1 appeared in the `nft` ruleset (`BAN ENFORCED`), and its unban removed it
(`Currently banned: 0`). So the defect is real and the cause is the missing package. The install on
MOLO1 is a hand change that `asys` does not track, since `nftables` is in no group yet. A socket
error right after `systemctl restart fail2ban` was only the one second the server takes to open
it. The code fix is in 0.6.5: `nftables` is in the Debian `security` group, before `fail2ban`, with a
test. RHEL was read, not run: its `security` group has `firewalld`, which pulls nftables, so no
change there (not run on a real AlmaLinux host). The next `asys apply` on MOLO1 shows `= package
nftables`.

Closed 2026-12-16, adminSys 0.6.5.
