# 03 Spam Test

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A190DD60F522502F`
> Repository: r34w0k3n/huntress2025
> Original path: Challenges/Day 01/03 - Spam Test.md
> Source: https://github.com/r34w0k3n/huntress2025/blob/e8395f3ac8eff608ab82671ec61d68ab1e0e9867/Challenges/Day%2001/03%20-%20Spam%20Test.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Huntress 2025
**Difficulty:** 

## Description

Category: Warmups Author: John Hammond Again, rather self-explanatory. The flag was the MD5 hash of the Generic Test for Unsolicited Bulk Email string. Flag: <REDACTED_FLAG>

## Concept

Category: Warmups Author: John Hammond Again, rather self-explanatory. The flag was the MD5 hash of the Generic Test for Unsolicited Bulk Email string. Flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for 03 Spam Test and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

john

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** XJS*C4JDBQADN1.NSBN3*2IDNEN*GTUBE-STANDARD-ANTI-UBE-TEST-EMAIL*C.34X

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
>>> import hashlib
>>> print("<REDACTED_FLAG>" % hashlib.md5(b"XJS*C4JDBQADN1.NSBN3*2IDNEN*GTUBE-STANDARD-ANTI-UBE-TEST-EMAIL*C.34X").hexdigest())
<REDACTED_FLAG>

## Source

- Repository: `r34w0k3n/huntress2025`
- Path: `Challenges/Day 01/03 - Spam Test.md`
- Commit: `e8395f3ac8eff608ab82671ec61d68ab1e0e9867`
- URL: https://github.com/r34w0k3n/huntress2025/blob/e8395f3ac8eff608ab82671ec61d68ab1e0e9867/Challenges/Day%2001/03%20-%20Spam%20Test.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
