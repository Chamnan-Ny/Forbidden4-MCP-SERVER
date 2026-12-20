# BlockSynergy — live run results

Target: `10.129.246.255` (HTB lab, machines SG VPN)
Date: 2026-11-08

## Flags (read from the live target)

- User: `c3990d764fad36a1b05e6d3d95c80166` (read as `walter`, `/home/walter/user.txt`)
- Root: `d6d3de0484779bbc67159af6991c2fda` (read via SUID `/opt/staging/.diag`, `euid=0`)

## Chain used

1. Forged `Blockchain_Reward` transaction to top up a fresh wallet, unlocking VIP.
2. VIP node tester SSRF via redirector on `10.10.14.76:8081` -> `127.0.0.1:8080/admin/...`, shell injection in `target=` -> shell as `walter`.
3. Hank contract debug-log path traversal (`__meta__.log_file = ../../../../home/hank/.ssh/authorized_keys`) -> SSH key added for `hank`.
4. Restore-daemon symlink/inotify race: `/var/restore_work/_opt_staging.tar.gz` -> hank file, swap malicious tarball after checksum read -> SUID root helper at `/opt/staging/.diag`.

## Cleanup performed

- `/opt/staging/.diag` removed (verified absent).
- Injected `hank` `authorized_keys` removed; local private key/wallet deleted.
- Hank-side `malicious/restore_payload/race` files removed; `/var/restore_work` left empty.
- Local redirector/relay/HTTP listeners stopped.
