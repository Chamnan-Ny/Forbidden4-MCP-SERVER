# Chrome Footprints Challenge - Detailed Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E12546646B338671`
> Repository: securinets-enit/cat-the-flag2
> Original path: Forensics/challenge3_chrome_footprints/chrome_footprints_challenge/organizer_files/DETAILED_WRITEUP.md
> Source: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/Forensics/challenge3_chrome_footprints/chrome_footprints_challenge/organizer_files/DETAILED_WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Name: Chrome Footprints in Sidi Bou Said Category: Digital Forensics Difficulty: Medium Flag: <REDACTED_FLAG>

## Concept

Players start by examining the Chrome profile structure: Expected Output:

## Objective

Reproduce the documented solution for Chrome Footprints Challenge - Detailed Writeup and recover the flag.

## Prerequisites

- Basic Forensics: strings, grep, file Database: sqlite3 Text Analysis: Any text editor Decryption: Python (recommended)
- Basic Forensics: strings, grep, file Database: sqlite3 Text Analysis: Any text editor Decryption: Python (recommended) Created by: C4spr0x1A Date: 2025

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1: Initial Analysis
- Step 1: Initial Analysis (command 2)
- Step 2: Identify Suspicious Extensions
- Step 3: Examine Extension Manifests

## Tools

python, strings, file

## Phases

### analysis: Step 1: Initial Analysis

Players start by examining the Chrome profile structure: Expected Output:

```bash
ls -la profile/Default/
```

### analysis: Step 1: Initial Analysis (command 2)

Players start by examining the Chrome profile structure: Expected Output:

Documented artifact:
Extensions/
History
Local Extension Settings/
Cache/
Bookmarks
Downloads
Preferences
Local State

### analysis: Step 2: Identify Suspicious Extensions

Players examine the Extensions directory: Found Extensions: mplghmkobfajdnppdjmclfcachmezzzz (Zodiac-Helper) pmgloihbdckpkjgnlbhedfdbclololol (Machmoum Password Manager)

```bash
ls -la profile/Default/Extensions/
```

### analysis: Step 3: Examine Extension Manifests

Zodiac-Helper Extension: Key Findings: Extension name: "Zodiac-Helper" Permissions: storage, tabs, cookies, webRequest Content scripts for cafe.tn domains Machmoum Password Manager: Key Findings: Extension name: "Machmoum Password Manager" Description mentions "jasmine-scented security" Author: "C4spr0x1A"

```bash
cat profile/Default/Extensions/mplghmkobfajdnppdjmclfcachmezzzz/0.1.37/manifest.json
```

### analysis: Step 3: Examine Extension Manifests (command 2)

Zodiac-Helper Extension: Key Findings: Extension name: "Zodiac-Helper" Permissions: storage, tabs, cookies, webRequest Content scripts for cafe.tn domains Machmoum Password Manager: Key Findings: Extension name: "Machmoum Password Manager" Description mentions "jasmine-scented security" Author: "C4spr0x1A"

```bash
cat profile/Default/Extensions/pmgloihbdckpkjgnlbhedfdbclololol/1.0.2/manifest.json
```

### analysis: Step 4: Analyze Extension Code

Zodiac-Helper Background Script: Key Findings: Encrypted flag chunks stored in local storage Key hint: "jasmine_essence_2024" Vault functionality mentioned Machmoum Password Manager Background Script: Key Findings: Master key: "jasmine_2024" Encryption key hint: "machmoum_essence" Tunisia timezone setting

```bash
cat profile/Default/Extensions/mplghmkobfajdnppdjmclfcachmezzzz/0.1.37/background.js
```

### analysis: Step 4: Analyze Extension Code (command 2)

Zodiac-Helper Background Script: Key Findings: Encrypted flag chunks stored in local storage Key hint: "jasmine_essence_2024" Vault functionality mentioned Machmoum Password Manager Background Script: Key Findings: Master key: "jasmine_2024" Encryption key hint: "machmoum_essence" Tunisia timezone setting

```bash
cat profile/Default/Extensions/pmgloihbdckpkjgnlbhedfdbclololol/1.0.2/background.js
```

### analysis: Step 5: Find Encrypted Data

Players discover the Local Extension Settings: Found Files: 000001.log 000002.log 000003.log 000004.log

```bash
ls -la "profile/Default/Local Extension Settings/mplghmkobfajdnppdjmclfcachmezzzz/"
```

### exfiltration: Step 6: Extract Base64 Chunks

File Contents: Extracted Chunks: PgQAHR8GGwgZEiYmJA== Ow5cAwILCQEDFAUyNQ== UAkfPQZdGD40NzkF RA9dFDw8GlwYWUwc

```bash
cat "profile/Default/Local Extension Settings/mplghmkobfajdnppdjmclfcachmezzzz/000001.log"
cat "profile/Default/Local Extension Settings/mplghmkobfajdnppdjmclfcachmezzzz/000002.log"
cat "profile/Default/Local Extension Settings/mplghmkobfajdnppdjmclfcachmezzzz/000003.log"
cat "profile/Default/Local Extension Settings/mplghmkobfajdnppdjmclfcachmezzzz/000004.log"
```

### exploitation: Step 7: Find Decryption Method

Vault HTML Page: Key Findings: Method: XOR Key Hint: "jasmine_essence_2024" Data chunks stored in extension settings

```bash
cat profile/Default/Extensions/mplghmkobfajdnppdjmclfcachmezzzz/0.1.37/vault.html
```

### exploitation: Step 9: Perform Decryption

Python Script: Output: <REDACTED_FLAG>

```python
import base64

# The base64 chunks
chunks = [
    'PgQAHR8GGwgZEiYmJA==',
    'Ow5cAwILCQEDFAUyNQ==', 
    'UAkfPQZdGD40NzkF',
    'RA9dFDw8GlwYWUwc'
]

# Decode all chunks
decoded_data = b''
for chunk in chunks:
    decoded_data += base64.b64decode(chunk)

# XOR with 'machmoum' key
key = b'machmoum'
result = b''
for i, byte in enumerate(decoded_data):
    result += bytes([byte ^ key[i % len(key)]])

print(result.decode('utf-8'))
```

## Source

- Repository: `securinets-enit/cat-the-flag2`
- Path: `Forensics/challenge3_chrome_footprints/chrome_footprints_challenge/organizer_files/DETAILED_WRITEUP.md`
- Commit: `22fb103b385190753c137f65dfa70cc1ebae7a4a`
- URL: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/Forensics/challenge3_chrome_footprints/chrome_footprints_challenge/organizer_files/DETAILED_WRITEUP.md
- Source: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/Forensics/challenge3_chrome_footprints/organizer_files/DETAILED_WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
