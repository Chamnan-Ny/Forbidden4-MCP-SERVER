# X Marks the Spot

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B258B53DF6102FC3`
> Repository: Gems52/deadface-ctf-2026-writeups
> Original path: writeups/crypto/x-marks-the-spot.md
> Source: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/crypto/x-marks-the-spot.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

A network sensor picked up an outbound packet from a host registered to "Spectre Technology". The payload is hex-encoded, and it is hiding something spookyboi wants kept secret.

## Concept

A network sensor picked up an outbound packet from a host registered to "Spectre Technology". The payload is hex-encoded, and it is hiding something spookyboi wants kept secret.

## Objective

Reproduce the documented solution for X Marks the Spot and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Step 2: Guess the cipher, single-byte XOR
- Step 3: Found it
- Flag

## Tools

python

## Phases

### analysis: Step 2: Guess the cipher, single-byte XOR

The challenge only says "decrypt it" with no further hints, and the data is fairly short. A very common lightweight "encryption" in CTF challenges (and, historically, in real malware) is single-byte XOR: every byte of the plaintext is XOR-ed with the *same* one byte, repeated. This has exactly 256 possible keys (0–255), making it trivial to brute-force by trying every possible key and checking if any of the 256 results look like readable English containing something like "deadface{".

```python
h = '02362b2964302c2164372c25202b3337'  # (full hex string)
data = bytes.fromhex(h)
for k in range(256):
    out = bytes(b ^ k for b in data)
    if b'deadface' in out.lower():
        print(k, out)
```

### analysis: Step 3: Found it

Key 0x68 produced fully readable text: Beginner tip: brute-forcing single-byte XOR is one of the very first techniques worth trying whenever short, hex-encoded or Base64-encoded gibberish shows up with no other obvious structure; it costs almost nothing to try (only 256 possibilities) and is correct surprisingly often in beginner/intermediate crypto challenges.

Documented artifact:
From the shadows of Spectre Technology: <REDACTED_FLAG>

**Expected:** shows up with no other obvious structure; it costs almost nothing to try (only 256 possibilities) and is correct surprisingly often in beginner/intermediate crypto challenges.

### flag_recovery: Flag

← Back to index

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `Gems52/deadface-ctf-2026-writeups`
- Path: `writeups/crypto/x-marks-the-spot.md`
- Commit: `ea9f891a7b86244656e60ddbad81cf3c8d8fe231`
- URL: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/crypto/x-marks-the-spot.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
