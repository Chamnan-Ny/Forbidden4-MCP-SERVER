# CTF Reverse - Language-Specific Techniques - Code Coverage Side-Channel Attack

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-77A5B2EC28854193`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/languages.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages.md#code-coverage-side-channel-attack
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Coverup, Nullcon 2026): PHP challenge provides XDebug code coverage data alongside encrypted output.

## Concept

Apply the documented Code Coverage Side-Channel Attack technique when a challenge shows the same pattern.

## Objective

Apply the documented Code Coverage Side-Channel Attack technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Coverup, Nullcon 2026): PHP challenge provides XDebug code coverage data alongside encrypted output.
- Code Coverage Side-Channel Attack

## Tools

python

## Phases

### analysis: Recognize Code Coverage Side-Channel Attack

(Coverup, Nullcon 2026): PHP challenge provides XDebug code coverage data alongside encrypted output.

### exploitation: Code Coverage Side-Channel Attack

Apply the documented code coverage side-channel attack technique with challenge-specific parameters and inspect the result.

```python
import json

# Load coverage data
with open('coverage.json') as f:
    cov = json.load(f)

# Extract executed XOR values from branch coverage
executed_xored = set()
for line_no, hit_count in cov['encrypt.php']['lines'].items():
    if hit_count > 0:
        # Map line numbers to the chr(N) value in the if-statement
        executed_xored.add(extract_value_from_line(line_no))

# For each position, filter candidates
for pos in range(len(ciphertext)):
    candidates = []
    for key_byte in range(256):
        xored = plaintext_byte ^ key_byte  # or reverse S-box lookup
        if xored in executed_xored:
            candidates.append(key_byte)
    # Combined with known plaintext prefix, this uniquely determines key
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/languages.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages.md#code-coverage-side-channel-attack

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
