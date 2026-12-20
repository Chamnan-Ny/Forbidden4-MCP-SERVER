# crypto/aes5

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-280A25C6A824011C`
> Repository: CloudTronUSA/codegate2026-writeups
> Original path: crypto/aes5.md
> Source: https://github.com/CloudTronUSA/codegate2026-writeups/blob/03a808133c21b217d4b56d02616ff70ae5d966ab/crypto/aes5.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

This challenge is a custom 5-round AES-like service. Reading the code gives the entire model: 1. The cipher uses six independent 16-byte round keys: K0, K1, K2, K3, K4, K5 2. Encryption is: initial whitening: state ^= K0 rounds 1..4: SubBytes -> ShiftRows -> MixColumns -> AddRoundKey round 5: SubBytes -> ShiftRows -> AddRoundKey 3. The service exposes: encryption oracle decryption oracle key submission 4. The query limit is 4096, and it counts only encryption/decryption menu actions. The most important design choice is that the round keys are independent. That means any attack that depends on the AES key schedule is irrelevant here. We must recover all 96 bytes directly from the oracle behavior. The full solve path is: 1. Read the service and rewrite it into a more attack-friendly equivalent form. 2. Recover K0 using a 5-round YoyoTricks key-recovery attack. 3. Recover K5 using a classic

## Concept

This challenge is a custom 5-round AES-like service. Reading the code gives the entire model: 1. The cipher uses six independent 16-byte round keys: K0, K1, K2, K3, K4, K5 2. Encryption is: initial whitening: state ^= K0 rounds 1..4: SubBytes -> ShiftRows -> MixColumns -> AddRoundKey round 5: SubBytes -> ShiftRows -> AddRoundKey 3. The service exposes: encryption oracle decryption oracle key submission 4. The query limit is 4096, and it counts only encryption/decryption menu actions. The most important design choice is that the round keys are independent. That means any attack that depends on the AES key schedule is irrelevant here. We must recover all 96 bytes directly from the oracle behavior. The full solve path is: 1. Read the service and rewrite it into a more attack-friendly equivalent form. 2. Recover K0 using a 5-round YoyoTricks key-recovery attack. 3. Recover K5 using a classic

## Objective

Reproduce the documented solution for crypto/aes5 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Start from the actual service implementation
- Final Solve
- Final Solve (command 2)

## Tools

python

## Phases

### analysis: 1. Start from the actual service implementation

The challenge code in for_user/aes5.py gives the exact round structure: This is a 5-round AES-style block cipher where the last round omits MixColumns. At first glance that looks close to reduced-round AES, but the important difference is that the keys are independent. We therefore want attacks that use only the round function structure, not the AES schedule.

```python
state = bytes_to_state(plaintext)
add_round_key(state, round_keys[0])
for r in range(1, 5):
    sub_bytes(state)
    shift_rows(state)
    mix_columns(state)
    add_round_key(state, round_keys[r])
sub_bytes(state)
shift_rows(state)
add_round_key(state, round_keys[5])
```

### exploitation: Final Solve

Run it from the challenge directory:

```python
import itertools
import os
import random
import socket
import sys
import types

sys.modules["flag"] = types.SimpleNamespace(flag="dummy")
from for_user.aes5 import (
    INV_SBOX,
    SBOX,
    add_round_key,
    aes5_decrypt_block,
    aes5_encrypt_block,
    bytes_to_state,
    inv_mix_columns,
    inv_shift_rows,
    inv_sub_bytes,
    mix_columns,
    shift_rows,
    state_to_bytes,
    sub_bytes,
)

def xor_bytes(a, b):
    return bytes(x ^ y for x, y in zip(a, b))

def sr_bytes(block):
    state = bytes_to_state(block)
    shift_rows(state)
    return state_to_bytes(state)

def isr_bytes(block):
    state = bytes_to_state(block)
    inv_shift_rows(state)
    return state_to_bytes(state)

def sb_bytes(block):
    state = bytes_to_state(block)
    sub_bytes(state)
    return state_to_bytes(state)

def isb_bytes(block):
    state = bytes_to_state(block)
    inv_sub_bytes(state)
    return state_to_bytes(state)

def mc_bytes(block):
    state = bytes_to_state(block)
    mix_columns(state)
    return state_to_bytes(state)

def imc_bytes(block):
    state = bytes_to_state(block)
    inv_mix_columns(state)
    return state_to_bytes(state)

