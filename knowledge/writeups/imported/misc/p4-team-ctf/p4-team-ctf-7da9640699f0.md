# ransom, RE, 50pts

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-60EFE11BE92D8616`
> Repository: p4-team/ctf
> Original path: 2018-04-30-rhme3/ransom.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-04-30-rhme3/ransom.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2018 04 30 Rhme 3
**Difficulty:** 

## Description

Public 2018 04 30 rhme 3 write-up for ransom, RE, 50pts.

## Concept

Public 2018 04 30 rhme 3 write-up for ransom, RE, 50pts.

## Objective

Reproduce the documented solution for ransom, RE, 50pts and recover the flag.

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

**Expected:** Your car is taken hostage by REVENANTTOAD ransomware version DEBUG_a4fae86c.
To get your car back, send your user ID:
3835320719001400

and $1337 to the following rhme3coin address: 
[CENSORED].

Already paid? Then enter the received unlock code here:

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import serial, sys

s = serial.Serial("/dev/ttyUSB0", 115200, timeout = 2)
s.write("xxx\n")

for c in range("0123456789ABCDEF"):
    print s.read_until("here:")
    s.write(chr(c) + "\n")
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
2
It was a pleasure doing business with you.
Your car is now unlocked.
Here is a bonus:
3f2bf3eb080475048eee8103a52e0ef8
Have a nice day!

## Source

- Repository: `p4-team/ctf`
- Path: `2018-04-30-rhme3/ransom.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-04-30-rhme3/ransom.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
