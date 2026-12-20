# Whisper -- BlackHat MEA 2026

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C3A3D28BDDFD7A19`
> Repository: secopssite/BHMEA26
> Original path: forensics/whisper.md
> Source: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/forensics/whisper.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `file_recovery`
**Platform:** Unknown
**Difficulty:** easy

## Description

A Linux dev workstation tried to upload an encrypted file to a file-sharing service; the dev claims they were "testing an AI tool." The AI tool is Ollama (local LLM runner). Trace its install/usage on the triage image and recover the staged exfil data.

## Concept

A Linux dev workstation tried to upload an encrypted file to a file-sharing service; the dev claims they were "testing an AI tool." The AI tool is Ollama (local LLM runner). Trace its install/usage on the triage image and recover the staged exfil data.

## Objective

Reproduce the documented solution for Whisper -- BlackHat MEA 2026 and recover the flag.

## Prerequisites

- Install: sudo apt install -y python3 p7zip-full sqlite3 ripgrep

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. Recover the exfiltrated data
- Official detail (from the author writeup)

## Tools

curl, python, file, openssl

## Phases

### exploitation: 2. Recover the exfiltrated data

The encrypted file the proxy alert caught is staged on disk; the key/method is recoverable from the workstation artifacts (history, config, the wrapper script the dev used).

```bash
rg -n -i "encrypt|upload|share|\.enc|openssl|gpg" ./home/ ./tmp/ ./var/
openssl enc -d -aes-256-cbc -in staged.enc -out plain.bin -k    # example shape
grep -ao "<REDACTED_FLAG>" plain.bin
```

### analysis: Official detail (from the author writeup)

The Ollama model history reveals the phrase; the deleted cache_mgr.py (carve it back) defines a BLAKE2b derivation of that phrase into a password; that password opens the WinZip-AES session.zip, inside which internal_api_keys.csv holds a Base64 master_vault value that decodes to the flag.

**Expected:** History          : .ollama/history  (reveals the phrase the script consumed)
Deleted script   : cache_mgr.py     (defines the password derivation)
Derivation       : BLAKE2b
Container        : WinZip AES session.zip
Recovered record : internal_api_keys.csv -> master_vault (Base64 -> flag)

## Source

- Repository: `secopssite/BHMEA26`
- Path: `forensics/whisper.md`
- Commit: `7e278d8e33cd04d0400bafc796f344bdaf561650`
- URL: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/forensics/whisper.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
