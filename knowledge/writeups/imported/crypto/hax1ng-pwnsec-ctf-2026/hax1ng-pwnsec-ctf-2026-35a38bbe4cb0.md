# skill issue '@'aelmo

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9FE36BEE2004308F`
> Repository: hax1ng/pwnsec-ctf-2026
> Original path: crypto/skill-issue-aelmo/README.md
> Source: https://github.com/hax1ng/pwnsec-ctf-2026/blob/e318d219c0b701ff6bdc9200d79ac90f264a12c7/crypto/skill-issue-aelmo/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

Ok mr aelmo we need to talk... @ibrahim Attachments: skill-issue----aelmo.zip (archive password:  The archive contains a single SageMath generator, chall.py. No network interaction is required beyond grabbing one static output blob.

## Concept

Reproduce the documented solution for skill issue '@'aelmo and recover the flag.

## Objective

Reproduce the documented solution for skill issue '@'aelmo and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/4 snippets parsed; none executed.

## Indicators

- Initial Analysis
- Initial Analysis (command 2)
- Exploitation
- Exploitation (command 2)

## Tools

python, sage

## Phases

### analysis: Initial Analysis

chall.py builds a secret the hard way. It picks a random 2048-bit prime p (never printed), derives three random 16x16 byte matrices m0, m1, m2, and "mixes" each one entry-by-entry with public, seed-derived factors: The mixing diagonals d0, d1, d2 come from the printed seed via SHAKE-256, so we can recompute every factor 1 + d[i] - d[j]. The three mixed blocks are then stacked into a 48x48 upper block-Toeplitz matrix: The server prints the seed, the flag length, and as a flat list of 2304 integer

```python
def mix(m, d):
    return matrix(ZZ, n, n, [(1 + d[i] - d[j]) * ZZ(m[i, j]) for i in range(n) for j in range(n)])
```

**Expected:** X = [ x0 x1 x2 ]
    [  0 x0 x1 ]
    [  0  0 x0 ]
...
C = f(X) mod p,     f(t) = t^4097 + 3*t^257 + 11*t^17 + 42*t + 99

### analysis: Initial Analysis (command 2)

chall.py builds a secret the hard way. It picks a random 2048-bit prime p (never printed), derives three random 16x16 byte matrices m0, m1, m2, and "mixes" each one entry-by-entry with public, seed-derived factors: The mixing diagonals d0, d1, d2 come from the printed seed via SHAKE-256, so we can recompute every factor 1 + d[i] - d[j]. The three mixed blocks are then stacked into a 48x48 upper block-Toeplitz matrix: The server prints the seed, the flag length, and as a flat list of 2304 integer

```python
sealed = xor(flag, mask(p, len(flag)))
```

**Expected:** X = [ x0 x1 x2 ]
    [  0 x0 x1 ]
    [  0  0 x0 ]
...
C = f(X) mod p,     f(t) = t^4097 + 3*t^257 + 11*t^17 + 42*t + 99

### exploitation: Exploitation

The end-to-end driver is solve.py, which chains the four substantive stages. Run it on a host with sage-run and flatter (the two lattice reductions are the expensive part — roughly 9 minutes and 1 minute on this instance): Stage 1 — project and extract the orthogonal lattice (projected_embedding.sage). We select 152 of the 256 matrix coordinates (deterministically from the seed, always including every diagonal entry, the full first row, and the first four full columns), build V = [vec(I); vec(C0

```bash
python3 solve.py remote_public.json remoteemb
```

### exploitation: Exploitation (command 2)

The end-to-end driver is solve.py, which chains the four substantive stages. Run it on a host with sage-run and flatter (the two lattice reductions are the expensive part — roughly 9 minutes and 1 minute on this instance): Stage 1 — project and extract the orthogonal lattice (projected_embedding.sage). We select 152 of the 256 matrix coordinates (deterministically from the seed, always including every diagonal entry, the full first row, and the first four full columns), build V = [vec(I); vec(C0

```python
for j in range(4):
    e = sum(C[0][k]*partial[k*N+j] - partial[k]*C[k][j] for k in range(N))
p = gcd(abs(e0), abs(e1), abs(e2), abs(e3))
```

### flag_recovery: Flag

A cached final run prints:

Documented artifact:

**Expected:** [*] short second-kernel rows: [(5, 1), (35, 48805)]
[+] recovered p (2048 bits) = 1933285945531078796485996...
[+] unique diagonal shift 127
[+] inverted f modulo charpoly(x0)^3
[+] insertion offset 219
[+] flag bytes b''
[FLAG]

## Lessons Learned

- A hidden modulus can be recovered indirectly: find a short secret vector in a
- Large-penalty lattice embeddings are a practical way to extract integer
- The scalar-identity ambiguity (A vs A + tI) is natural in matrix-centralizer
- For repeated block-triangular matrices, inverting a scalar polynomial modulo an

## Source

- Repository: `hax1ng/pwnsec-ctf-2026`
- Path: `crypto/skill-issue-aelmo/README.md`
- Commit: `e318d219c0b701ff6bdc9200d79ac90f264a12c7`
- URL: https://github.com/hax1ng/pwnsec-ctf-2026/blob/e318d219c0b701ff6bdc9200d79ac90f264a12c7/crypto/skill-issue-aelmo/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
