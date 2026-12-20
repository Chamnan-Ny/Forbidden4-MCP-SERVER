# CTF Crypto - PRNG Attacks (CTF-Era Techniques) - Time-Seeded PRNG Offset via Format-String Global Write (FireShell 2019)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BF2D0CFE7677541A`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/prng-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng-attacks.md#time-seeded-prng-offset-via-format-string-global-write-fireshell-2019
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `prng`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Server seeds srand((time(0)/10) + bet) where bet is a writable global. Use a format string primitive to set bet, then predict all subsequent rand() outputs offline with matching libc.

## Concept

Apply the documented Time-Seeded PRNG Offset via Format-String Global Write (FireShell 2019) technique when a challenge shows the same pattern.

## Objective

Apply the documented Time-Seeded PRNG Offset via Format-String Global Write (FireShell 2019) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Server seeds srand((time(0)/10) + bet) where bet is a writable global. Use a format string primitive to set bet, then predict all subsequent rand() outputs offline with matching li
- Time-Seeded PRNG Offset via Format-String Global Write (FireShell 2019)

## Tools

python

## Phases

### analysis: Recognize Time-Seeded PRNG Offset via Format-String Global Write (FireShell 2019)

Server seeds srand((time(0)/10) + bet) where bet is a writable global. Use a format string primitive to set bet, then predict all subsequent rand() outputs offline with matching libc.

### exploitation: Time-Seeded PRNG Offset via Format-String Global Write (FireShell 2019)

Apply the documented time-seeded prng offset via format-string global write (fireshell 2019) technique with challenge-specific parameters and inspect the result.

```python
# 1. Format-string: %Xc%Y$n  writes desired bet value at &bet (0x602020)
# 2. Locally: predict rand() with C stdlib
from ctypes import CDLL
libc = CDLL('libc.so.6')
libc.srand((int(time.time())//10) + bet_value)
predicted = [libc.rand() for _ in range(n)]
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/prng-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng-attacks.md#time-seeded-prng-offset-via-format-string-global-write-fireshell-2019

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
