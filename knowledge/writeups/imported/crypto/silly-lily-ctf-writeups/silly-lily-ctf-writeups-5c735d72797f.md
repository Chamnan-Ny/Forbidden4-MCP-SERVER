# BinaryBasis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0D234A4104B8D2B7`
> Repository: silly-lily/CTF-Writeups
> Original path: 2024_HackTheBooCTF/crypto/BinaryBasis/README.md
> Source: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2024_HackTheBooCTF/crypto/BinaryBasis/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2024 HackTheBooCTF
**Difficulty:** 

## Description

In the depths of an old tomb, a cryptic puzzle guarded a powerful relic. Many had attempted to break its code, but none had succeeded. This time, a daring cryptographer discovered a faint inscription on the wall—a clue, seemingly meaningless, about pairs and shadows of two. As they delved into the cipher, the hint began to make sense, guiding their steps through the labyrinth of numbers. But as the final secret unraveled, the crypt echoed with a low whisper: "Some things are better left in darkness." The relic was revealed, but the curse had only just begun. Challenge Files: source.py, output.txt

## Concept

Reproduce the documented solution for BinaryBasis and recover the flag.

## Objective

Reproduce the documented solution for BinaryBasis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/4 snippets parsed; none executed.

## Indicators

- Recovering the Primes
- Recovering the Primes (command 2)
- Factoring n
- Decryption

## Tools

python

## Phases

### exploitation: Recovering the Primes

Looking at the challenge files, we see $n$ is the product of 16 primes $p_{0},..,p_{15}$, $e$ is the encryption key, and $c$ is the encrypted flag: We can make the equations: $ n = p_{0}...p_{15}\\ e = 0x10001\\ c = m^e \pmod{n}\\ $ Additionally, we see that the $treat$ variable is a calculation using the primes: We can make an equation for $treat$ which is the sum of primes each with increasing coefficient powers of $2$: $ treat = \sum_{i=0}^{15}2^{4919-158*(2*i+1)}p_{i} treat = \sum_{i=0}^{15}

```python
# source.py
FLAG = open('flag.txt', 'rb').read()

primes = [getPrime(128) for _ in range(16)]

n = prod(primes)
e = 0x10001
m = bytes_to_long(FLAG)
c = pow(m, e, n)
```

**Expected:** we see $n$ is the product of 16 primes $p_{0},.

### exploitation: Recovering the Primes (command 2)

Looking at the challenge files, we see $n$ is the product of 16 primes $p_{0},..,p_{15}$, $e$ is the encryption key, and $c$ is the encrypted flag: We can make the equations: $ n = p_{0}...p_{15}\\ e = 0x10001\\ c = m^e \pmod{n}\\ $ Additionally, we see that the $treat$ variable is a calculation using the primes: We can make an equation for $treat$ which is the sum of primes each with increasing coefficient powers of $2$: $ treat = \sum_{i=0}^{15}2^{4919-158*(2*i+1)}p_{i} treat = \sum_{i=0}^{15}

```python
# source.py
treat = sum([primes[i]*2**(4919-158*(2*i+1)) for i in range(16)])
```

**Expected:** we see $n$ is the product of 16 primes $p_{0},.

### analysis: Factoring n

Using Python, we can recover $p_{14}$ the same way we recovered $p_{15}$. We repeat this process until we have recovered all the primes:

```python
# soln.py
acc = 0
primes = []
for i in range(15,-1,-1):
    
    power = 0x1337-158*(2*i+1)
    adjusted_power = power-acc
    adjusted_multiple = int(2**adjusted_power)
  
    treat = treat//adjusted_multiple
    acc+=adjusted_power
    
    next_power = 0x1337-158*(2*(i-1)+1)
    adjusted_next_power = next_power-acc
    adjusted_next_multiple = int(2**adjusted_next_power)

    prime = treat%adjusted_next_multiple
    treat-=prime
    primes.append(prime)
```

### exploitation: Decryption

Using Python, we can find the inverse of $e$ and then decrypt:

```python
# soln.py
phi = prod([prime-1 for prime in primes])
d = inverse(e,phi)
m = pow(c,d,n)
m = long_to_bytes(m).decode()
```

## Source

- Repository: `silly-lily/CTF-Writeups`
- Path: `2024_HackTheBooCTF/crypto/BinaryBasis/README.md`
- Commit: `052e8f003ca8db06134b81e7b776fc086280b930`
- URL: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2024_HackTheBooCTF/crypto/BinaryBasis/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
