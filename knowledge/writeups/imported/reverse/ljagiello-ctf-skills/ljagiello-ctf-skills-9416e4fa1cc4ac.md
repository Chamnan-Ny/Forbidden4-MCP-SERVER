# Advanced Reverse Engineering Tools (Part 2) - PEDA current inst Bit-by-Bit Flag Scraper (CONFidence CTF 2019 Teaser)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-31A718E6D7D0A4DF`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/tools-advanced-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-advanced-2.md#gdb-constraint-extraction-with-ilplp-solver-backdoorctf-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Elementary): A large obfuscated validator dispatches one call functionN per flag bit. Each check reads flag[offset] >> bit & 1, calls an opaque functionN(that_bit), and compares the return with a constant. Rather than decompile hundreds of wrapper functions, drive GDB+PEDA to step through the dispatcher and read edi (argument) / eax (return) directly:

## Concept

(Elementary): A large obfuscated validator dispatches one call functionN per flag bit. Each check reads flag[offset] >> bit & 1, calls an opaque functionN(that_bit), and compares the return with a constant. Rather than decompile hundreds of wrapper functions, drive GDB+PEDA to step through the dispatcher and read edi (argument) / eax (return) directly:

## Objective

Apply the documented PEDA current inst Bit-by-Bit Flag Scraper (CONFidence CTF 2019 Teaser) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- When a binary enforces linear arithmetic relationships between input bytes, extract constraints automatically via GDB and solve with an ILP solver.
- GDB Constraint Extraction with ILP/LP Solver (BackdoorCTF 2017)
- Send input where input[i] = i (position-encoded). Single-step through the binary monitoring the CPU zero flag (ZF). When ZF is set at a comparison involving a specific position's v
- GDB Position-Encoded Input with Zero Flag Monitoring (EKOPARTY 2017)
- A binary has execute-only permissions (mode --x, no read bit). The file cannot be read directly or with standard tools, but the kernel still maps it into memory on execution.
- LD PRELOAD to Dump Execute-Only Binary (BackdoorCTF 2017)
- (Elementary): A large obfuscated validator dispatches one call functionN per flag bit. Each check reads flag[offset] >> bit & 1, calls an opaque functionN(that_bit), and compares t
- PEDA current inst Bit-by-Bit Flag Scraper (CONFidence CTF 2019 Teaser)

## Tools

python, gdb, file

## Phases

### analysis: Recognize PEDA current inst Bit-by-Bit Flag Scraper (CONFidence CTF 2019 Teaser)

(Elementary): A large obfuscated validator dispatches one call functionN per flag bit. Each check reads flag[offset] >> bit & 1, calls an opaque functionN(that_bit), and compares the return with a constant. Rather than decompile hundreds of wrapper functions, drive GDB+PEDA to step through the dispatcher and read edi (argument) / eax (return) directly:

### exploitation: PEDA current inst Bit-by-Bit Flag Scraper (CONFidence CTF 2019 Teaser)

Apply the documented peda current inst bit-by-bit flag scraper (confidence ctf 2019 teaser) technique with challenge-specific parameters and inspect the result.

```python
# peda.current_inst(rip) returns (addr, mnemonic_str); use it as a cheap
# disassembler to track the shift/add offsets passed to each checker.
def get_current_inst():
    return peda.current_inst(peda.getreg("rip"))[1]

peda.execute('file ./elementary')
peda.set_breakpoint(0x555555554000 + 0xCEB88)
peda.execute("run  bit index
        elif cur.startswith('add'):
            offset = int(cur.split(',')[1], 16)  # byte index in flag
        peda.execute('si')
    while 'call' not in get_current_inst(): peda.execute('si')
    tmp = peda.getreg('edi')
    peda.execute('ni')
    ret = peda.getreg('eax')
    # Oracle: if return == arg the checker voted "bit=0", else "bit=1"
    flag[offset * 8 + bit] = '0' if (ret != 0 and tmp == ret) else '1'
    peda.execute('set $eax=0')        # neutralise so loop continues
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/tools-advanced-2.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-advanced-2.md#gdb-constraint-extraction-with-ilplp-solver-backdoorctf-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-advanced-2.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-advanced-2.md#gdb-position-encoded-input-with-zero-flag-monitoring-ekoparty-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-advanced-2.md#ld-preload-to-dump-execute-only-binary-backdoorctf-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-advanced-2.md#peda-current-inst-bit-by-bit-flag-scraper-confidence-ctf-2019-teaser

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
