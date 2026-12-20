---
id: challenge-library-e02f9e
name: Library
description: Public tryhackme write-up for Library.
category: misc
triggers: [library, general, tryhackme]
tools: [gobuster, dirb, nikto, python, file, hydra]
artifacts: [.zip]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: chrispritchard-ctf-writeups-a16a9f3e8a0e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Library

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `chrispritchard-ctf-writeups-a16a9f3e8a0e.json` (`TECH-96722E313C4BE381`)
**Source validation:** `imported`

## When to use

- Library
- general
- TryHackMe

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** User-agent: rockyou Disallow: /

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```python
!/usr/bin/env python
import os
import zipfile

def zipdir(path, ziph):
    for root, dirs, files in os.walk(path):
        for file in files:
            ziph.write(os.path.join(root, file))

if __name__ == '__main__':
    zipf = zipfile.ZipFile('/var/backups/website.zip', 'w', zipfile.ZIP_DEFLATED)
    zipdir('/var/www/html', zipf)
    zipf.close()
```

### 3. Documented command 3

Run the documented command 3 and inspect its output. Documented artifact: Matching Defaults entries for meliodas on ubuntu: env_reset, mail_badpass, secure_path=/usr/local/sbin\:/usr/local/bin\:/usr/sbin\:/usr/bin\:/sbin\:/bin\:/snap/bin User meliodas may run the following commands on ubuntu: (ALL) NOPASSWD: /usr/bin/python* /home/meliodas/bak.py

## Placeholders to review

`ZIP_DEFLATED`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
