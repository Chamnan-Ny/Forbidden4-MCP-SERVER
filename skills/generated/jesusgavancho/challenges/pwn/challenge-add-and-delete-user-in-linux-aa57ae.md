---
id: challenge-add-and-delete-user-in-linux-aa57ae
name: add and delete user in linux
description: We can use useradd or adduser command to add users in Linux.
category: pwn
triggers: [add and delete user in linux, general, unknown, add, delete, user, linux]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-a0026e806525
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# add and delete user in linux

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-a0026e806525.json` (`TECH-B034D56CC4F1D8E5`)
**Source validation:** `imported`

## When to use

- add and delete user in linux
- general
- Unknown

## Steps

### 1. Add Users

We can use useradd or adduser command to add users in Linux.

```bash
useradd 
adduser 

# -p: Specify password
useradd  -p 

# -u: Specify UID
# -g: Specify GID
useradd -u 1000 -g 1000
```

### 2. Delete Users

We can use userdel or deluser command to delete users in Linux.

```bash
userdel 
deluser 

# -r: Remove home directory and mail spool
userdel -r
```

### 3. List Users in Linux

To list users exist in Linux, run the following commands.

```bash
cat /etc/passwd
cat /etc/shadow
```

### 4. Allow Users to Run Commands as Root Privilege

Add users to the “sudo” group.

```bash
usermod -a -G sudo 

# Check the permissions
su 
sudo -l
```

## Placeholders to review

`UID`, `GID`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
