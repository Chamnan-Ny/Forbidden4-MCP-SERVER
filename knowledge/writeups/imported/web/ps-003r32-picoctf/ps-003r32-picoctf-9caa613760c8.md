# WebDecode

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6D2C794203F43440`
> Repository: PS-003R32/picoCTF
> Original path: picoCTF-2024/Web-Exploitation/WebDecode.md
> Source: https://github.com/PS-003R32/picoCTF/blob/bcaf80b370d938d63f2b924f648d681ce5fd96da/picoCTF-2024/Web-Exploitation/WebDecode.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

Do you know how to use the web inspector? Start searching here to find the flag Right click and go to View page source. Here you will have three navigation links home, about, contact. Now navigate to each of the link and find any clues. You will notice theres not much in the source code. But look at the source of the about section. we have a base64 encoded text which might be our flag. Use the command line utility for base64 to decode the text. Theres the flag. Flag:

## Concept

Do you know how to use the web inspector? Start searching here to find the flag Right click and go to View page source. Here you will have three navigation links home, about, contact. Now navigate to each of the link and find any clues. You will notice theres not much in the source code. But look at the source of the about section. we have a base64 encoded text which might be our flag. Use the command line utility for base64 to decode the text. Theres the flag. Flag:

## Objective

Reproduce the documented solution for WebDecode and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
echo "cGljb0NURnt3ZWJfc3VjYzNzc2Z1bGx5X2QzYzBkZWRfZjZmNmI3OGF9" | base64 -d
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `PS-003R32/picoCTF`
- Path: `picoCTF-2024/Web-Exploitation/WebDecode.md`
- Commit: `bcaf80b370d938d63f2b924f648d681ce5fd96da`
- URL: https://github.com/PS-003R32/picoCTF/blob/bcaf80b370d938d63f2b924f648d681ce5fd96da/picoCTF-2024/Web-Exploitation/WebDecode.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
