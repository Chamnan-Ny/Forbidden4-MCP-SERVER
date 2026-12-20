# Python Wrangling

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B2132B13EA3AFDDA`
> Repository: PS-003R32/picoCTF
> Original path: picoCTF-2021/General-Skills/Python Wrangling.md
> Source: https://github.com/PS-003R32/picoCTF/blob/bcaf80b370d938d63f2b924f648d681ce5fd96da/picoCTF-2021/General-Skills/Python%20Wrangling.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** picoCTF
**Difficulty:** 

## Description

Description Python scripts are invoked kind of like programs in the Terminal... Can you run this Python script using this password to get the flag? if you open the ende.py in a text editor you will see it uses base64 and fernet modules for encr and decr. flag: <REDACTED_FLAG>

## Concept

Description Python scripts are invoked kind of like programs in the Terminal... Can you run this Python script using this password to get the flag? if you open the ende.py in a text editor you will see it uses base64 and fernet modules for encr and decr. flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Python Wrangling and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
cat pw.txt
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
python3 ende.py -d flag.txt.en
```

## Source

- Repository: `PS-003R32/picoCTF`
- Path: `picoCTF-2021/General-Skills/Python Wrangling.md`
- Commit: `bcaf80b370d938d63f2b924f648d681ce5fd96da`
- URL: https://github.com/PS-003R32/picoCTF/blob/bcaf80b370d938d63f2b924f648d681ce5fd96da/picoCTF-2021/General-Skills/Python%20Wrangling.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
