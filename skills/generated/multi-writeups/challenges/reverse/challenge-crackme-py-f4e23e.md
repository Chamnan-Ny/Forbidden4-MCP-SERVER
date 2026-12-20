---
id: challenge-crackme-py-f4e23e
name: crackme-py
description: Public write-up for crackme-py.
category: reverse
triggers: [crackme-py, binary_patching, unknown]
tools: [cyberchef]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-picoctf-2021-writeups-b60c4877fbbe
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# crackme-py

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-picoctf-2021-writeups-b60c4877fbbe.json` (`TECH-47BEF68983AC49B8`)
**Source validation:** `imported`

## When to use

- crackme-py
- binary_patching
- Unknown

## Steps

### 1. Solving

Open up the source code:

```python
# Hiding this really important number in an obscure piece of code is brilliant!
# AND it's encrypted!
# We want our biggest client to know his information is safe with us.
bezos_cc_secret = "A:4@r%uL`M-^M0c0AbcM-MFE067d3eh2bN"

# Reference alphabet
alphabet = "!\"#$%&'()*+,-./0123456789:;?@ABCDEFGHIJKLMNOPQRSTUVWXYZ"+ \
            "[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~"
```

### 2. Solving (command 2)

Open up the source code:

```python
def decode_secret(secret):
    """ROT47 decode

    NOTE: encode and decode are the same operation in the ROT cipher family.
    """
```

### 3. Solving (command 3)

Open up the source code: Documented artifact: <REDACTED_FLAG>

## Placeholders to review

`AND`, `ABCDEFGHIJKLMNOPQRSTUVWXYZ`, `ROT47`, `NOTE`, `ROT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
