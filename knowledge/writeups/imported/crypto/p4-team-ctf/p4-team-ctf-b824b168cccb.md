# Lost modulus (crypto, 230p, 42 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8DBE1F900713BB9D`
> Repository: p4-team/ctf
> Original path: 2018-10-20-hitcon/crypto_paillier/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-10-20-hitcon/crypto_paillier/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2018 10 20 Hitcon
**Difficulty:** 

## Description

This is the key part here. Once we have the modulus, we can easily recover the flag using homomorphic properties of the encryption. In order to recover the modulus we exploit the encryption-decryption oracle. If we encrypt a number bigger than n and then decrypt it back, the number will be cut by mod n. This way we know the number was too big, and n is smaller. We can use this property to recover all bits of the modulus, but it would cost us exactly 2048 operations, leaving no requests for flag recovery. But we know the whole least significant byte, so we recover all upper bits of n bit by bit, and then recover last byte of n at once, leaving us with 14 operations to work on the flag. The re

## Concept

This is the key part here. Once we have the modulus, we can easily recover the flag using homomorphic properties of the encryption. In order to recover the modulus we exploit the encryption-decryption oracle. If we encrypt a number bigger than n and then decrypt it back, the number will be cut by mod n. This way we know the number was too big, and n is smaller. We can use this property to recover all bits of the modulus, but it would cost us exactly 2048 operations, leaving no requests for flag recovery. But we know the whole least significant byte, so we recover all upper bits of n bit by bit, and then recover last byte of n at once, leaving us with 14 operations to work on the flag. The re

## Objective

Reproduce the documented solution for Lost modulus (crypto, 230p, 42 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Recover public key modulus
- Recover public key modulus (command 2)
- Recover public key modulus (command 3)
- Recover the flag

## Tools

python

## Phases

### exploitation: Recover public key modulus

This is the key part here. Once we have the modulus, we can easily recover the flag using homomorphic properties of the encryption. In order to recover the modulus we exploit the encryption-decryption oracle. If we encrypt a number bigger than n and then decrypt it back, the number will be cut by mod n. This way we know the number was too big, and n is smaller. We can use this property to recover all bits of the modulus, but it would cost us exactly 2048 operations, leaving no requests for flag

```python
for bit in range(bitsize - 1, -1, -1):
        payload = 2 ** bit
        e = enc(long_to_bytes(payload)).decode("hex")
        result = dec(e)
        if result == '00':
            start_bit = bit
            break
```

### exploitation: Recover public key modulus (command 2)

This is the key part here. Once we have the modulus, we can easily recover the flag using homomorphic properties of the encryption. In order to recover the modulus we exploit the encryption-decryption oracle. If we encrypt a number bigger than n and then decrypt it back, the number will be cut by mod n. This way we know the number was too big, and n is smaller. We can use this property to recover all bits of the modulus, but it would cost us exactly 2048 operations, leaving no requests for flag

```python
payload = 2 ** start_bit  # 100000...
    for bit in range(start_bit - 1, 7, -1):
        payload ^= 2 ** bit
        print(bin(payload))
        e = enc(long_to_bytes(payload)).decode("hex")
        result = dec(e)
        if result != '00':  # didn't work, set the bit back to 0
            payload ^= 2 ** bit
```

### exploitation: Recover public key modulus (command 3)

This is the key part here. Once we have the modulus, we can easily recover the flag using homomorphic properties of the encryption. In order to recover the modulus we exploit the encryption-decryption oracle. If we encrypt a number bigger than n and then decrypt it back, the number will be cut by mod n. This way we know the number was too big, and n is smaller. We can use this property to recover all bits of the modulus, but it would cost us exactly 2048 operations, leaving no requests for flag

```python
too_large = payload ^ 0xff
    e = enc(long_to_bytes(too_large)).decode("hex")
    result = int(dec(e), 16)
    for i in range(256):
        potential_n = payload ^ i
        mod = too_large % potential_n
        if mod == result:
            return potential_n
```

### flag_recovery: Recover the flag

We can easily recover the flag byte-by-byte using homomorphic properties of Paillier cryptosystem. We can get back the last byte simply by sending encrypted flag for decryption. Now we want to shift the decrypted flag back one byte, so if our ciphertext decrypts to alamakota we want to somehow change the ciphertext so it will decrypt to alamakot. It can be done if we first subtract the value of the last byte making the plaintext alamakot\x00 and then if we divide the value by 256 making it alama

```python
f = ''
    divisor = modinv(2 ** 8, n)
    g = n + 1 
    for i in range(14):
        last_byte = dec(long_to_bytes(flag)).decode("hex")
        f += last_byte
        print(f[::-1])
        sub = paillier_encrypt_simple(n - bytes_to_long(last_byte), g, n)
        flag = flag * sub % (n * n)
        flag = pow(flag, divisor, n * n)
```

### flag_recovery: Recover the flag (command 2)

We can easily recover the flag byte-by-byte using homomorphic properties of Paillier cryptosystem. We can get back the last byte simply by sending encrypted flag for decryption. Now we want to shift the decrypted flag back one byte, so if our ciphertext decrypts to alamakota we want to somehow change the ciphertext so it will decrypt to alamakot. It can be done if we first subtract the value of the last byte making the plaintext alamakot\x00 and then if we divide the value by 256 making it alama

```python
divisor = modinv(2 ** 8, n)
    for last_byte in known_suffix[::-1]:
        sub = paillier_encrypt_simple(n - bytes_to_long(last_byte), n + 1, n)
        flag = flag * sub % (n * n)
        flag = pow(flag, divisor, n * n)
```

## Source

- Repository: `p4-team/ctf`
- Path: `2018-10-20-hitcon/crypto_paillier/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-10-20-hitcon/crypto_paillier/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
