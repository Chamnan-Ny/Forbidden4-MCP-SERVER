# CTF Crypto - PRNG & Key Recovery - LCG Parameter Recovery Attack

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2916434EC9AD84C7`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/prng.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#lcg-parameter-recovery-attack
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Linear Congruential Generators are weak PRNGs. Given consecutive outputs, recover parameters:

## Concept

Apply the documented LCG Parameter Recovery Attack technique when a challenge shows the same pattern.

## Objective

Apply the documented LCG Parameter Recovery Attack technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Linear Congruential Generators are weak PRNGs. Given consecutive outputs, recover parameters:
- LCG Parameter Recovery Attack

## Tools

python, sage

## Phases

### analysis: Recognize LCG Parameter Recovery Attack

Linear Congruential Generators are weak PRNGs. Given consecutive outputs, recover parameters:

### exploitation: LCG Parameter Recovery Attack

Apply the documented lcg parameter recovery attack technique with challenge-specific parameters and inspect the result.

```python
# Given sequence: [s0, s1, s2, s3, ...]
# crypto-attacks library: github.com/jvdsn/crypto-attacks
from attacks.lcg import parameter_recovery

sequence = [
    72967016216206426977511399018380411256993151454761051136963936354667101207529,
    49670218548812619526153633222605091541916798863041459174610474909967699929824,
    # ... more outputs
]

m, a, c = parameter_recovery.attack(sequence)
print(f"Modulus m: {m}")
print(f"Multiplier a: {a}")
print(f"Increment c: {c}")
```

### analysis: LCG Parameter Recovery Attack (implementation 2)

Apply the documented lcg parameter recovery attack technique with challenge-specific parameters and inspect the result.

```python
# Recover XOR key (which is LCG output)
def recover_lcg_output(plaintext, ciphertext, timestamp):
    pt_bytes = plaintext.encode('utf-8').ljust(32, b'\0')
    ct_int = int.from_bytes(bytes.fromhex(ciphertext), 'big')
    return timestamp ^ int.from_bytes(pt_bytes, 'big') ^ ct_int

# After recovering LCG params, generate RSA primes
lcg = LCG(a, c, m, seed)
primes = []
while len(primes) < 8:
    candidate = lcg.next()
    if is_prime(candidate) and candidate.bit_length() == 256:
        primes.append(candidate)

n = prod(primes)
phi = prod(p - 1 for p in primes)
d = pow(65537, -1, phi)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/prng.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#lcg-parameter-recovery-attack

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
