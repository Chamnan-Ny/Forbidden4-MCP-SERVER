# Cryptomaze

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2BA7D84092053C0B`
> Repository: La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC
> Original path: Cryptography/cryptomaze.md
> Source: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/Cryptography/cryptomaze.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

In this challenge, you are tasked with recovering a hidden flag that has been encrypted using a combination of a Linear Feedback Shift Register (LFSR) and AES encryption. The LFSR is used to generate the AES key. If we can reproduce the LFSR output, we can recover the key and decrypt the message. The provided file contains: Initial state of the LFSR Tap positions Encrypted flag in hexadecimal

## Concept

The encryption scheme uses two components: 1. LFSR (Linear Feedback Shift Register) to generate a key stream 2. AES encryption using the generated key Since the initial state and tap positions are provided, the LFSR output can be reproduced exactly. AES-128 requires 128 bits, so we generate the first 128 bits from the LFSR to reconstruct the AES key.

## Objective

Reproduce the documented solution for Cryptomaze and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

state = [0,0,1,0,0,1,0,1,1,1,1,0,1,1,0,0,1,0,0,1,0,1,1,0,1,0,0,1,0,1,0,1,
         0,1,0,0,1,1,0,1,1,0,0,0,1,0,1,1,1,1,0,0,0,1,0,0,0,1,0,1,1,0,1,1]

taps = [63,61,60,58]

bits = []

for _ in range(128):
    bits.append(state[0])
    feedback = state[63] ^ state[61] ^ state[60] ^ state[58]
    state = state[1:] + [feedback]

key = bytes(
    int("".join(map(str,bits[i:i+8])),2)
    for i in range(0,128,8)
)

ciphertext = bytes.fromhex("8f0e6d0f5b0dc1db201948b9e0cebd8f9195f08c0c8364a8741150da8e5bc72838338e7e04fbddef0c6260a4eb758417")

cipher = Cipher(algorithms.AES(key), modes.ECB()).decryptor()
plaintext = cipher.update(ciphertext) + cipher.finalize()

print(plaintext)
```

## Lessons Learned

- LFSRs are deterministic if the initial state is known
- Weak key generation can compromise otherwise strong encryption
- AES itself was not broken — only the key generation process

## Source

- Repository: `La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC`
- Path: `Cryptography/cryptomaze.md`
- Commit: `d7983165cb1784b022a2faaf485b62fcc30280e2`
- URL: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/Cryptography/cryptomaze.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
