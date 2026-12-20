# Steganography — NullOrigin CTF 2026

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E126A88F10ACF453`
> Repository: White0xdi3/NullOrigin-CTF-2026-Writeups
> Original path: stego/README.md
> Source: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** Unknown
**Difficulty:** 

## Description

Every payload on this chain, in every channel, is packed into the same little container: 31's plate-card.txt teaches this shape, and it matters more than it looks: this board has dozens of flag-shaped strings sitting in plain metadata, obvious bitplanes, and amplified residuals, and *none of them* are wrapped in this container. The magic bytes plus the CRC check are the only oracle you get — they tell you whether you've found the right channel. Nothing on this chain ever tells you whether a flag is right, except whether it opens the next stage. Internalize this on stage 31, because by stage 33 the decoys stop being obviously wrong and start being CRC-plausible. The payload for stages 31–36 i

## Concept

Every payload on this chain, in every channel, is packed into the same little container: 31's plate-card.txt teaches this shape, and it matters more than it looks: this board has dozens of flag-shaped strings sitting in plain metadata, obvious bitplanes, and amplified residuals, and *none of them* are wrapped in this container. The magic bytes plus the CRC check are the only oracle you get — they tell you whether you've found the right channel. Nothing on this chain ever tells you whether a flag is right, except whether it opens the next stage. Internalize this on stage 31, because by stage 33 the decoys stop being obviously wrong and start being CRC-plausible. The payload for stages 31–36 i

## Objective

Reproduce the documented solution for Steganography — NullOrigin CTF 2026 and recover the flag.

## Prerequisites

- Install: pip install -r requirements.txt

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The works entry
- The key schedule
- Running the solvers
- Running the solvers (command 2)

## Tools

python, strings, file, binwalk, steghide, zsteg

## Phases

### analysis: The works entry

Every payload on this chain, in every channel, is packed into the same little container: 31's plate-card.txt teaches this shape, and it matters more than it looks: this board has dozens of flag-shaped strings sitting in plain metadata, obvious bitplanes, and amplified residuals, and *none of them* are wrapped in this container. The magic bytes plus the CRC check are the only oracle you get — they tell you whether you've found the right channel. Nothing on this chain ever tells you whether a flag

**Expected:** b'PL8' | version: u8 | length: u16 LE | crc32: u32 LE | payload

### analysis: The key schedule

Stage 31 is the only unkeyed stage — there's no previous flag to key it with. Every stage from 32 onward encrypts its works entry with a stream cipher keyed on the *previous* stage's flag. 32's keycard.txt publishes the schedule in full, once: Stages 33 through 38 all use this construction silently. A couple of the later stages' clue documents even reference it obliquely without restating it ("k is what the card says it is") — so if you skipped 32 because it looked cheap, go back and read the ca

Documented artifact:
k        = SHA-256(previous_flag)          # braces included, exact bytes
stream   = SHA-256(k || counter_be32) for counter = 0, 1, 2, ...
           concatenated and truncated to the needed length
payload  = ciphertext XOR stream           # octet for octet, from the front

### exploitation: Running the solvers

Every stage ships a working reference solver at /solve/solve.py. Each one is self-contained — it only reads the challenge files, reproduces the intended extraction from scratch, and prints the recovered flag. None of them import a private answer-key module. 31-driftwood is the only unkeyed stage — run it with just the challenge directory: 32 through 36 and 38 are each keyed by the *previous* stage's flag, so pass the flag you just recovered as the next argument: Chain them stage by stage, feedin

```bash
pip install -r requirements.txt
```

**Expected:** output into the next one's command line.

### exploitation: Running the solvers (command 2)

Every stage ships a working reference solver at /solve/solve.py. Each one is self-contained — it only reads the challenge files, reproduces the intended extraction from scratch, and prints the recovered flag. None of them import a private answer-key module. 31-driftwood is the only unkeyed stage — run it with just the challenge directory: 32 through 36 and 38 are each keyed by the *previous* stage's flag, so pass the flag you just recovered as the next argument: Chain them stage by stage, feedin

```bash
python3 31-driftwood/solve/solve.py /path/to/downloaded/31-driftwood
```

**Expected:** output into the next one's command line.

### exploitation: Running the solvers (command 3)

Every stage ships a working reference solver at /solve/solve.py. Each one is self-contained — it only reads the challenge files, reproduces the intended extraction from scratch, and prints the recovered flag. None of them import a private answer-key module. 31-driftwood is the only unkeyed stage — run it with just the challenge directory: 32 through 36 and 38 are each keyed by the *previous* stage's flag, so pass the flag you just recovered as the next argument: Chain them stage by stage, feedin

```bash
python3 32-safelight/solve/solve.py /path/to/downloaded/32-safelight "<REDACTED_FLAG>"
```

**Expected:** output into the next one's command line.

## Source

- Repository: `White0xdi3/NullOrigin-CTF-2026-Writeups`
- Path: `stego/README.md`
- Commit: `fe40f7056c249e9f04e57e76e84496a463c49796`
- URL: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
