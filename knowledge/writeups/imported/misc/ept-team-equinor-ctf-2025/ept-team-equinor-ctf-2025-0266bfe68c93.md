# Even moar pixel perfect

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D6B886F4AB877451`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/onsite/Even moar pixel perfect/iku-toppene/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/onsite/Even%20moar%20pixel%20perfect/iku-toppene/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

There is a wall in the contest area which you can upload "videos" to, and for this challenge a new feature is added where you can upload a python script which has access to a FLAG environment variable, which you can use to produce a light show to leak the flag. We simply flashed a starting sequence to give us some time to start recording, and then flashed the binary of each letter one by one, with a empty frame inbetween to more easily space them. After this just record it (and spend like 45 minutes trying to decode it properly while thinking someone is going to snipe it from you) :) Since we didn't print any leading zeros, cyberchef gave the wrong output so i just wrote this script:

## Concept

There is a wall in the contest area which you can upload "videos" to, and for this challenge a new feature is added where you can upload a python script which has access to a FLAG environment variable, which you can use to produce a light show to leak the flag. We simply flashed a starting sequence to give us some time to start recording, and then flashed the binary of each letter one by one, with a empty frame inbetween to more easily space them. After this just record it (and spend like 45 minutes trying to decode it properly while thinking someone is going to snipe it from you) :) Since we didn't print any leading zeros, cyberchef gave the wrong output so i just wrote this script:

## Objective

Reproduce the documented solution for Even moar pixel perfect and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Flag

## Tools

python, cyberchef

## Phases

### exploitation: Solution

There is a wall in the contest area which you can upload "videos" to, and for this challenge a new feature is added where you can upload a python script which has access to a FLAG environment variable, which you can use to produce a light show to leak the flag. We simply flashed a starting sequence to give us some time to start recording, and then flashed the binary of each letter one by one, with a empty frame inbetween to more easily space them. After this just record it (and spend like 45 min

```py
raw = """
GRGRRRR
GRGRGRR
GGGGRGG
GGGRRG
GGRRRGR
GGRGGR
GGRGRG
GGRGGR
GGRGGG
GGRRRG
GGRRRRG
GGRRGRR
GGRGGR
GRGGGGG
GRGGGR
GRGGGGG
GRRRRGG
GGRRRR
GGRGGRR
GRRGGGG
GGGRGRG
GGGRRGR
GRGRRGG

GRGRRGG
GRGRRGG
GRGRRGG
GRGRRGG
GRGRRGG

GGRGGR
GGRGGG
GGRRRG
GGRRRRG
GGRRGRR
GGRGGR
GRGGGGG
GRGGGR
GRGGGGG
GRRRRGG
GGRRRR
GGRGGRR
GRRGGGG
GGGRGRG
GGGRRGR
GRGRRGG

GRRRGRG
GRGRRRR
GRGRGRR
GGGGRGG
GGGRRG

GGRGGR
GGRGGG
GGRRRG
GGRRRRG
GGRRGRR
GGRGGR
GRGGGGG
GRGGGR
GRGGGGG
GRRRRGG
GGRRRR

GRRRRGG
GGRRRR
GGRGGRR
GRRGGGG
GGGRGRG
GGGRRGR
GRGRRGG
GRGGGGG
GRGGGR
GRGGGGG
GGRGRR
GGRGGGR
GRRRGRR
GRGGGGG
GRGGGR
GRGGGGG
GRRGGRR
GGRRRG
GGRRGGG
GRRGRRR
GGGRGRR
GRRGRR
GRGGGGG
GRGGGR
GRGGGGG
GGRRGGR
GGRRRGG
GGRRGGR
GGRGGG
GGRRRGR
GGRRRR
GGRRGR
GGRGGG
GGRRRG
GGRRRGR
GGGGGRG
"""

for line in raw.split():
    # print(line)
    b = line.replace("R", "0").replace("G", "1")
    n = int(b, 2)
    c = chr(n)
    # print(n, c)
    print(c, end="")
```

**Expected:** import os, json

flag = os.getenv("FLAG")

red = [255, 0, 0]
green = [0, 255, 0]
trans = [0, 0, 0]
white = [255, 255, 255]

empty = [[trans] * 55, [trans]*55, [trans]*55, [trans]*55]

# start with flashing the middle two rows red and green alternating
arr = [
        [[trans] * 55, [red]*55, [green]*55, [trans]*55],
        [[trans] * 55, [green]*55, [red]*55, [trans]*55],
        [[trans] * 55, [red]*55, [green]*55, [trans]*55],
        [[trans] * 55, [green]*55, [red]*55, [trans]*55],
        [[trans] * 55, [red]*55, [green]*55, [trans]*55],
        [[trans] * 55, [green]*55, [red]*55, [trans]*55],
        [[trans] * 55, [red]*55, [green]*55, [trans]*55],
        [[trans] * 55, [green]*55, [red]*55, [trans]*55],
]

for c in flag:
    nr = ord(c)
    b = bin(nr)[2:] # string of binary digits

    line = []
    for _ in range(17): # offset to about our approximate X coordinate in the room (off by 1 sadly)
        line.append(trans)
    
    for digit in b:
        if digit == "0":

### flag_recovery: Flag

$ python3 dec2.py <REDACTED_FLAG>

**Expected:** ## Bilde (encodet `O`)

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/onsite/Even moar pixel perfect/iku-toppene/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/onsite/Even%20moar%20pixel%20perfect/iku-toppene/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
