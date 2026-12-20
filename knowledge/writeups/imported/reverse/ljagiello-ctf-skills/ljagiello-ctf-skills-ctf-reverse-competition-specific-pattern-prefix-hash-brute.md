# CTF Reverse - Competition-Specific Patterns (Part 2) - Prefix Hash Brute-Force (Nullcon 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D0DE698D14CABB97`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns-ctf-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-2.md#prefix-hash-brute-force-nullcon-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Hashinator): Binary hashes every prefix of the input independently and outputs one digest per prefix. Given N output digests, the flag has N-1 characters.

## Concept

Apply the documented Prefix Hash Brute-Force (Nullcon 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Prefix Hash Brute-Force (Nullcon 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Hashinator): Binary hashes every prefix of the input independently and outputs one digest per prefix. Given N output digests, the flag has N-1 characters.
- Prefix Hash Brute-Force (Nullcon 2026)

## Tools

python

## Phases

### analysis: Recognize Prefix Hash Brute-Force (Nullcon 2026)

(Hashinator): Binary hashes every prefix of the input independently and outputs one digest per prefix. Given N output digests, the flag has N-1 characters.

### exploitation: Prefix Hash Brute-Force (Nullcon 2026)

Apply the documented prefix hash brute-force (nullcon 2026) technique with challenge-specific parameters and inspect the result.

```python
for pos in range(1, len(target_hashes)):
    for ch in charset:
        candidate = known_prefix + ch + padding
        hashes = run_binary(candidate)
        if hashes[pos] == target_hashes[pos]:
            known_prefix += ch
            break
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns-ctf-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-2.md#prefix-hash-brute-force-nullcon-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
