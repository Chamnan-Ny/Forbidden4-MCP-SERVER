# OmniCTF 2026 Quals - DeadWeight Write-Up - Forensics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0020CAAC46E2781F`
> Repository: CyberCoder-bit/OmniCTF-2026-Quals-Writeups
> Original path: forensics/DeadWeight/DeadWeight.md
> Source: https://github.com/CyberCoder-bit/OmniCTF-2026-Quals-Writeups/blob/1f0eeda09dcb3497edb456b710fb264ef4d42cec/forensics/DeadWeight/DeadWeight.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Q1 = <REDACTED_FLAG> Q2 = <REDACTED_FLAG> Q3 = <REDACTED_FLAG> Q4 = <REDACTED_FLAG> Q5 = <REDACTED_FLAG>

## Concept

Q1 = <REDACTED_FLAG> Q2 = <REDACTED_FLAG> Q3 = <REDACTED_FLAG> Q4 = <REDACTED_FLAG> Q5 = <REDACTED_FLAG>

## Objective

Reproduce the documented solution for OmniCTF 2026 Quals - DeadWeight Write-Up - Forensics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, strings, file, volatility, pycryptodome

## Phases

### exploitation: Solution

We are given a memory dump, and I used Volatility3 to analyze it. I renamed the file to deadweight.raw. Basic Reconnaissance First, I do some basic reconnaissance using Volatility. Question 1: What is the SID (Security Account Identifier) of the user who tried to delete the flag? (Ex. <REDACTED_FLAG>) To find the SID of the user who tried to delete the flag, we first dump out all the processes. Question 2: When did the user delete the flag.txt? (Ex:<REDACTED_FLAG>) We can look at the cons

```bash
vol -f deadweight.raw windows.pslist > pslist.txt
vol -f deadweight.raw windows.psscan > psscan.txt
vol -f deadweight.raw windows.pstree > pstree.txt
vol -f deadweight.raw windows.cmdline > cmdline.txt
```

**Expected:** C:\Users\Masquerade\Downloads\Flag.txt|https://pastebin.com/dl/egKYMmM4|pid:8888,ProcessStart:133935394035944728
C:\Users\Masquerade\Downloads\Flag.txt|https://pastebin.com/dl/egKYMmM4|pid:8888,ProcessStart:133935394035944728
...
[+] Canonical effective keys recovered
    key1:   b'<REDACTED_FLAG>'
    middle: 2225bc93279ef48b44c6710079649a36b66755c56fc0dd7e7098d

[*] Found 1 effective key match(es).

[+] MD5 validation succeeded
    FLAG: <REDACTED_FLAG>
    MD5:  b029aefa19e1889303614610be7d3295

[+] Final verified result
    <REDACTED_FLAG>

### exploitation: Solution (command 2)

We are given a memory dump, and I used Volatility3 to analyze it. I renamed the file to deadweight.raw. Basic Reconnaissance First, I do some basic reconnaissance using Volatility. Question 1: What is the SID (Security Account Identifier) of the user who tried to delete the flag? (Ex. <REDACTED_FLAG>) To find the SID of the user who tried to delete the flag, we first dump out all the processes. Question 2: When did the user delete the flag.txt? (Ex:<REDACTED_FLAG>) We can look at the cons

```bash
cat pslist.txt
```

**Expected:** C:\Users\Masquerade\Downloads\Flag.txt|https://pastebin.com/dl/egKYMmM4|pid:8888,ProcessStart:133935394035944728
C:\Users\Masquerade\Downloads\Flag.txt|https://pastebin.com/dl/egKYMmM4|pid:8888,ProcessStart:133935394035944728
...
[+] Canonical effective keys recovered
    key1:   b'<REDACTED_FLAG>'
    middle: 2225bc93279ef48b44c6710079649a36b66755c56fc0dd7e7098d

[*] Found 1 effective key match(es).

[+] MD5 validation succeeded
    FLAG: <REDACTED_FLAG>
    MD5:  b029aefa19e1889303614610be7d3295

[+] Final verified result
    <REDACTED_FLAG>

### exploitation: Solution (command 3)

We are given a memory dump, and I used Volatility3 to analyze it. I renamed the file to deadweight.raw. Basic Reconnaissance First, I do some basic reconnaissance using Volatility. Question 1: What is the SID (Security Account Identifier) of the user who tried to delete the flag? (Ex. <REDACTED_FLAG>) To find the SID of the user who tried to delete the flag, we first dump out all the processes. Question 2: When did the user delete the flag.txt? (Ex:<REDACTED_FLAG>) We can look at the cons

```bash
8924    2892    conhost.exe     0xc187bc811340  4       -       1       False   2025-06-04 19:28:57.000000 UTC  N/A     Disabled
```

**Expected:** C:\Users\Masquerade\Downloads\Flag.txt|https://pastebin.com/dl/egKYMmM4|pid:8888,ProcessStart:133935394035944728
C:\Users\Masquerade\Downloads\Flag.txt|https://pastebin.com/dl/egKYMmM4|pid:8888,ProcessStart:133935394035944728
...
[+] Canonical effective keys recovered
    key1:   b'<REDACTED_FLAG>'
    middle: 2225bc93279ef48b44c6710079649a36b66755c56fc0dd7e7098d

[*] Found 1 effective key match(es).

[+] MD5 validation succeeded
    FLAG: <REDACTED_FLAG>
    MD5:  b029aefa19e1889303614610be7d3295

[+] Final verified result
    <REDACTED_FLAG>

## Source

- Repository: `CyberCoder-bit/OmniCTF-2026-Quals-Writeups`
- Path: `forensics/DeadWeight/DeadWeight.md`
- Commit: `1f0eeda09dcb3497edb456b710fb264ef4d42cec`
- URL: https://github.com/CyberCoder-bit/OmniCTF-2026-Quals-Writeups/blob/1f0eeda09dcb3497edb456b710fb264ef4d42cec/forensics/DeadWeight/DeadWeight.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
