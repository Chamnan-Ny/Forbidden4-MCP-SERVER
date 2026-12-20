# Corruped file

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-530B4B335AA24F54`
> Repository: PS-003R32/picoCTF
> Original path: CMU-Africa/Forensics/Corrupted file.md
> Source: https://github.com/PS-003R32/picoCTF/blob/bcaf80b370d938d63f2b924f648d681ce5fd96da/CMU-Africa/Forensics/Corrupted%20file.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

This file seems broken... or is it? Maybe a couple of bytes could make all the difference. Can you figure out how to bring it back to life? Download the file here. Using hexedit or xxd you will notice the header JFIF which is nothing but jpeg interchangable format. So if you copy the file to cp file file.jpg. but its corrupted and we need to remove the first 2 bytes as it doesnt match the jpg file format and might work. usinf dd we can patch the file. Flag

## Concept

This file seems broken... or is it? Maybe a couple of bytes could make all the difference. Can you figure out how to bring it back to life? Download the file here. Using hexedit or xxd you will notice the header JFIF which is nothing but jpeg interchangable format. So if you copy the file to cp file file.jpg. but its corrupted and we need to remove the first 2 bytes as it doesnt match the jpg file format and might work. usinf dd we can patch the file. Flag

## Objective

Reproduce the documented solution for Corruped file and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
dd if="$file" bs=1 skip=2 of=tmp.jpg status=none
printf '\xFF\xD8' | cat - tmp.jpg > "${file%.jpg}_repaired.jpg"
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `PS-003R32/picoCTF`
- Path: `CMU-Africa/Forensics/Corrupted file.md`
- Commit: `bcaf80b370d938d63f2b924f648d681ce5fd96da`
- URL: https://github.com/PS-003R32/picoCTF/blob/bcaf80b370d938d63f2b924f648d681ce5fd96da/CMU-Africa/Forensics/Corrupted%20file.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
