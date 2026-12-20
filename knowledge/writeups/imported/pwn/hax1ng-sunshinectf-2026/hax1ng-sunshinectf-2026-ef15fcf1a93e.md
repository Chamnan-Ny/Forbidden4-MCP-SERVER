# Safe House

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FB7FF673A5EAF077`
> Repository: hax1ng/SunshineCTF-2026
> Original path: pwn/safe-house/README.md
> Source: https://github.com/hax1ng/SunshineCTF-2026/blob/f0ff67fee71c2224b2bd50ceef0e3c3a62e20620/pwn/safe-house/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** SunshineCTF 2026
**Difficulty:** 

## Description

The safe house processes reports and files notes for the field. Get past the front desk and into the vault. nc chal.sunshinectf.games 26007 &nbsp;·&nbsp; file: service

## Concept

Reproduce the documented solution for Safe House and recover the flag.

## Objective

Reproduce the documented solution for Safe House and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- Core concept — two bugs chained
- Flag retrieval

## Tools

netcat, python, file

## Phases

### analysis: Core concept — two bugs chained

Bug 1 — stack overflow in SUBMIT. SUBMIT reads bytes into a 64-byte stack buffer without bounding it. The saved return address is 72 bytes in, giving us ROP. Since there's no PIE, we build chains from the binary's own functions. Bug 2 — negative record index in the child. For a fetch (protocol op 3) the child reads a signed 32-bit index and rejects anything > 15, but never checks for negatives. Records are 0x40c bytes; the first public record is at 0x4060b0 and the first *system* record (the fla

Documented artifact:
0x4060b0 - 4 × 0x40c = 0x405080

**Expected:** return address is 72 bytes in, giving us ROP.

### flag_recovery: Flag retrieval

Perform the documented Flag retrieval step.

```bash
python3 solve.py --remote        # chal.sunshinectf.games:26007
...
<REDACTED_FLAG>
```

## Lessons Learned

- Signed vs. unsigned index checks. Validating only the upper bound of a *signed
- Chain a classic stack overflow (control flow) with a logic bug (the real primitive).
- When a child speaks only over an internal socket, you don't need its stdout — forge its
- No PIE turns fixed .bss/.rodata addresses into reliable gadget and data sources.

## Source

- Repository: `hax1ng/SunshineCTF-2026`
- Path: `pwn/safe-house/README.md`
- Commit: `f0ff67fee71c2224b2bd50ceef0e3c3a62e20620`
- URL: https://github.com/hax1ng/SunshineCTF-2026/blob/f0ff67fee71c2224b2bd50ceef0e3c3a62e20620/pwn/safe-house/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
