# leakyrsa

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-902A8A87191805DD`
> Repository: aymanbenayad/CTFLocal-ENSIAS-2026
> Original path: crypto/leakyrsa/solve/README.md
> Source: https://github.com/aymanbenayad/CTFLocal-ENSIAS-2026/blob/6ae0d27a4648397d2b4784a3ac4eb8da999f9e35/crypto/leakyrsa/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTFLocal ENSIAS 2026
**Difficulty:** 

## Description

Description: "" The files leakyrsa.py and out.txt were provided.

## Concept

Description: "" The files leakyrsa.py and out.txt were provided.

## Objective

Reproduce the documented solution for leakyrsa and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

python

## Phases

### analysis: Writeup

This challenge is a RSA implementation where the output contains the modulus n, the exposant e, the crypted flag c and a leaked value v where v = p + q + k and k is a random intenger in (0, 2048). The goal to recover the flag is to find p and q. Since we have p + q + k, we'll first bruteforce the value k. In the iteration where k is guessed, we would be able to recover the exact value of p + q. At this point, we know both: p + q p * q = n Instead of building a classic two equations system, an ea

```python
from Cryptodome.Util.number import long_to_bytes, isPrime
from math import isqrt

def read_outputs(filename="out.txt"):
    data = {}
    with open(filename) as f:
        for line in f:
            if "=" in line:
                k, v = line.strip().split("=", 1)
                data[k.strip()] = int(v.strip())
    return data

def main():
    data = read_outputs("out.txt")
    n, e, c, v = data["n"], data["e"], data["c"], data["v"]

    for i in range(-2048, 2049):
        p_plus_q = v - i
        
        delta = p_plus_q**2 - 4 * n
        if delta < 0:
            continue
        
        sqrt_delta = isqrt(delta)
        if sqrt_delta**2 != delta:
            continue
        
        if (p_plus_q + sqrt_delta) % 2 != 0:
            continue
        if (p_plus_q - sqrt_delta) % 2 != 0:
            continue

        p = (p_plus_q + sqrt_delta) // 2
        q = (p_plus_q - sqrt_delta) // 2
        
        if p * q != n:
            continue
        if not (isPrime(p) and isPrime(q)):
            continue

        phi = (p - 1) * (q - 1)
        d = pow(e, -1, phi)
        m = pow(c, d, n)
        try:
            msg = long_to_bytes(m)
            if all(32 <= b < 127 for b in msg):
                print(f"[+] Found! k={i}")
                print("Flag =", msg.decode())
                return
        except Exception:
            continue

    print("[-] Not found.")

if __name__ == "__main__":
    main()
```

**Expected:** output contains the modulus n, the exposant e, the crypted flag c and a leaked value v where v = p + q + k and k is a random intenger in (0, 2048).

## Source

- Repository: `aymanbenayad/CTFLocal-ENSIAS-2026`
- Path: `crypto/leakyrsa/solve/README.md`
- Commit: `6ae0d27a4648397d2b4784a3ac4eb8da999f9e35`
- URL: https://github.com/aymanbenayad/CTFLocal-ENSIAS-2026/blob/6ae0d27a4648397d2b4784a3ac4eb8da999f9e35/crypto/leakyrsa/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
