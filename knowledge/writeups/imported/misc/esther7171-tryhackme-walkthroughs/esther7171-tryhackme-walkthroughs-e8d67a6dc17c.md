# 25 Days of Cyber Security - TryHackMe writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BF07CB5C9896014F`
> Repository: Esther7171/TryHackMe-Walkthroughs
> Original path: Room/25 Days of Cyber Security/Readme.md
> Source: https://github.com/Esther7171/TryHackMe-Walkthroughs/blob/138c0c2c34de41237df1170ed20b355e15193173/Room/25%20Days%20of%20Cyber%20Security/Readme.md
> License: BSD
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Read the contents of the text file within the Documents folder. What is the file hash for db.exe?

## Concept

Read the contents of the text file within the Documents folder. What is the file hash for db.exe?

## Objective

Reproduce the documented solution for 25 Days of Cyber Security - TryHackMe writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- What is the name of the cookie used for authentication?
- In what format is the value of this cookie encoded?
- Having decoded the cookie, what format is the data stored in?
- What is the value of Santa's cookie?

## Tools

nmap, gobuster, strings, file, wireshark, smbclient

## Phases

### analysis: What is the name of the cookie used for authentication?

Perform the documented What is the name of the cookie used for authentication? step.

**Expected:** auth

### analysis: In what format is the value of this cookie encoded?

Perform the documented In what format is the value of this cookie encoded? step.

**Expected:** Hexadecimal

### exploitation: Having decoded the cookie, what format is the data stored in?

Perform the documented Having decoded the cookie, what format is the data stored in? step.

**Expected:** JSON

### analysis: What is the value of Santa's cookie?

Perform the documented What is the value of Santa's cookie? step.

**Expected:** 7b22636f6d70616e79223a22546865204265737420466573746976616c20436f6d70616e79222c2022757365726e616d65223a2273616e7461227d

### flag_recovery: What is the flag you're given when the line is fully active?

Perform the documented What is the flag you're given when the line is fully active? step.

Documented artifact:
<REDACTED_FLAG>

### exploitation: What string of text needs adding to the URL to get access to the upload page?

Perform the documented What string of text needs adding to the URL to get access to the upload page? step.

Documented artifact:
?id=ODIzODI5MTNiYmYw

### analysis: What type of file is accepted by the site?

Perform the documented What type of file is accepted by the site? step.

**Expected:** Image

### exploitation: In which directory are the uploaded files stored?

Perform the documented In which directory are the uploaded files stored? step.

```bash
/uploads/
```

### flag_recovery: What is the flag in /var/www/flag.txt?

Perform the documented What is the flag in /var/www/flag.txt? step.

Documented artifact:
<REDACTED_FLAG>

### flag_recovery: What is the flag?

Perform the documented What is the flag? step.

Documented artifact:
<REDACTED_FLAG>

### analysis: Given the URL "http://shibes.xyz/api.php", what would the entire wfuzz command look like to query the "breed" parameter using the wordlist "big.txt" (assume that "big.txt" is in your current directory)

Perform the documented Given the URL "http://shibes.xyz/api.php", what would the entire wfuzz command look like to query the "breed" parameter using the wordlist "big.txt" (assume that "big.txt" is in your current directory) step.

Documented artifact:
wfuzz -c -z file,big.txt http://shibes.xyz/api.php?breed=FUZZ

### analysis: Use GoBuster (against the target you deployed -- not the shibes.xyz domain) to find the API directory. What file is there?

Perform the documented Use GoBuster (against the target you deployed -- not the shibes.xyz domain) to find the API directory. What file is there? step.

**Expected:** site-log.php

## Source

- Repository: `Esther7171/TryHackMe-Walkthroughs`
- Path: `Room/25 Days of Cyber Security/Readme.md`
- Commit: `138c0c2c34de41237df1170ed20b355e15193173`
- URL: https://github.com/Esther7171/TryHackMe-Walkthroughs/blob/138c0c2c34de41237df1170ed20b355e15193173/Room/25%20Days%20of%20Cyber%20Security/Readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
