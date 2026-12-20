---
id: challenge-kenobi-tryhackme-room-writeup-5b2657
name: Kenobi tryhackme room writeup
description: nmap -p 445 --script=smb-enum-shares.nse,smb-enum-users.nse $ip enumeration result of p445 result shows 3 shares the anonymous share is accessible without any password
category: misc
triggers: [kenobi tryhackme room writeup, general, unknown, kenobi, tryhackme, room, writeup]
tools: [nmap, netcat, file, smbclient]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: akewakbiru-thm-writeups-bb1478c9a08d
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Kenobi tryhackme room writeup

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `akewakbiru-thm-writeups-bb1478c9a08d.json` (`TECH-63F8E7D90E7EA75B`)
**Source validation:** `imported`

## When to use

- Kenobi tryhackme room writeup
- general
- Unknown

## Steps

### 1. Enumerating port 445 (smb)

nmap -p 445 --script=smb-enum-shares.nse,smb-enum-users.nse $ip enumeration result of p445 result shows 3 shares the anonymous share is accessible without any password

```bash
smbclient //$ip/anonymous -> listing the directory reveal a log.txt file.
```

### 2. Enumerating port 445 (smb) (command 2)

nmap -p 445 --script=smb-enum-shares.nse,smb-enum-users.nse $ip enumeration result of p445 result shows 3 shares the anonymous share is accessible without any password

```bash
smbget -R smb://$ip/anonymous # downloads every file found in the share recursively to the local machine
```

### 3. Enumerating port 111 (rpcbind)

result shows that the /var directory is mountable

```bash
nmap -p 111 --script=nfs-ls,nfs-statfs,nfs-showmount {target_ip}
```

### 4. Enumerating port 111 (rpcbind) (command 2)

result shows that the /var directory is mountable

```bash
sudo mount $ip:/var /tmp
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
