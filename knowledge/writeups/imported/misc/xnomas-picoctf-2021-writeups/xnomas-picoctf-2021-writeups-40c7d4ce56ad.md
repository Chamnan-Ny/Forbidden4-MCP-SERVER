# keygenme-py

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3B8DB93A7C20B68B`
> Repository: xnomas/PicoCTF-2021-Writeups
> Original path: keygenme-py/README.md
> Source: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/keygenme-py/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Instead of running the script right away, it is best practice to read the source code, right?

## Concept

Instead of running the script right away, it is best practice to read the source code, right?

## Objective

Reproduce the documented solution for keygenme-py and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Looking at the keygenme-trial.py
- Looking at the keygenme-trial.py (command 2)
- Looking at the keygenme-trial.py (command 3)
- Dynamic key

## Phases

### analysis: Looking at the keygenme-trial.py

Instead of running the script right away, it is best practice to read the source code, right?

```py
# GLOBALS --v
arcane_loop_trial = True
jump_into_full = False
full_version_code = ""

username_trial = "FREEMAN"
bUsername_trial = b"FREEMAN"

key_part_static1_trial = "<REDACTED_FLAG>"
key_full_template_trial = key_part_static1_trial + key_part_dynamic1_trial + key_part_static2_trial
```

### analysis: Looking at the keygenme-trial.py (command 2)

Instead of running the script right away, it is best practice to read the source code, right?

```py
username_trial = "FREEMAN"
bUsername_trial = b"FREEMAN"
```

### analysis: Looking at the keygenme-trial.py (command 3)

Instead of running the script right away, it is best practice to read the source code, right?

```py
key_full_template_trial = key_part_static1_trial + key_part_dynamic1_trial + key_part_static2_trial
```

### analysis: Dynamic key

To check the validity of the dynamic key, the following function is used (I split it):

```py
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

### analysis: Dynamic key (command 2)

To check the validity of the dynamic key, the following function is used (I split it):

```py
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

## Source

- Repository: `xnomas/PicoCTF-2021-Writeups`
- Path: `keygenme-py/README.md`
- Commit: `efe24043674b05bc524142d193a3d70ab2c4f148`
- URL: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/keygenme-py/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
