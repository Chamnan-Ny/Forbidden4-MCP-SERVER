# CTF Crypto - Elliptic Curve Attacks - X25519 Low-Order Points + All-Zero Check (RFC 7748)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6CD64F4E2EBF991E`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/ecc-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#x25519-low-order-points-all-zero-check-rfc-7748
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `diffie_hellman`
**Platform:** CTF Skills
**Difficulty:** 

## Description

server skips the check, attacker sends low-order u, forces predictable K.

## Concept

Apply the documented X25519 Low-Order Points + All-Zero Check (RFC 7748) technique when a challenge shows the same pattern.

## Objective

Apply the documented X25519 Low-Order Points + All-Zero Check (RFC 7748) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- server skips the check, attacker sends low-order u, forces predictable K.
- X25519 Low-Order Points + All-Zero Check (RFC 7748)

## Tools

python, sage

## Phases

### analysis: Recognize X25519 Low-Order Points + All-Zero Check (RFC 7748)

server skips the check, attacker sends low-order u, forces predictable K.

### exploitation: X25519 Low-Order Points + All-Zero Check (RFC 7748)

Apply the documented x25519 low-order points + all-zero check (rfc 7748) technique with challenge-specific parameters and inspect the result.

```python
def x25519_clamped(sk: bytes) -> int:
    assert len(sk) == 32
    b = bytearray(sk)
    b[0] &= 0xF8   # clear low 3 bits -> multiple of cofactor 8
    b[31] &= 0x7F  # clear high bit
    b[31] |= 0x40  # set second-high bit
    return int.from_bytes(bytes(b), "little")

def is_all_zero(shared: bytes) -> bool:
    r = 0
    for byte in shared:
        r |= byte
    return r == 0  # constant-time shape, same as RFC 7748

# Triage: u = 0 and u = 1 are always small-order (orders 4 and 4).
# Full low-order set has 8 points of order dividing 8; enumerate others by
# scanning small u and keeping inputs whose X25519 output is all-zero for
# two independent clamped scalars (Sage: E = EllipticCurve(GF(2^255-19), [0,486662,0,1,0])).
LOW_ORDER_PROBES = (0, 1)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/ecc-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#x25519-low-order-points-all-zero-check-rfc-7748

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
