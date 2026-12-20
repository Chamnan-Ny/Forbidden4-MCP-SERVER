---
id: challenge-github-dorks-99afd0
name: github dorks
description: Public write-up for github dorks.
category: pwn
triggers: [github dorks, general, unknown, github, dorks]
tools: [git, docker]
artifacts: [.json, .conf]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-6eeba494f0e3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# github dorks

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-6eeba494f0e3.json` (`TECH-C6988D4A45E37618`)
**Source validation:** `imported`

## When to use

- github dorks
- general
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
path:.env
path:.env passwd
path:.env password
path:.env secret

path:*.env api
path:*.env passwd
path:*.env password
path:*.env secret

path:config.* auth
path:config.* password
path:config.* passwd
path:config.* token
path:config.json password

"example.com" password
"example.com" passwd
"example.com" credential
"example.com" creds
```

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```bash
path:.htpasswd
```

### 3. Documented command 3

Run the documented command 3 and inspect its output.

```bash
path:wp-config.php
```

### 4. Documented command 4

Run the documented command 4 and inspect its output.

```bash
path:*.db
path:*.sqlite3
path:.pgpass
path:my.cnf
path:redis.conf
path:mongod.conf
```

### 5. Documented command 5

Run the documented command 5 and inspect its output.

```bash
path:.git-credentials
```

### 6. Documented command 6

Run the documented command 6 and inspect its output.

```bash
path:.bash_history
path:.bash_profile
path:.bashrc
path:.profile

path:.bashrc password
path:.bash_history root

path:etc/passwd
path:etc/shadow

path:password.*
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
