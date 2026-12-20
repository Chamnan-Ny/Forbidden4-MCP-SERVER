---
id: challenge-sudo-admin-groups-f802cf
name: Sudo/Admin Groups
description: Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.
category: crypto
triggers: [sudo admin groups, general, unknown, sudo, admin, groups]
tools: [file, docker]
artifacts: [.conf]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-541a19a4e2a0
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Sudo/Admin Groups

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-541a19a4e2a0.json` (`TECH-392D1FB1D4275379`)
**Source validation:** `imported`

## When to use

- Sudo/Admin Groups
- general
- Unknown

## Steps

### 1. **PE - Method 1**

Sometimes, by default \(or because some software needs it\) inside the /etc/sudoers file you can find some of these lines: This means that any user that belongs to the group sudo or admin can execute anything as sudo. If this is the case, to become root you can just execute:

```bash
# Allow members of group sudo to execute any command
%sudo	ALL=(ALL:ALL) ALL

# Allow members of group admin to execute any command
%admin 	ALL=(ALL:ALL) ALL
```

**Expected:** sudo su

### 2. PE - Method 2

Find all suid binaries and check if there is the binary Pkexec: If you find that the binary pkexec is a SUID binary and you belong to sudo or admin, you could probably execute binaries as sudo using pkexec. Check the contents of: There you will find which groups are allowed to execute pkexec and by default in some linux can appear some of the groups sudo or admin. To become root you can execute: If you try to execute pkexec and you get this error: It's not because you don't have permissions but

```bash
find / -perm -4000 2>/dev/null
```

### 3. PE - Method 2 (command 2)

Find all suid binaries and check if there is the binary Pkexec: If you find that the binary pkexec is a SUID binary and you belong to sudo or admin, you could probably execute binaries as sudo using pkexec. Check the contents of: There you will find which groups are allowed to execute pkexec and by default in some linux can appear some of the groups sudo or admin. To become root you can execute: If you try to execute pkexec and you get this error: It's not because you don't have permissions but

```bash
cat /etc/polkit-1/localauthority.conf.d/*
```

### 4. PE - Method 2 (command 3)

Find all suid binaries and check if there is the binary Pkexec: If you find that the binary pkexec is a SUID binary and you belong to sudo or admin, you could probably execute binaries as sudo using pkexec. Check the contents of: There you will find which groups are allowed to execute pkexec and by default in some linux can appear some of the groups sudo or admin. To become root you can execute: If you try to execute pkexec and you get this error: It's not because you don't have permissions but

```bash
pkexec "/bin/sh" #You will be prompted for your user password
```

## Placeholders to review

`ALL`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
