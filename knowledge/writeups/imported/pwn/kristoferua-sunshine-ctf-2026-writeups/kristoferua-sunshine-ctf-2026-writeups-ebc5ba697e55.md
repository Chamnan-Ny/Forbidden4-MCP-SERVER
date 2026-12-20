# Cache Money

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2CE64AAD1394451E`
> Repository: kristoferUA/sunshine-CTF-2026-writeups
> Original path: cache-money-writeup/README.md
> Source: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/cache-money-writeup/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** Unknown
**Difficulty:** 

## Description

The service offers 16 wallet slots. A wallet stores its name, balance, ledger pointer, ledger size, and active state. Ledger sizes from 32 to 256 bytes are accepted. When a wallet is transferred, its ledger is freed and then assigned to the destination wallet. The source is cleared, but the destination still points to the freed allocation. Depositing through that destination edits the allocator's freed-chunk data. Repeating the transfer after clearing the tcache key puts the same chunk into the tcache list a second time.

## Concept

The service offers 16 wallet slots. A wallet stores its name, balance, ledger pointer, ledger size, and active state. Ledger sizes from 32 to 256 bytes are accepted. When a wallet is transferred, its ledger is freed and then assigned to the destination wallet. The source is cleared, but the destination still points to the freed allocation. Depositing through that destination edits the allocator's freed-chunk data. Repeating the transfer after clearing the tcache key puts the same chunk into the tcache list a second time.

## Objective

Reproduce the documented solution for Cache Money and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Leaking libc
- Reproducing the result
- Result

## Tools

python

## Phases

### analysis: Leaking libc

Open eight pairs of wallets with 256-byte ledgers and transfer each even-numbered wallet into the next slot. A 256-byte request uses a 0x110 chunk. Seven freed chunks fill the tcache bin; the eighth is placed in the unsorted bin. Withdrawing from wallet 15 prints the unsorted-bin link. For this libc, the leaked pointer is libc_base + 0x203b20, so:

**Expected:** libc_base = leak - 0x203b20
system    = libc_base + 0x58740

### analysis: Reproducing the result

Requires Python 3.8 or later and only uses the standard library: The default target is chal.sunshinectf.games:26004. The host and port can be overridden with --host and --port. The libc offsets above match the challenge's supplied libc.

```bash
python solve.py
```

### analysis: Result

The recovered flag is:

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `kristoferUA/sunshine-CTF-2026-writeups`
- Path: `cache-money-writeup/README.md`
- Commit: `2e12fc9ed79dfea1ebff0d55f06614e1522bba8f`
- URL: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/cache-money-writeup/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
