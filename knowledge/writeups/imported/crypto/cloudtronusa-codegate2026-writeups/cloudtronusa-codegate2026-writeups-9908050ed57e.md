# crypto/ghost

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0D5ACDC685E4FB03`
> Repository: CloudTronUSA/codegate2026-writeups
> Original path: crypto/ghost.md
> Source: https://github.com/CloudTronUSA/codegate2026-writeups/blob/03a808133c21b217d4b56d02616ff70ae5d966ab/crypto/ghost.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

The service prints a random 64-bit IV, allows up to 128 calls to a query oracle, and then asks for two different 256-bit message blocks. If those two blocks collide under the service’s compression function, the flag is printed. The attachment is where the structure of the challenge is revealed. In challenge/src/server.py, the submit path parses two 64-hex-character inputs, converts them into eight 32-bit words each, and computes: The flag is returned only if w1 != w2 and h1 == h2. Then challenge/src/utils.py shows the compression function and the block cipher behind it: and: The block cipher is a 32-round Feistel network. The 256-bit message block is used as the block-cipher key, split into eight 32-bit words. The key schedule is: That immediately turns the problem into a block-cipher collision problem. Because: for a fixed iv, a compression collision is equivalent to: So the real job is

## Concept

The service prints a random 64-bit IV, allows up to 128 calls to a query oracle, and then asks for two different 256-bit message blocks. If those two blocks collide under the service’s compression function, the flag is printed. The attachment is where the structure of the challenge is revealed. In challenge/src/server.py, the submit path parses two 64-hex-character inputs, converts them into eight 32-bit words each, and computes: The flag is returned only if w1 != w2 and h1 == h2. Then challenge/src/utils.py shows the compression function and the block cipher behind it: and: The block cipher is a 32-round Feistel network. The 256-bit message block is used as the block-cipher key, split into eight 32-bit words. The key schedule is: That immediately turns the problem into a block-cipher collision problem. Because: for a fixed iv, a compression collision is equivalent to: So the real job is

## Objective

Reproduce the documented solution for crypto/ghost and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Use the oracle to recover every hidden S-box entry
- 2. Turn the first three rounds into a local collision
- 3. Search for a real 3-round state collision
- 4. Force the first 8 rounds to return to the IV

## Tools

curl, python

## Phases

### exploitation: 1. Use the oracle to recover every hidden S-box entry

From utils.py, the round core is: The sbox_layer() function applies eight 4-bit S-boxes independently, one nibble at a time: So if we can choose an input word whose eight nibbles are all the same, one oracle call tells us what all eight S-box rows output for that nibble. That is exactly what the oracle lets us do. Send: for each nibble value i from 0 through f. Then: and every one of the eight S-box rows is evaluated on input nibble i. The server returns: If we rotate that value right by 11 bits

```python
def sbox_layer(x, sboxes):
    y = 0
    for i in range(8):
        nib = (x >> (4 * i)) & 0xF
        y |= (sboxes[i][nib] & 0xF) << (4 * i)
    return y & MASK32
```

**Expected:** round_core(right, subkey) = rotl32(sbox_layer((right + subkey) mod 2^32), 11)
...
right  = 0
subkey = 0xiiiiiiii
...
right + subkey = 0xiiiiiiii
...
core = rotl32(sbox_layer(0xiiiiiiii), 11)
...
sboxes[0][i], sboxes[1][i], ..., sboxes[7][i]

### analysis: 2. Turn the first three rounds into a local collision

Now that the S-boxes are known, the next goal is to make two related keys collapse back to the same state after three rounds. The reason to target three rounds first is the key schedule. The first 24 rounds are three copies of k1..k8, and the last 8 rounds are k8..k1. If we can make the first three rounds collide, and later force the first 8 rounds to return to the IV, then the structure repeats and the same local collision can be used again near the end of the cipher. The bit we want to activat

**Expected:** delta1 = delta3 = 0x80000000
...
((1 << b) - 1) << i
...
delta1 = 0x80000000
delta2 = 1 << (7 + i)
delta3 = 0x80000000
...
k1' = k1 ^ delta1
k2' = k2 ^ delta2
k3' = k3 ^ delta3

### analysis: 3. Search for a real 3-round state collision

We now encrypt the session IV locally for exactly 3 rounds under two related 3-word prefixes: using the recovered S-boxes. For random k1, k2, k3, the differential only holds with some probability. There is no need to reason about that symbolically once we can execute the cipher. We simply test it directly: 1. run 3 rounds under K, 2. run 3 rounds under K', 3. keep the candidate only if the round-3 states are exactly equal. This gives us a genuine 3-round local collision for the live session.

**Expected:** K  = (k1,  k2,  k3)
K' = (k1', k2', k3')

### exploitation: 4. Force the first 8 rounds to return to the IV

Once both encryptions have the same state after round 3, they will stay synchronized as long as we use the same later subkeys in both messages. That means we can now choose the remaining words identically and only worry about steering a single shared state. The target is: If we can make that happen, then because rounds 9 through 16 and rounds 17 through 24 reuse the same k1..k8 schedule, the state after round 24 will also be the IV. That is exactly the point where the reversed final key schedule

**Expected:** state after round 8 = IV
...
(L5, R5)
...
round_core(right, subkey) = target
...
m1 = [k1,  k2,  k3,  k4, k5, k6, k7, k8]
m2 = [k1', k2', k3', k4, k5, k6, k7, k8]
...
state after round 8 = IV

### analysis: 5. Reuse the same local collision at the end of the cipher

The full schedule is: Because the first 8 rounds return to the IV, the next two identical 8-round blocks do the same thing again. So after round 24 the internal state is back at the IV. Rounds 25 through 29 use: and those are identical in both messages. So the two encryptions are still synchronized when round 30 begins. Then rounds 30 through 32 use: and the related key uses: That recreates the same 3-round local-collision pattern we used at the start, but now at the end of the full 32-round cip

**Expected:** k1..k8, k1..k8, k1..k8, k8..k1
...
k8, k7, k6, k5, k4
...
k3, k2, k1
...
k3', k2', k1'
...
encrypt(iv, m1) == encrypt(iv, m2)
...
E_m1(iv) ^ iv = E_m2(iv) ^ iv

**Fallback:** If the equality fails, it keeps searching.

### exploitation: Final Solve

Run it with:

```python
#!/usr/bin/env python3

