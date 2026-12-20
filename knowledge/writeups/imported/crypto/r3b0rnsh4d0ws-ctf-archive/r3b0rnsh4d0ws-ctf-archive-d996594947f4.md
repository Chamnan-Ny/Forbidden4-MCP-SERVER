# mruonline - rollingsilence (Rolling XOR Cipher)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5AE6A98DE3B8F23E`
> Repository: r3b0rnsh4d0ws/ctf-archive
> Original path: writeups/MRU-Online/Crypto/mru_rollingsilence.md
> Source: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/MRU-Online/Crypto/mru_rollingsilence.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** CTF Archive
**Difficulty:** 

## Description

CTF: mruonline Category: crypto / rev Challenge: rollingsilence File: rollingsilence (stripped ELF 64-bit binary)

## Concept

CTF: mruonline Category: crypto / rev Challenge: rollingsilence File: rollingsilence (stripped ELF 64-bit binary)

## Objective

Reproduce the documented solution for mruonline - rollingsilence (Rolling XOR Cipher) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Method

## Tools

python, file

## Phases

### analysis: Method

Reverse-engineer the binary entry point. The .rodata section contains 26 encoded bytes. The decoder loop: 1. XOR byte with key (init=0x89) 2. key = (key + i) & 0xFF 3. key = ROL(key, 1) 4. key ^= 0xA5

```python
data = bytes.fromhex("ebc6a948bd61e98319c1b570de58b8498e2816f155a5092d2062")
key = 0x89
out = []
for i, b in enumerate(data):
    out.append(b ^ key)
    key = (key + i) & 0xff
    key = ((key > 7)
    key ^= 0xA5
print(bytes(out).decode())
```

## Source

- Repository: `r3b0rnsh4d0ws/ctf-archive`
- Path: `writeups/MRU-Online/Crypto/mru_rollingsilence.md`
- Commit: `554b7511a5aaaa12143fbda0dd6c65a093ca81ad`
- URL: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/MRU-Online/Crypto/mru_rollingsilence.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
