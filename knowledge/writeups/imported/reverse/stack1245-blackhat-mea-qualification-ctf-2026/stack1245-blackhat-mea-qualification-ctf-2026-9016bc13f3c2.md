# free-agentic-tool

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5C96EE3D8195E76B`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: reverse/free-agentic-tool/writeup/en.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/reverse/free-agentic-tool/writeup/en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

This challenge recovers a deterministic X25519 session and final ciphertext from a Go Windows executable and a PCAP.

## Concept

The executable, debug archive, and packet capture in the supplied ZIP were checked against the original writeup's data flow. The input path was anchored to the challenge root instead of the caller's working directory.

## Objective

Reproduce the documented solution for free-agentic-tool and recover the flag.

## Prerequisites

- The executable, debug archive, and packet capture in the supplied ZIP were checked against the original writeup's data flow. The input path was anchored to the challenge root instead of the caller's working directory.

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

An embedded AES-CBC key opens the debug material and reveals the username plus hostname. These values deterministically produce the X25519 private key, enabling session decryption, and the capture-specific final stream recovers the Base64 plaintext.

**Expected:** Input: dist.zip
Executable: Go 1.20.5 PE
Debug archive: AES-CBC
Key agreement: deterministic X25519(username + '_' + hostname)
Capture: init/session packets
Final t7 recovery: embedded capture-specific T7_STREAM

### exploitation: Solution and Reproduction

../solve.py reads challenge/dist.zip directly and executes the full recovery path. Successful default output contains only the flag; detailed values require the explicit verbose option.

```bash
python solve.py
```

**Expected:** output contains only the flag; detailed values require the explicit verbose option.

### analysis: Result

The result verified by the original solution was checked against the root flag file.

**Expected:** <REDACTED_FLAG>

## Lessons Learned

- The key exchange is deterministic and reproducible, while the final stream is specific to this capture.
- Separating the general algorithm from instance constants prevents overstating the solver's scope.

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `reverse/free-agentic-tool/writeup/en.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/reverse/free-agentic-tool/writeup/en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
