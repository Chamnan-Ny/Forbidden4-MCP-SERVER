# math or meth?

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-39B831EA0DE39E09`
> Repository: hax1ng/the-few-chosen-ctf-2026
> Original path: crypto/math-or-meth/README.md
> Source: https://github.com/hax1ng/the-few-chosen-ctf-2026/blob/05d15b328273d9b78e4d1a7f661c9691d075a513/crypto/math-or-meth/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `lattice`
**Platform:** Unknown
**Difficulty:** 

## Description

We get two files: chall.py (the generator) and output.py (its printed output — a big prime p and a list h). No remote service, everything is offline. The generator takes the flag body (the text inside <REDACTED_FLAG>"math or meth?" and the "Br Ba" (Breaking Bad) flavor are just there to tell you it's a math challenge. Flag format is the standard <REDACTED_FLAG>

## Concept

Reproduce the documented solution for math or meth? and recover the flag.

## Objective

Reproduce the documented solution for math or meth? and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Initial Analysis
- Flag

## Tools

python, sage

## Phases

### analysis: Initial Analysis

chall.py is tiny and tells you exactly how the data is built: From output.py: n = 57, m = 88, B = 32, p is a 1084-bit prime, and h is 88 residues mod p. So we know: The message is 88 base-33 digits, each in [0, 32] (that's min(v) >= 0, max(v) <= 32). One of the 57 rows of A is literally the flag's digit expansion. h[j] = sum_i a[i] * A[i][j] mod p, i.e. h is a random mod-p linear combination of the 57 rows. The key structural fact: h lives in the row space of A mod p, so h is orthogonal (mod p)

```python
n = 57
B = 32
base = B + 1            # 33
p = getPrime(1084)

x = bytes_to_long(msg)
row = []                # base-33 little-endian digits of the message
while x:
    row.append(x % base)
    x //= base

m = len(row)
assert n < m
a = [secrets.randbelow(p) for _ in range(n)]                     # 57 secret weights mod p
A = [[secrets.randbelow(base) for _ in range(m)] for _ in range(n)]  # 57 x m base-33 matrix
planted_idx = secrets.randbelow(n)
A[planted_idx] = row[:]                                          # one row IS the flag digits

h = [sum(a[i] * A[i][j] for i in range(n)) % p for j in range(m)]  # published, length m
```

**Expected:** output.

### flag_recovery: Flag

CVP against the digit cube recovers the one printable row, whose base-33 decoding is the flag body:

**Expected:** this_is_a_very_very_long_flag_for_a_short_ctf_chall_ggs

## Lessons Learned

- Recognize the shape: "secret small matrix + published mod p linear combos of it" is the
- Orthogonal lattice attack in two moves: first recover the integer *kernel* of the hidden matrix
- Bounds are your friend: knowing every entry is in [0,32] turns "which lattice point?" into a
- Offload the reduction: the actual LLL/BKZ work (via flatter) is the only expensive part —

## Source

- Repository: `hax1ng/the-few-chosen-ctf-2026`
- Path: `crypto/math-or-meth/README.md`
- Commit: `05d15b328273d9b78e4d1a7f661c9691d075a513`
- URL: https://github.com/hax1ng/the-few-chosen-ctf-2026/blob/05d15b328273d9b78e4d1a7f661c9691d075a513/crypto/math-or-meth/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
