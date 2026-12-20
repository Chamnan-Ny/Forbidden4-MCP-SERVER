# Baby Sponge (crypto, 297p, 27 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-851D919297DACC8C`
> Repository: p4-team/ctf
> Original path: 2019-03-23-0ctf-quals/crypto_keccak/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-03-23-0ctf-quals/crypto_keccak/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2019 03 23 0 CTF Quals
**Difficulty:** 

## Description

Public 2019 03 23 0 ctf quals write-up for Baby Sponge (crypto, 297p, 27 solved).

## Concept

Public 2019 03 23 0 ctf quals write-up for Baby Sponge (crypto, 297p, 27 solved).

## Objective

Reproduce the documented solution for Baby Sponge (crypto, 297p, 27 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
def dohash(self, msg):
    return CompactFIPS202.Keccak(1552, 48, bytearray(msg), 0x06, 32)

(...)

self.dosend("first message(hex): ")
msg0 = self.recvhex(8000)
self.dosend("second message(hex): ")
msg1 = self.recvhex(8000)
if msg0!=msg1 and self.dohash(msg0) == self.dohash(msg1):
    self.dosend("%s\n" % FLAG)
else:
    self.dosend(">.<\n")
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
def SHAKE128(inputBytes, outputByteLen):
    return Keccak(1344, 256, inputBytes, 0x1F, outputByteLen)

def SHAKE256(inputBytes, outputByteLen):
    return Keccak(1088, 512, inputBytes, 0x1F, outputByteLen)

def SHA3_224(inputBytes):
    return Keccak(1152, 448, inputBytes, 0x06, 224//8)

def SHA3_256(inputBytes):
    return Keccak(1088, 512, inputBytes, 0x06, 256//8)

def SHA3_384(inputBytes):
    return Keccak(832, 768, inputBytes, 0x06, 384//8)

def SHA3_512(inputBytes):
    return Keccak(576, 1024, inputBytes, 0x06, 512//8)
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
state = 0
for data_chunk in chunk(input_data, rate_size):
    state ^= data_chunk
    state = F(state)

# generate output, we don't care
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
def sanity():
    msg = urandom(rate / 8)
    _, c, state1 = hash(msg)
    while True:
        msg2 = urandom(rate / 8)
        _, c2, state2 = hash(msg2)
        if c == c2:
            break
    zero = '\0' * (rate / 8)
    res1, _, _ = hash(msg + zero)
    fixer = xor_hex(state1, state2).decode("hex")[:-(capacity / 8)]
    res2, _, _ = hash(msg2 + fixer)
    print('res1', res1)
    print('res2', res2)
    assert res1 == res2
    assert msg != msg2
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
def Keccak(rate, capacity, inputBytes, delimitedSuffix, outputByteLen):
    outputBytes = bytearray()
    state = bytearray([0 for i in range(200)])
    rateInBytes = rate // 8
    blockSize = 0
    if (((rate + capacity) != 1600) or ((rate % 8) != 0)):
        return
    inputOffset = 0
    # === Absorb all the input blocks ===
    while (inputOffset < len(inputBytes)):
        blockSize = min(len(inputBytes) - inputOffset, rateInBytes)
        for i in range(blockSize):
            state[i] = state[i] ^ inputBytes[i + inputOffset]
        inputOffset = inputOffset + blockSize
        if (blockSize == rateInBytes):
            state = KeccakF1600(state)
            blockSize = 0
        # we leak those values at the end
        state_hex = str(state).encode("hex")
        c = state[-capacity / 8:]
(...)
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
def collide():
    msg, msg2 = collision_search()
    zero = '\0' * (rate / 8)
    _, _, state1 = hash(msg)
    res1, _, _ = hash(msg + zero)
    _, _, state2 = hash(msg2)
    fixer = xor_hex(state1, state2).decode("hex")[:-(capacity / 8)]
    res2, _, _ = hash(msg2 + fixer)
    print(msg, msg2)
    assert msg != msg2
    assert res1 == res2
    return msg + zero, msg2 + fixer
```

## Source

- Repository: `p4-team/ctf`
- Path: `2019-03-23-0ctf-quals/crypto_keccak/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-03-23-0ctf-quals/crypto_keccak/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
