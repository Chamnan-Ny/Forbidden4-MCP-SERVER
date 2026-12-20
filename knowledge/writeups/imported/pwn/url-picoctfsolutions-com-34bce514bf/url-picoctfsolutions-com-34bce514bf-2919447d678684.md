# What's your input? picoCTF 2021 Solution - picoctf 2021 what s your input

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-194C1369F2910ACF`
> Repository: url/picoctfsolutions-com-34bce514bf
> Original path: https://picoctfsolutions.com/picoctf-2021-what-s-your-input
> Source: https://picoctfsolutions.com/picoctf-2021-what-s-your-input
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

This challenge runs a Python 2 script on a remote server that asks you two questions. The vulnerability is in the Python 2 input() function, which evaluates whatever you type as a Python expression rather than treating it as a plain string. By typing a variable name instead of a literal answer, you can read the server's internal state - or spawn a shell entirely.

## Concept

This challenge runs a Python 2 script on a remote server that asks you two questions. The vulnerability is in the Python 2 input() function, which evaluates whatever you type as a Python expression rather than treating it as a plain string. By typing a variable name instead of a literal answer, you can read the server's internal state - or spawn a shell entirely.

## Objective

Apply the documented picoctf 2021 what s your input technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- This challenge runs a Python 2 script on a remote server that asks you two questions. The vulnerability is in the Python 2 input() function, which evaluates whatever you type as a
- picoctf 2021 what s your input

## Tools

netcat, python

## Phases

### analysis: Recognize picoctf 2021 what s your input

This challenge runs a Python 2 script on a remote server that asks you two questions. The vulnerability is in the Python 2 input() function, which evaluates whatever you type as a Python expression rather than treating it as a plain string. By typing a variable name instead of a literal answer, you can read the server's internal state - or spawn a shell entirely.

### exploitation: picoctf 2021 what s your input

Apply the documented picoctf 2021 what s your input technique with challenge-specific parameters and inspect the result.

```bash
nc
 mercury.picoctf.net
```

## Source

- Repository: `url/picoctfsolutions-com-34bce514bf`
- Path: `https://picoctfsolutions.com/picoctf-2021-what-s-your-input`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-what-s-your-input

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
