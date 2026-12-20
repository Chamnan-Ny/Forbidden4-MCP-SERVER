# Bad Memory (forensics, 255 solves, 50 points)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5930C8219128F1D3`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: temp/forensics_bad_memory/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/temp/forensics_bad_memory/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

I know that I have to find a password and MD5 hash it for the flag. Using file it says the file is Data. Opening as txt is gibberish. I've tried grepping for password, opening in autopsy, opening in FTK, but most programs can't determine the file structure. Also tried foremost to see if it would extract the deleted files. Reinstalled Volatiltiy3 in Kali and got it working. Worked my way through the windows. to see what will give me the password. Used python3 vol.py -f /media/sf_Kali_Shared/huntress/memory/image/image.bin windows.hashdump.Hashdump and received a few hashes to check out. Cracked the nthash <REDACTED_HASH> using CrackStation and found goldfish#. Used md5hashgen

## Concept

I know that I have to find a password and MD5 hash it for the flag. Using file it says the file is Data. Opening as txt is gibberish. I've tried grepping for password, opening in autopsy, opening in FTK, but most programs can't determine the file structure. Also tried foremost to see if it would extract the deleted files. Reinstalled Volatiltiy3 in Kali and got it working. Worked my way through the windows. to see what will give me the password. Used python3 vol.py -f /media/sf_Kali_Shared/huntress/memory/image/image.bin windows.hashdump.Hashdump and received a few hashes to check out. Cracked the nthash <REDACTED_HASH> using CrackStation and found goldfish#. Used md5hashgen

## Objective

Reproduce the documented solution for Bad Memory (forensics, 255 solves, 50 points) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, file, foremost, volatility, autopsy

## Phases

### exploitation: Solution

I know that I have to find a password and MD5 hash it for the flag. Using file it says the file is Data. Opening as txt is gibberish. I've tried grepping for password, opening in autopsy, opening in FTK, but most programs can't determine the file structure. Also tried foremost to see if it would extract the deleted files. Reinstalled Volatiltiy3 in Kali and got it working. Worked my way through the windows. to see what will give me the password. Used python3 vol.py -f /media/sf_Kali_Shared/huntr

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `temp/forensics_bad_memory/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/temp/forensics_bad_memory/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
