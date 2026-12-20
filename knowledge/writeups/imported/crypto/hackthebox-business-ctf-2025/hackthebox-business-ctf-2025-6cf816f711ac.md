# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B1B7A3EBA135867E`
> Repository: hackthebox/business-ctf-2025
> Original path: crypto/Phoenix Zero Trust/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/crypto/Phoenix%20Zero%20Trust/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `prng`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

Phoenix Zero Trust ​ 2th May 2025 ​ Prepared By: rasti ​ Challenge Author(s): magicfrank ​ Difficulty: Easy

## Concept

While the Schnorr protocol is sound (an attacker can't pass verification without knowing the secret key), in the challenge we can exploit the use of Mersenne Twister as the random number generator. The protocol is perfect zero knowledge, which means that for any valid challenge c, a simulator can craft a convincing (u, z) pair without ever knowing the witness (key for the dlog): 1. Choose random c and z. 2. Compute u = g^z / h^c mod p. Here the simulator just crafter a valid transcript that is exactly indistinguishable from a real one. The only difference is that the simulator can 'cheat' with choosing c, while in the protocol is the server that chooses it. Here, if we can predict the next c

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Knowledge of Schnorr identification schemes
- Understanding of Mersenne Twister and PRNG state recovery

## Tools

python, pwntools, file

## Phases

### exploitation: Attacking Mersenne Twister

The random challenge $c$ is generated using a Mersenne Twister In this case we don't see 32bits output, but we see the output of rand_range(0,p). Luckily, p is a 2048bits prime (nice multiple of 32), and for how the MT works, to generate a N-bit number, it samples 32bits at a time untill it fills all the bit. In this case, it generates 64times rng.get_rand_bits(32) and then concatenates the result to get the final number. This can be seen also experimenting a bit even with the python implementat

```python
>>> random.seed(1337)
>>> hex(random.randrange(1,p))
'0x9ac68d26ea43fe43ebf96c57b0c751a5ade42791505078bada1298c4cbb452ae2bd4e7abf522dfdc3f12cc0c75ffbff51e5876bf982e524e5a695365d51f25e60490392aa9eb72624f93de30ccd1118fbccfb637cd367ad167433a8667518339e369ab3d591d3569ab0a0d83b2ff51348161701f10ba53d8e66eb1186613c33da29c4db3d20833556cecc2581bfa530d5d685155e98cd7d9dd23f7b6a801cf8bc2f40b3034775758b2767375fe03e76f643cb56d4ec10fc6fee29f53ebf644bb5c1ed35fca2410fda28718e5623a7a755531ae6dd30a286ec6737b8b2a6a7b5fbb5d75b895f628f2922badb05da83cffb5bab1cd888417a5ecefe37b9e250d04'
>>> random.seed(1337)
>>> hex(random.getrandbits(32))
'0x9e250d03'
>>> hex(random.getrandbits(32))
'0xecefe37b'
>>> hex(random.getrandbits(32))
'0x888417a5'
...
```

**Expected:** use rand_mt::Mt as CSRNG;
[...]
fn schnorr_challenge(p: &BigUint, rng: &mut CSRNG) -> BigUint {
    rng.gen_biguint_range(&BigUint::one(), p)
}

### exploitation: Exploit

First connect with pwntools Now we have to recover 624 consecutive 32-bits output from the server. We can do this by sending 10 times the login request, and then parsing the output of the challenge. Using RandCrack (or any other tool) now we can recover the internal state of the Mersenne Twister. And at this point we can predict the next challenge and create a valid proof running the simulator

```py
from pwn import process, remote
from randcrack import RandCrack
import random

r = remote('0.0.0.0', 1337)
p = 0xFFFFFFFFFFFFFFFFADF85458A2BB4A9AAFDC5620273D3CF1D8B9C583CE2D3695A9E13641146433FBCC939DCE249B3EF97D2FE363630C75D8F681B202AEC4617AD3DF1ED5D5FD65612433F51F5F066ED0856365553DED1AF3B557135E7F57C935984F0C70E0E68B77E2A689DAF3EFE8721DF158A136ADE73530ACCA4F483A797ABC0AB182B324FB61D108A94BB2C8E3FBB96ADAB760D7F4681D4F42A3DE394DF4AE56EDE76372BB190B07A7C8EE0A6D709E02FCE1CDF7E2ECC03404CD28342F619172FE9CE98583FF8E4F1232EEF28183C3FE3B1B4C6FAD733BB5FCBC2EC22005C58EF1837D1683B2C6F34A26C1B2EFFA886B423861285C97FFFFFFFFFFFFFFFF
```

**Expected:** output from the server.

### exploitation: Exploit (command 2)

First connect with pwntools Now we have to recover 624 consecutive 32-bits output from the server. We can do this by sending 10 times the login request, and then parsing the output of the challenge. Using RandCrack (or any other tool) now we can recover the internal state of the Mersenne Twister. And at this point we can predict the next challenge and create a valid proof running the simulator

```py
outs = []
for _ in range(10):
    r.sendline(b'2')
    r.sendline(b'overwatch')
    r.sendline(b'1')
    r.sendline(b'1')
    r.recvuntil(b'Challenge c: ')
    c = int(r.recvline().strip().decode())
    c -= 1
    for _ in range(64):
        outs.append(c & 0xffffffff)
        c >>= 32
```

**Expected:** output from the server.

### exploitation: Exploit (command 3)

First connect with pwntools Now we have to recover 624 consecutive 32-bits output from the server. We can do this by sending 10 times the login request, and then parsing the output of the challenge. Using RandCrack (or any other tool) now we can recover the internal state of the Mersenne Twister. And at this point we can predict the next challenge and create a valid proof running the simulator

```py
rc = RandCrack()
for i in range(624):
    rc.submit(outs[i])
for i in range(624, len(outs)): 
    rc.predict_getrandbits(32) # syncronize the state to the server one
```

**Expected:** output from the server.

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `crypto/Phoenix Zero Trust/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/crypto/Phoenix%20Zero%20Trust/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
