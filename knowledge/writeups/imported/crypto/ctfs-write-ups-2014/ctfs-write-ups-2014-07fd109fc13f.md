# SECCON CTF 2014: Easy Cipher

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8F8D3BC870373E75`
> Repository: ctfs/write-ups-2014
> Original path: seccon-ctf-2014/easy-cipher/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/seccon-ctf-2014/easy-cipher/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Seccon CTF 2014
**Difficulty:** 

## Description

The cipher is a list of numbers. Some of them are formatted as plain decimal numbers; others start with a leading 0 and are formatted as octals; some contain letters and are in fact hexadecimal digits; and others consist of 5 digits or more that are either 1 or 0, in which case the number is formatted using binary notation. By interpreting each number as described, you end up with a list of numbers, each of which represents a character by its Unicode code point. Turning the list of numbers into a string reveals the following plain text: The flag is <REDACTED_FLAG>. You can verify the flag using this code:

## Concept

The cipher is a list of numbers. Some of them are formatted as plain decimal numbers; others start with a leading 0 and are formatted as octals; some contain letters and are in fact hexadecimal digits; and others consist of 5 digits or more that are either 1 or 0, in which case the number is formatted using binary notation. By interpreting each number as described, you end up with a list of numbers, each of which represents a character by its Unicode code point. Turning the list of numbers into a string reveals the following plain text: The flag is <REDACTED_FLAG>. You can verify the flag using this code:

## Objective

Reproduce the documented solution for SECCON CTF 2014: Easy Cipher and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

python

## Phases

### analysis: Write-up

The cipher is a list of numbers. Some of them are formatted as plain decimal numbers; others start with a leading 0 and are formatted as octals; some contain letters and are in fact hexadecimal digits; and others consist of 5 digits or more that are either 1 or 0, in which case the number is formatted using binary notation. By interpreting each number as described, you end up with a list of numbers, each of which represents a character by its Unicode code point. Turning the list of numbers into

Documented artifact:
Welcome to the SECCON 2014 online CTF.The SECCON is the biggest hacker contest in Japan.Oops, you want to know the flag, don't you?Here you are.<REDACTED_FLAG>Have fun!

**Expected:** reveals the following plain text: The flag is <REDACTED_FLAG>.

### analysis: Write-up (command 2)

The cipher is a list of numbers. Some of them are formatted as plain decimal numbers; others start with a leading 0 and are formatted as octals; some contain letters and are in fact hexadecimal digits; and others consist of 5 digits or more that are either 1 or 0, in which case the number is formatted using binary notation. By interpreting each number as described, you end up with a list of numbers, each of which represents a character by its Unicode code point. Turning the list of numbers into

```bash
python decrypt.py ciphertxt
```

**Expected:** reveals the following plain text: The flag is <REDACTED_FLAG>.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `seccon-ctf-2014/easy-cipher/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/seccon-ctf-2014/easy-cipher/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
