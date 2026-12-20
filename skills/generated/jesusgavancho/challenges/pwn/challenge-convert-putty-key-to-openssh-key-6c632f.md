---
id: challenge-convert-putty-key-to-openssh-key-6c632f
name: convert putty key to openssh key
description: If you don’t have putty-tools on Linux, install it at first. If you use puttygen on Windows, install the PuTTYgen in the official page.
category: pwn
triggers: [convert putty key to openssh key, general, unknown, convert, putty, key, openssh]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-5da6214945d3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# convert putty key to openssh key

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-5da6214945d3.json` (`TECH-651074A1E5B584AE`)
**Source validation:** `imported`

## When to use

- convert putty key to openssh key
- general
- Unknown

## Steps

### 1. Install PuTTYgen

If you don’t have putty-tools on Linux, install it at first. If you use puttygen on Windows, install the PuTTYgen in the official page.

```bash
# Install in Linux
sudo apt install putty-tools
```

### 2. PuTTY to SSH Key

If you use puttygen on Linux, run the following command to convert PuTTY key to OpenSSH keys (private/public). If you use puttygen on Windows, follow these steps: 1. Open PuTTYgen. 2. Click on Conversions → Import key at the top menu. Then upload the PuTTY key file (.ppk). 3. After uploading, click on Conversions → Export OpenSSH key. 4. The OpenSSH private key will be downloaded.

```bash
# SSH private key
puttygen keyfile.ppk -O private-openssh -o id_rsa

# SSH public key
puttygen keyfile.ppk -O public-openssh -o id_rsa.pub
```

## Placeholders to review

`SSH`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
