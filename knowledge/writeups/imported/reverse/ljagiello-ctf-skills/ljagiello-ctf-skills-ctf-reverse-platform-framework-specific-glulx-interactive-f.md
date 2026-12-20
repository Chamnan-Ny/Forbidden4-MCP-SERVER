# CTF Reverse - Platform & Framework-Specific Techniques - Glulx Interactive Fiction Bytecode Matrix Validation (PlaidCTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-594A057F6D17D496`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/languages-platforms.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages-platforms.md#glulx-interactive-fiction-bytecode-matrix-validation-plaidctf-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Challenge is a Glulx interactive fiction story (.ulx/.blorb) that accepts player input, scrambles it via a matrix multiplication inside the VM, and compares the result to a hardcoded vector. A hidden xyzzy-style command enables a debug room whose side exit reveals the target vector and constant matrix.

## Concept

Apply the documented Glulx Interactive Fiction Bytecode Matrix Validation (PlaidCTF 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented Glulx Interactive Fiction Bytecode Matrix Validation (PlaidCTF 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Challenge is a Glulx interactive fiction story (.ulx/.blorb) that accepts player input, scrambles it via a matrix multiplication inside the VM, and compares the result to a hardcod
- Glulx Interactive Fiction Bytecode Matrix Validation (PlaidCTF 2018)

## Tools

python, git, sage

## Phases

### analysis: Recognize Glulx Interactive Fiction Bytecode Matrix Validation (PlaidCTF 2018)

Challenge is a Glulx interactive fiction story (.ulx/.blorb) that accepts player input, scrambles it via a matrix multiplication inside the VM, and compares the result to a hardcoded vector. A hidden xyzzy-style command enables a debug room whose side exit reveals the target vector and constant matrix.

### exploitation: Glulx Interactive Fiction Bytecode Matrix Validation (PlaidCTF 2018)

Apply the documented glulx interactive fiction bytecode matrix validation (plaidctf 2018) technique with challenge-specific parameters and inspect the result.

```python
from sage.all import matrix, Zmod

M = matrix(Zmod(2**32), rows)       # rows[i] = extracted matrix row
target = vector(Zmod(2**32), output)
answer = M.solve_right(target)      # required player input as 32-bit words
print(bytes(answer.list()).decode())
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/languages-platforms.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages-platforms.md#glulx-interactive-fiction-bytecode-matrix-validation-plaidctf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