def l_bytes(block):
    state = bytes_to_state(block)
    shift_rows(state)
    mix_columns(state)
    return state_to_bytes(state)

def linv_bytes(block):
    state = bytes_to_state(block)
    inv_mix_columns(state)
    inv_shift_rows(state)
    return state_to_bytes(state)

def inv_mc_col(col):
    state = [[0] * 4 for _ in range(4)]
    for row in range(4):
        state[row][0] = col[row]
    inv_mix_columns(state)
    return bytes(state[row][0] for row in range(4))

def mc_col(col):
    state = [[0] * 4 for _ in range(4)]
    for row in range(4):
        state[row][0] = col[row]
    mix_columns(state)
    return bytes(state[row][0] for row in range(4))

def round_full(state_bytes, round_key):
    state = bytes_to_state(state_bytes)
    sub_bytes(state)
    shift_rows(state)
    mix_columns(state)
    add_round_key(state, round_key)
    return state_to_bytes(state)

def recover_state_before_last_round(ciphertext, round_key):
    return isb_bytes(linv_bytes(xor_bytes(ciphertext, round_key)))

def recvuntil(sock, marker):
    data = b""
    while not data.endswith(marker):
        chunk = sock.recv(1)
        if not chunk:
            raise EOFError("socket closed")
        data += chunk
    return data

def recvline(sock):
    return recvuntil(sock, b"\n")

class LocalOracle:
    def __init__(self, round_keys):
        self.round_keys = round_keys
        self.queries = 0

    def enc(self, block):
        self.queries += 1
        return aes5_encrypt_block(block, self.round_keys)

    def dec(self, block):
        self.queries += 1
        return aes5_decrypt_block(block, self.round_keys)

class RemoteOracle:
    def __init__(self, host, port):
        self.sock = socket.create_connection((host, port))
        self.queries = 0
        recvuntil(self.sock, b"> ")

    def _menu_query(self, option, prompt, payload):
        self.sock.sendall(option + b"\n")
        recvuntil(self.sock, prompt)
        self.sock.sendall(payload.hex().encode() + b"\n")
        out = recvline(self.sock).strip()
        recvuntil(self.sock, b"> ")
        self.queries += 1
        return bytes.fromhex(out.decode())

    def enc(self, block):
        return self._menu_query(b"1", b"pt> ", block)

    def dec(self, block):
        return self._menu_query(b"2", b"ct> ", block)

    def submit(self, round_keys):
        self.sock.sendall(b"3\n")
        recvline(self.sock)
        for idx, key in enumerate(round_keys):
            recvuntil(self.sock, f"k{idx}> ".encode())
            self.sock.sendall(key.hex().encode() + b"\n")
        out = recvline(self.sock).decode().strip()
        return out

class Attack:
    def __init__(self, oracle):
        self.oracle = oracle
        self.ddt_inputs = {(a, b): [] for a in range(256) for b in range(256)}
        self.ddt_outputs = {(a, b): [] for a in range(256) for b in range(256)}
        for x in range(256):
            sx = SBOX[x]
            for alpha in range(256):
                y = x ^ alpha
                beta = sx ^ SBOX[y]
                self.ddt_inputs[(alpha, beta)].append(x)
                self.ddt_outputs[(alpha, beta)].append(sx)
        self.d3_sets = self.precompute_d3_sets()
        self.d2_sets = self.precompute_d2_sets()
        self.k0_super = None
        self.k5_super = None
        self.k4 = None
        self.k3 = None
        self.k2 = None
        self.k1 = None

    def super_enc(self, block):
        return isr_bytes(self.oracle.enc(isr_bytes(block)))

    def super_dec(self, block):
        return sr_bytes(self.oracle.dec(sr_bytes(block)))

    def f4_enc(self, block):
        pt = xor_bytes(self.k0_super, isb_bytes(imc_bytes(block)))
        return self.super_enc(pt)

    def f3_enc(self, block):
        return isb_bytes(xor_bytes(self.f4_enc(block), self.k5_super))

    def f2_enc(self, block):
```

### exploitation: Final Solve (command 2)

Run it from the challenge directory:

```bash
python3 ./solve.py {target_ip} 13337
```

## Source

- Repository: `CloudTronUSA/codegate2026-writeups`
- Path: `crypto/aes5.md`
- Commit: `03a808133c21b217d4b56d02616ff70ae5d966ab`
- URL: https://github.com/CloudTronUSA/codegate2026-writeups/blob/03a808133c21b217d4b56d02616ff70ae5d966ab/crypto/aes5.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
