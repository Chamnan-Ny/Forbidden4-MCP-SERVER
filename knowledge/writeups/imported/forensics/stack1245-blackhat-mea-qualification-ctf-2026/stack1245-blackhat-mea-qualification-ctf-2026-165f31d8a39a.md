# Whisper

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F878964540489699`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: forensics/Whisper/writeup/en.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/forensics/Whisper/writeup/en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `file_recovery`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

This forensics challenge reconstructs an encrypted session password from Ollama history and a deleted script.

## Concept

The supplied archive's model history, trashed script, and cached ZIP were compared in the order documented by the original writeup. The solver path reads only the required members into memory.

## Objective

Reproduce the documented solution for Whisper and recover the flag.

## Prerequisites

- The supplied archive's model history, trashed script, and cached ZIP were compared in the order documented by the original writeup. The solver path reads only the required members into memory.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Core Analysis
- Solution and Reproduction
- Result

## Tools

python, file

## Phases

### analysis: Core Analysis

The model history reveals the phrase consumed by the script, and the deleted code defines its BLAKE2b derivation. That password opens the WinZip AES session, after which a Base64 value in the internal CSV is decoded.

**Expected:** Input: whisper_evidence.tar.zip
History: .ollama/history
Deleted script: cache_mgr.py
Derivation: BLAKE2b
Container: WinZip AES session.zip
Recovered record: internal_api_keys.csv -> master_vault

### exploitation: Solution and Reproduction

../solve.py reads challenge/whisper_evidence.tar.zip and can store intermediate results under output/. Its default successful output is only the flag.

```bash
python solve.py
```

**Expected:** output/.

### analysis: Result

The result verified by the original solution was checked against the root flag file.

**Expected:** <REDACTED_FLAG>

## Lessons Learned

- A deleted file, model history, and application cache form one password-derivation chain.
- Following data dependencies is more direct than relying only on chronology.

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `forensics/Whisper/writeup/en.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/forensics/Whisper/writeup/en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
