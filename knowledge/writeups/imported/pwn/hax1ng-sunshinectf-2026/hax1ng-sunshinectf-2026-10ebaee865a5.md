# Code Breaker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C3E12A2EF7B8EBEB`
> Repository: hax1ng/SunshineCTF-2026
> Original path: pwn/code-breaker/README.md
> Source: https://github.com/hax1ng/SunshineCTF-2026/blob/f0ff67fee71c2224b2bd50ceef0e3c3a62e20620/pwn/code-breaker/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** Unknown
**Difficulty:** 

## Description

CodeBreaker: enterprise-grade encrypted key-value storage. All traffic is encrypted with our proprietary cipher. Your data has never been safer. nc chal.sunshinectf.games 26005 &nbsp;·&nbsp; files: code_breaker, libc.so.6, ld-linux-x86-64.so.2

## Concept

Reproduce the documented solution for Code Breaker and recover the flag.

## Objective

Reproduce the documented solution for Code Breaker and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- The cipher (fully reproducible client-side)
- Flag retrieval

## Tools

netcat, python, strings

## Phases

### analysis: The cipher (fully reproducible client-side)

A 256-byte SBOX at 0x2040, two counters (0x42c0 our-encrypt, 0x42c4 our-decrypt) each advancing by message length, and a 2-byte big-endian length prefix per frame. The SBOX is extracted straight from the ELF .rodata to avoid transcription errors.

Documented artifact:
ks(ctr, i) = SBOX[(ctr + i + key[i & 15]) & 0xff]
ct[i] = pt[i] ^ ks(ctr, i)

### flag_recovery: Flag retrieval

Perform the documented Flag retrieval step.

```bash
python3 solve.py          # chal.sunshinectf.games:26005
...
uid=1337(code_breaker) ...
cat flag.txt
```

## Lessons Learned

- When the protocol is encrypted, reproduce the cipher first; a leaked nonce + an
- Refcounted free logic that only nulls pointers at refcount 0 is a classic UAF source.
- Intel CET doesn't stop data-pointer hijacks. Overwriting a function pointer that

## Source

- Repository: `hax1ng/SunshineCTF-2026`
- Path: `pwn/code-breaker/README.md`
- Commit: `f0ff67fee71c2224b2bd50ceef0e3c3a62e20620`
- URL: https://github.com/hax1ng/SunshineCTF-2026/blob/f0ff67fee71c2224b2bd50ceef0e3c3a62e20620/pwn/code-breaker/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
