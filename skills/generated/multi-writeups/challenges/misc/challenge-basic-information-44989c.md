---
id: challenge-basic-information-44989c
name: Basic Information
description: Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.
category: misc
triggers: [basic information, general, unknown, basic, information]
tools: [file]
artifacts: [.key, .pem]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-30c05ee4df71
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Basic Information

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-30c05ee4df71.json` (`TECH-5015DFACBFA82DDD`)
**Source validation:** `imported`

## When to use

- Basic Information
- general
- Unknown

## Steps

### 1. Enumeration

To interact with this filesystem you need to install the GlusterFS client (sudo apt-get install glusterfs-cli). To list and mount the available volumes you can use: If you receive an error trying to mount the filesystem, you can check the logs in /var/log/glusterfs/ Errors mentioning certificates can be fixed by stealing the files (if you have access to the system): /etc/ssl/glusterfs.ca /etc/ssl/glusterfs.key /etc/ssl/glusterfs.ca.pem And storing them in your machine /etc/ssl or /usr/lib/ssl di

```bash
sudo gluster --remote-host={target_ip} volume list
# This will return the name of the volumes

sudo mount -t glusterfs {target_ip}:/ /mnt/
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
