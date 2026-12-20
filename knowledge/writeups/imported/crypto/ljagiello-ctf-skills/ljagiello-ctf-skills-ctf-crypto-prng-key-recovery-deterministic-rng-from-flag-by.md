# CTF Crypto - PRNG & Key Recovery - Deterministic RNG from Flag Bytes + Hill Climbing (VuwCTF 2025)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-237DCBAB3D94D849`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/prng.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#deterministic-rng-from-flag-bytes-hill-climbing-vuwctf-2025
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `prng`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Totally Random Art): Flag bytes seed Python random.Random(). First N bytes of flag are known format, remaining bytes produce deterministic output.

## Concept

Apply the documented Deterministic RNG from Flag Bytes + Hill Climbing (VuwCTF 2025) technique when a challenge shows the same pattern.

## Objective

Apply the documented Deterministic RNG from Flag Bytes + Hill Climbing (VuwCTF 2025) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Totally Random Art): Flag bytes seed Python random.Random(). First N bytes of flag are known format, remaining bytes produce deterministic output.
- Deterministic RNG from Flag Bytes + Hill Climbing (VuwCTF 2025)

## Tools

python

## Phases

### analysis: Recognize Deterministic RNG from Flag Bytes + Hill Climbing (VuwCTF 2025)

(Totally Random Art): Flag bytes seed Python random.Random(). First N bytes of flag are known format, remaining bytes produce deterministic output.

### exploitation: Deterministic RNG from Flag Bytes + Hill Climbing (VuwCTF 2025)

Apply the documented deterministic rng from flag bytes + hill climbing (vuwctf 2025) technique with challenge-specific parameters and inspect the result.

```python
import random

def render(flag_bytes):
    rng = random.Random()
    rng.seed(flag_bytes)
    grid = [[0]*10 for _ in range(5)]
    for b in flag_bytes:
        steps, stroke = divmod(b, 16)
        x, y = 0, 0
        for _ in range(steps):
            dx, dy = rng.choice([(0,1),(0,-1),(1,0),(-1,0)])
            x = (x + dx) % 10
            y = (y + dy) % 5
        grid[y][x] = (grid[y][x] + stroke) % 16
    return grid

# Hill climb: try each byte value, keep the one that maximizes grid match
target = parse_target_art()
flag = list(b'<REDACTED_FLAG>')
for pos in range(7, 17):
    best_score, best_char = -1, 0
    for c in range(32, 127):
        candidate = bytes(flag + [c])
        score = sum(1 for y in range(5) for x in range(10)
                    if render(candidate)[y][x] == target[y][x])
        if score > best_score:
            best_score, best_char = score, c
    flag.append(best_char)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/prng.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#deterministic-rng-from-flag-bytes-hill-climbing-vuwctf-2025

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
