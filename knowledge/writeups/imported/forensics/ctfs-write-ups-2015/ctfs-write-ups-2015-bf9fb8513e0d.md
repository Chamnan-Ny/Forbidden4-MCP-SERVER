# Securinets Quals CTF 2015: Forensics2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CBF9C1C158A8B889`
> Repository: ctfs/write-ups-2015
> Original path: securinets-ctf-2015/forensics/forensics2/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/securinets-ctf-2015/forensics/forensics2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** Securinets CTF 2015
**Difficulty:** 

## Description

by polym We are given a rar that we extract to find two files, SAM and SYSTEM: Both files are from the Windows Registry database (see wiki). While SAM (Security Account Manager) contains usernames and passwords, SYSTEM also contains a system bootkey to encrypt and decrypt SAM password hashes. On Linux, we can use bkhive and samdump2 to recover the password files with decrypted LM and NTLM hashes. First, we use bkhive on SYSTEM to recover the bootkey bootkey: Now, we can use samdump2 on SAM using the bootkey to get the password file containing our hashes: The passwords are stored in the second hashes row, containing NTLM hashes. We have several options to crack these hashes - In this writeup

## Concept

by polym We are given a rar that we extract to find two files, SAM and SYSTEM: Both files are from the Windows Registry database (see wiki). While SAM (Security Account Manager) contains usernames and passwords, SYSTEM also contains a system bootkey to encrypt and decrypt SAM password hashes. On Linux, we can use bkhive and samdump2 to recover the password files with decrypted LM and NTLM hashes. First, we use bkhive on SYSTEM to recover the bootkey bootkey: Now, we can use samdump2 on SAM using the bootkey to get the password file containing our hashes: The passwords are stored in the second hashes row, containing NTLM hashes. We have several options to crack these hashes - In this writeup

## Objective

Reproduce the documented solution for Securinets Quals CTF 2015: Forensics2 and recover the flag.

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

by polym We are given a rar that we extract to find two files, SAM and SYSTEM: Both files are from the Windows Registry database (see wiki). While SAM (Security Account Manager) contains usernames and passwords, SYSTEM also contains a system bootkey to encrypt and decrypt SAM password hashes. On Linux, we can use bkhive and samdump2 to recover the password files with decrypted LM and NTLM hashes. First, we use bkhive on SYSTEM to recover the bootkey bootkey: Now, we can use samdump2 on SAM using

```bash
+bash-4.3$ unrar x forensics.rar

UNRAR 5.21 freeware      Copyright (c) 1993-2015 Alexander Roshal

Extracting from forensics.rar

Creating    forensics                                                 OK
Extracting  forensics/SAM                                             OK
Extracting  forensics/SYSTEM                                          OK
All OK
```

### analysis: Write-up (command 2)

by polym We are given a rar that we extract to find two files, SAM and SYSTEM: Both files are from the Windows Registry database (see wiki). While SAM (Security Account Manager) contains usernames and passwords, SYSTEM also contains a system bootkey to encrypt and decrypt SAM password hashes. On Linux, we can use bkhive and samdump2 to recover the password files with decrypted LM and NTLM hashes. First, we use bkhive on SYSTEM to recover the bootkey bootkey: Now, we can use samdump2 on SAM using

```bash
bkhive SYSTEM bootkey
bkhive 1.1.1 by Objectif Securite
http://www.objectif-securite.ch
original author: ncuomo@studenti.unina.it

Root Key : CMI-<REDACTED_FLAG>
Default ControlSet: 001
Bootkey: 5b851e0b74d0f3c73519e18d9cb76a2b
```

### analysis: Write-up (command 3)

by polym We are given a rar that we extract to find two files, SAM and SYSTEM: Both files are from the Windows Registry database (see wiki). While SAM (Security Account Manager) contains usernames and passwords, SYSTEM also contains a system bootkey to encrypt and decrypt SAM password hashes. On Linux, we can use bkhive and samdump2 to recover the password files with decrypted LM and NTLM hashes. First, we use bkhive on SYSTEM to recover the bootkey bootkey: Now, we can use samdump2 on SAM using

```bash
samdump2 SAM bootkey > windows-passwd.txt
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `securinets-ctf-2015/forensics/forensics2/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/securinets-ctf-2015/forensics/forensics2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
