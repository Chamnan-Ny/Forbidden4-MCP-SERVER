---
id: challenge-web-tool-wfuzz-2a1343
name: Web Tool - WFuzz
description: Installed in Kali Github: https://github.com/xmendez/wfuzz
category: web
triggers: [web tool - wfuzz, general, unknown, web, tool, wfuzz]
tools: [file, git]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-68868b17de7a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Web Tool - WFuzz

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-68868b17de7a.json` (`TECH-2D74E1525EBCF21C`)
**Source validation:** `imported`

## When to use

- Web Tool - WFuzz
- general
- Unknown

## Steps

### 1. Installation

Installed in Kali Github: https://github.com/xmendez/wfuzz

```bash
pip install wfuzz
```

### 2. Encoders options

In order to use an encoder, you have to indicate it in the "-w" or "-z" option. Examples:

```bash
wfuzz -e encoders #Prints the available encoders
#Examples: urlencode, md5, base64, hexlify, uri_hex, doble urlencode
```

### 3. Encoders options (command 2)

In order to use an encoder, you have to indicate it in the "-w" or "-z" option. Examples:

```bash
-z file,/path/to/file,md5 #Will use a list inside the file, and will transform each value into its md5 hash before sending it
-w /path/to/file,base64 #Will use a list, and transform to base64
-z list,each-element-here,hexlify #Inline list and to hex before sending values
```

### 4. Bruteforce Directory/RESTful bruteforce

Arjun parameters wordlist

**Expected:** wfuzz -c -w /tmp/tmp/params.txt --hc 404 https://domain.com/api/FUZZ

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
