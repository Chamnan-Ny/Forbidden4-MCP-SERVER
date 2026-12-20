# BlockSynergy — live run notes (2026-11-08)

Target: `10.129.246.255` (HTB lab, authorized)
VPN: `machines_sg-1.ovpn` (`tun0` = `10.10.14.76`)

## Flags (read from this live instance)

- User: `c3990d764fad36a1b05e6d3d95c80166` — `/home/walter/user.txt`
- Root: `d6d3de0484779bbc67159af6991c2fda` — `/root/root.txt`

## Chain used

1. Forged a `Blockchain_Reward` transaction to a fresh wallet, loaded the wallet, and unlocked VIP.
2. Registered a VIP node pointing at a local redirector (`10.10.14.76:8081`) that redirected to
   `http://127.0.0.1:8080/admin/...`. Command injection in the ping `target` userinfo gave a
   `walter` reverse shell.
3. Used the smart-contract debug `on_claim` log hook with path traversal to append a generated
   Ed25519 key to `/home/hank/.ssh/authorized_keys`, then SSH'd as `hank`.
4. Won the restore TOCTOU: symlinked `/var/restore_work/_opt_staging.tar.gz` to a hank-owned file,
   triggered `/opt/staging/restore`, and atomically swapped a malicious tar into place after the
   checksum reader closed but before `tar -C /` reopened the archive. Extraction produced a
   root-owned SUID bash at `/opt/staging/.diag`, used to read `/root/root.txt`.

## Cleanup performed

- Removed `/opt/staging/.diag`; `/opt/staging` is back to just `smart_contracts`.
- Removed our injected key line from `/home/hank/.ssh/authorized_keys` (left other entries alone).
- Removed hank-side archives/logs and `/var/restore_work/_opt_staging.tar.gz`.
- Stopped local listeners on 8081/8082/8083/4445 and closed the reverse shell.
- Deleted the local wallet and generated SSH private key.

No passwords, private keys, or FTP credentials are recorded here.
