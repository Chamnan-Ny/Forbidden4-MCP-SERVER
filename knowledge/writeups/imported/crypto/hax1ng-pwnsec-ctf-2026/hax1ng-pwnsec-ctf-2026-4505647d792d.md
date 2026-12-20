# tap tap

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1BCC901F723E2EAA`
> Repository: hax1ng/pwnsec-ctf-2026
> Original path: crypto/tap-tap/README.md
> Source: https://github.com/hax1ng/pwnsec-ctf-2026/blob/e318d219c0b701ff6bdc9200d79ac90f264a12c7/crypto/tap-tap/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `prng`
**Platform:** Unknown
**Difficulty:** 

## Description

tap tap, who's there? @Tsumi We get chall.py, which generates a sequence of big numbers, chops the low bits off each, prints the high bits plus a ciphertext, and quits.

## Concept

Reproduce the documented solution for tap tap and recover the flag.

## Objective

Reproduce the documented solution for tap tap and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Initial Analysis
- The Vulnerability / Core Concept
- Exploitation
- Exploitation (command 2)

## Tools

python, strings, git, sage

## Phases

### analysis: Initial Analysis

The whole generator fits in a few lines: Three things are secret: the prime p, the 25 coefficients C, and the full sequence A (low bits included). The hashing itself is not broken — SHA-256 and SHAKE-256 are doing their job. The weakness is that their input is a recoverable linear sequence. Each printed value is a 128-bit number with its bottom 48 bits sawn off: So we know 80 of the 128 bits of each output, for 180 consecutive outputs.

```python
p = 2**128 - randint(2**48, 2**50)       # prime just below 2^128
while not isPrime(p):
    p -= 1

n = 25
C = [randint(1, p) for _ in range(n)]    # 25 secret feedback coefficients
A = [randint(1, p) for _ in range(n)]    # 25 secret initial state words

for _ in range(180):                      # extend the sequence 180 steps
    A.append(sum(ci * ai for ci, ai in zip(C[::-1], A[::-1])) % p)

Y = [ai >> 48 for ai in A[::-1][:180]][::-1]   # leak only the top 80 bits

seed = sha256(''.join(map(str, A)).encode()).digest()
key  = shake_256(seed).digest(len(flag))
ct   = strxor(key, flag)
```

**Expected:** A[i+25] = 2^48 * Y[i] + z[i],   0 <= z[i] < 2^48

### analysis: The Vulnerability / Core Concept

This is a Fibonacci-style LFSR over GF(p) of order 25: If full outputs were printed, plain linear algebra would recover the coefficients. The twist is that only the high 80 bits leak and the recurrence is over an unknown prime. But "many modular linear equations, each off by a small error" is precisely what lattice reduction eats for breakfast. This is the truncated-LFSR / truncated-LCG family of attacks. A couple of structural gifts make it tractable: p lives just below 2^128. p = 2^128 - (a 48

**Expected:** A[t] = C[0]*A[t-25] + C[1]*A[t-24] + ... + C[24]*A[t-1]   (mod p)

### exploitation: Exploitation

Full solver: solve_tap.py. It wraps the lattice engine from truncated-fibonacci-lfsr-solver with the challenge-specific parsing, sequence rebuild, and decryption. Step 1 — Find annihilating relations with a lattice. Take length-90 sliding windows of the leaked values. Because the real sequence has order 25, enough shifted windows can't be independent; there are integer combinations that cancel modulo the real p. The hidden low bits add a small error, which lattice reduction (flatter + a short BK

```python
seed = sha256("".join(map(str, A)).encode()).digest()
key  = shake_256(seed).digest(len(ct))
flag = bytes(x ^ y for x, y in zip(ct, key))
```

**Expected:** p = 340282366920938463463374127620052448857
...
A[i] = C[0]^-1 * (A[i+25] - C[1]*A[i+1] - ... - C[24]*A[i+24])  (mod p)
...
[*] gcd(resultants) has 3200 bits
[*] Modulus candidates: [340282366920938463463374127620052448857]
[+] p = 340282366920938463463374127620052448857
[+] flag = b''

### exploitation: Exploitation (command 2)

Full solver: solve_tap.py. It wraps the lattice engine from truncated-fibonacci-lfsr-solver with the challenge-specific parsing, sequence rebuild, and decryption. Step 1 — Find annihilating relations with a lattice. Take length-90 sliding windows of the leaked values. Because the real sequence has order 25, enough shifted windows can't be independent; there are integer combinations that cancel modulo the real p. The hidden low bits add a small error, which lattice reduction (flatter + a short BK

```bash
git clone https://github.com/MrBanhMi/truncated-fibonacci-lfsr-solver.git
PYTHONPATH="$PWD/truncated-fibonacci-lfsr-solver" sage-run solve_tap.py chall.py
```

**Expected:** p = 340282366920938463463374127620052448857
...
A[i] = C[0]^-1 * (A[i+25] - C[1]*A[i+1] - ... - C[24]*A[i+24])  (mod p)
...
[*] gcd(resultants) has 3200 bits
[*] Modulus candidates: [340282366920938463463374127620052448857]
[+] p = 340282366920938463463374127620052448857
[+] flag = b''

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:

## Lessons Learned

- Chopping bits off a linear-recurrence output doesn't make it safe: every sample still satisfies the same recurrence, and 180 of them give a lattice tons of repeated structure.
- Resultants + GCD recover an unknown modulus from polynomials that share a factor modulo it (p^25 shows up as a ~3200-bit GCD).
- A prime "near a power of two" is a gift — you know where to look even before recovering it.
- Once the generator state is recovered, strong final hashes (SHA-256/SHAKE-256) can't save it: the attacker reconstructs their exact input. And watch the exact serialization — decimal join with no separators.

## Source

- Repository: `hax1ng/pwnsec-ctf-2026`
- Path: `crypto/tap-tap/README.md`
- Commit: `e318d219c0b701ff6bdc9200d79ac90f264a12c7`
- URL: https://github.com/hax1ng/pwnsec-ctf-2026/blob/e318d219c0b701ff6bdc9200d79ac90f264a12c7/crypto/tap-tap/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
