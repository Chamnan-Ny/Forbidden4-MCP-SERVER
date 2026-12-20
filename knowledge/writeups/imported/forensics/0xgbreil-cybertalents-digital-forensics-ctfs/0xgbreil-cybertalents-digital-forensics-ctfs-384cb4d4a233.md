# X-File - Digital Forensics Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8D3A4076B8E61111`
> Repository: 0xgbreil/CyberTalents-Digital-Forensics-CTFs
> Original path: Easy/X-File/X-File.md
> Source: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/X-File/X-File.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CyberTalents Digital Forensics CTFs
**Difficulty:** 

## Description

someone hiding a secret in this file, can you help me to recover the flag from the secret

## Concept

someone hiding a secret in this file, can you help me to recover the flag from the secret

## Objective

Reproduce the documented solution for X-File - Digital Forensics Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Cracking the ZIP Password
- Extracting the Archive

## Tools

file

## Phases

### analysis: Cracking the ZIP Password

The challenge file is a password-protected ZIP archive. I used fcrackzip with the rockyou.txt wordlist to crack the password: The password was successfully recovered:

```bash
sudo fcrackzip -D -p /usr/share/wordlists/rockyou.txt -v -u lost-backup.zip
```

**Expected:** automotive

### exfiltration: Extracting the Archive

After obtaining the password, I extracted the ZIP file using: This revealed a file named presentation.txt containing the flag.

```bash
unzip -P automotive lost-backup.zip
```

**Expected:** revealed a file named presentation.

## Source

- Repository: `0xgbreil/CyberTalents-Digital-Forensics-CTFs`
- Path: `Easy/X-File/X-File.md`
- Commit: `9d86307210ceedcbd20c3f3e20398169e619e8bf`
- URL: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/X-File/X-File.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
