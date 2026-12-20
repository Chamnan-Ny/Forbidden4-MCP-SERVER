# challenge 57

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8D5C1CD2EAD4A937`
> Repository: Orelbenr/cryptopals-writeups
> Original path: Set8_Abstract_Algebra/challenge_57/README.md
> Source: https://github.com/Orelbenr/cryptopals-writeups/blob/9feb67cb61dd91d436aa4e3289cf32318ce55d95/Set8_Abstract_Algebra/challenge_57/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `diffie_hellman`
**Platform:** Unknown
**Difficulty:** 

## Description

Challenge: https://cryptopals.com/sets/8/challenges/57.txt

## Concept

Challenge: https://cryptopals.com/sets/8/challenges/57.txt

## Objective

Reproduce the documented solution for challenge 57 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The Implementation
- The Implementation (command 2)
- The Implementation (command 3)

## Tools

python, radare2

## Phases

### analysis: The Implementation

We build the following Oracle to represent Bob's side of *Diffie-Hellman key agreement*: For the factorization part, we use the simple *Trial division Algorithm*: Using Bob's response, we use brute-force searching to find the value of a (mod r) The CRT (Chinese Remainder Theorem) algorithm to retrieve Bob's secret key: Finally, the whole attack: And we can verify it finds the correct key:

```python
class BobOracle:
    """
    Alice computes u=g^a, and sends u to Bob.
    Bob computes v=g^b and sends v to Alice.
    The secret shared by Alice and Bob is w = g^(a*b).
    """
    
    # class consts
    shared_secret_len = math.ceil(math.log2(p) / 8)

    def __init__(self):
        # initiate random private key
        self._b = random.randint(1, q-1)

    @classmethod
    def generate_shared_secret(cls, u: int, b: int) -> bytes:
        shared_secret = pow(u, b, p)
        shared_secret = shared_secret.to_bytes(cls.shared_secret_len, byteorder='big')
        return shared_secret

    def get_response(self, u: int) -> tuple[bytes, bytes]:
        shared_secret = self.generate_shared_secret(u, self._b)
        m = b"crazy flamboyant for the rap enjoyment"
        digest = hmac.digest(key=shared_secret, msg=m, digest='sha256')
        return m, digest
```

### analysis: The Implementation (command 2)

We build the following Oracle to represent Bob's side of *Diffie-Hellman key agreement*: For the factorization part, we use the simple *Trial division Algorithm*: Using Bob's response, we use brute-force searching to find the value of a (mod r) The CRT (Chinese Remainder Theorem) algorithm to retrieve Bob's secret key: Finally, the whole attack: And we can verify it finds the correct key:

```python
def trial_division(n: int) -> Iterator[int]:
    """
    Basic Integer Factorization Algorithm.
    https://en.wikipedia.org/wiki/Trial_division
    """
    while n % 2 == 0:
        yield 2
        n //= 2

    f = 3
    while f * f <= n:
        if n % f == 0:
            yield f
            n //= f
        else:
            f += 2

    if n != 1:
        yield n
```

### analysis: The Implementation (command 3)

We build the following Oracle to represent Bob's side of *Diffie-Hellman key agreement*: For the factorization part, we use the simple *Trial division Algorithm*: Using Bob's response, we use brute-force searching to find the value of a (mod r) The CRT (Chinese Remainder Theorem) algorithm to retrieve Bob's secret key: Finally, the whole attack: And we can verify it finds the correct key:

```python
def brute_force_search_private_key(response, h, r) -> int:
    for i in range(r):
        shared_secret = BobOracle.generate_shared_secret(h, i)
        digest = hmac.digest(key=shared_secret, msg=response[0], digest='sha256')
        if digest == response[1]:
            return i

    raise Exception('should not reach here')
```

## Source

- Repository: `Orelbenr/cryptopals-writeups`
- Path: `Set8_Abstract_Algebra/challenge_57/README.md`
- Commit: `9feb67cb61dd91d436aa4e3289cf32318ce55d95`
- URL: https://github.com/Orelbenr/cryptopals-writeups/blob/9feb67cb61dd91d436aa4e3289cf32318ce55d95/Set8_Abstract_Algebra/challenge_57/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
