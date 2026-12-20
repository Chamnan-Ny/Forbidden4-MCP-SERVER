# Comment Card

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-598D7986E72DCB56`
> Repository: AymenBoukadida/wolvctf-2026-pwn
> Original path: 03-comment-card/README.md
> Source: https://github.com/AymenBoukadida/wolvctf-2026-pwn/blob/2de6d96e78af4891940332612d4f21b1dd64ed49/03-comment-card/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Wolvctf 2026 Pwn
**Difficulty:** 

## Description

feedbackKiosk() calls printf(buffer) on our input. Our input is treated as the format string, so %s makes printf read memory as a string. The flag is stored in the global at 0x404040.

## Concept

feedbackKiosk() calls printf(buffer) on our input. Our input is treated as the format string, so %s makes printf read memory as a string. The flag is stored in the global at 0x404040.

## Objective

Reproduce the documented solution for Comment Card and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploit

## Tools

netcat, python

## Phases

### exploitation: Exploit

Send %7$s, four padding bytes, then the flag address. On x86-64, printf takes its first five values from registers. Stack values start at %6$, so our padding is 6 and our address is 7. %7$s reads the address and prints the flag.

```python
payload  = b'%7$s'
payload += b'AAAA'
payload += p64(0x404040)
```

## Source

- Repository: `AymenBoukadida/wolvctf-2026-pwn`
- Path: `03-comment-card/README.md`
- Commit: `2de6d96e78af4891940332612d4f21b1dd64ed49`
- URL: https://github.com/AymenBoukadida/wolvctf-2026-pwn/blob/2de6d96e78af4891940332612d4f21b1dd64ed49/03-comment-card/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
