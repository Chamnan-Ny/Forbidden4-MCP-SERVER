# CTF Reverse - Competition-Specific Patterns (Part 3) - Fork + Pipe + Dead Branch Anti-Analysis (RCTF 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-276FC5F230E75B3C`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns-ctf-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#fork-pipe-dead-branch-anti-analysis-rctf-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** CTF Skills
**Difficulty:** 

## Description

; patching the comparison constant reaches the hidden code path.

## Concept

Apply the documented Fork + Pipe + Dead Branch Anti-Analysis (RCTF 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented Fork + Pipe + Dead Branch Anti-Analysis (RCTF 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- ; patching the comparison constant reaches the hidden code path.
- Fork + Pipe + Dead Branch Anti-Analysis (RCTF 2017)

## Tools

python, strace

## Phases

### analysis: Recognize Fork + Pipe + Dead Branch Anti-Analysis (RCTF 2017)

; patching the comparison constant reaches the hidden code path.

### exploitation: Fork + Pipe + Dead Branch Anti-Analysis (RCTF 2017)

Apply the documented fork + pipe + dead branch anti-analysis (rctf 2017) technique with challenge-specific parameters and inspect the result.

```bash
# Detection: fork() + pipe() + read()/write() in main
# The child process reads from pipe, needs to know its own PID

# Dead branch pattern:
# cmp DWORD PTR [ebp-0xc], 0x1  ; compares 0 with 1, always false
# je  real_flag_computation      ; never taken

# Patch: change comparison value from 0x1 to 0x0
# Find: 83 7d f4 01 → change to: 83 7d f4 00
python3 -c "
data = open('binary','rb').read()
data = data.replace(b'\x83\x7d\xf4\x01', b'\x83\x7d\xf4\x00')
open('binary_patched','wb').write(data)
"
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns-ctf-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#fork-pipe-dead-branch-anti-analysis-rctf-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
