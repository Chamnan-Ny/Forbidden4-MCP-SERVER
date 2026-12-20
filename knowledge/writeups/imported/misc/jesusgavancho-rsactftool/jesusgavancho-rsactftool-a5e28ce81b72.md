# roca attack

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7A48AFAEAE939DD6`
> Repository: jesusgavancho/RsaCtfTool
> Original path: sage/roca_attack.py
> Source: https://github.com/jesusgavancho/RsaCtfTool/blob/4c2c22d15f9729fce161e4f4bc46e6fe9c53e820/sage/roca_attack.py
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** RsaCtfTool
**Difficulty:** 

## Description

# I need to import it in the function otherwise multiprocessing doesn't find it in its context # the known part of p: 65537^a * M^-1 (mod N) # Find a small root (x0 = k) using Coppersmith's algorithm # There will be no roots for an incorrect guess of a. # reconstruct p from the recovered k

## Concept

# I need to import it in the function otherwise multiprocessing doesn't find it in its context # the known part of p: 65537^a * M^-1 (mod N) # Find a small root (x0 = k) using Coppersmith's algorithm # There will be no roots for an incorrect guess of a. # reconstruct p from the recovered k

## Objective

Use the documented roca attack script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- roca attack
- miscellaneous

## Tools

sage

## Phases

### analysis: Review the documented script

# I need to import it in the function otherwise multiprocessing doesn't find it in its context # the known part of p: 65537^a * M^-1 (mod N) # Find a small root (x0 = k) using Coppersmith's algorithm # There will be no roots for an incorrect guess of a. # reconstruct p from the recovered k

**Expected:** The script's inputs and assumptions match the target.

### exploitation: roca attack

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

## Source

- Repository: `jesusgavancho/RsaCtfTool`
- Path: `sage/roca_attack.py`
- Commit: `4c2c22d15f9729fce161e4f4bc46e6fe9c53e820`
- URL: https://github.com/jesusgavancho/RsaCtfTool/blob/4c2c22d15f9729fce161e4f4bc46e6fe9c53e820/sage/roca_attack.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
