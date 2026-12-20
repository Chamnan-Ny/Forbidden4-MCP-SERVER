# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-37FDEDBEA16C0D12`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: crypto/Copperbox/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/crypto/Copperbox/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

Copperbox ​ 6th March 2025 ​ Prepared By: rasti ​ Challenge Author(s): blupper ​ Difficulty: Medium

## Concept

Truncated LCG outputs is a relatively common occurance in CTFs, and solving them usually involves some kind of lattice reduction techniques. The goal is to recover $x$, this amounts to seed-recovery of this LCG, we should expect to be able to do this with the given information if we just set up the right equations.

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Manipulation of algebraic equations
- Basic knowledge of the uses for Coppersmith's method

## Tools

python, sage

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
x, e1, e2 = polygens(F, 'x, e1, e2')
sym_gen = lcg(x, a, b)
p1 = next(sym_gen) - ((h1<<trunc) + e1)*next(sym_gen)
p2 = next(sym_gen) - ((h2<<trunc) + e2)*next(sym_gen)
```

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `crypto/Copperbox/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/crypto/Copperbox/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
