# crackme-py

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-47BEF68983AC49B8`
> Repository: xnomas/PicoCTF-2021-Writeups
> Original path: crackme_py/README.md
> Source: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/crackme_py/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for crackme-py.

## Concept

Reproduce the documented solution for crackme-py and recover the flag.

## Objective

Reproduce the documented solution for crackme-py and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solving
- Solving (command 2)
- Solving (command 3)

## Tools

cyberchef

## Phases

### analysis: Solving

Open up the source code:

```py
# Hiding this really important number in an obscure piece of code is brilliant!
# AND it's encrypted!
# We want our biggest client to know his information is safe with us.
bezos_cc_secret = "A:4@r%uL`M-^M0c0AbcM-MFE067d3eh2bN"

# Reference alphabet
alphabet = "!\"#$%&'()*+,-./0123456789:;?@ABCDEFGHIJKLMNOPQRSTUVWXYZ"+ \
            "[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~"
```

### analysis: Solving (command 2)

Open up the source code:

```py
def decode_secret(secret):
    """ROT47 decode

    NOTE: encode and decode are the same operation in the ROT cipher family.
    """
```

### analysis: Solving (command 3)

Open up the source code:

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `xnomas/PicoCTF-2021-Writeups`
- Path: `crackme_py/README.md`
- Commit: `efe24043674b05bc524142d193a3d70ab2c4f148`
- URL: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/crackme_py/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
