---
id: challenge-lfi2rce-via-eternal-waiting-53d6e7
name: LFI2RCE via Eternal waiting
description: By default when a file is uploaded to PHP (even if it isn't expecting it), it will generate a temporary file in /tmp with a name such as php[a-zA-Z0-9]{6}, although I have seen some docker images where the generated files don't contain digits. In a local file inclusion, if you manage to include that uploaded file, you will get RCE. Note that by default PHP only allows to upload 20 files in a single request (set in /etc/php//apache2/php.ini): Also, the number of potential filenames are 62\*62\*62\*62\*62\*62 = 56800235584
category: web
triggers: [lfi2rce via eternal waiting, lfi, unknown, lfi2rce, eternal, waiting]
tools: [file, docker]
artifacts: [.ini]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-0a4074717089
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# LFI2RCE via Eternal waiting

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-0a4074717089.json` (`TECH-D49A3AC1C53865EC`)
**Source validation:** `imported`

## When to use

- LFI2RCE via Eternal waiting
- lfi
- Unknown

## Steps

### 1. Basic Information

By default when a file is uploaded to PHP (even if it isn't expecting it), it will generate a temporary file in /tmp with a name such as php[a-zA-Z0-9]{6}, although I have seen some docker images where the generated files don't contain digits. In a local file inclusion, if you manage to include that uploaded file, you will get RCE. Note that by default PHP only allows to upload 20 files in a single request (set in /etc/php//apache2/php.ini): Also, the number of potential filenames are 62\*62\*62 Documented artifact: ; Maximum number of files that can be uploaded via a single request max_file_uploads = 20

### 2. Eternal wait technique

In this technique we only need to control a relative path. If we manage to upload files and make the LFI never end, we will have "enough time" to brute-force uploaded files and find any of the ones uploaded. Pros of this technique: You just need to control a relative path inside an include Doesn't require nginx or unexpected level of access to log files Doesn't require a 0 day to cause a segmentation fault Doesn't require a path disclosure The main problems of this technique are: Need a specific

```bash
php -a # open php cli
include("/sys/kernel/security/apparmor/revision");
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
