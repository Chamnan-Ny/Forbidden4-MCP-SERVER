# CTF Crypto - PRNG & Key Recovery - C srand/rand Synchronization via Python ctypes

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-48E534DE77238623`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/prng.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#c-srandrand-synchronization-via-python-ctypes
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Binary seeds C's PRNG with srand(time(NULL)) at startup and uses rand() for encryption keys, random challenges, or XOR masks. Python's random module uses Mersenne Twister (different algorithm), so calling random.seed(t) produces wrong outputs. Use ctypes to load the same libc and call C's srand()/rand() directly.

## Concept

Apply the documented C srand/rand Synchronization via Python ctypes technique when a challenge shows the same pattern.

## Objective

Apply the documented C srand/rand Synchronization via Python ctypes technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Binary seeds C's PRNG with srand(time(NULL)) at startup and uses rand() for encryption keys, random challenges, or XOR masks. Python's random module uses Mersenne Twister (differen
- C srand/rand Synchronization via Python ctypes

## Tools

python, pwntools

## Phases

### analysis: Recognize C srand/rand Synchronization via Python ctypes

Binary seeds C's PRNG with srand(time(NULL)) at startup and uses rand() for encryption keys, random challenges, or XOR masks. Python's random module uses Mersenne Twister (different algorithm), so calling random.seed(t) produces wrong outputs. Use ctypes to load the same libc and call C's srand()/rand() directly.

### exploitation: C srand/rand Synchronization via Python ctypes

Apply the documented c srand/rand synchronization via python ctypes technique with challenge-specific parameters and inspect the result.

```python
from ctypes import CDLL
from time import time

# Load the SAME libc used by the target binary
libc = CDLL('./libc.so.6')  # or CDLL('libc.so.6') for system libc

# Seed at the same second as the binary starts
libc.srand(int(time()))

# Generate the same sequence as the binary's rand() calls
for i in range(16):
    value = libc.rand() & 0xff  # match binary's truncation (e.g., & 0xff for byte)
    print(value)
```

### analysis: C srand/rand Synchronization via Python ctypes (implementation 2)

Apply the documented c srand/rand synchronization via python ctypes technique with challenge-specific parameters and inspect the result.

```python
from ctypes import CDLL
from time import time
from pwn import u32, p32

libc_imp = CDLL('./libc.so.6')
libc_imp.srand(int(time()))

# Binary XORs each 4-byte block with rand() output
encrypted_data = b'...'  # read from heap/memory
result = b''
for i in range(0, len(encrypted_data), 4):
    block = u32(encrypted_data[i:i+4])
    libc_imp.rand()       # skip delay-related rand() call if binary does extra calls
    key = libc_imp.rand()
    block ^= key
    result += p32(block)
```

### analysis: C srand/rand Synchronization via Python ctypes (implementation 3)

Apply the documented c srand/rand synchronization via python ctypes technique with challenge-specific parameters and inspect the result.

```c
// random_lib.c — compile with: gcc -shared -o random_lib.so random_lib.c
#include 
void setseed(int seed) { srand(seed); }
int generate() { return rand() & 0xff; }
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/prng.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#c-srandrand-synchronization-via-python-ctypes

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
