# timer

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EA99F3B3FF575654`
> Repository: snwau/picoCTF-2023-Writeup
> Original path: Reverse Engineering/timer/timer.md
> Source: https://github.com/snwau/picoCTF-2023-Writeup/blob/a0564b2c6a2df9d4aee70d9b635f44655a367300/Reverse%20Engineering/timer/timer.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `android_reversing`
**Platform:** Unknown
**Difficulty:** 

## Description

100 points Category: Reverse Engineering Tags : #android #apk #strings

## Concept

100 points Category: Reverse Engineering Tags : #android #apk #strings

## Objective

Reproduce the documented solution for timer and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

strings, file

## Phases

### exploitation: Solution

An android .apk file is a zip bundle, therefore unzipping and initially searching for the expected flag string locates the file to display the strings for. $ unzip timer.apk $ grep -rw picoCTF . grep: ./classes3.dex: binary file matches $ strings -t x classes3.dex | grep picoCTF 160f *<REDACTED_FLAG> Actual flag value redacted for the purposes of the write up.

## Source

- Repository: `snwau/picoCTF-2023-Writeup`
- Path: `Reverse Engineering/timer/timer.md`
- Commit: `a0564b2c6a2df9d4aee70d9b635f44655a367300`
- URL: https://github.com/snwau/picoCTF-2023-Writeup/blob/a0564b2c6a2df9d4aee70d9b635f44655a367300/Reverse%20Engineering/timer/timer.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
