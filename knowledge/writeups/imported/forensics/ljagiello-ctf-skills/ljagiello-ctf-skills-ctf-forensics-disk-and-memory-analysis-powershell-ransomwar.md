# CTF Forensics - Disk and Memory Analysis - PowerShell Ransomware Analysis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1F1AA47B2DD71893`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-and-memory.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-and-memory.md#powershell-ransomware-analysis
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Email From Krampus): PowerShell memory dump + network capture.

## Concept

Apply the documented PowerShell Ransomware Analysis technique when a challenge shows the same pattern.

## Objective

Apply the documented PowerShell Ransomware Analysis technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- (Email From Krampus): PowerShell memory dump + network capture.
- PowerShell Ransomware Analysis

## Tools

python, strings, wireshark

## Phases

### analysis: Recognize PowerShell Ransomware Analysis

(Email From Krampus): PowerShell memory dump + network capture.

### exploitation: PowerShell Ransomware Analysis

Apply the documented powershell ransomware analysis technique with challenge-specific parameters and inspect the result.

```bash
python power_dump.py powershell.DMP
# Or: strings powershell.DMP | grep -A5 "function\|Invoke-"
```

### analysis: PowerShell Ransomware Analysis (implementation 2)

Apply the documented powershell ransomware analysis technique with challenge-specific parameters and inspect the result.

```bash
# Filter SMTP traffic in Wireshark
# Export attachment, base64 decode
```

### analysis: PowerShell Ransomware Analysis (implementation 3)

Apply the documented powershell ransomware analysis technique with challenge-specific parameters and inspect the result.

```bash
# Key often generated with Get-Random, regex search:
strings powershell.DMP | grep -E '^[A-Za-z0-9]{24}$' | sort | head
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-and-memory.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-and-memory.md#powershell-ransomware-analysis

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
