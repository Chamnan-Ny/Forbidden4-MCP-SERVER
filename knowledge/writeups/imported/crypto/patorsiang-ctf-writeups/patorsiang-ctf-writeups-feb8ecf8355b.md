# Mod 26

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-76628ACBA9F35194`
> Repository: patorsiang/ctf-writeups
> Original path: practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/mod-26/README.md
> Source: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/mod-26/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** CyLab Academy / picoCTF
**Difficulty:** 

## Description

The challenge hands over a single string and says it can be solved in the browser with CyberChef: The goal is to decode it into the flag.

## Concept

The challenge hands over a single string and says it can be solved in the browser with CyberChef: The goal is to decode it into the flag.

## Objective

Reproduce the documented solution for Mod 26 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Problem Summary
- Key Idea
- CyberChef Recipe
- Commands Or Script

## Tools

python, file, cyberchef

## Phases

### analysis: Problem Summary

The challenge hands over a single string and says it can be solved in the browser with CyberChef: The goal is to decode it into the flag.

**Expected:** <REDACTED_FLAG>

### analysis: Key Idea

The title is the hint. "Mod 26" means arithmetic on the 26-letter alphabet — a Caesar shift. Line up the known prefix: A shift of 13 is ROT13, the special case everyone memorises. The nice part: 13 + 13 = 26 ≡ 0 (mod 26), so ROT13 is its own inverse. Encoding and decoding are the same operation, which is why CyberChef only gives you one ROT13 button rather than an encode/decode pair.

**Expected:** c -> p   is +13
v -> i   is +13
p -> c   is +13
b -> o   is +13

### analysis: CyberChef Recipe

Paste the ciphertext into Input; the flag appears in Output. Two notes: There is no "decode" button, and that is the lesson. ROT13 is an involution, so the same operation encodes and decodes. Compare From Base64, which needs a separate To Base64 — a real inverse pair. If the shift weren't 13, the same operation covers it: set Amount to the shift, or use ROT13 Brute Force to dump all 26 candidates at once and eyeball the readable one. That is the general Caesar tool. Terminal route, no tooling ne

```bash
echo "<REDACTED_FLAG>" | tr 'A-Za-z' 'N-ZA-Mn-za-m'
```

**Expected:** Output.

### analysis: Commands Or Script

solve.py implements a general Caesar rather than hardcoding 13, and recovers the shift from the picoCTF{ crib instead of assuming it: The ciphertext is not a literal in solve.py. It is read from values.txt, which is the single source of truth for the challenge input — a second copy would be a second thing to keep in sync, with nothing enforcing that it stays in sync. test_recon.py covers the flag, the crib-derived shift, non-letter pass-through, a ciphertext no shift can fix (so the finder is pr

```bash
python3 solve.py
# shift: 13
# FLAG: <REDACTED_FLAG>
```

### analysis: Commands Or Script (command 2)

solve.py implements a general Caesar rather than hardcoding 13, and recovers the shift from the picoCTF{ crib instead of assuming it: The ciphertext is not a literal in solve.py. It is read from values.txt, which is the single source of truth for the challenge input — a second copy would be a second thing to keep in sync, with nothing enforcing that it stays in sync. test_recon.py covers the flag, the crib-derived shift, non-letter pass-through, a ciphertext no shift can fix (so the finder is pr

```bash
printf '<REDACTED_FLAG>\n' > values.txt && python3 test_recon.py
    assert rot13(CIPHERTEXT) == FLAG
AssertionError
```

### analysis: Commands Or Script (command 3)

solve.py implements a general Caesar rather than hardcoding 13, and recovers the shift from the picoCTF{ crib instead of assuming it: The ciphertext is not a literal in solve.py. It is read from values.txt, which is the single source of truth for the challenge input — a second copy would be a second thing to keep in sync, with nothing enforcing that it stays in sync. test_recon.py covers the flag, the crib-derived shift, non-letter pass-through, a ciphertext no shift can fix (so the finder is pr

```bash
python3 test_recon.py    # or: pytest test_recon.py
```

### flag_recovery: Flag

Perform the documented Flag step.

**Expected:** <REDACTED_FLAG>

## Lessons Learned

- The flag is a joke, and the joke is the lesson. "next time I'll try
- Derive the key, don't guess it. ROT13 is the famous shift, but the
- Structure surviving intact (spaces, braces, punctuation in place) is the
- Brute force is trivially cheap here anyway: 26 keys, eyeball the one that

## Source

- Repository: `patorsiang/ctf-writeups`
- Path: `practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/mod-26/README.md`
- Commit: `035b7b41773f74bca12eb1cda7b3facfa567966b`
- URL: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/mod-26/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
