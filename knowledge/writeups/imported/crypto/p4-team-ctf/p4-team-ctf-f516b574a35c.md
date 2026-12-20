# UFF (crypto, 100+25p, 12 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-07576A8DFA46BEBB`
> Repository: p4-team/ctf
> Original path: 2018-12-08-hxp/crypto_uff/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-12-08-hxp/crypto_uff/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** 2018 12 08 Hxp
**Difficulty:** 

## Description

Public 2018 12 08 hxp write-up for UFF (crypto, 100+25p, 12 solved).

## Concept

Public 2018 12 08 hxp write-up for UFF (crypto, 100+25p, 12 solved).

## Objective

Reproduce the documented solution for UFF (crypto, 100+25p, 12 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, radare2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
unsigned find(unsigned char const *pk)
{
    unsigned idx;
    for (idx = 0; idx < K; ++idx)
        if (!strncmp(pk, keys[idx].pk, 32))
            break;
    return idx;
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
printf("public key> "); fflush(stdout);
if (sizeof(pk) != read_hex(pk, sizeof(pk)) || K == (idx = find(pk)))
    break;
//
print_hex(m, sign(m, n, keys[idx].sk, pk));
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
def signature(m, sk, pk):
    h = H(sk)
    a = 2 ** (b - 2) + sum(2 ** i * bit(h, i) for i in range(3, b - 2))
    r = Hint(''.join([h[i] for i in range(b / 8, b / 4)]) + m)
    R = scalarmult(B, r)
    S = (r + Hint(encodepoint(R) + pk + m) * a) % l
    return encodepoint(R) + encodeint(S)
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
def forge_signature(m, pk, a):
    from ed import encodepoint, Hint, scalarmult, encodeint, B, l
    r = 42  # why not? ;)
    R = scalarmult(B, r)
    S = (r + Hint(encodepoint(R) + pk + m) * a) % l
    return encodepoint(R) + encodeint(S)
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
S1 = (r + h1 * a) mod L
S2 = (r + h2 * a) mod L
S1 - S2 = a(h1-h2) mod L
a = (S1 - S2) * modinv(h1 - h2, L)

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
def recover(pk1, sig1, pk2, sig2, message1, message2):
    from ed import decodepoint, decodeint, encodepoint, Hint, b, l
    R1 = decodepoint(sig1[0:b / 8])
    S1 = decodeint(sig1[b / 8:b / 4])
    h1 = Hint(encodepoint(R1) + pk1 + message1)

    R2 = decodepoint(sig2[0:b / 8])
    S2 = decodeint(sig2[b / 8:b / 4])
    h2 = Hint(encodepoint(R2) + pk2 + message1)

    a = (S1 - S2) * modinv(h1 - h2, l)
    print('a', a)
    forged_signature = forge_signature(message2, pk1, a)
    checkvalid(forged_signature, message2, pk1)
    return (forged_signature + message2).encode("hex")
```

## Source

- Repository: `p4-team/ctf`
- Path: `2018-12-08-hxp/crypto_uff/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-12-08-hxp/crypto_uff/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
