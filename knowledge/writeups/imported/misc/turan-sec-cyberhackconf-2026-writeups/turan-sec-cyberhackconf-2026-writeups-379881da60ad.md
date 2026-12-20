# Corrupted Terminal Emulator

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DD60BC95A34BDEAE`
> Repository: turan-sec/cyberhackconf-2026-writeups
> Original path: misc/corrupted-terminal/README.md
> Source: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/misc/corrupted-terminal/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Our AI terminal crashed during a critical update. The system is now in recovery mode. Can you navigate the broken system and unlock it? nc 7000

## Concept

Our AI terminal crashed during a critical update. The system is now in recovery mode. Can you navigate the broken system and unlock it? nc 7000

## Objective

Reproduce the documented solution for Corrupted Terminal Emulator and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 0 — Connect
- Step 1 — Decode `ls` Output
- Step 2 — Decode `cat` Output
- Step 4 — Assemble the Unlock Key

## Tools

netcat, python, file

## Phases

### analysis: Step 0 — Connect

You'll see a banner and terminal> prompt. Type help first.

```bash
nc  7000
```

### exploitation: Step 1 — Decode `ls` Output

Run: You'll see lines like: Each line is: base64( octal_bytes( real_filename ) )

Documented artifact:
terminal> ls

**Expected:** MTYyMTQ1MTQxMTQ0MTU1MTQ1MDU2MTY0MTcwMTY0
  ...

### exploitation: Step 2 — Decode `cat` Output

Run: The output contains noise lines, then:

Documented artifact:
terminal> cat kernel.log

**Expected:** [B2-BEGIN]
0100101101000101...
...
[B2-END]

[MD5] 0367343c43599c43fcc57da47a649901 [/MD5]

### analysis: Step 4 — Assemble the Unlock Key

After decoding all three files: Final unlock key: 32c8acd7d_fx

```python
import hashlib
A = "t3rm1nal"
B = "c0rrupt"
C = "d_fx"
key = hashlib.md5((A + B).encode()).hexdigest()[:8] + C
print(key)  # 32c8acd7d_fx
```

### flag_recovery: Step 5 — Unlock and Get Flag

Response:

Documented artifact:
terminal> unlock 32c8acd7d_fx

### flag_recovery: Step 5 — Unlock and Get Flag (command 2)

Response:

Documented artifact:
*** ACCESS GRANTED ***

Flag: <REDACTED_FLAG>

## Source

- Repository: `turan-sec/cyberhackconf-2026-writeups`
- Path: `misc/corrupted-terminal/README.md`
- Commit: `dfe53e6f25be99e66c21152e77343fad0cd1f590`
- URL: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/misc/corrupted-terminal/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
