---
id: script-roca-attack-5b7b84
name: roca attack
description: # I need to import it in the function otherwise multiprocessing doesn't find it in its context # the known part of p: 65537^a * M^-1 (mod N) # Find a small root (x0 = k) using Coppersmith's algorithm # There will be no roots for an incorrect guess of a. # reconstruct p from the recovered k
category: misc
triggers: [roca attack, miscellaneous, roca, attack]
tools: [sage]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-rsactftool-a5e28ce81b72
source_type: script
version: 1.0.0
level: advanced
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# roca attack

> Converted from a script record. **Reference only:** this is
> challenge-specific exploit or analysis code. Keep `auto: false`
> and `trusted: false` unless it is reviewed and tested against a
> fixture.

**Source:** `jesusgavancho-rsactftool-a5e28ce81b72.json` (`TECH-7A48AFAEAE939DD6`)
**Source validation:** `imported`

## When to use

- roca attack
- miscellaneous

## Steps

### 1. Review the documented script

# I need to import it in the function otherwise multiprocessing doesn't find it in its context # the known part of p: 65537^a * M^-1 (mod N) # Find a small root (x0 = k) using Coppersmith's algorithm # There will be no roots for an incorrect guess of a. # reconstruct p from the recovered k

**Expected:** The script's inputs and assumptions match the target.

### 2. roca attack

Run the documented roca attack script with challenge-specific values.

```python
import sys
from sage.all import inverse_mod, PolynomialRing, floor, Zmod

def solve(M, n, a, m, XX, invmod_Mn, F, x, beta):
    # I need to import it in the function otherwise multiprocessing doesn't find it in its context
    from sage_functions import coppersmith_howgrave_univariate

    base = int(65537)
    # the known part of p: 65537^a * M^-1 (mod N)
    known = int(pow(base, a, M) * invmod_Mn)
    pol = x + known
    t = m + 1
    # Find a small root (x0 = k) using Coppersmith's algorithm
    roots = coppersmith_howgrave_univariate(pol, n, beta, m, t, XX)
    # There will be no roots for an incorrect guess of a.
    for k in roots:
        # reconstruct p from the recovered k
        p = int(k * M + pow(base, a, M))
        if n % p == 0:
            return p, n // p

def roca(n):

    keySize = n.bit_length()

    if keySize > 1
    sup = (a3 + order) >> 1
    # Upper bound for the small root x0
    XX = floor(2 * n ** 0.5 / M_prime)
    invmod_Mn = inverse_mod(M_prime, n)
    # Create the polynom f(x)
    F = PolynomialRing(Zmod(n), implementation="NTL", names=("x",))
    (x,) = F._first_ngens(1)
    # Search 10 000 values at a time, using multiprocess
    # too big chunks is slower, too small chunks also
    chunk_size = 10000
    for inf_a in range(inf, sup, chunk_size):
        # create an array with the parameter for the solve function
        inputs = [
            ((M_prime, n, a, m, XX, invmod_Mn, F, x, beta), {})
            for a in range(inf_a, inf_a + chunk_size)
        ]
        # the sage builtin multiprocessing stuff
        from sage.parallel.multiprocessing_sage import parallel_iter
        from multiprocessing import cpu_count

        for k, val in parallel_iter(cpu_count(), solve, inputs):
            if val:
                p = val[0]
                q = val[1]
                print("{}:{}".format(p, q))
                return val
    return "Fail"

if __name__ == "__main__":
    """
    # Test values
    p = 80688738291820833650844741016523373313635060001251156496219948915457811770063
    q = 69288134094572876629045028069371975574660226148748274586674507084213286357069
    n = p * q
    n = 5590772118685579117817112787486780348504267507289026685912623973671010394384988015497235515969796783937905129055952167826830196634107346761087047942625347
    """
    # a = 176170, interval = [171312, 771912]
    n = int(sys.argv[1])
    # For the test values chosen, a is quite close to the minimal value so the search is not too long
    try:
        roca(n)
    except:
        print("FAIL")
```

**Expected:** The script produces the documented output or exploit result.

## Placeholders to review

`NTL`, `FAIL`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