import random
import re
import socket
import subprocess
import sys

HOST = "{target_ip}"
PORT = 13479
MASK32 = 0xFFFFFFFF

def rotl32(x, r):
    x &= MASK32
    return ((x > (32 - r))

def rotr32(x, r):
    x &= MASK32
    return ((x >> r) | ((x > 32) & MASK32, block & MASK32

def join_block(left, right):
    return ((left & MASK32)  ").decode("latin1")
    iv = int(re.search(r"IV = ([0-9a-f]{16})", menu).group(1), 16)
    return sock, iv

def query_core(sock, right, subkey):
    sock.sendall(b"1\n")
    recv_until(sock, b"right > ")
    sock.sendall(f"{right:x}\n".encode())
    recv_until(sock, b"subkey > ")
    sock.sendall(f"{subkey:x}\n".encode())
    out = recv_until(sock, b"> ").decode("latin1")
    return int(re.search(r"core = ([0-9a-f]{8})", out).group(1), 16)

def recover_sboxes_in_session(sock):
    outs = []
    for i in range(16):
        x = int(f"{i:x}" * 8, 16)
        outs.append(query_core(sock, 0, x))
    sboxes = [[0] * 16 for _ in range(8)]
    for i, y in enumerate(outs):
        z = rotr32(y, 11)
        for j in range(8):
            sboxes[j][i] = (z >> (4 * j)) & 0xF
    return sboxes

def build_helpers(sboxes):
    inv = []
    images = []
    compat = []
    for row in sboxes:
        row_inv = {y: [] for y in range(16)}
        for x, y in enumerate(row):
            row_inv[y].append(x)
        inv.append(row_inv)
        img = sorted({y for y in row})
        images.append(set(img))
        row_compat = {}
        for d in range(16):
            pair = None
            for a in img:
                b = a ^ d
                if b in images[-1]:
                    pair = (a, b)
                    break
            row_compat[d] = pair
        compat.append(row_compat)
    return inv, images, compat

def sbox_layer(x, sboxes):
    y = 0
    for i in range(8):
        nib = (x >> (4 * i)) & 0xF
        y |= (sboxes[i][nib] & 0xF) > (4 * i)) & 0xF) not in images[i]:
            return False
    return True

def random_input_for_output(target, right, inv):
    z = rotr32(target, 11)
    x = 0
    for i in range(8):
        nib = (z >> (4 * i)) & 0xF
        choices = inv[i][nib]
        if not choices:
            return None
        x |= random.choice(choices) > (4 * i)) & 0xF]
        if pair is None:
            return None
        a, _ = pair
        z |= a  best:
                best = cand
    if best is None:
        raise RuntimeError("no usable differential in S7")
    _, i, b, dy, count = best
    return {
        "delta1": 0x80000000,
        "delta2": 1 << (7 + i),
        "delta3": 0x800
```

### exploitation: Final Solve (command 2)

Run it with:

```bash
python3 ./solve.py
```

## Source

- Repository: `CloudTronUSA/codegate2026-writeups`
- Path: `crypto/ghost.md`
- Commit: `03a808133c21b217d4b56d02616ff70ae5d966ab`
- URL: https://github.com/CloudTronUSA/codegate2026-writeups/blob/03a808133c21b217d4b56d02616ff70ae5d966ab/crypto/ghost.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
