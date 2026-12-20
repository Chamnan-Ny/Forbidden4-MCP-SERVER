# L3aky Canvas

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F57523680328ACAD`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: web/l3aky-canvas/solution/README.md
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/web/l3aky-canvas/solution/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

This challenge has 2 bugs. A path-traversal file read and a one-byte arbitrary write. Use them together to patch the login check inside the running server. First read /proc/self/maps to beat ASLR, patch the sete in auth_check to setne through /proc/self/mem with a single byte write, then log in with any credentials. The moderator page then lists the rooms and reveals the flag's randomly named file. Use the same file read to finally read the flag.

## Concept

This challenge has 2 bugs. A path-traversal file read and a one-byte arbitrary write. Use them together to patch the login check inside the running server. First read /proc/self/maps to beat ASLR, patch the sete in auth_check to setne through /proc/self/mem with a single byte write, then log in with any credentials. The moderator page then lists the rooms and reveals the flag's randomly named file. Use the same file read to finally read the flag.

## Objective

Reproduce the documented solution for L3aky Canvas and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1

## Tools

strings, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `web/l3aky-canvas/solution/README.md`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/web/l3aky-canvas/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
