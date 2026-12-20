---
id: ctf-reverse-competition-specific-patterns-part-3-burrows-wheeler-transform-inversion-without-terminator-asis-ctf-finals-2016
name: CTF Reverse - Competition-Specific Patterns (Part 3) - Burrows-Wheeler Transform Inversion without Terminator (ASIS CTF Finals 2016)
description: BWT applied to binary representation without a standard terminating character. Requires brute-force inversion by trying all possible original strings.
category: reverse
triggers: [burrows-wheeler transform inversion without terminator asis , general, reverse_engineering, ctf, reverse, competition-specific, patterns, part, burrows-wheeler, transform]
tools: [python, strings]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: ljagiello-ctf-skills-ctf-reverse-competition-specific-pattern-burrows-wheeler-tr
source_type: technique
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CTF Reverse - Competition-Specific Patterns (Part 3) - Burrows-Wheeler Transform Inversion without Terminator (ASIS CTF Finals 2016)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-reverse-competition-specific-pattern-burrows-wheeler-transform-inversion-without-termin-4d6749e.json` (`TECH-959C59CE2130D2D9`)
**Source validation:** `imported`

## When to use

- Burrows-Wheeler Transform Inversion without Terminator (ASIS CTF Finals 2016)
- general
- reverse_engineering

## Steps

### 1. Recognize Burrows-Wheeler Transform Inversion without Terminator (ASIS CTF Finals 2016)

BWT applied to binary representation without a standard terminating character. Requires brute-force inversion by trying all possible original strings.

### 2. Burrows-Wheeler Transform Inversion without Terminator (ASIS CTF Finals 2016)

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

## Placeholders to review

`BWT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
