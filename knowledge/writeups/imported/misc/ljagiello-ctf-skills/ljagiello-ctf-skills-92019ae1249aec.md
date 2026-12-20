# Misc Field Notes - UTF-16 Endianness Reversal

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-77F116D325FE863D`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/field-notes.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/field-notes.md#ctfd-platform-navigation-no-browser
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Detect CTFd (curl -s "$CTF_URL/api/v1/" | head -5) and interact via API. Ask the user for their API token (CTFd Settings > Access Tokens) — it is not provided by default. Then use Authorization: Token $CTF_TOKEN header for all requests.

## Concept

Detect CTFd (curl -s "$CTF_URL/api/v1/" | head -5) and interact via API. Ask the user for their API token (CTFd Settings > Access Tokens) — it is not provided by default. Then use Authorization: Token $CTF_TOKEN header for all requests.

## Objective

Apply the documented CTFd Platform Navigation (No Browser) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Detect CTFd (curl -s "$CTF_URL/api/v1/" | head -5) and interact via API. Ask the user for their API token (CTFd Settings > Access Tokens) — it is not provided by default. Then use
- CTFd Platform Navigation (No Browser)
- (Cooked Books): CSV/spreadsheet numeric values (48-126) are ASCII character codes.
- ASCII in Numeric Data Columns
- (endians): Text "turned to Japanese" -- mojibake from UTF-16 endianness mismatch.
- UTF-16 Endianness Reversal

## Tools

curl, python, file, cyberchef

## Phases

### analysis: Recognize UTF-16 Endianness Reversal

(endians): Text "turned to Japanese" -- mojibake from UTF-16 endianness mismatch.

### exploitation: UTF-16 Endianness Reversal

Apply the documented utf-16 endianness reversal technique with challenge-specific parameters and inspect the result.

```python
# If encoded as UTF-16-LE but decoded as UTF-16-BE:
fixed = mojibake.encode('utf-16-be').decode('utf-16-le')
```

## Failed Approaches / Negative Results

- .

## Lessons Learned

- .

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/field-notes.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/field-notes.md#ctfd-platform-navigation-no-browser
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/field-notes.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/field-notes.md#ascii-in-numeric-data-columns
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/field-notes.md#utf-16-endianness-reversal

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
