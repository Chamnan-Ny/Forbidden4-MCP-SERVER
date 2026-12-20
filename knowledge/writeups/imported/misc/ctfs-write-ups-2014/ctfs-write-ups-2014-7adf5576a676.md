# ASIS Cyber Security Contest Finals 2014: XORQR

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2B911F2AD5B92CDD`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-finals-2014/xorqr/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/xorqr/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Asis CTF Finals 2014
**Difficulty:** 

## Description

_This write-up is made by Steven of the HacknamStyle CTF team._ This challenge sends, after you send "START", a blob of text consisting of "-" and "+" characters formatted in a square, such as this one: This blob represents a QR code where each character represents either a white or black pixel. The QR code is mangled so that some rows and columns have been inverted. With information from wikipedia about QR codes we can see that the QR code can be restored by making sure that the Position and Alignment patterns are shown correctly. After that, it's just a matter of decoding the restored QR code and submitting the decoded text. After 15 rounds or so, where the server sometimes injects "?" ins

## Concept

_This write-up is made by Steven of the HacknamStyle CTF team._ This challenge sends, after you send "START", a blob of text consisting of "-" and "+" characters formatted in a square, such as this one: This blob represents a QR code where each character represents either a white or black pixel. The QR code is mangled so that some rows and columns have been inverted. With information from wikipedia about QR codes we can see that the QR code can be restored by making sure that the Position and Alignment patterns are shown correctly. After that, it's just a matter of decoding the restored QR code and submitting the decoded text. After 15 rounds or so, where the server sometimes injects "?" ins

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Finals 2014: XORQR and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

netcat

## Phases

### analysis: Write-up

_This write-up is made by Steven of the HacknamStyle CTF team._ This challenge sends, after you send "START", a blob of text consisting of "-" and "+" characters formatted in a square, such as this one: This blob represents a QR code where each character represents either a white or black pixel. The QR code is mangled so that some rows and columns have been inverted. With information from wikipedia about QR codes we can see that the QR code can be restored by making sure that the Position and Al

Documented artifact:
-+++++-+---++-+-----+
-------++--++-+++++++
--+++--++--++-++---++
--+++--++--++-++---++
--+++--++-----++---++
-------++++---+++++++
-+++++-++-----+-----+
+-----++---+---+++++-
+-+--+--+--+-+-------
-+++-++-++--+--+++--+
-+++-+-++++-+--+++++-
+--++-++--++++-+--+--
++--++--+--+++-++-++-
+-----+++-+-+-++++---
-+++++-++--+++---++-+
-------++-++++-+++++-
--+++--+--++-------++
--+++--+---++++++-++-
--+++--+++-++++++-+-+
-------+--+++-+-+--++
-+++++-+--++++-++-+-+

**Expected:** Congratulations! The flag is ASIS_68d47fab03368ff94025a4f4a1dabf0f

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-finals-2014/xorqr/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/xorqr/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
