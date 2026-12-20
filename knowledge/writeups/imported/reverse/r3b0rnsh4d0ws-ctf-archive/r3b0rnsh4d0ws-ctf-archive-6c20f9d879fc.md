# Nexploit Evil Corp CTF — E-CORP ACCESS CONTROL (Reversing, 250 pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BB2BD747226EA1AE`
> Repository: r3b0rnsh4d0ws/ctf-archive
> Original path: writeups/Nexploit-Evil-Corp-2026/Reverse/nexploit_ecorp_access_control.md
> Source: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/Nexploit-Evil-Corp-2026/Reverse/nexploit_ecorp_access_control.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Archive
**Difficulty:** 

## Description

Encoded check tables live in .data/.bss — dump writable sections, don't trust strings. (x ^ k) + i compare pattern → rolling-key XOR, trivially invertible byte-by-byte. Verify recovered key against the live binary; watch prefix-length mismatches vs the advertised flag format.

## Concept

Encoded check tables live in .data/.bss — dump writable sections, don't trust strings. (x ^ k) + i compare pattern → rolling-key XOR, trivially invertible byte-by-byte. Verify recovered key against the live binary; watch prefix-length mismatches vs the advertised flag format.

## Objective

Reproduce the documented solution for Nexploit Evil Corp CTF — E-CORP ACCESS CONTROL (Reversing, 250 pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Check algorithm (fcn.000011e9)
- Solve (inversion)

## Tools

python, strings

## Phases

### analysis: Check algorithm (fcn.000011e9)

Perform the documented Check algorithm (fcn.000011e9) step.

Documented artifact:
len must equal dword [0x4020] = 33
r9 = 0x4040 (33-byte encoded table in .data)
key = 0x5A
for i in 0..32:
    if table[i] != ((input[i] ^ key) + i): return DENIED
    key = (key + input[i]) & 0xFF
return GRANTED

### exploitation: Solve (inversion)

Perform the documented Solve (inversion) step.

```python
key = 0x5A
out = bytearray()
for i, enc in enumerate(data):
    c = ((enc - i) & 0xFF) ^ key
    out.append(c)
    key = (key + c) & 0xFF
```

## Lessons Learned

- Encoded check tables live in .data/.bss — dump writable sections, don't trust strings.
- (x ^ k) + i compare pattern → rolling-key XOR, trivially invertible byte-by-byte.
- Verify recovered key against the live binary; watch prefix-length mismatches vs the advertised flag format.

## Source

- Repository: `r3b0rnsh4d0ws/ctf-archive`
- Path: `writeups/Nexploit-Evil-Corp-2026/Reverse/nexploit_ecorp_access_control.md`
- Commit: `554b7511a5aaaa12143fbda0dd6c65a093ca81ad`
- URL: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/Nexploit-Evil-Corp-2026/Reverse/nexploit_ecorp_access_control.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
