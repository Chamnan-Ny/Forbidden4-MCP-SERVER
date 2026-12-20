# Building Instructions

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4AB1D10D993DC9CA`
> Repository: project-sekai-ctf/sekaictf-2025
> Original path: reverse/what-in-ternation/challenge/README.md
> Source: https://github.com/project-sekai-ctf/sekaictf-2025/blob/683dd81ae520581add40ec21c4819866e28cbde4/reverse/what-in-ternation/challenge/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Sekaictf 2025
**Difficulty:** 

## Description

Public sekaictf 2025 write-up for Building Instructions.

## Concept

Public sekaictf 2025 write-up for Building Instructions.

## Objective

Reproduce the documented solution for Building Instructions and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** $ yosys ./flag_checker.ys

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
python3 verilog_to_ternlog.py ./program.json > program.cpp
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
gcc -O3 -march=native -g main.cpp -o what-in-ternation`
```

## Source

- Repository: `project-sekai-ctf/sekaictf-2025`
- Path: `reverse/what-in-ternation/challenge/README.md`
- Commit: `683dd81ae520581add40ec21c4819866e28cbde4`
- URL: https://github.com/project-sekai-ctf/sekaictf-2025/blob/683dd81ae520581add40ec21c4819866e28cbde4/reverse/what-in-ternation/challenge/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
