---
id: challenge-apache-conf-privilege-escalation-92aea6
name: apache conf privilege escalation
description: If we can modify the apache configuration file, we can update the web owner (www-data) to arbitrary user.
category: pwn
triggers: [apache conf privilege escalation, general, unknown, apache, conf, privilege, escalation]
tools: [netcat, file]
artifacts: [.conf]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-exploit-notes-e0cd1b635fac
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# apache conf privilege escalation

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-e0cd1b635fac.json` (`TECH-749585B76F24A580`)
**Source validation:** `imported`

## When to use

- apache conf privilege escalation
- general
- Unknown

## Steps

### 1. Investigation

If we can modify the apache configuration file, we can update the web owner (www-data) to arbitrary user.

```bash
ls -al /etc/apache2

-rwxrwxrwx  1 root root  7094 NOV 7  2023 apache2.conf
```

### 2. 1. Update Apache.Conf

First modify “apache.conf” file to change the web user with new one.

```bash
# These need to be set in /etc/apache2/envvars
User www-data
Group www-data
```

### 3. 4. Get a Shell

We need to start a listener in local terminal. Then access to the web page e.g. https://example.com/shell.php. We should get a shell as the desired user.

```bash
nc -lvnp 1234
```

## Placeholders to review

`NOV`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
