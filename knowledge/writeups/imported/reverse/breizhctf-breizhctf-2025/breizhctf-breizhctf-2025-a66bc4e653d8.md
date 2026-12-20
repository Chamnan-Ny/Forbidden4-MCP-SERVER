# LC-3 assembler in python

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F22698160CD69DBD`
> Repository: BreizhCTF/breizhctf-2025
> Original path: reverse/breizhmulator1/src/lc3-asm/README.md
> Source: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/reverse/breizhmulator1/src/lc3-asm/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Breizhctf 2025
**Difficulty:** 

## Description

To debug, you can use simple disassembler written by me: I found it very usefull trying to understand what went wrong (invalid address in symbol table, invalid LC count, invalid opcode encoding, etc.). There is a lot of debug information printing out when assembling but it can be ignored or deleted.

## Concept

To debug, you can use simple disassembler written by me: I found it very usefull trying to understand what went wrong (invalid address in symbol table, invalid LC count, invalid opcode encoding, etc.). There is a lot of debug information printing out when assembling but it can be ignored or deleted.

## Objective

Reproduce the documented solution for LC-3 assembler in python and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Debug

## Tools

python, file

## Phases

### analysis: Debug

To debug, you can use simple disassembler written by me: I found it very usefull trying to understand what went wrong (invalid address in symbol table, invalid LC count, invalid opcode encoding, etc.). There is a lot of debug information printing out when assembling but it can be ignored or deleted.

```bash
python3 disasm.py [obj-file]
```

## Source

- Repository: `BreizhCTF/breizhctf-2025`
- Path: `reverse/breizhmulator1/src/lc3-asm/README.md`
- Commit: `a01a4f3b2a3c6df7f89a9176078272046fc1e118`
- URL: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/reverse/breizhmulator1/src/lc3-asm/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
