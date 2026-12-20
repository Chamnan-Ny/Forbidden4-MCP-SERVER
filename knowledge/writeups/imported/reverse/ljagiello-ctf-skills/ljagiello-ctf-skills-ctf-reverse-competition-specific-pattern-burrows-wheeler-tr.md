# CTF Reverse - Competition-Specific Patterns (Part 3) - Burrows-Wheeler Transform Inversion without Terminator (ASIS CTF Finals 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-959C59CE2130D2D9`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns-ctf-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#burrows-wheeler-transform-inversion-without-terminator-asis-ctf-finals-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

BWT applied to binary representation without a standard terminating character. Requires brute-force inversion by trying all possible original strings.

## Concept

Apply the documented Burrows-Wheeler Transform Inversion without Terminator (ASIS CTF Finals 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented Burrows-Wheeler Transform Inversion without Terminator (ASIS CTF Finals 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- BWT applied to binary representation without a standard terminating character. Requires brute-force inversion by trying all possible original strings.
- Burrows-Wheeler Transform Inversion without Terminator (ASIS CTF Finals 2016)

## Tools

python, strings

## Phases

### analysis: Recognize Burrows-Wheeler Transform Inversion without Terminator (ASIS CTF Finals 2016)

BWT applied to binary representation without a standard terminating character. Requires brute-force inversion by trying all possible original strings.

### exploitation: Burrows-Wheeler Transform Inversion without Terminator (ASIS CTF Finals 2016)

Apply the documented burrows-wheeler transform inversion without terminator (asis ctf finals 2016) technique with challenge-specific parameters and inspect the result.

```python
def bwt_inverse_bruteforce(bwt_string):
    """Invert BWT when no terminating character is present.
    Standard BWT inverse needs the terminator position.
    Without it, try all n possible rotations."""
    n = len(bwt_string)

    # Standard BWT inverse produces a table
    table = [''] * n
    for _ in range(n):
        table = sorted([bwt_string[i] + table[i] for i in range(n)])

    # Without terminator, all n rows are valid candidates
    # Filter by known constraints (e.g., starts with '1' for binary, matches XOR pattern)
    candidates = []
    for row in table:
        # Apply challenge-specific validation
        if is_valid_plaintext(row):
            candidates.append(row)

    return candidates

def bwt_with_xor_rounds(encrypted_hex, num_rounds):
    """Multi-round BWT with XOR key derived from round index"""
    data = bytes.fromhex(encrypted_hex)
    for round_idx in range(num_rounds - 1, -1, -1):
        # Each round: BWT on binary representation, then XOR with round-based key
        binary_str = ''.join(format(b, '08b') for b in data)
        candidates = bwt_inverse_bruteforce(binary_str)
        # Select candidate matching constraints (leading '1', trailing bit rule)
        data = select_valid_candidate(candidates, round_idx)
    return data
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns-ctf-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#burrows-wheeler-transform-inversion-without-terminator-asis-ctf-finals-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
