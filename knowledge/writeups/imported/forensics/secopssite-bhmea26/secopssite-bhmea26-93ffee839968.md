# Qfact -- BlackHat MEA 2026

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E62F8340292CBBBF`
> Repository: secopssite/BHMEA26
> Original path: forensics/qfact.md
> Source: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/forensics/qfact.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `malware_analysis`
**Platform:** Unknown
**Difficulty:** easy

## Description

A finance workstation was hit by ransomware; Windows Defender quarantined the malicious file (it's not on disk in the clear). The "Q" = Quarantine — carve the sample out of Defender's quarantine store, reverse its encryption, decrypt the victim's files.

## Concept

A finance workstation was hit by ransomware; Windows Defender quarantined the malicious file (it's not on disk in the clear). The "Q" = Quarantine — carve the sample out of Defender's quarantine store, reverse its encryption, decrypt the victim's files.

## Objective

Reproduce the documented solution for Qfact -- BlackHat MEA 2026 and recover the flag.

## Prerequisites

- Install: sudo apt install -y python3 python3-pip p7zip-full

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Decrypt the Defender quarantine (static RC4 key)
- Official detail (from the author writeup)

## Tools

python, strings, file, ghidra, git

## Phases

### exploitation: 1. Decrypt the Defender quarantine (static RC4 key)

Defender stores quarantined content RC4-encrypted with a hardcoded key (1E 87 78 1B 8D BA A8 44 CE 69 70 2C 0C 78 B7 86 A3 F6 23 B7 …).

```bash
python3 defender-dump/quarantine.py \
    -q "./ProgramData/Microsoft/Windows Defender/Quarantine" -o recovered/
ls -l recovered/    # original malware + metadata (original path, detection name)
```

### analysis: Official detail (from the author writeup)

So the recovered malware is an HTA; its char-code sequence gives the AES-256 key, host info (computer_name + username, from the triage artifacts) gives the IV = MD5(...), and decrypting the 9 affected files exposes a Base64 value that decodes to the flag.

**Expected:** Quarantine layer : fixed Microsoft Defender RC4 key
Recovered payload: HTA
File cipher      : AES-256-CBC
AES key          : from the HTA's character-code sequence
IV               : MD5(computer_name + username)
Affected files   : 9 (decrypt -> a Base64 value -> flag)

## Source

- Repository: `secopssite/BHMEA26`
- Path: `forensics/qfact.md`
- Commit: `7e278d8e33cd04d0400bafc796f344bdaf561650`
- URL: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/forensics/qfact.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
