---
id: challenge-add-and-delete-groups-in-linux-060627
name: add and delete groups in linux
description: Ussers who belong to sudo group can execute commands with sudo. To add a user to the sudo group, run the following command. After that, we can check the result.
category: pwn
triggers: [add and delete groups in linux, general, unknown, add, delete, groups, linux]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-475fd4a5f91f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# add and delete groups in linux

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-475fd4a5f91f.json` (`TECH-3F2205A809467F2C`)
**Source validation:** `imported`

## When to use

- add and delete groups in linux
- general
- Unknown

## Steps

### 1. Sudo Group

Ussers who belong to sudo group can execute commands with sudo. To add a user to the sudo group, run the following command. After that, we can check the result.

```bash
usermod -a -G sudo
```

### 2. Sudo Group (command 2)

Ussers who belong to sudo group can execute commands with sudo. To add a user to the sudo group, run the following command. After that, we can check the result.

```bash
# Switch to target user
su 
# List the user's privileges.
sudo -l
```

### 3. List Groups

We can see groups exist in Linux using the following commands.

```bash
cat /etc/group

groups
# List groups where the specific user in
groups
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
