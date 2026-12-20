# CTF Misc - Games, VMs & Constraint Solving (Part 2) - De Bruijn Sequence for Substring Coverage (BearCatCTF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-62910F128130824C`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/games-and-vms-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-2.md#de-bruijn-sequence-for-substring-coverage-bearcatctf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Brown's Revenge): Server generates random n-bit binary code each round. Input must contain the code as a substring. Pass 20+ rounds with a single fixed input under a character limit.

## Concept

Apply the documented De Bruijn Sequence for Substring Coverage (BearCatCTF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented De Bruijn Sequence for Substring Coverage (BearCatCTF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Brown's Revenge): Server generates random n-bit binary code each round. Input must contain the code as a substring. Pass 20+ rounds with a single fixed input under a character lim
- De Bruijn Sequence for Substring Coverage (BearCatCTF 2026)

## Tools

python, strings

## Phases

### analysis: Recognize De Bruijn Sequence for Substring Coverage (BearCatCTF 2026)

(Brown's Revenge): Server generates random n-bit binary code each round. Input must contain the code as a substring. Pass 20+ rounds with a single fixed input under a character limit.

### exploitation: De Bruijn Sequence for Substring Coverage (BearCatCTF 2026)

Apply the documented de bruijn sequence for substring coverage (bearcatctf 2026) technique with challenge-specific parameters and inspect the result.

```python
def de_bruijn(k, n):
    """Generate de Bruijn sequence B(k, n): cyclic sequence containing
    every k-ary string of length n exactly once as a substring."""
    a = [0] * k * n
    sequence = []
    def db(t, p):
        if t > n:
            if n % p == 0:
                sequence.extend(a[1:p+1])
        else:
            a[t] = a[t - p]
            db(t + 1, p)
            for j in range(a[t - p] + 1, k):
                a[t] = j
                db(t + 1, t)
    db(1, 1)
    return sequence

# For 12-bit binary codes: B(2, 12) has length 4096
seq = ''.join(map(str, de_bruijn(2, 12)))
payload = seq + seq[:11]  # Linearize: 4096 + 11 = 4107 chars
# Every possible 12-bit code appears as a substring
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/games-and-vms-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-2.md#de-bruijn-sequence-for-substring-coverage-bearcatctf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
