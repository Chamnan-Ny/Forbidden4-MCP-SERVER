# LFSR Labyrinth — Write Up (283 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-43AAB61610DDB939`
> Repository: quocbao210/UofTCTF-2026-WriteUp
> Original path: UofTCTF/Crypto/UofT LFSR Labyrinth/WRITEUP.md
> Source: https://github.com/quocbao210/UofTCTF-2026-WriteUp/blob/2fa6a29f1e60a85bdb174d9b7f10e5648166675d/UofTCTF/Crypto/UofT%20LFSR%20Labyrinth/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** UofTCTF
**Difficulty:** 

## Description

Everything about the cipher is public (the “blueprint”): the 48‑bit LFSR taps, the nonlinear filter function, the HKDF info string, and the fact the flag is encrypted with ChaCha20‑Poly1305. The *only* secret is the initial 48‑bit internal state of the LFSR. If you recover that state, you can derive the same key and decrypt the flag. The “80 bits of trace” is the giveaway: you’re handed 80 output bits of the stream cipher, which leak enough information to solve for the hidden state.

## Concept

Brute forcing the secret 48‑bit state would be ~2^48, which is too big. But we are given 80 keystream bits. Each keystream bit gives one equation that the secret state must satisfy. Because we know exactly how the internal state shifts each time, we can write constraints linking: the unknown initial state state[0][0..47] the unknown states at later times state[1], state[2], … the known output bits keystream[0..79] Even though the filter is nonlinear, the state is only 48 bits and the trace is 80 bits, so an SMT/SAT solver (like Z3) can solve it quickly.

## Objective

Reproduce the documented solution for LFSR Labyrinth — Write Up (283 solves) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2) The nonlinear filter (WG‑flavoured ANF)
- Reproducible solver script
- Reproducible solver script (command 2)

## Tools

python, pycryptodome, z3

## Phases

### analysis: 2) The nonlinear filter (WG‑flavoured ANF)

The keystream bit isn’t a simple linear tap. Instead it uses 7 tapped bits from the LFSR: filter taps: [0, 4, 7, 11, 16, 22, 29] Call those 7 bits: Then the output bit z[t] is computed using an ANF (algebraic normal form), which is just a polynomial over GF(2): “multiplication” is AND “addition” is XOR Each term like (1,2,3) means x1 AND x2 AND x3. All term results are XORed together to produce z[t]. This list of monomials is in filter_cipher.py as WG_ANF_TERMS and is repeated in challenge.json

Documented artifact:
x0 = state[t][0]
x1 = state[t][4]
x2 = state[t][7]
x3 = state[t][11]
x4 = state[t][16]
x5 = state[t][22]
x6 = state[t][29]

**Expected:** output bit z[t] is computed using an ANF (algebraic normal form), which is just a polynomial over GF(2): “multiplication” is AND “addition” is XOR Each term like (1,2,3) means x1 AND x2 AND x3.

### exploitation: Reproducible solver script

Save this as solve.py in this folder (or run it directly with python3 -). Run:

```python
import json
from z3 import Solver, Bool, BoolVal, Xor, And, sat

from filter_cipher import NLFFilterCipher
from crypto import decrypt

def anf_output(tap_bits, terms):
    acc = BoolVal(False)
    for mon in terms:
        prod = BoolVal(True)
        for idx in mon:
            prod = And(prod, tap_bits[idx])
        acc = Xor(acc, prod)
    return acc

def main():
    with open("challenge.json", "r") as f:
        chal = json.load(f)

    L = chal["L"]
    feedback_taps = chal["feedback_taps"]
    filter_taps = chal["filter_taps"]
    terms = [tuple(t) for t in chal["filter_terms"]]
    keystream = chal["keystream"]

    T = len(keystream)  # 80

    s = Solver()
    state = [[Bool(f"s_{t}_{i}") for i in range(L)] for t in range(T + 1)]

    for t in range(T):
        # Output constraint: z[t] == leaked keystream[t]
        tap_bits = [state[t][i] for i in filter_taps]  # 7 variables
        zt = anf_output(tap_bits, terms)
        s.add(zt == BoolVal(bool(keystream[t])))

        # LFSR transition constraints
        fb = BoolVal(False)
        for idx in feedback_taps:
            fb = Xor(fb, state[t][idx])
        s.add(state[t + 1][0] == fb)
        for i in range(1, L):
            s.add(state[t + 1][i] == state[t][i - 1])

    if s.check() != sat:
        raise SystemExit("No solution found (unexpected).")

    m = s.model()
    state0 = [1 if m.evaluate(state[0][i], model_completion=True) else 0 for i in range(L)]

    # Verify keystream matches
    cipher = NLFFilterCipher(feedback_taps, filter_taps, state0)
    assert cipher.keystream(T) == keystream

    # Decrypt flag
    nonce = bytes.fromhex(chal["nonce"])
    ct = bytes.fromhex(chal["ct"])
    flag = decrypt(nonce, ct, state0)
    print(flag.decode())

if __name__ == "__main__":
    main()
```

### exploitation: Reproducible solver script (command 2)

Save this as solve.py in this folder (or run it directly with python3 -). Run:

```bash
python3 solve.py
```

## Source

- Repository: `quocbao210/UofTCTF-2026-WriteUp`
- Path: `UofTCTF/Crypto/UofT LFSR Labyrinth/WRITEUP.md`
- Commit: `2fa6a29f1e60a85bdb174d9b7f10e5648166675d`
- URL: https://github.com/quocbao210/UofTCTF-2026-WriteUp/blob/2fa6a29f1e60a85bdb174d9b7f10e5648166675d/UofTCTF/Crypto/UofT%20LFSR%20Labyrinth/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
