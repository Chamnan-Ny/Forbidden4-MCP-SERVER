# misc04

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5BB433604D470FA2`
> Repository: perfectblue/ctf-writeups
> Original path: 2020/whitehat-grandprix-2020/misc04/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/whitehat-grandprix-2020/misc04/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2020
**Difficulty:** 

## Description

WhiteHat 2020 Quals: Misc 04 ============================== We are given a windows memory dump and a comment "Let me show you, how to getting source code.", which we will ignore. Using volatility ================ The profile is Win10x64. Nothing suspicious, mostly chrome.exe. Again, nothing much. GREP to the rescue ================== Having found no interesting files, we will now look for URLs: Drawing from past CTF experience, we look specifically for dropbox.com, docs.google.com and drive.google.com urls. After going through a few we find https://drive.google.com/file/d/1trYCpFE5n1X5O0noENhCGjQF3mWuk_xW/view, it's a xlsx spreadsheet with one of tabs called "FLAG". We download it, unpack it as PKZip archive and grep all files for WhiteHat:

## Concept

WhiteHat 2020 Quals: Misc 04 ============================== We are given a windows memory dump and a comment "Let me show you, how to getting source code.", which we will ignore. Using volatility ================ The profile is Win10x64. Nothing suspicious, mostly chrome.exe. Again, nothing much. GREP to the rescue ================== Having found no interesting files, we will now look for URLs: Drawing from past CTF experience, we look specifically for dropbox.com, docs.google.com and drive.google.com urls. After going through a few we find https://drive.google.com/file/d/1trYCpFE5n1X5O0noENhCGjQF3mWuk_xW/view, it's a xlsx spreadsheet with one of tabs called "FLAG". We download it, unpack it as PKZip archive and grep all files for WhiteHat:

## Objective

Reproduce the documented solution for misc04 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file, volatility

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
volatility imageinfo -f kevin_mitnick.1.raw
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
volatility pslist --profile=Win10x64 -f kevin_mitnick.1.raw | tee pslist
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
volatility filescan --profile=Win10x64 -f kevin_mitnick.1.raw | tee filescan
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
egrep -a --only-matching 'https?://[[:print:]]*' kevin_mitnick.1.raw | sort | uniq > urls

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
unzip Hotel_Financial_Model_2013_Complete_V6-xls.xlsx
grep -rain WhiteHat
xl/sharedStrings.xml:10: ... <REDACTED_FLAG> ...
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2020/whitehat-grandprix-2020/misc04/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/whitehat-grandprix-2020/misc04/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
