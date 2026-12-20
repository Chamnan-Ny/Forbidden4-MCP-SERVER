# Baby RSA (crypto)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B63FCA96ECA80239`
> Repository: p4-team/ctf
> Original path: 2017-09-02-tokyo/crypto_rsa/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-09-02-tokyo/crypto_rsa/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2017 09 02 Tokyo
**Difficulty:** 

## Description

PL In the task we get encrypted flag, public key and encryption source code written in Ruby. All math code is sound and the main part is just: So it's a classic RSA encryption, just as indicated in the task name. The flag is fully padded with random bytes, the primes are large and of similar order, most likely not factorizable directly. Once we validated the math code and decided that it's ok and it doesn't help us that it uses Fermat primarity test (so p or q could be composite Carmichael numbers), the only vulnerability could be in key generation. The N is generated as: It's not a normal thing to derive q from p, so it might indicate some problem with this setup. If we had there q = 19*p i

## Concept

PL In the task we get encrypted flag, public key and encryption source code written in Ruby. All math code is sound and the main part is just: So it's a classic RSA encryption, just as indicated in the task name. The flag is fully padded with random bytes, the primes are large and of similar order, most likely not factorizable directly. Once we validated the math code and decided that it's ok and it doesn't help us that it uses Fermat primarity test (so p or q could be composite Carmichael numbers), the only vulnerability could be in key generation. The N is generated as: It's not a normal thing to derive q from p, so it might indicate some problem with this setup. If we had there q = 19*p i

## Objective

Reproduce the documented solution for Baby RSA (crypto) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ENG
- ENG (command 2)
- ENG (command 3)

## Tools

python, file, gmpy2, sage

## Phases

### analysis: ENG

PL In the task we get encrypted flag, public key and encryption source code written in Ruby. All math code is sound and the main part is just: So it's a classic RSA encryption, just as indicated in the task name. The flag is fully padded with random bytes, the primes are large and of similar order, most likely not factorizable directly. Once we validated the math code and decided that it's ok and it doesn't help us that it uses Fermat primarity test (so p or q could be composite Carmichael numbe

```ruby
p = rand(2**1024)
q = 19 * p + rand(2**512)

p = next_prime(p)
q = next_prime(q)

e = 65537
d = mod_inverse(e, (p - 1) * (q - 1))

n = (p.to_i * q.to_i)

flag = File.binread('flag').unpack1("H*").to_i(16) * 256
while flag * 256 + 255 < n
  flag = flag * 256 + rand(256)
end

enc = mod_pow(flag, e, n)
dec = mod_pow(enc, d, n)
fail unless dec == flag
File.write('pubkey', [n, e].to_json)
File.write('flag.enc', enc)
File.write('privkey', [n, d].to_json)
```

**Expected:** gives us an interesting property - since high bits are preserved, from high bits point of view we actually have the case N = p*19*p! We can do p_approx = gmpy2.

### analysis: ENG (command 2)

PL In the task we get encrypted flag, public key and encryption source code written in Ruby. All math code is sound and the main part is just: So it's a classic RSA encryption, just as indicated in the task name. The flag is fully padded with random bytes, the primes are large and of similar order, most likely not factorizable directly. Once we validated the math code and decided that it's ok and it doesn't help us that it uses Fermat primarity test (so p or q could be composite Carmichael numbe

```python
p = rand(2**1024)
q = 19 * p + rand(2**512)
p = next_prime(p)
q = next_prime(q)
n = (p.to_i * q.to_i)
```

**Expected:** gives us an interesting property - since high bits are preserved, from high bits point of view we actually have the case N = p*19*p! We can do p_approx = gmpy2.

### analysis: ENG (command 3)

PL In the task we get encrypted flag, public key and encryption source code written in Ruby. All math code is sound and the main part is just: So it's a classic RSA encryption, just as indicated in the task name. The flag is fully padded with random bytes, the primes are large and of similar order, most likely not factorizable directly. Once we validated the math code and decided that it's ok and it doesn't help us that it uses Fermat primarity test (so p or q could be composite Carmichael numbe

```python
p_approx = isqrt(N/19)
q_approx = 19*p_approx + 2**512

F. = PolynomialRing(Zmod(N), implementation='NTL')
f = x - q_approx
d = f.small_roots(X=2**hidden, beta=0.5)
```

**Expected:** gives us an interesting property - since high bits are preserved, from high bits point of view we actually have the case N = p*19*p! We can do p_approx = gmpy2.

## Source

- Repository: `p4-team/ctf`
- Path: `2017-09-02-tokyo/crypto_rsa/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-09-02-tokyo/crypto_rsa/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
