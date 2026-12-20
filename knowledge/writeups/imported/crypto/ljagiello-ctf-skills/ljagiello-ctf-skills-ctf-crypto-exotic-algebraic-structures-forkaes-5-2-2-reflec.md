# CTF Crypto - Exotic Algebraic Structures - ForkAES-5-2-2 Reflective Differential (BSidesSF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8D93ABBB1338069F`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/exotic-crypto.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto.md#forkaes-5-2-2-reflective-differential-bsidessf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(forkaes): ForkAES splits a 10-round AES-like permutation into a sequential fork structure: 5 rounds before the fork, then two parallel 2-round branches. The branching is reflective — both output blocks share the same middle state so a differential trail through the 5-round stem can be matched across both forks simultaneously.

## Concept

Apply the documented ForkAES-5-2-2 Reflective Differential (BSidesSF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented ForkAES-5-2-2 Reflective Differential (BSidesSF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- (forkaes): ForkAES splits a 10-round AES-like permutation into a sequential fork structure: 5 rounds before the fork, then two parallel 2-round branches. The branching is reflectiv
- ForkAES-5-2-2 Reflective Differential (BSidesSF 2026)

## Tools

python, pycryptodome, sage

## Phases

### analysis: Recognize ForkAES-5-2-2 Reflective Differential (BSidesSF 2026)

(forkaes): ForkAES splits a 10-round AES-like permutation into a sequential fork structure: 5 rounds before the fork, then two parallel 2-round branches. The branching is reflective — both output blocks share the same middle state so a differential trail through the 5-round stem can be matched across both forks simultaneously.

### exploitation: ForkAES-5-2-2 Reflective Differential (BSidesSF 2026)

Apply the documented forkaes-5-2-2 reflective differential (bsidessf 2026) technique with challenge-specific parameters and inspect the result.

**Expected:** 5 rounds
    P ─────────────► W  (fork point)
                     ├─► 2 rounds ─► C0  (branch 0)
                     └─► 2 rounds ─► C1  (branch 1)

### analysis: ForkAES-5-2-2 Reflective Differential (BSidesSF 2026) (implementation 2)

Apply the documented forkaes-5-2-2 reflective differential (bsidessf 2026) technique with challenge-specific parameters and inspect the result.

```python
from Crypto.Cipher import AES  # for S-box reference only; ForkAES is custom
# Standard AES S-box (256 bytes); verify against `AES.new(b'\0'*16, AES.MODE_ECB).`
SBOX = [
    0x63,0x7c,0x77,0x7b,0xf2,0x6b,0x6f,0xc5,0x30,0x01,0x67,0x2b,0xfe,0xd7,0xab,0x76,
    0xca,0x82,0xc9,0x7d,0xfa,0x59,0x47,0xf0,0xad,0xd4,0xa2,0xaf,0x9c,0xa4,0x72,0xc0,
    0xb7,0xfd,0x93,0x26,0x36,0x3f,0xf7,0xcc,0x34,0xa5,0xe5,0xf1,0x71,0xd8,0x31,0x15,
    0x04,0xc7,0x23,0xc3,0x18,0x96,0x05,0x9a,0x07,0x12,0x80,0xe2,0xeb,0x27,0xb2,0x75,
    0x09,0x83,0x2c,0x1a,0x1b,0x6e,0x5a,0xa0,0x52,0x3b,0xd6,0xb3,0x29,0xe3,0x2f,0x84,
    0x53,0xd1,0x00,0xed,0x20,0xfc,0xb1,0x5b,0x6a,0xcb,0xbe,0x39,0x4a,0x4c,0x58,0xcf,
    0xd0,0xef,0xaa,0xfb,0x43,0x4d,0x33,0x85,0x45,0xf9,0x02,0x7f,0x50,0x3c,0x9f,0xa8,
    0x51,0xa3,0x40,0x8f,0x92,0x9d,0x38,0xf5,0xbc,0xb6,0xda,0x21,0x10,0xff,0xf3,0xd2,
    0xcd,0x0c,0x13,0xec,0x5f,0x97,0x44,0x17,0xc4,0xa7,0x7e,0x3d,0x64,0x5d,0x19,0x73,
    0x60,0x81,0x4f,0xdc,0x22,0x2a,0x90,0x88,0x46,0xee,0xb8,0x14,0xde,0x5e,0x0b,0xdb,
    0xe0,0x32,0x3a,0x0a,0x49,0x06,0x24,0x5c,0xc2,0xd3,0xac,0x62,0x91,0x95,0xe4,0x79,
    0xe7,0xc8,0x37,0x6d,0x8d,0xd5,0x4e,0xa9,0x6c,0x56,0xf4,0xea,0x65,0x7a,0xae,0x08,
    0xba,0x78,0x25,0x2e,0x1c,0xa6,0xb4,0xc6,0xe8,0xdd,0x74,0x1f,0x4b,0xbd,0x8b,0x8a,
    0x70,0x3e,0xb5,0x66,0x48,0x03,0xf6,0x0e,0x61,0x35,0x57,0xb9,0x86,0xc1,0x1d,0x9e,
    0xe1,0xf8,0x98,0x11,0x69,0xd9,0x8e,0x94,0x9b,0x1e,0x87,0xe9,0xce,0x55,0x28,0xdf,
    0x8c,0xa1,0x89,0x0d,0xbf,0xe6,0x42,0x68,0x41,0x99,0x2d,0x0f,0xb0,0x54,0xbb,0x16,
]
INV_SBOX = [0]*256
for i, v in enumerate(SBOX):
    INV_SBOX[v] = i

def forkaes_reflect(P, keys5, keys_branch0, keys_branch1):
    """Reference ForkAES-5-2-2: 5 before fork, 2 per branch. keys are 16-byte round keys."""
    state = list(P)
    for r in range(5):
        # SubBytes, ShiftRows, MixColumns (skip last), AddRoundKey
        state = [SBOX[b] for b in state]
        state = shift_rows(state)
        if r != 4:
            state = mix_columns(state)
        state = [s ^ k for s, k in zip(state, keys5[r])]
    # fork
    c0 = list(state)
    c1 = list(state)
    for r in range(2):
        c0 = [SBOX[b] for b in c0]
        c0 = shift_rows(c0)
        if r != 1: c0 = mix_columns(c0)
        c0 = [s ^ k for s, k in zip(c0, keys_branch0[r])]
    for r in range(2):
        c1 = [SBOX[b] for b in c1]
        c1 = shift_rows(c1)
        if r != 1: c1 = mix_columns(c1)
        c1 = [s ^ k for s, k in zip(c1, keys_branch1[r])]
    return bytes(c0), bytes(c1)

def shift_rows(state):
    # state 16 bytes column-major: index = row + 4*col
    out = [0]*16
    for r in range(4):
        for c in range(4):
            out[r + 4*c] = state[r + 4*((c + r) % 4)]
    return out

def mix_columns(state):
    # AES MixColumns per column
    out = [0]*16
    for c in range(4):
        a0, a1, a2, a3 = state[0+4*c], state[1+4*c], state[2+4*c], state[3+4*c]
        out[0+4*c] = xtime(a0)^xtime(a1)^a1^a2^a3
        out[1+4*c] = a0^xtime(a1)^xtime(a2)^a2^a3
        out[2+4*c] = a0^a1^xtime(a2)^xtime(a3)^a3
        out[3+4*c] = xtime(a0)^a0^a1^a2^xtime(a3)
    return out

def xtime(a):
    return ((a << 1) ^ 0x11b) & 0xff if a & 0x80 else (a << 1) & 0xff
```

### analysis: ForkAES-5-2-2 Reflective Differential (BSidesSF 2026) (implementation 3)

Apply the documented forkaes-5-2-2 reflective differential (bsidessf 2026) technique with challenge-specific parameters and inspect the result.

```python
def fork_differential_attack(pairs):
    """pairs: list of ((P, P'), (C0, C1, C0', C1')) with chosen ΔP."""
    # 1. Filter pairs where differential trail through 5-round stem is plausible
    #    (precompute DDT for S-box; MixColumns diffusion tells you which bytes active)
    # 2. For each surviving pair, brute-force last-round keys branch0/branch1 separately:
    for c0, c1, c0p, c1p in ciphertext_pairs:
        for k6_0_guess in range(256):  # last round key byte-wise; real brute over SubBytes diff
            # invert last round: C -> state before last AddRoundKey -> InvShiftRows -> InvSubBytes differential
            delta_w0 = inv_branch_differential(c0, c0p, k6_0_guess, branch=0)
            for k6_1_guess in range(256):
                delta_w1 = inv_branch_differential(c1, c1p, k6_1_guess, branch=1)
                if delta_w0 == delta_w1 and delta_w0 is not None:
                    # reflective match -> key bytes correct, proceed to full key
                    return k6_0_guess, k6_1_guess, delta_w0
    return None

def inv_branch_differential(c, cp, k_guess, branch=0):
    """Invert 2-round branch one round back using key guess, return Δ at fork."""
    # c ^ k_guess -> InvShiftRows -> InvSubBytes difference -> MixColumns inverse
    pre = [b ^ k_guess for b in c]  # toy: per-byte; real per 4-byte column
    # ... apply InvSBOX differential check via DDT ...
    return pre  # placeholder for fork delta
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/exotic-crypto.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto.md#forkaes-5-2-2-reflective-differential-bsidessf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
