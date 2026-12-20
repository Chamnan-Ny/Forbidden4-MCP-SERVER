---
id: challenge-keygenme-py-15cc2a
name: keygenme-py
description: Instead of running the script right away, it is best practice to read the source code, right?
category: misc
triggers: [keygenme-py, encoding, unknown]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-picoctf-2021-writeups-40c7d4ce56ad
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# keygenme-py

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-picoctf-2021-writeups-40c7d4ce56ad.json` (`TECH-3B8DB93A7C20B68B`)
**Source validation:** `imported`

## When to use

- keygenme-py
- encoding
- Unknown

## Steps

### 1. Looking at the keygenme-trial.py

Instead of running the script right away, it is best practice to read the source code, right?

```python
# GLOBALS --v
arcane_loop_trial = True
jump_into_full = False
full_version_code = ""

username_trial = "FREEMAN"
bUsername_trial = b"FREEMAN"

key_part_static1_trial = "<REDACTED_FLAG>"
key_full_template_trial = key_part_static1_trial + key_part_dynamic1_trial + key_part_static2_trial
```

### 2. Looking at the keygenme-trial.py (command 2)

Instead of running the script right away, it is best practice to read the source code, right?

```python
username_trial = "FREEMAN"
bUsername_trial = b"FREEMAN"
```

### 3. Looking at the keygenme-trial.py (command 3)

Instead of running the script right away, it is best practice to read the source code, right?

```python
key_full_template_trial = key_part_static1_trial + key_part_dynamic1_trial + key_part_static2_trial
```

### 4. Dynamic key

To check the validity of the dynamic key, the following function is used (I split it):

```python
def check_key(key, username_trial):

    global key_full_template_trial

    if len(key) != len(key_full_template_trial):
        return False
    else:
        # Check static base key part --v
        i = 0
        for c in key_part_static1_trial:
            if key[i] != c:
                return False

            i += 1
```

### 5. Dynamic key (command 2)

To check the validity of the dynamic key, the following function is used (I split it):

```python
if key[i] != hashlib.sha256(username_trial).hexdigest()[4]:
    return False
else:
    i += 1

if key[i] != hashlib.sha256(username_trial).hexdigest()[5]:
    return False
else:
    i += 1

if key[i] != hashlib.sha256(username_trial).hexdigest()[3]:
    return False
else:
    i += 1

if key[i] != hashlib.sha256(username_trial).hexdigest()[6]:
    return False
else:
    i += 1

if key[i] != hashlib.sha256(username_trial).hexdigest()[2]:
    return False
else:
    i += 1

if key[i] != hashlib.sha256(username_trial).hexdigest()[7]:
    return False
else:
    i += 1

if key[i] != hashlib.sha256(username_trial).hexdigest()[1]:
    return False
else:
    i += 1

if key[i] != hashlib.sha256(username_trial).hexdigest()[8]:
    return False
```

## Placeholders to review

`GLOBALS`, `FREEMAN`, `REDACTED_FLAG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
