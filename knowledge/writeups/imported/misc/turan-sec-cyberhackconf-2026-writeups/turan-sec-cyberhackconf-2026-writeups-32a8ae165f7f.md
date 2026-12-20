# Aria

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-163B055C0CBFF36E`
> Repository: turan-sec/cyberhackconf-2026-writeups
> Original path: misc/aria/README.md
> Source: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/misc/aria/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

You found the IP of an abandoned server. When you connect, ARIA greets you — an AI that was shut down 1147 days ago. It's fragmented. Paranoid. It lies. But the flag is hidden inside it. Pass all its tests — before it fully breaks down. Files: src/server_uz.py, src/Dockerfile

## Concept

You found the IP of an abandoned server. When you connect, ARIA greets you — an AI that was shut down 1147 days ago. It's fragmented. Paranoid. It lies. But the flag is hidden inside it. Pass all its tests — before it fully breaks down. Files: src/server_uz.py, src/Dockerfile

## Objective

Reproduce the documented solution for Aria and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Act II — Rule change
- Act III — Memory
- Act IV — Logic word game
- Act V — Silence

## Tools

netcat, python, pwntools

## Phases

### analysis: Act II — Rule change

ARIA accepts a YES/NO answer then changes the rules mid-game. New task: count the set bits (1-bits) in the ASCII codes of ARIA: Answer: 10

Documented artifact:
A = 01000001 → 2 ones
R = 01010010 → 3 ones
I = 01001001 → 3 ones
A = 01000001 → 2 ones
Total = 10

### analysis: Act III — Memory

ARIA shows a string (e.g., MLVkSRNLM). Algorithm: reverse it, then base64 decode. ARIA then lies and says the flag starts with <REDACTED_FLAG>

```python
import base64
s = "MLVkSRNLM"
print(base64.b64decode(s[::-1]))  # → KERNEL
```

**Expected:** shows a string (e.

### analysis: Act IV — Logic word game

Two rules per round (5 rounds): 1. Your word must start with the last letter of ARIA's word 2. Your word must contain at least one letter from the Act III word (e.g., KERNEL) Example: ARIA says BINARY → last letter Y → you need a word starting with Y containing K/E/R/N/L. Answer: YELL (starts with Y, contains E and L) ✓ Automate with pwntools if needed:

```python
import itertools
words = open('/usr/share/dict/words').read().upper().splitlines()
def find_word(last_char, required_chars):
    for w in words:
        if w[0] == last_char and any(c in w for c in required_chars):
            return w
```

### analysis: Act V — Silence

ARIA asks you to send exactly 7 empty lines (SILENCE = 7 letters). Sending any non-empty input resets the counter. Sending 8+ lines disconnects you.

```python
for _ in range(7):
    r.sendline(b"")
```

### analysis: Act VI — Final

ARIA "crashes" and floods output with garbage. Hidden inside are [OK] entries. Extract them all, reverse each fragment, then concatenate in reverse order: Example fragments: }n3k0rb, _yd43rl4_s1, _t4hw, _ll1k, _tn4c_, u0y, {g4lf → reversed each: br0k3n}, 1s_4lr34dy_, wh4t_, k1ll_, _c4nt_, y0u, <REDACTED_FLAG> (Note: the flag inside the challenge uses fl4g{} format; the CTFd submission flag is CHC-prefixed below.)*

```python
import re
parts = re.findall(r'\[OK\] (\S+)', data)
flag = ''.join(p[::-1] for p in reversed(parts))
```

**Expected:** output with garbage.

## Source

- Repository: `turan-sec/cyberhackconf-2026-writeups`
- Path: `misc/aria/README.md`
- Commit: `dfe53e6f25be99e66c21152e77343fad0cd1f590`
- URL: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/misc/aria/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
