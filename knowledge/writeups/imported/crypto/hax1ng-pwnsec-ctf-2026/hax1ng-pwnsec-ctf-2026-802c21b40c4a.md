# The One Hit Wonder

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-44FD2B71B8BDD06D`
> Repository: hax1ng/pwnsec-ctf-2026
> Original path: crypto/the-one-hit-wonder/README.md
> Source: https://github.com/hax1ng/pwnsec-ctf-2026/blob/e318d219c0b701ff6bdc9200d79ac90f264a12c7/crypto/the-one-hit-wonder/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Pwnsec CTF 2026
**Difficulty:** 

## Description

The challenge is an interactive service (chall.py) with a tiny menu: It generates a 1536-bit strong prime p and two secrets u, v, then lets you "tap" the function z(t) = v / (u + t) mod p at up to eight distinct inputs — but each tap only returns the top 890 bits of z. The check option asks you to hand back the exact u and v; a wrong guess just prints no. Get it right and it prints the flag.

## Concept

Reproduce the documented solution for The One Hit Wonder and recover the flag.

## Objective

Reproduce the documented solution for The One Hit Wonder and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Initial Analysis
- The Vulnerability / Core Concept
- Exploitation
- Exploitation (command 2)

## Tools

python, sage

## Phases

### analysis: Initial Analysis

The relevant part of chall.py: Sizes: 890 known bits out of 1536 sounds generous, but every sample hides a *different* 646-bit suffix, and check is one-shot — no brute force. The eight taps have to cooperate.

```python
p = int(getStrongPrime(1536))
n = p.bit_length()          # 1536
k = (58 * n) // 100         # 890 kept bits
u = randbelow(p)
v = randbelow(p - 1) + 1
...
z = (v * pow((t + u) % p, -1, p)) % p
h = top(z, k, n)            # z >> (1536 - 890)  -> drops the low 646 bits
```

**Expected:** modulus      n = 1536 bits
returned     k =  890 bits  (per tap)
hidden       646 bits  (per tap)
samples      8

### analysis: The Vulnerability / Core Concept

Write each unknown value as z_i = h_i·B + r_i with B = 2^646 and 0 ≤ r_i < B. Centering the missing interval, set C_i = h_i·B + B/2 and e_i = z_i − C_i, so −B/2 ≤ e_i < B/2. The original relation becomes That is bilinear (it contains e_i·u), which ordinary hidden-number-problem lattices can't attack directly. The key move is to choose consecutive taps t_i = i for i = 0..7 and take repeated finite differences. Because z_i = v/(u+i), the reciprocal finite-difference identity makes the transformed

**Expected:** (C_i + e_i)(u + t_i) = v  mod p.
...
(7 − j)·S_{j+1} = (x − j)·S_j   mod p,    j = 0..6.

### exploitation: Exploitation

Collect eight consecutive taps. solve_remote.py connects to the live service (host redacted to CHALLENGE_HOST), pulls p, n, k, and taps t = 0,1,...,7. Crucially it keeps the TLS session open the whole time — the prime and secrets are fresh per connection, so the check has to happen on the same socket. While the heavy lattice work runs, it keeps the session alive with the harmless log command. Solve the bounded errors with Cuso (solve_difference.py). This is the core solver. It rebuilds the finit

```python
rels = [(7-i)*s[i+1] - (x-i)*s[i] == 0 for i in range(7)]
roots = cuso.find_small_roots(
    rels, bounds, modulus=p,
    use_graph_optimization=False,   # unhelpful for this sparse chain
    allow_partial_solutions=True,   # d_j recovered even if x isn't in the dict
)
```

**Expected:** returns one partial root with every d_j.

### exploitation: Exploitation (command 2)

Collect eight consecutive taps. solve_remote.py connects to the live service (host redacted to CHALLENGE_HOST), pulls p, n, k, and taps t = 0,1,...,7. Crucially it keeps the TLS session open the whole time — the prime and secrets are fresh per connection, so the check has to happen on the same socket. While the heavy lattice work runs, it keeps the session alive with the harmless log command. Solve the bounded errors with Cuso (solve_difference.py). This is the core solver. It rebuilds the finit

```python
for t in range(8):
    z = v * pow((u+t) % p, -1, p) % p
    assert (z >> 646) == highs[t]
```

**Expected:** returns one partial root with every d_j.

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:
<REDACTED_FLAG>

## Lessons Learned

- The challenge isn't about guessing missing bits — it's about *choosing queries
- Finite differences of v/(u+i) kill the numerator v and leave a single large
- allow_partial_solutions=True matters: Cuso can return the bounded roots even
- Dead ends worth remembering: treating products u·e_i as independent linear

## Source

- Repository: `hax1ng/pwnsec-ctf-2026`
- Path: `crypto/the-one-hit-wonder/README.md`
- Commit: `e318d219c0b701ff6bdc9200d79ac90f264a12c7`
- URL: https://github.com/hax1ng/pwnsec-ctf-2026/blob/e318d219c0b701ff6bdc9200d79ac90f264a12c7/crypto/the-one-hit-wonder/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
