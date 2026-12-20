# sol

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-812ABAFC92B9C4E3`
> Repository: RPISEC/HackTheVote
> Original path: 2016/reversing/machines/sol/solve.py
> Source: https://github.com/RPISEC/HackTheVote/blob/266fab23b441169435aa9fbaa8814cf33250b293/2016/reversing/machines/sol/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2016
**Difficulty:** 

## Description

!/usr/bin/env python2 made easier, can now do it with two bytes and 14 00's, assuming some creativity in REing the design ... lol this is short

## Concept

!/usr/bin/env python2 made easier, can now do it with two bytes and 14 00's, assuming some creativity in REing the design ... lol this is short

## Objective

Use the documented sol script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- sol
- reverse_engineering

## Phases

### analysis: Review the documented script

!/usr/bin/env python2 made easier, can now do it with two bytes and 14 00's, assuming some creativity in REing the design ... lol this is short

**Expected:** The script's inputs and assumptions match the target.

### exploitation: sol

Run the documented sol script with challenge-specific values.

```python
#!/usr/bin/env python2
import sys
import os
from binascii import *

# made easier, can now do it with two bytes and 14 00's, assuming some
# creativity in REing the design
# ... lol this is short

while True:

	daily_iv = int(raw_input("IV? "),2)

	print "00%02x%02x" % (0xF & (daily_iv^8), (daily_iv>>4)^10) + "00"*13
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `RPISEC/HackTheVote`
- Path: `2016/reversing/machines/sol/solve.py`
- Commit: `266fab23b441169435aa9fbaa8814cf33250b293`
- URL: https://github.com/RPISEC/HackTheVote/blob/266fab23b441169435aa9fbaa8814cf33250b293/2016/reversing/machines/sol/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
