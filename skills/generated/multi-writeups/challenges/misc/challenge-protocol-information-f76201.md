---
id: challenge-protocol-information-f76201
name: Protocol Information (8b5c5d)
description: Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.
category: misc
triggers: [protocol information, general, unknown, protocol, information]
tools: [nmap, python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-148791421fc2
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Protocol Information

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-148791421fc2.json` (`TECH-7F5253E12DCA6B15`)
**Source validation:** `imported`

## When to use

- Protocol Information
- general
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT STATE SERVICE REASON VERSION 10000/tcp open ndmp syn-ack Symantec/Veritas Backup Exec ndmp

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```bash
nmap -n -sV --script "ndmp-fs-info or ndmp-version" -p 10000  #Both are default scripts
```

### 3. Documented command 2

Run the documented command 2 and inspect its output.

```bash
msf5 > use exploit/unix/misc/distcc_exec
nmap -p 3632  --script distcc-cve2004-2687 --script-args="distcc-exec.cmd='id'"
```

### 4. Documented command 2

Run the documented command 2 and inspect its output.

```bash
nmap -n -sV --script enip-info -p 44818 
pip3 install cpppo
python3 -m cpppo.server.enip.list_services [--udp] [--broadcast] --list-identity -a
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
