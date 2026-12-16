# fail2ban-nftables — on Debian 13 fail2ban bans through nftables, which base does not install

*Created: 2026-12-16*

Found on MOLO1 (Molo1Takeover, Gate A). Debian 13 sets `banaction` to nftables in
`jail.d/defaults-debian.conf`. `base` installs fail2ban only, nftables is absent, so the jail runs
and counts bans but a ban may not be enforced. The owner checks with the fail2ban journal (errors
mentioning nft) and `iptables -S` (a `f2b` chain).

Wanted: nftables in the Debian `security` group of `os/debian/packages.ini`, or a `banaction` that
the host has; then a test that the group lists it. Check the RHEL group for the same gap.
