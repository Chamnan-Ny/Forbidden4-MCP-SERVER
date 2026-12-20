# web/pixelpad

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-33A573BDDE41FB62`
> Repository: CloudTronUSA/codegate2026-writeups
> Original path: web/pixelpad.md
> Source: https://github.com/CloudTronUSA/codegate2026-writeups/blob/03a808133c21b217d4b56d02616ff70ae5d966ab/web/pixelpad.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

This challenge is a source-assisted web exploitation challenge built around a fake “staff review” workflow. At a high level, the app works like this: 1. a normal user creates an HTML note 2. the note can be submitted for staff review 3. a privileged staff bot opens the note 4. the staff workflow opens a staff-only export page 5. that export page renders a bitmap containing the flag 6. the review system measures that bitmap and stores a summary 7. that summary is returned to the unprivileged user through the normal review API So the vulnerbility is that the review system itself leaks measurements from a staff-only page, and we can control what region is measured (to produce the measurement). There is also an important fake flag clue in the source. In docker-compose.yml, the local development flag is: In server/lib/sheet.js, the real exported flag comes from process.env.FLAG, so the live s

## Concept

This challenge is a source-assisted web exploitation challenge built around a fake “staff review” workflow. At a high level, the app works like this: 1. a normal user creates an HTML note 2. the note can be submitted for staff review 3. a privileged staff bot opens the note 4. the staff workflow opens a staff-only export page 5. that export page renders a bitmap containing the flag 6. the review system measures that bitmap and stores a summary 7. that summary is returned to the unprivileged user through the normal review API So the vulnerbility is that the review system itself leaks measurements from a staff-only page, and we can control what region is measured (to produce the measurement). There is also an important fake flag clue in the source. In docker-compose.yml, the local development flag is: In server/lib/sheet.js, the real exported flag comes from process.env.FLAG, so the live s

## Objective

Reproduce the documented solution for web/pixelpad and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Final Solve

## Tools

python, file, docker

## Phases

### exploitation: Final Solve

Run it:

```bash
python3 solve.py {target_ip}
```

**Expected:** #!/usr/bin/env python3
import json
import random
import string
import sys
import time
from urllib import error, request

SYMBOLS = {
    "0": ["01110", "10001", "10011", "10101", "11001", "10001", "01110"],
    "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
    "2": ["01110", "10001", "00001", "01110", "10000", "10000", "11111"],
    "3": ["11111", "00001", "00010", "00110", "00001", "10001", "01110"],
    "4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"],
    "5": ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
    "6": ["00111", "01000", "10000", "11110", "10001", "10001", "01110"],
    "7": ["11111", "00001", "00001", "00010", "00100", "01000", "10000"],
    "8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"],
    "9": ["01110", "10001", "10001", "01111", "00001", "00010", "11100"],
    "a": ["00000", "00000", "01100", "00010", "01110", "10010", "01111"],
    "b": ["10000", "10000", "10110", "11001", "10001"

## Source

- Repository: `CloudTronUSA/codegate2026-writeups`
- Path: `web/pixelpad.md`
- Commit: `03a808133c21b217d4b56d02616ff70ae5d966ab`
- URL: https://github.com/CloudTronUSA/codegate2026-writeups/blob/03a808133c21b217d4b56d02616ff70ae5d966ab/web/pixelpad.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
