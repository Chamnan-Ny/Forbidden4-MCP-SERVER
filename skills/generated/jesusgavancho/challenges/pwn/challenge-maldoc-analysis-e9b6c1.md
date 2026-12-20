---
id: challenge-maldoc-analysis-e9b6c1
name: maldoc analysis
description: Additionally, we can use CyberChef. Follow this steps: 1. Open CyberChef 2. Upload the suspicious doc file on CyberChef. 3. Use the "Strings" function to extract strings. 4. If you found obfuscated strings in the results, add the "Find / Replace" function to remove extra strings. 5. If necessary, add the "Drop bytes" function to remove extra bytes.
category: pwn
triggers: [maldoc analysis, general, unknown, maldoc, analysis]
tools: [python, strings, file, binwalk, exiftool, cyberchef]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-91baf5081f09
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# maldoc analysis

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-91baf5081f09.json` (`TECH-457B80CF39A8A676`)
**Source validation:** `imported`

## When to use

- maldoc analysis
- general
- Unknown

## Steps

### 1. Find Interesting Information

Additionally, we can use CyberChef. Follow this steps: 1. Open CyberChef 2. Upload the suspicious doc file on CyberChef. 3. Use the "Strings" function to extract strings. 4. If you found obfuscated strings in the results, add the "Find / Replace" function to remove extra strings. 5. If necessary, add the "Drop bytes" function to remove extra bytes.

```bash
strings example.doc
exiftool example.doc
binwalk -e example.doc
```

### 2. Dump Macros

If you don’t have oletools, install it first. To dump macros, run the following command.

```bash
# Install `oletools` module
python -m ven venv
source venv/bin/activate
pip install oletools
```

### 3. Dump Macros (command 2)

If you don’t have oletools, install it first. To dump macros, run the following command.

```bash
olevba -c example.doc
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
