# EVEN RSA CAN BE BROKEN??? picoCTF 2025 Solution - picoctf 2025 even rsa can be broken

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-425A1E7075869497`
> Repository: url/picoctfsolutions-com-1c961c34d7
> Original path: https://picoctfsolutions.com/picoctf-2025-even-rsa-can-be-broken
> Source: https://picoctfsolutions.com/picoctf-2025-even-rsa-can-be-broken
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF Skills
**Difficulty:** 

## Description

The service prints the RSA modulus N, public exponent e, and the encrypted flag. Because N is even (one prime is 2), phi(N) collapses to q − 1, letting us recover the private key instantly.

## Concept

The service prints the RSA modulus N, public exponent e, and the encrypted flag. Because N is even (one prime is 2), phi(N) collapses to q − 1, letting us recover the private key instantly.

## Objective

Apply the documented picoctf 2025 even rsa can be broken technique when a challenge shows the same pattern.

## Prerequisites

- RSA CalculatorDecrypt RSA ciphertexts, factor n from the sum of primes, or generate key parameters. Handles arbitrarily large BigInt values.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- The service prints the RSA modulus N, public exponent e, and the encrypted flag. Because N is even (one prime is 2), phi(N) collapses to q − 1, letting us recover the private key i
- picoctf 2025 even rsa can be broken

## Tools

netcat, python, pycryptodome

## Phases

### analysis: Recognize picoctf 2025 even rsa can be broken

The service prints the RSA modulus N, public exponent e, and the encrypted flag. Because N is even (one prime is 2), phi(N) collapses to q − 1, letting us recover the private key instantly.

### exploitation: picoctf 2025 even rsa can be broken

Apply the documented picoctf 2025 even rsa can be broken technique with challenge-specific parameters and inspect the result.

```bash
nc
 verbal-sleep.picoctf.net
```

### analysis: picoctf 2025 even rsa can be broken (implementation 2)

Apply the documented picoctf 2025 even rsa can be broken technique with challenge-specific parameters and inspect the result.

```python
python3 
-
 <<
'PY'

from
 Crypto.Util.number 
import
 long_to_bytes

N 
=
 17537614138261784213928370696328752813986709042120259741743863531969271925248508130709263987579968737098825108090143054462035829031497144145084077726439478

e 
=
 65537

c 
=
 500999009267678624516047659709252359357617573394764885215777300193779755469169055470413103372380540804173690532104688560933359092326890889141499089827957

q 
=
 N 
//
 2

phi 
=
 q 
-
 1

d 
=
 pow
(e, 
-
1
, phi)

m 
=
 pow
(c, d, N)

print
(long_to_bytes(m).decode())

PY
```

## Source

- Repository: `url/picoctfsolutions-com-1c961c34d7`
- Path: `https://picoctfsolutions.com/picoctf-2025-even-rsa-can-be-broken`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2025-even-rsa-can-be-broken

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
