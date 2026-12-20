# Rustyschool

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8D2B2F48229FF8A3`
> Repository: perfectblue/ctf-writeups
> Original path: 2024/googlectf-2024/rev-rustyschool/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2024/googlectf-2024/rev-rustyschool/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2024
**Difficulty:** 

## Description

Right, so you go in your ... fucken ... IDA Pro and throw some F5 on it. The shit is illegible so you squint at it really hard and read the function names of the library calls I guess? That didn't really go anywhere so I just started playing with the binary. First you notice it produces different output each time, so it must call rand() or similar. It also means for the challenge to be solveable, it needs to include something in the encrypted output that can be used to derive the original random state. Running it under strace, we can see it uses the getrandom syscall. We also notice it reads in the input in blocks of 48 bytes, and emits 60 bytes. So it's probably including 12 extra bytes of the random state so the process is invertible. The random value generation is likely important for the crypto, so this is probably a good starting point. So we look for a path from main to getrandom.

## Concept

Right, so you go in your ... fucken ... IDA Pro and throw some F5 on it. The shit is illegible so you squint at it really hard and read the function names of the library calls I guess? That didn't really go anywhere so I just started playing with the binary. First you notice it produces different output each time, so it must call rand() or similar. It also means for the challenge to be solveable, it needs to include something in the encrypted output that can be used to derive the original random state. Running it under strace, we can see it uses the getrandom syscall. We also notice it reads in the input in blocks of 48 bytes, and emits 60 bytes. So it's probably including 12 extra bytes of the random state so the process is invertible. The random value generation is likely important for the crypto, so this is probably a good starting point. So we look for a path from main to getrandom.

## Objective

Reproduce the documented solution for Rustyschool and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- OK, so the actual challenge
- OK, so the actual challenge (command 2)

## Tools

python, gdb, ida, strace, sage

## Phases

### analysis: OK, so the actual challenge

Right, so you go in your ... fucken ... IDA Pro and throw some F5 on it. The shit is illegible so you squint at it really hard and read the function names of the library calls I guess? That didn't really go anywhere so I just started playing with the binary. First you notice it produces different output each time, so it must call rand() or similar. It also means for the challenge to be solveable, it needs to include something in the encrypted output that can be used to derive the original random

```python3
random_bytes = ...

def derive(seed: bytes, *, m: int) -> bytes:
    assert len(seed) == 12
    arr = [u16(seed[i * 2 : i * 2 + 2]) for i in range(6)]
    out = []
    for i in range(6):
        key = 0
        c0, c1 = arr[(i + 2 * m) % 6], arr[(i + 2 * m + 1) % 6]
        while c0 and c1:
            key ^^= c0 & -(c1 & 1)
            v17 = (c0 >= 1
        out.append(arr[(i + 4 + m) % 6] ^^ key)
    return b"".join(p16(x) for x in out)

def process_block(block: bytes, *, rounds=12) -> bytes:
    assert len(block) == 48
    rv0, rv1 = random_bytes(12), b"\x00"
    b = [block[i * 12 : (i + 1) * 12] for i in range(4)]
    for _ in range(rounds):
        i = [int.from_bytes(x, "little") for x in b]
        rv0, rv1 = derive(rv0, m=0), derive(rv0, m=1)
        cb1 = xor(hashlib.md5(rv0 + b[2]).digest()[:12], b[0])
        bs = ((i[1] + i[3]) * i[0] + pow(i[2], i[1], P)) % P
        cb2 = xor(hashlib.sha1(rv1 + b[2]).digest()[:12], b[1])
        b = b[2], cb1, bs.to_bytes(12, "little"), cb2
```

**Expected:** output each time, so it must call rand() or similar.

### analysis: OK, so the actual challenge (command 2)

Right, so you go in your ... fucken ... IDA Pro and throw some F5 on it. The shit is illegible so you squint at it really hard and read the function names of the library calls I guess? That didn't really go anywhere so I just started playing with the binary. First you notice it produces different output each time, so it must call rand() or similar. It also means for the challenge to be solveable, it needs to include something in the encrypted output that can be used to derive the original random

```python
def solve_(solve_for, m):

    R. = PolynomialRing(GF(2))   
    irreducible_poly = x^16 + x^5 + x^3 + x + 1
    F = GF(2^16, modulus=irreducible_poly, name='a')

    F_solve_for = [F.from_integer(x) for x in solve_for]

    G. = F[]
    if m == 0:
        my_id = Ideal(
            a0 * a1 + a4 - F_solve_for[0],
            a1 * a2 + a5 - F_solve_for[1],
            a2 * a3 + a0 - F_solve_for[2],
            a3 * a4 + a1 - F_solve_for[3],
            a4 * a5 + a2 - F_solve_for[4],
            a5 * a0 + a3 - F_solve_for[5],
        )
    elif m == 1:
        my_id = Ideal(
            a2 * a3 + a5 - F_solve_for[0],
            a3 * a4 + a0 - F_solve_for[1],
            a4 * a5 + a1 - F_solve_for[2],
            a5 * a0 + a2 - F_solve_for[3],
            a0 * a1 + a3 - F_solve_for[4],
            a1 * a2 + a4 - F_solve_for[5],
        )
    assert my_id.dimension() == 0
    my_variety = my_id.variety()
    fuckshit = [[
        variety[a0].to_integer(),
        variety[a1].to_integer(),
        variety[a2].to_integer(),
        variety[a3].to_integer(),
        variety[a4].to_integer(),
        variety[a5].to_integer()
    ] for variety in my_variety]
    return fuckshit
```

**Expected:** output each time, so it must call rand() or similar.

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2024/googlectf-2024/rev-rustyschool/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2024/googlectf-2024/rev-rustyschool/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
