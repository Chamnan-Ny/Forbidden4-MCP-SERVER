---
id: challenge-chinese-remainder-theorem-4a4b4b
name: chinese remainder theorem
description: If moduli (n1, n2, etc.) are co-primes, the following rules hold: In addition, if the values of a1, a2, … ak and n1, n2, … nk are defined, we can calculate x by the following approach.
category: pwn
triggers: [chinese remainder theorem, general, unknown, chinese, remainder, theorem]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-c1cdad0da1e8
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# chinese remainder theorem

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-c1cdad0da1e8.json` (`TECH-8D99B65496172B8F`)
**Source validation:** `imported`

## When to use

- chinese remainder theorem
- general
- Unknown

## Steps

### 1. Basic

If moduli (n1, n2, etc.) are co-primes, the following rules hold: In addition, if the values of a1, a2, … ak and n1, n2, … nk are defined, we can calculate x by the following approach.

```python
x ≡ a1 mod n1 # means `x % n1 = a1`
x ≡ a2 mod n2 # means `x % n2 = a2`
...
x ≡ ak mod nk # means `x % nk = ak`
```

### 2. Basic (command 2)

If moduli (n1, n2, etc.) are co-primes, the following rules hold: In addition, if the values of a1, a2, … ak and n1, n2, … nk are defined, we can calculate x by the following approach.

```python
# Calculate N
N = n1 * n2 * n3 * ... * nk

# Calculate Ni (N1, N2, ..., Nk)
N1 = n2 * n3 * n4 ... * nk
N2 = n1 * n3 * n4 ... * nk
N3 = n1 * n2 * n4 ... * nk
...
Nk = n1 * n2 * n3 ... * n(k-1)

# Calculate xi (x1, x2, ..., xk)
N1*x1 ≡ 1 (mod n1) # means `N1*x1 % n1 = 1`
N2*x2 ≡ 1 (mod n2) # means `N2*x2 % n2 = 1`
N3*x3 ≡ 1 (mod n3) # means `N3*x3 % n3 = 1`
...
Nk*xk ≡ 1 (mod nk) # means `Nk*xk % nk = 1`

# x is sum of each ai*Ni*xi (mod N)
x = a1*N1*x1 + a2*N2*x2 + a3*N3*x3 + ... + ak*Nk*xk (mod N)
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
