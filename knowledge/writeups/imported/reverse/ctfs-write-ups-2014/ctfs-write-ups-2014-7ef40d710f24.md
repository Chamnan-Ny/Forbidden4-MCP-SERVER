# Pwnium CTF 2014: Kernel Land

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B569DB15A1510124`
> Repository: ctfs/write-ups-2014
> Original path: pwnium-ctf-2014/kernel-land/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/pwnium-ctf-2014/kernel-land/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Pwnium CTF 2014
**Difficulty:** 

## Description

The algorithm is described in timer_tick and the data is in the global variable flag. Calculate the flag as follows:

## Concept

The algorithm is described in timer_tick and the data is in the global variable flag. Calculate the flag as follows:

## Objective

Reproduce the documented solution for Pwnium CTF 2014: Kernel Land and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

python

## Phases

### analysis: Write-up

The algorithm is described in timer_tick and the data is in the global variable flag. Calculate the flag as follows:

```python
flag_data =[
0x49, 0x74, 0x6F, 0x66, 0x72, 0x6A, 0x78, 0x62, 0x32, 0x60, 0x2E,
0x2E, 0x63, 0x2E, 0x32, 0x2E, 0x36, 0x30, 0x33, 0x31, 0x5D, 0x67,
0x36, 0x62, 0x31, 0x67, 0x67, 0x30, 0x5E, 0x29, 0x62, 0x31, 0x31,
0x63, 0x62, 0x5E, 0x5E, 0x2D, 0x5D, 0x7A]

for i in range(1, 4):
    for x in range(len(flag_data)):
        flag_data[x] = ((flag_data[x]^i)+1) % 256

print "".join(map(chr, flag_data))
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `pwnium-ctf-2014/kernel-land/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/pwnium-ctf-2014/kernel-land/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
