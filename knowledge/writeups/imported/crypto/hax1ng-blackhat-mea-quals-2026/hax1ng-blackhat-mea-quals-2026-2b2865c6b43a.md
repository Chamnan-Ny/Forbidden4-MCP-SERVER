# Reduce, Reuse, Recycle

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C093A57BBF89D666`
> Repository: hax1ng/blackhat-mea-quals-2026
> Original path: crypto/reduce-reuse-recycle/README.md
> Source: https://github.com/hax1ng/blackhat-mea-quals-2026/blob/1b4472013226659ef685fbadc3dcae05652aaf3c/crypto/reduce-reuse-recycle/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

The server reuses a single AES-GCM key and nonce, puts the AES key itself inside every plaintext, and leaks only alternating halves of each GCM tag. Three same-length messages recover the GCM authentication value H = AES_K(0); two adjacent-length pairs turn into a big GF(2) linear system for the key's hexadecimal text. That system still leaves ~2^16 candidate keys, and getting them out of a generic SAT solver is too slow — so the trick is to notice that one particular ASCII bit is set only for the digits 8 and 9, which are sparse in a random key. Guessing their positions collapses the search into tiny 16-bit linear systems, each candidate checked with AES_K(0) == H. Once the key is accepted,

## Concept

Reproduce the documented solution for Reduce, Reuse, Recycle and recover the flag.

## Objective

Reproduce the documented solution for Reduce, Reuse, Recycle and recover the flag.

## Prerequisites

- Install: python3 -m pip install pycryptodome

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- The three 48-byte messages differ only in their first data block. A 48-byte
- plaintext spans three GHASH data blocks plus a length block, so a first-block
- difference is multiplied by H^4:
- T_a XOR T_b = delta(a, b) * H^4
- Multiplication by a known field element is linear on the 128 bits of H^4.
- Round 0 gives 64 known bits per tag difference; two independent differences give
- 128 equations, which (for these characters) are full rank. Solve over GF(2) for
- X = H^4, then take a fourth root in the field: H = X^(2^126) (because

## Tools

python, file, pycryptodome, z3, sage

## Phases

### analysis: What we're given

A single Python service (prob.py). The whole challenge is these few lines: To get the flag we have to submit keys[0] (the AES key) after only round 0, and then keys[1] (the nonce) after round 1.

```python
from Crypto.Cipher import AES
import os, signal

signal.alarm(300)
keys = [os.urandom(16), os.urandom(16)]

for r in [0, 1]:
    for ch in input("> ")[:6]:
        cipher = AES.new(keys[0], AES.MODE_GCM, nonce=keys[1])
        cipher.encrypt(f"{ch}|encrypted by {keys[0].hex()}".encode())
        print(cipher.hexdigest()[r::2])
    assert input(f"keys[{r}]> ") == keys[r].hex()

print(os.environ.get("DYN_FLAG", ...))
```

### analysis: The vulnerability / core idea

Point 6 lets us control message lengths precisely. We send six characters whose UTF-8 encodings have hand-picked lengths: That layout gives us exactly: three 48-byte messages → recover H; a 47/48-byte adjacent pair, and a 49/50-byte adjacent pair → key equations.

Documented artifact:
Character:       A   é   ק   ˎ   €   😀
UTF-8 length:    1   2   2   2   3   4
Message length: 47  48  48  48  49  50     (fixed suffix "|encrypted by "+32 hex = 46 bytes)

**Expected:** gives us exactly: three 48-byte messages → recover H; a 47/48-byte adjacent pair, and a 49/50-byte adjacent pair → key equations.

### exploitation: Step 1 — recover `H` from half-tags

The three 48-byte messages differ only in their first data block. A 48-byte plaintext spans three GHASH data blocks plus a length block, so a first-block difference is multiplied by H^4: Multiplication by a known field element is linear on the 128 bits of H^4. Round 0 gives 64 known bits per tag difference; two independent differences give 128 equations, which (for these characters) are full rank. Solve over GF(2) for X = H^4, then take a fourth root in the field: H = X^(2^126) (because x^(2^128

Documented artifact:
T_a XOR T_b = delta(a, b) * H^4

### analysis: Step 3 — the sparse `8`/`9` trick (the part that makes it practical)

Look at the low nibbles of hex ASCII. Bit l3 (value 8) is set only for the characters 8 and 9. For a random key that happens with probability 2/16 = 1/8 per character — about four set bits across 32 characters. So pick all 32 l3 bits as free coordinates of the affine solution space; Gaussian elimination gives 16 more residual coordinates. Then enumerate possible positions of 8/9 in increasing Hamming weight. Wherever l3 = 1, validity forces l1 = l2 = alpha = 0 (three extra linear equations per o

```python
AES.new(candidate, AES.MODE_ECB).encrypt(bytes(16)) == H   # i.e. AES_K(0) == H
```

### exploitation: Exploitation

The full chain is automated in exploit.py:

Documented artifact:
connect  → send "Aéקˎ€😀"  → read 6 high-nibble tag lines → recover H
         → enumerate key (sparse 8/9) → submit keys[0]
replay   → read 6 low-nibble tag lines → join full tags → recover nonce
         → submit keys[1] → read flag

### analysis: Running it

The exploit makes exactly one scoring connection per attempt and auto-reconnects on an unfavorable (heavy 8/9) key or a flaky instance.

```bash
python3 -m pip install pycryptodome

# Fixed local reproduction (no network) — recovers a known key+nonce:
python3 exploit.py --selftest --max-weight 4

# Against the live service (per-instance host/port from the platform):
python3 exploit.py tcp.flagyard.com  --max-weight 5 --attempts 10
```

### flag_recovery: Flag retrieval

Perform the documented Flag retrieval step.

**Expected:** [*] high halves: [...]
[+] H     = 
[+] key   = 
[*] low halves:  [...]
[+] nonce = 
[+] flag  =

## Lessons Learned

- Reduce (half-tag leak) + Reuse (key *and* nonce) + Recycle (key text
- Nonce reuse makes GHASH a linear oracle; carefully chosen UTF-8 lengths let you
- When a search space is "small" (2^16) but a solver chokes, look for exploitable

## Source

- Repository: `hax1ng/blackhat-mea-quals-2026`
- Path: `crypto/reduce-reuse-recycle/README.md`
- Commit: `1b4472013226659ef685fbadc3dcae05652aaf3c`
- URL: https://github.com/hax1ng/blackhat-mea-quals-2026/blob/1b4472013226659ef685fbadc3dcae05652aaf3c/crypto/reduce-reuse-recycle/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
