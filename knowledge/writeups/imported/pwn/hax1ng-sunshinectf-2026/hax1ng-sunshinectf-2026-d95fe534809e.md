# Cache Money

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B030AA1B3B668B2A`
> Repository: hax1ng/SunshineCTF-2026
> Original path: pwn/cache-money/README.md
> Source: https://github.com/hax1ng/SunshineCTF-2026/blob/f0ff67fee71c2224b2bd50ceef0e3c3a62e20620/pwn/cache-money/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** Unknown
**Difficulty:** 

## Description

The arcade's credit manager tracks every wallet in the house. The books haven't been audited in years, so help yourself. nc chal.sunshinectf.games 26004 &nbsp;·&nbsp; files: cache_money, libc.so.6, ld-linux-x86-64.so.2

## Concept

Reproduce the documented solution for Cache Money and recover the flag.

## Objective

Reproduce the documented solution for Cache Money and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- Core concept — Use-After-Free via `Transfer
- Flag retrieval

## Tools

netcat, python

## Phases

### analysis: Core concept — Use-After-Free via `Transfer`

The Transfer handler is the bug. It frees the source's ledger, then copies the (now dangling) pointer into an active destination without nulling it: That single mistake gives both halves of a UAF: Withdraw(dst) reads the freed chunk → heap and libc leaks (tcache fd under safe-linking, unsorted-bin fd/bk). Deposit(dst) writes into the freed chunk → tcache poisoning (overwrite the fd). Because the binary is No PIE + Partial RELRO, the .bss wallet array (0x4040c0) and free@GOT (0x404000) are at fix

```c
free(src->ledger);
dst->ledger = src->ledger;   // dangling: dst points at a freed chunk, dst stays active
dst->size   = src->size;
src->ledger = 0; src->size = 0; src->active = 0;
```

### flag_recovery: Flag retrieval

Perform the documented Flag retrieval step.

```bash
python3 solve.py          # against chal.sunshinectf.games:26004
...
uid=1337(cache_money) ...
cat flag.txt
```

## Lessons Learned

- A dangling pointer copied to a still-active object (and not nulled) is a full UAF:
- glibc 2.39 safe-linking only mangles fd with addr >> 12. Leak any freed chunk's
- No PIE + Partial RELRO makes .bss globals and the GOT fixed targets, so overlapping a

## Source

- Repository: `hax1ng/SunshineCTF-2026`
- Path: `pwn/cache-money/README.md`
- Commit: `f0ff67fee71c2224b2bd50ceef0e3c3a62e20620`
- URL: https://github.com/hax1ng/SunshineCTF-2026/blob/f0ff67fee71c2224b2bd50ceef0e3c3a62e20620/pwn/cache-money/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
