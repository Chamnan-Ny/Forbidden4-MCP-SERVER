# The Odyssey

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-20F7196F19962CF6`
> Repository: hax1ng/pwnsec-ctf-2026
> Original path: crypto/the-odyssey/README.md
> Source: https://github.com/hax1ng/pwnsec-ctf-2026/blob/e318d219c0b701ff6bdc9200d79ac90f264a12c7/crypto/the-odyssey/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

odysseus needed 20 years to go back home, would you take longer than him to solve this challenge? @ibrahim Attachments: the-odyssey.zip (archive password:  The archive ships chall.py and util.py. util.py implements a byte-sized Keccak-style sponge; chall.py dumps three kinds of leaks and then asks for one 12-byte administrator tag. Send the right tag and the socket prints the flag.

## Concept

Reproduce the documented solution for The Odyssey and recover the flag.

## Objective

Reproduce the documented solution for The Odyssey and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 5/5 snippets parsed; none executed.

## Indicators

- Initial Analysis
- The Vulnerability / Core Concept
- Exploitation
- Exploitation (command 2)

## Tools

python, sage

## Phases

### analysis: Initial Analysis

The primitive in util.py is a 25-byte (200-bit) Keccak: rate 16 bytes, turn() = 18 rounds, edge() stops 3 rounds early, tail() applies those last 3 rounds, peek() leaks 8 bytes, tag() returns 12. The secret sponge state is opened(key, fog) = turn(key + fog) with a 16-byte key and 9-byte fog. We never need key or fog — recovering the 25-byte opened state* is enough to forge any tag. For each of two 24-byte guest messages the server computes a pre-tail state before, then flips one secret byte posi

```python
state = before[:]
state[position] ^= wire[label]
scan[label] = peek(tail(state))
```

**Expected:** returns 12.

### analysis: The Vulnerability / Core Concept

Everything hinges on the helper shape(), which evaluates all low-degree Boolean monomials at a byte: Random XORs of these evaluations are Reed–Muller codewords — small gives RM(3, 8), wide gives RM(4, 8). A random permutation of the 256 byte-labels shuffles the evaluation order but *cannot destroy the code*, and RM duality (RM(r,8)^⊥ = RM(7−r,8)) is what lets us recover the hidden byte geometry. The attack peels the challenge apart in layers: HSSP lattices turn the wake subset sums back into bin

```python
small = [x for x in range(256) if x.bit_count() < 4]   # monomials of degree < 4
wide  = [x for x in range(256) if x.bit_count() < 5]    # degree < 5
```

### exploitation: Exploitation

Keep the TLS connection open while solving (the instance is fresh per connection): 1. Recover the Reed–Muller coordinates (recover_maps.sage). Each wake is a hidden subset-sum problem mod p = 2^512 − 569: 24 columns are RM(3,8) codewords, 2 are noise. A two-pass Nguyen–Stern LLL recovers the 26 hidden binary component vectors per wake; a 2^13 + 2^13 meet-in-the-middle subset-sum table decodes every value. The three wake groups overlap by exactly 12 genuine codewords, so pairwise intersection dro

```bash
ncat --ssl CHALLENGE_HOST 443 | tee instance.txt
```

**Expected:** reveals all 8 bad columns.

### exploitation: Exploitation (command 2)

Keep the TLS connection open while solving (the instance is fresh per connection): 1. Recover the Reed–Muller coordinates (recover_maps.sage). Each wake is a hidden subset-sum problem mod p = 2^512 − 569: 24 columns are RM(3,8) codewords, 2 are noise. A two-pass Nguyen–Stern LLL recovers the 26 hidden binary component vectors per wake; a 2^13 + 2^13 meet-in-the-middle subset-sum table decodes every value. The three wake groups overlap by exactly 12 genuine codewords, so pairwise intersection dro

```bash
sage-run recover_maps.sage instance.txt recovered.json
```

**Expected:** reveals all 8 bad columns.

### exploitation: Exploitation (command 3)

Keep the TLS connection open while solving (the instance is fresh per connection): 1. Recover the Reed–Muller coordinates (recover_maps.sage). Each wake is a hidden subset-sum problem mod p = 2^512 − 569: 24 columns are RM(3,8) codewords, 2 are noise. A two-pass Nguyen–Stern LLL recovers the 26 hidden binary component vectors per wake; a 2^13 + 2^13 meet-in-the-middle subset-sum table decodes every value. The three wake groups overlap by exactly 12 genuine codewords, so pairwise intersection dro

```bash
python3 analyze_options.py recovered.json
```

**Expected:** reveals all 8 bad columns.

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:

## Lessons Learned

- None of the three leaks looks friendly on its own — giant subset sums, noisy
- Reed–Muller structure survives permutation: Schur products climb the degree,
- Cube sums (Boolean derivatives over affine cubes) are the classic way to kill a
- You rarely need the "real" secret:  the 25-byte opened sponge state is

## Source

- Repository: `hax1ng/pwnsec-ctf-2026`
- Path: `crypto/the-odyssey/README.md`
- Commit: `e318d219c0b701ff6bdc9200d79ac90f264a12c7`
- URL: https://github.com/hax1ng/pwnsec-ctf-2026/blob/e318d219c0b701ff6bdc9200d79ac90f264a12c7/crypto/the-odyssey/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
