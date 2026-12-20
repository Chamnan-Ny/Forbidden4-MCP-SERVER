# CTF Reverse - Competition-Specific Patterns (Part 3) - Batch Crackme Automation via objdump Pattern Extraction (DEF CON 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3EFA5FF065B8E9F0`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns-ctf-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#batch-crackme-automation-via-objdump-pattern-extraction-def-con-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Solve hundreds of identical-structure crackmes by scripting objdump to extract comparison values and arithmetic operations, computing keys without execution.

## Concept

Apply the documented Batch Crackme Automation via objdump Pattern Extraction (DEF CON 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented Batch Crackme Automation via objdump Pattern Extraction (DEF CON 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solve hundreds of identical-structure crackmes by scripting objdump to extract comparison values and arithmetic operations, computing keys without execution.
- Batch Crackme Automation via objdump Pattern Extraction (DEF CON 2017)

## Tools

python, objdump

## Phases

### analysis: Recognize Batch Crackme Automation via objdump Pattern Extraction (DEF CON 2017)

Solve hundreds of identical-structure crackmes by scripting objdump to extract comparison values and arithmetic operations, computing keys without execution.

### exploitation: Batch Crackme Automation via objdump Pattern Extraction (DEF CON 2017)

Apply the documented batch crackme automation via objdump pattern extraction (def con 2017) technique with challenge-specific parameters and inspect the result.

```bash
# Simple variant: extract CMP immediates directly
objdump -M intel -d $binary | grep -P "cmp\s+rdi" | \
    grep -oP "0x\w{1,2}" | xxd -r -p

# Complex variant: parse add/sub/cmp chains and reverse-compute
# Each binary: series of add/sub rdi,N then cmp rdi,target
# Reverse: start from target, undo operations in reverse order
python3 <<'EOF'
import subprocess, re, glob
for binary in sorted(glob.glob("crackmes/*")):
    asm = subprocess.check_output(["objdump", "-M", "intel", "-d", binary]).decode()
    ops = re.findall(r'(add|sub)\s+rdi,(0x\w+)', asm)
    target = int(re.search(r'cmp\s+rdi,(0x\w+)', asm).group(1), 16)
    # Reverse operations
    for op, val in reversed(ops):
        val = int(val, 16)
        target = (target - val) if op == 'add' else (target + val)
    print(chr(target & 0xff), end='')
EOF
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns-ctf-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#batch-crackme-automation-via-objdump-pattern-extraction-def-con-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
