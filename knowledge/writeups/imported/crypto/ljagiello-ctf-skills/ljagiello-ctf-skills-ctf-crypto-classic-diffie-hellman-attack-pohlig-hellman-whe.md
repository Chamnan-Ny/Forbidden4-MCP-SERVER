# CTF Crypto - Classic Diffie-Hellman Attacks - Pohlig-Hellman When p-1 Is Smooth

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C9D7228CFE86A1F0`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/dh-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/dh-attacks.md#pohlig-hellman-when-p-1-is-smooth
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

is server regenerating weak p per connection: retry until smooth.

## Concept

Apply the documented Pohlig-Hellman When p-1 Is Smooth technique when a challenge shows the same pattern.

## Objective

Apply the documented Pohlig-Hellman When p-1 Is Smooth technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- is server regenerating weak p per connection: retry until smooth.
- Pohlig-Hellman When p-1 Is Smooth

## Tools

python, sympy

## Phases

### analysis: Recognize Pohlig-Hellman When p-1 Is Smooth

is server regenerating weak p per connection: retry until smooth.

### exploitation: Pohlig-Hellman When p-1 Is Smooth

Apply the documented pohlig-hellman when p-1 is smooth technique with challenge-specific parameters and inspect the result.

```python
def pohlig_hellman_dh(g, h, p):
    """Solve g^x = h mod p when p-1 is smooth.
    Hand-rolled BSGS per prime-power subgroup + sympy factorint/crt.
    (sympy.ntheory.discrete_log is NOT used: it raises "Log does not
    exist" on valid composite-order inputs, e.g. discrete_log(211, 2, 107).)
    """
    from math import isqrt
    from sympy import factorint
    from sympy.ntheory.modular import crt

    order = p - 1
    res, mod = [], []
    for prime, exp in factorint(order).items():
        pe = prime ** exp
        co = order // pe
        # BSGS on prime-power subgroup of order pe
        m = isqrt(pe) + 1
        base = pow(g, co, p)
        table, cur = {}, 1
        for j in range(m):
            table.setdefault(cur, j)
            cur = cur * base % p
        factor = pow(pow(base, -1, p), m, p)
        gamma = pow(h, co, p)
        xi = None
        for i in range(m):
            if gamma in table:
                xi = i * m + table[gamma]
                break
            gamma = gamma * factor % p
        res.append(xi)
        mod.append(pe)
    x, _ = crt(mod, res)
    return int(x % (p - 1))
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/dh-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/dh-attacks.md#pohlig-hellman-when-p-1-is-smooth

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
