---
id: challenge-vulnnet-internal-fe6dae
name: VulnNet internal
description: Public write-up for VulnNet internal.
category: crypto
triggers: [vulnnet internal, general, unknown, vulnnet, internal]
tools: [nmap, file, smbclient]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: slowdeb-tryhackme-3f32fbc25b4e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# VulnNet internal

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `slowdeb-tryhackme-3f32fbc25b4e.json` (`TECH-4859C1109D0AD321`)
**Source validation:** `imported`

## When to use

- VulnNet internal
- general
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
nmap -sV -sC -p- vulnet.thm -oN nmap.txt

-sV  →  Probe open ports to determine service
-sC  →  Scan using the default set of scripts
-p-  →  Scan all ports
-oN  →  Save the ouput of the scan in a file
vulnet.thm → ip address of the room
```

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```bash
smbclient -L //vulnet.thm/
```

### 3. Documented command 3

Run the documented command 3 and inspect its output.

```bash
smbclient //vulnet.thm/shares -u Anonymous

mget  →  to download files
```

### 4. Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** showmount -e

### 5. Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** mkdir /tmp/conf mount -t nfs -o id_address_of_room:/opt/conf /tmp/vuln -o nolock

### 6. Documented command 6

Run the documented command 6 and inspect its output.

```bash
./redis-cli -h vulnet.thm

auth B65Hx562F@ggAZ@F

keys *

get “internal flag”

lrange “authlist” 0 -4
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
