# CTF Crypto - Classic Diffie-Hellman Attacks - Small-Subgroup Confinement / Lim-Lee (Static Key Recovery via CRT)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AAF4DAA88034FCCD`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/dh-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/dh-attacks.md#small-subgroup-confinement-lim-lee-static-key-recovery-via-crt
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

When: static server key b reused across sessions, p-1 = q * h with many small factors in h. Attacker sends element of small order r | h, server computes S = element^b, oracle (MAC/decrypt/encrypt with derived key) reveals b mod r by brute-forcing r candidates. Repeat for coprime r_i, CRT to full b. Lim-Lee 1997; RFC 2785.

## Concept

Apply the documented Small-Subgroup Confinement / Lim-Lee (Static Key Recovery via CRT) technique when a challenge shows the same pattern.

## Objective

Apply the documented Small-Subgroup Confinement / Lim-Lee (Static Key Recovery via CRT) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- When: static server key b reused across sessions, p-1 = q * h with many small factors in h. Attacker sends element of small order r | h, server computes S = element^b, oracle (MAC/
- Small-Subgroup Confinement / Lim-Lee (Static Key Recovery via CRT)

## Tools

python, sage, sympy

## Phases

### analysis: Recognize Small-Subgroup Confinement / Lim-Lee (Static Key Recovery via CRT)

When: static server key b reused across sessions, p-1 = q * h with many small factors in h. Attacker sends element of small order r | h, server computes S = element^b, oracle (MAC/decrypt/encrypt with derived key) reveals b mod r by brute-forcing r candidates. Repeat for coprime r_i, CRT to full b. Lim-Lee 1997; RFC 2785.

### exploitation: Small-Subgroup Confinement / Lim-Lee (Static Key Recovery via CRT)

Apply the documented small-subgroup confinement / lim-lee (static key recovery via crt) technique with challenge-specific parameters and inspect the result.

```python
from sympy import factorint
from sympy.ntheory.modular import crt

def subgroup_generator(g, p, r):
    """Element of exact order r (r | p-1)."""
    assert (p - 1) % r == 0
    h = pow(g, (p - 1) // r, p)
    assert pow(h, r, p) == 1 and h != 1
    return h

def recover_mod_r(malicious_pub, r, oracle_derive_check):
    """Brute-force b mod r: try S_j = malicious_pub^j, check oracle."""
    for j in range(r):
        if oracle_derive_check(pow(malicious_pub, j, p)):
            return j
    return None

# Workflow: for each small prime factor r of (p-1)/q:
#   w = subgroup_generator(g, p, r)
#   send w as peer public key, server derives S = w^b
#   b_mod_r = recover_mod_r(w, r, lambda S: try_decrypt_or_verify(S))
# residues.append(b_mod_r); moduli.append(r)
# b, _ = crt(moduli, residues)  # if prod(moduli) > q, full key; else BSGS/Lambda remainder
```

### analysis: Small-Subgroup Confinement / Lim-Lee (Static Key Recovery via CRT) (implementation 2)

Apply the documented small-subgroup confinement / lim-lee (static key recovery via crt) technique with challenge-specific parameters and inspect the result.

```python
# Sage: subgroup element + Pohlig per factor is automatic via discrete_log on the subgroup
# w = g^((p-1)/r) mod p  (order r); b_mod_r = discrete_log(Mod(server_S, p), Mod(w, p))
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/dh-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/dh-attacks.md#small-subgroup-confinement-lim-lee-static-key-recovery-via-crt

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
