# Code Breaker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-91B7E06A76B82598`
> Repository: kristoferUA/sunshine-CTF-2026-writeups
> Original path: code-breaker-writeup/README.md
> Source: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/code-breaker-writeup/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** Unknown
**Difficulty:** 

## Description

Frames begin with a two-byte big-endian length. The service opens with a clear 01 || A frame, where A is 16 bytes. I reply with 02 || B, where B is a fresh 16-byte value. The 256-byte lookup table starts at file offset 0x2040. Starting with a zeroed 16-byte key, the solver applies four rounds over A || B: The handshake check is derived from that key: I send 03 || check through the stream transform. For byte i and direction counter c, the transform is byte xor S[(c + i + key[i mod 16]) mod 256]. The service's encrypted 04 00 reply confirms the counters are synchronized.

## Concept

Frames begin with a two-byte big-endian length. The service opens with a clear 01 || A frame, where A is 16 bytes. I reply with 02 || B, where B is a fresh 16-byte value. The 256-byte lookup table starts at file offset 0x2040. Starting with a zeroed 16-byte key, the solver applies four rounds over A || B: The handshake check is derived from that key: I send 03 || check through the stream transform. For byte i and direction counter c, the transform is byte xor S[(c + i + key[i mod 16]) mod 256]. The service's encrypted 04 00 reply confirms the counters are synchronized.

## Objective

Reproduce the documented solution for Code Breaker and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Rebuilding the handshake
- Reproducing the result
- Reproducing the result (command 2)
- Result

## Tools

python, file

## Phases

### analysis: Rebuilding the handshake

Frames begin with a two-byte big-endian length. The service opens with a clear 01 || A frame, where A is 16 bytes. I reply with 02 || B, where B is a fresh 16-byte value. The 256-byte lookup table starts at file offset 0x2040. Starting with a zeroed 16-byte key, the solver applies four rounds over A || B: The handshake check is derived from that key: I send 03 || check through the stream transform. For byte i and direction counter c, the transform is byte xor S[(c + i + key[i mod 16]) mod 256].

**Expected:** for round in 0..3:
    for i in 0..15:
        x = S[(A || B)[(i + 8*round) mod 32] xor key[i]]
        key[i] = rol8(x xor (A || B)[3*round + i], 3)
...
check[i] = key[(i + 5) mod 16] xor S[key[i]]

### analysis: Reproducing the result

The solver uses Python's standard library and reads the lookup table from challenge/code_breaker. The default service is chal.sunshinectf.games:26005: A different target can be supplied with --host and --port:

```bash
python solve.py
```

### analysis: Reproducing the result (command 2)

The solver uses Python's standard library and reads the lookup table from challenge/code_breaker. The default service is chal.sunshinectf.games:26005: A different target can be supplied with --host and --port:

```bash
python solve.py --host chal.sunshinectf.games --port 26005
```

### analysis: Result

The recovered flag is:

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `kristoferUA/sunshine-CTF-2026-writeups`
- Path: `code-breaker-writeup/README.md`
- Commit: `2e12fc9ed79dfea1ebff0d55f06614e1522bba8f`
- URL: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/code-breaker-writeup/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
