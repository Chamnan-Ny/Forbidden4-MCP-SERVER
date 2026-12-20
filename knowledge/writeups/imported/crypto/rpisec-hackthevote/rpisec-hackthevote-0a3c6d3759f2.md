# TOPKEK

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-814EFC8981226103`
> Repository: RPISEC/HackTheVote
> Original path: 2016/crypto/topkek/sol/README.md
> Source: https://github.com/RPISEC/HackTheVote/blob/266fab23b441169435aa9fbaa8814cf33250b293/2016/crypto/topkek/sol/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2016
**Difficulty:** 

## Description

Public 2016 write-up for TOPKEK.

## Concept

Reproduce the documented solution for TOPKEK and recover the flag.

## Objective

Reproduce the documented solution for TOPKEK and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** TOP!! KEK! TOP! KEK!! TOP!!

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
TOP!! -> 11
KEK!  -> 0
TOP!  -> 1
KEK!! -> 00
TOP!! -> 11

= 11010011

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
#!/usr/bin/env python2
"""
Example solution for TOPKEK
"""

# Split up the kek string
with open('../handout/kek.txt') as f:
    kekked = f.read().split()

# Translating to binary
keks = {'KEK': '0', 'TOP': '1'}

# Convert to binary
binmsg = ''.join([keks[kek[:3]] * len(kek[3:]) for kek in kekked])

# Convert to ascii and print
print hex(int(binmsg, 2))[2:-1].decode('hex')
```

## Source

- Repository: `RPISEC/HackTheVote`
- Path: `2016/crypto/topkek/sol/README.md`
- Commit: `266fab23b441169435aa9fbaa8814cf33250b293`
- URL: https://github.com/RPISEC/HackTheVote/blob/266fab23b441169435aa9fbaa8814cf33250b293/2016/crypto/topkek/sol/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
