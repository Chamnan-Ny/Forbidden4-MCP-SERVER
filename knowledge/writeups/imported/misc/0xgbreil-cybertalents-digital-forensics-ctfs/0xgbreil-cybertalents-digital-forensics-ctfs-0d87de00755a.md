# X-File Challenge Description

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-354B4BABD63BD59E`
> Repository: 0xgbreil/CyberTalents-Digital-Forensics-CTFs
> Original path: Easy/Sad mummy/Sad mummy.md
> Source: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/Sad%20mummy/Sad%20mummy.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CyberTalents Digital Forensics CTFs
**Difficulty:** 

## Description

someone hiding a secret in this file. can you help me to recover the flag from the secret

## Concept

someone hiding a secret in this file. can you help me to recover the flag from the secret

## Objective

Reproduce the documented solution for X-File Challenge Description and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Identifying the File Type and Trying to Open It
- Identifying the File Type and Trying to Open It (command 2)
- Cracking the ZIP Password
- Getting the Flag

## Tools

file

## Phases

### analysis: Identifying the File Type and Trying to Open It

We will use the file command to identify the file type: We can see that it is a ZIP archive. Then, we try to extract it using: The archive requires a password.

```bash
file lost-backup.zip
```

### analysis: Identifying the File Type and Trying to Open It (command 2)

We will use the file command to identify the file type: We can see that it is a ZIP archive. Then, we try to extract it using: The archive requires a password.

```bash
unzip lost-backup.zip
```

### analysis: Cracking the ZIP Password

We can use fcrackzip to crack the ZIP password using a dictionary attack with rockyou.txt. The password was found: So, the ZIP password is:

```bash
sudo fcrackzip -D -p /usr/share/wordlists/rockyou.txt -v -u ./lost-backup.zip
```

**Expected:** PASSWORD FOUND!!!!: pw == automotive
...
automotive

### flag_recovery: Getting the Flag

Now we can extract the ZIP file and find the text file containing the flag.

```bash
cat presentation.txt
```

### flag_recovery: Final Flag

The Flag is :

```bash
<REDACTED_FLAG>
```

## Source

- Repository: `0xgbreil/CyberTalents-Digital-Forensics-CTFs`
- Path: `Easy/Sad mummy/Sad mummy.md`
- Commit: `9d86307210ceedcbd20c3f3e20398169e619e8bf`
- URL: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/Sad%20mummy/Sad%20mummy.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
