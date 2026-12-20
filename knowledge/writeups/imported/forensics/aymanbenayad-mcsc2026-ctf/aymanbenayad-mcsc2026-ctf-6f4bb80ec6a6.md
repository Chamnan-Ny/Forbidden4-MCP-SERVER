# All-in-One Forensics Challenge Solver - Complete Summary

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3190B90401A77D99`
> Repository: aymanbenayad/MCSC2026-CTF
> Original path: forensics/Freelanced/solve/README.md
> Source: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/forensics/Freelanced/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `malware_analysis`
**Platform:** MCSC 2026 CTF
**Difficulty:** 

## Description

Your forensics CTF challenge has been analyzed and consolidated into comprehensive all-in-one solvers that automate the entire solving process.

## Concept

Your forensics CTF challenge has been analyzed and consolidated into comprehensive all-in-one solvers that automate the entire solving process.

## Objective

Reproduce the documented solution for All-in-One Forensics Challenge Solver - Complete Summary and recover the flag.

## Prerequisites

- Install: sudo apt-get install openssl sqlcipher curl jq # Debian/Ubuntu; brew install openssl sqlcipher # macOS; pip install requests tqdm

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 🎯 Challenge Overview
- 📁 Expected Output
- 1. Encryption Key Generation
- 📧 Discord Bot Details

## Tools

curl, python, file, openssl

## Phases

### analysis: 🎯 Challenge Overview

Your forensics challenge involves 5 main solving stages:

Documented artifact:
┌─────────────────────────────────────────────────────────┐
│ CHALLENGE FLOW                                          │
├─────────────────────────────────────────────────────────┤
│ 1. EMAIL ANALYSIS                                       │
│    • Open EMAIL.eml                                     │
│    • Download zip from Google Drive (pass: pablinchidin)│
│                                                         │
│ 2. KEY RECOVERY (brutekey.sh)                           │
│    • Brute-force timestamps → SHA256 keys              │
│    • Target: Find key containing "2b2a712"             │
│    • Time window: ~2025-12-12 17:13 ± 30 minutes       │
│                                                         │
│ 3. DISCORD PARSING (parse-discord-messages.sh)          │
│    • Fetch bot messages from Discord channel            │
│    • Extract encrypted file payloads                    │
│    • Parse JSON responses                               │
│                                                         │
│ 4. FILE DECRYPTION (decrypt.sh)                         │
│    • Base64 decode → Gunzip → AES-256-CBC decrypt      │
│    • Use found encryption key                           │
│

### analysis: 📁 Expected Output

After running the solver:

Documented artifact:
✓ valid_key.txt               # Found encryption key + timestamp
✓ discord_messages.json       # Raw Discord API response
✓ encrypted_file_0.txt        # Extracted encrypted file
✓ encrypted_file_0.decrypted  # Successfully decrypted file
✓ message_content_*.txt       # Text messages from Discord
✓ database_password.txt       # Cracked SQLCipher password (optional)

### analysis: 1. Encryption Key Generation

Search criteria: Time window: 2025-12-12 17:13 ± 30 minutes (adjustable) Key fragment to match: "2b2a712" Iteration: 1 second steps

Documented artifact:
Key = SHA256("{system_id}:{arch}:{timestamp}")

Example:
  system_id: "pc"
  arch: "x86_64"
  timestamp: 1760084004
  → key: "afe7f1f245d554034423efe0d6ae1826..."

### analysis: 📧 Discord Bot Details

The malware uses this bot to exfiltrate files:

Documented artifact:
Token: <REDACTED_SECRET>
Channel ID: 1449071538686001333
API Version: v10
Message Format: Content between ``` markers

### flag_recovery: 💡 Finding the Flag

The flag is typically located in: 1. Decrypted files - Check for "MCSC{...}" or similar format 2. Database - Query after cracking password 3. Discord messages - May contain hints or direct flag 4. Configuration files - Could include secrets Search for it:

```bash
grep -r "MCSC{" *.decrypted
grep -r "<REDACTED_FLAG>" *.decrypted
grep -r "CTF" *.decrypted
```

### analysis: 🎯 TL;DR

Happy hunting! 🕵️

```bash
cd /home/sn4keey3s/Downloads/Forensicker
python3 solve-comprehensive.py
# Wait for completion
# Flag is in *.decrypted files or database
```

## Source

- Repository: `aymanbenayad/MCSC2026-CTF`
- Path: `forensics/Freelanced/solve/README.md`
- Commit: `5aa8c46c6475c32779b0983423874246b7aa6ff8`
- URL: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/forensics/Freelanced/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
