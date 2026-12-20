# Eva’s chance (crypto 150)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AB6627ABF08AD1B5`
> Repository: p4-team/ctf
> Original path: 2017-08-25-hackit/crypto150/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-08-25-hackit/crypto150/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2017 08 25 Hackit
**Difficulty:** 

## Description

PL We get cipher code, encrypted message, and we know that plaintext starts with Hello, Alice!. We're really only interested in the part: For each byte of the message we xor i-th bit of lfsr with 7-i-th bit of the message byte. Along the encryption the value of lfsr is being shifted right, and each time we use bit 1 we xor lfsr with poly value. It's worth noting that this function is both encrypt and decrypt, because for identical input values lfsr and poly we will xor with exactly the same bit values, and therefore it will invert itself. Seems a bit complicated, but we know some initial bytes of plaintext, so we can easily recover the first bits we were xoring with. So we know the lsb value

## Concept

PL We get cipher code, encrypted message, and we know that plaintext starts with Hello, Alice!. We're really only interested in the part: For each byte of the message we xor i-th bit of lfsr with 7-i-th bit of the message byte. Along the encryption the value of lfsr is being shifted right, and each time we use bit 1 we xor lfsr with poly value. It's worth noting that this function is both encrypt and decrypt, because for identical input values lfsr and poly we will xor with exactly the same bit values, and therefore it will invert itself. Seems a bit complicated, but we know some initial bytes of plaintext, so we can easily recover the first bits we were xoring with. So we know the lsb value

## Objective

Reproduce the documented solution for Eva’s chance (crypto 150) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ENG
- ENG (command 2)
- PL version
- PL version (command 2)

## Tools

python, z3

## Phases

### analysis: ENG

PL We get cipher code, encrypted message, and we know that plaintext starts with Hello, Alice!. We're really only interested in the part: For each byte of the message we xor i-th bit of lfsr with 7-i-th bit of the message byte. Along the encryption the value of lfsr is being shifted right, and each time we use bit 1 we xor lfsr with poly value. It's worth noting that this function is both encrypt and decrypt, because for identical input values lfsr and poly we will xor with exactly the same bit

```c
void encrypt(uint8_t * buffer, uint32_t lfsr, uint32_t poly, unsigned int length)
{
    for(uint32_t i = 0; i != length; i++)
    {
        for(uint8_t j = 7;; j--)
        {
            unsigned char lsb = lfsr & 1;
            buffer[i] ^= lsb>= 1;
            if (lsb)
                lfsr ^= poly;
            if (j == 0) break;
        }
    }
}
```

### analysis: ENG (command 2)

PL We get cipher code, encrypted message, and we know that plaintext starts with Hello, Alice!. We're really only interested in the part: For each byte of the message we xor i-th bit of lfsr with 7-i-th bit of the message byte. Along the encryption the value of lfsr is being shifted right, and each time we use bit 1 we xor lfsr with poly value. It's worth noting that this function is both encrypt and decrypt, because for identical input values lfsr and poly we will xor with exactly the same bit

```python
lfsr = z3.BitVec('x', 32)
    x = lfsr
    poly = z3.BitVec('y', 32)
    y = poly
    s = Solver()
    for i in range(len(known_plaintext_part)):
        for j in range(7, -1, -1):
            lsb = ((ord(known_plaintext_part[i]) ^ ord(ciphertext[i])) & (1 > j
            s.add(lfsr & 1 == lsb)
            lfsr = LShR(lfsr, 1)
            if lsb:
                lfsr ^= poly
    print(s.check())
    return int(str(s.model()[x])), int(str(s.model()[y]))
```

### analysis: PL version

W zadaniu dostajemy kod szyfrowania, szyfrogram i wiemy że plaintext zaczyna się od Hello, Alice!. Jedyna interesująca część to: Dla każdego bajtu wiadomości xorujemy i-ty bit zmiennej lfsr z 7-i-tym bitem bajtu wiadomości. W trakcie działania szyfrowania wartość zmiennej lfsr jest przeuswana o kolejne bity w prawo a za każdym razem gdy użyjemy bitu 1 xorujemy wartość lfsr z poly. Warto zauważyć, że podana funkcja jest zarówno szyfrowaniem jak i deszyfrowaniem, bo dla takich samych wartości lfsr

```c
void encrypt(uint8_t * buffer, uint32_t lfsr, uint32_t poly, unsigned int length)
{
    for(uint32_t i = 0; i != length; i++)
    {
        for(uint8_t j = 7;; j--)
        {
            unsigned char lsb = lfsr & 1;
            buffer[i] ^= lsb>= 1;
            if (lsb)
                lfsr ^= poly;
            if (j == 0) break;
        }
    }
}
```

### analysis: PL version (command 2)

W zadaniu dostajemy kod szyfrowania, szyfrogram i wiemy że plaintext zaczyna się od Hello, Alice!. Jedyna interesująca część to: Dla każdego bajtu wiadomości xorujemy i-ty bit zmiennej lfsr z 7-i-tym bitem bajtu wiadomości. W trakcie działania szyfrowania wartość zmiennej lfsr jest przeuswana o kolejne bity w prawo a za każdym razem gdy użyjemy bitu 1 xorujemy wartość lfsr z poly. Warto zauważyć, że podana funkcja jest zarówno szyfrowaniem jak i deszyfrowaniem, bo dla takich samych wartości lfsr

```python
lfsr = z3.BitVec('x', 32)
    x = lfsr
    poly = z3.BitVec('y', 32)
    y = poly
    s = Solver()
    for i in range(len(known_plaintext_part)):
        for j in range(7, -1, -1):
            lsb = ((ord(known_plaintext_part[i]) ^ ord(ciphertext[i])) & (1 > j
            s.add(lfsr & 1 == lsb)
            lfsr = LShR(lfsr, 1)
            if lsb:
                lfsr ^= poly
    print(s.check())
    return int(str(s.model()[x])), int(str(s.model()[y]))
```

## Source

- Repository: `p4-team/ctf`
- Path: `2017-08-25-hackit/crypto150/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-08-25-hackit/crypto150/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
