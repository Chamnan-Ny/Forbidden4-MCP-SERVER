# mruonline - biasedstream (LFSR Stream Cipher)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-573ED47801B5E4C3`
> Repository: r3b0rnsh4d0ws/ctf-archive
> Original path: writeups/MRU-Online/Crypto/mru_biasedstream.md
> Source: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/MRU-Online/Crypto/mru_biasedstream.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** CTF Archive
**Difficulty:** 

## Description

CTF: mruonline Category: crypto Challenge: biasedstream Files: cipherstreamer.py, output.bin (28 bytes encrypted)

## Concept

CTF: mruonline Category: crypto Challenge: biasedstream Files: cipherstreamer.py, output.bin (28 bytes encrypted)

## Objective

Reproduce the documented solution for mruonline - biasedstream (LFSR Stream Cipher) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

Perform the documented Solution step.

```python
ct = bytes.fromhex("a606c9deccd1c8c3cbd9cfcef5d9ded8cfcbc7f5c6cfcbc1cbcdcfd7")
state = 0x37
key = []
for _ in range(len(ct)):
    t = state
    u = (t >> 7) & 1
    state = ((t << 1) ^ (0xB8 & (-u))) & 0xFF
    key.append(state)
intermediate = bytes([c ^ k for c, k in zip(ct, key)])
plaintext = bytes([b ^ 0xAA for b in intermediate])
```

## Source

- Repository: `r3b0rnsh4d0ws/ctf-archive`
- Path: `writeups/MRU-Online/Crypto/mru_biasedstream.md`
- Commit: `554b7511a5aaaa12143fbda0dd6c65a093ca81ad`
- URL: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/MRU-Online/Crypto/mru_biasedstream.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
