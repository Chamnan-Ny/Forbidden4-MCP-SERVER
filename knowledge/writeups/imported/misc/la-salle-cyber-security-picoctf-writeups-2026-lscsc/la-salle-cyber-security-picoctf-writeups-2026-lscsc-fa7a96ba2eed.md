# Printer Shares

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D16C99DF4E6280A1`
> Repository: La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC
> Original path: General Skills/printer_shares.md
> Source: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/General%20Skills/printer_shares.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** Unknown
**Difficulty:** 

## Description

Oops! Someone accidentally sent an important file to a network printer—can you retrieve it from the print server? The challenge provides a host and port where the printer service is running.

## Concept

First, verify that the provided port is open: The connection succeeds, indicating a service is running on that port. Since the challenge title references printer shares, it suggests the device may expose a file share, which is common for network printers.

## Objective

Reproduce the documented solution for Printer Shares and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Analysis
- Approach
- Exploit
- Exploit (command 2)

## Tools

netcat, file, smbclient

## Phases

### analysis: Initial Analysis

First, verify that the provided port is open: The connection succeeds, indicating a service is running on that port. Since the challenge title references printer shares, it suggests the device may expose a file share, which is common for network printers.

```bash
nc -vz mysterious-sea.picoctf.net 49747
```

### analysis: Approach

Printers often expose SMB (Samba) shares for storing print jobs or documents. To check for available shares, use smbclient: This lists available public shares.

```bash
smbclient -L //mysterious-sea.picoctf.net -p PORT -N
```

### exploitation: Exploit

Connect to the discovered share: List files inside the share: This reveals several files, including: Download the flag: Exit the SMB session and read the file locally:

```bash
smbclient //mysterious-sea.picoctf.net/shares -p PORT -N
```

**Expected:** flag.txt
...
get flag.txt

### exploitation: Exploit (command 2)

Connect to the discovered share: List files inside the share: This reveals several files, including: Download the flag: Exit the SMB session and read the file locally:

```bash
ls
```

**Expected:** flag.txt
...
get flag.txt

### exploitation: Exploit (command 3)

Connect to the discovered share: List files inside the share: This reveals several files, including: Download the flag: Exit the SMB session and read the file locally:

```bash
cat flag.txt
```

**Expected:** flag.txt
...
get flag.txt

## Lessons Learned

- Many network printers expose SMB shares for print jobs
- Misconfigured public shares can expose sensitive files
- smbclient is a useful tool for interacting with SMB services

## Source

- Repository: `La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC`
- Path: `General Skills/printer_shares.md`
- Commit: `d7983165cb1784b022a2faaf485b62fcc30280e2`
- URL: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/General%20Skills/printer_shares.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
