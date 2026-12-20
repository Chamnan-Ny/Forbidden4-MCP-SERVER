# tinyCTF 2014: János the Ripper

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-62335767A4A74CC9`
> Repository: ctfs/write-ups-2014
> Original path: tinyctf-2014/janos-the-ripper/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/tinyctf-2014/janos-the-ripper/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Tinyctf 2014
**Difficulty:** 

## Description

Let’s extract the provided misc100.zip file: The extracted misc100 file is another ZIP archive: Let’s try to unzip it: Oh, it’s password-protected! Let’s crack the password usig fcrackzip or, as the challenge name suggests, john: A-ha! The ZIP password is fish. Now we can unzip the archive: The extracted flag.txt file contains the flag:

## Concept

Let’s extract the provided misc100.zip file: The extracted misc100 file is another ZIP archive: Let’s try to unzip it: Oh, it’s password-protected! Let’s crack the password usig fcrackzip or, as the challenge name suggests, john: A-ha! The ZIP password is fish. Now we can unzip the archive: The extracted flag.txt file contains the flag:

## Objective

Reproduce the documented solution for tinyCTF 2014: János the Ripper and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file, john

## Phases

### analysis: Write-up

Let’s extract the provided misc100.zip file: The extracted misc100 file is another ZIP archive: Let’s try to unzip it: Oh, it’s password-protected! Let’s crack the password usig fcrackzip or, as the challenge name suggests, john: A-ha! The ZIP password is fish. Now we can unzip the archive: The extracted flag.txt file contains the flag:

```bash
unzip misc100.zip
Archive:  misc100.zip
  inflating: misc100
```

### analysis: Write-up (command 2)

Let’s extract the provided misc100.zip file: The extracted misc100 file is another ZIP archive: Let’s try to unzip it: Oh, it’s password-protected! Let’s crack the password usig fcrackzip or, as the challenge name suggests, john: A-ha! The ZIP password is fish. Now we can unzip the archive: The extracted flag.txt file contains the flag:

```bash
file misc100
misc100: Zip archive data, at least v2.0 to extract
```

### analysis: Write-up (command 3)

Let’s extract the provided misc100.zip file: The extracted misc100 file is another ZIP archive: Let’s try to unzip it: Oh, it’s password-protected! Let’s crack the password usig fcrackzip or, as the challenge name suggests, john: A-ha! The ZIP password is fish. Now we can unzip the archive: The extracted flag.txt file contains the flag:

```bash
unzip misc100
Archive:  misc100
[misc100] flag.txt password:
<REDACTED_SECRET> incorrect--reenter:
   skipping: flag.txt                incorrect password
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `tinyctf-2014/janos-the-ripper/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/tinyctf-2014/janos-the-ripper/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
