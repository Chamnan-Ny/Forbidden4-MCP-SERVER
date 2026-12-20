# Polite Email

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7DF0640F91A3D807`
> Repository: ZebaLive/ctf-writeups
> Original path: docs/2025/openecsc/crypto/polite-email/writeup.md
> Source: https://github.com/ZebaLive/ctf-writeups/blob/dbf15d82f8ec91bab6a2e1198691d8cfe38a7516/docs/2025/openecsc/crypto/polite-email/writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

The service expects me to send the challenge author a polite e-mail that already contains their canned text. A response with the flag is only returned when: The mail body includes the exact polite template the challenge author provided. A single integer "MAC" value matches the output of five different CRC algorithms (three 32-bit variants and two 64-bit ones) when run over the submitted mail body. CRC computations are linear over GF(2), so I can treat the MAC requirement as a system of linear equations in the bits I control. By extending the polite mail with carefully chosen bytes I ensured that every CRC evaluates to zero, allowing me to submit a MAC of 0 and still pass all checks.

## Concept

Reproduce the documented solution for Polite Email and recover the flag.

## Objective

Reproduce the documented solution for Polite Email and recover the flag.

## Prerequisites

- 1. python3 with the fastcrc module (already packaged with the challenge) 2. ncat for interacting with the remote service

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution
- Solution Script

## Tools

python, file

## Phases

### exploitation: Solution

When I first looked at this challenge, I started by examining the email.py file to understand what exactly the service was checking. I immediately noticed the ImpossibleMAC function - it was requiring that a single MAC value matches the output of five different CRC algorithms: three 32-bit variants (crc32.autosar, crc32.iscsi, crc32.iso_hdlc) and two 64-bit ones (crc64.go_iso, crc64.xz). My first thought was "this seems impossible" - hence the function name! But then I remembered a key property

```python
# Example interaction (shortened):
# python email.py
# Enter name: Me
# Enter mail: 4465...dd08
# Enter MAC: 0
# => returns the flag
```

**Expected:** output of five different CRC algorithms: three 32-bit variants (crc32.

### exploitation: Solution Script

Running this script prints the required suffix 433dcdc3cdeec717cc41bea0e2030eaaf2ca2307b3d0145ba694dd08, which sets all CRC outputs to zero. Submitting the polite mail with this suffix and MAC 0 convinces the author that everything matches.

**Expected:** from fastcrc import crc32, crc64

CRC32S = ["autosar", "iscsi", "iso_hdlc"]
CRC64S = ["go_iso", "xz"]
ALGS = [(crc32, name, 32) for name in CRC32S] + [(crc64, name, 64) for name in CRC64S]

sender = "Me"
recipient = "Challenge Author"
body = "Pretty please give me the flag."
polite_email = f"""Dear {recipient}.

{body}

Best regards,
{sender}""".encode()

suffix_len = 28
num_bits = suffix_len * 8
base_suffix = bytes(suffix_len)

bases = []
bit_diffs = []

# Collect base values and XOR effects of flipping each suffix bit
for module, name, width in ALGS:
    func = getattr(module, name)
    base_val = func(polite_email + base_suffix)
    bases.append((base_val, width))
    diffs = []
    for bit in range(num_bits):
        test = bytearray(base_suffix)
        byte_idx, bit_idx = divmod(bit, 8)
        test[byte_idx] = 1 << (7 - bit_idx)
        diff = base_val ^ func(polite_email + bytes(test))
        diffs.append(diff)
    bit_diffs.append((diffs, width))

# Build the linear system ro

## Source

- Repository: `ZebaLive/ctf-writeups`
- Path: `docs/2025/openecsc/crypto/polite-email/writeup.md`
- Commit: `dbf15d82f8ec91bab6a2e1198691d8cfe38a7516`
- URL: https://github.com/ZebaLive/ctf-writeups/blob/dbf15d82f8ec91bab6a2e1198691d8cfe38a7516/docs/2025/openecsc/crypto/polite-email/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
