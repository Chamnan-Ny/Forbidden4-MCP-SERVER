# CTF Reverse - Competition-Specific Patterns (Part 3) - Sliding Window Popcount Differential Propagation (BearCatCTF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-56874F0B9098A727`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns-ctf-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#sliding-window-popcount-differential-propagation-bearcatctf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Treasure Hunt 4): Binary validates input via expected popcount (number of set bits) for each position of a 16-bit sliding window over the input bits.

## Concept

Apply the documented Sliding Window Popcount Differential Propagation (BearCatCTF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Sliding Window Popcount Differential Propagation (BearCatCTF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Treasure Hunt 4): Binary validates input via expected popcount (number of set bits) for each position of a 16-bit sliding window over the input bits.
- Sliding Window Popcount Differential Propagation (BearCatCTF 2026)

## Tools

python

## Phases

### analysis: Recognize Sliding Window Popcount Differential Propagation (BearCatCTF 2026)

(Treasure Hunt 4): Binary validates input via expected popcount (number of set bits) for each position of a 16-bit sliding window over the input bits.

### exploitation: Sliding Window Popcount Differential Propagation (BearCatCTF 2026)

Apply the documented sliding window popcount differential propagation (bearcatctf 2026) technique with challenge-specific parameters and inspect the result.

**Expected:** popcount(window[i+1]) - popcount(window[i]) = bit[i+16] - bit[i]

### analysis: Sliding Window Popcount Differential Propagation (BearCatCTF 2026) (implementation 2)

Apply the documented sliding window popcount differential propagation (bearcatctf 2026) technique with challenge-specific parameters and inspect the result.

```python
expected = [...]  # 337 expected popcount values
total_bits = 337 + 15  # = 352

# Brute-force the initial 16-bit window (must have popcount = expected[0])
for start_val in range(0x10000):
    if bin(start_val).count('1') != expected[0]:
        continue

    bits = [0] * total_bits
    for j in range(16):
        bits[j] = (start_val >> (15 - j)) & 1

    valid = True
    for i in range(len(expected) - 1):
        new_bit = bits[i] + (expected[i + 1] - expected[i])
        if new_bit not in (0, 1):
            valid = False
            break
        bits[i + 16] = new_bit

    if valid:
        # Convert bits to bytes
        flag_bytes = bytes(int(''.join(map(str, bits[i:i+8])), 2)
                          for i in range(0, total_bits, 8))
        if b'BCCTF' in flag_bytes or flag_bytes[:5].isascii():
            print(flag_bytes.decode(errors='replace'))
            break
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns-ctf-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#sliding-window-popcount-differential-propagation-bearcatctf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
