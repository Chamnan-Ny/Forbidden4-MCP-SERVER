# Bad Computations (Crypto, 800p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DCAD22CFE34C308D`
> Repository: p4-team/ctf
> Original path: 2017-10-06-klctf/bad_computations/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-10-06-klctf/bad_computations/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2017 10 06 Klctf
**Difficulty:** 

## Description

Public 2017 10 06 klctf write-up for Bad Computations (Crypto, 800p).

## Concept

Public 2017 10 06 klctf write-up for Bad Computations (Crypto, 800p).

## Objective

Reproduce the documented solution for Bad Computations (Crypto, 800p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
flag_bytes = [ord(x) for x in flag]
paillier_encrypted_constant = paillier_encrypt(b, g, n, r)

for i in range(len(flag_bytes)):
	flag_bytes[i] = (paillier_encrypt(flag_bytes[i], g, n, r) * paillier_encrypted_constant) % (n * n)
	flag_bytes[i] = paillier_decrypt(flag_bytes[i], [p, q], g)

flag_bytes = b64encode(bytearray(flag_bytes))
print(str(flag_bytes)[2:-1])
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
print("".join([chr(ord(c) - 22) for c in 'hnd/goJ/e4h1foWDhYOFiIZ+f3l1e4R5iI+Gin+FhA=='.decode("base64")]))
```

## Source

- Repository: `p4-team/ctf`
- Path: `2017-10-06-klctf/bad_computations/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-10-06-klctf/bad_computations/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
