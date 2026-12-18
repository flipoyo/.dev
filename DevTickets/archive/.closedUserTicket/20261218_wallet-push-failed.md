user@host:~/.cgs/sshKeyGen-20261214165330$ pixi run genkey wallet push
✨ Pixi task (genkey in default): python -m sshKeyGen wallet push: (make, load, export and list ssh keys (the sshKeyGen package's CLI))                                                  
genkey: bw failed: Cannot find file at /tmp/genkey-wallet-z5myq5uz/<uid>.crypt.ukey

It should tar.zip all ssh keys and git-crypt. and then trasfer to bw. I don't understand why it goes to tmp, and find nothing. everything lies in .cgs/.ukey !
---

*Closed 2026-12-18: carried into the plan WalletArchive (rank 1-1), with the owner answers asked while writing it.*
