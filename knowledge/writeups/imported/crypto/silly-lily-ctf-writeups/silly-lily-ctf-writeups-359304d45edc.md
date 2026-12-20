# RSA

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1BCCEABED8863933`
> Repository: silly-lily/CTF-Writeups
> Original path: 2025_UTCTF/Crypto/RSA/README.md
> Source: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2025_UTCTF/Crypto/RSA/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2025 UTCTF
**Difficulty:** 

## Description

Idk why people make e so large for rsa... it's so much easier to just use 3. Why use big number when small number do trick? Challenge Files: rsa.txt

## Concept

Reproduce the documented solution for RSA and recover the flag.

## Objective

Reproduce the documented solution for RSA and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Unpadded RSA Encryption Attack
- Unpadded RSA Encryption Attack (command 2)
- Unpadded RSA Encryption Attack (command 3)
- Flag

## Tools

python

## Phases

### exploitation: Unpadded RSA Encryption Attack

In an RSA Cryptosystem, the encryption formula is: If the special condition $m^{e} < n$ is satisfied, we have: And it follows that:

Documented artifact:
c \equiv m^{e} \pmod{n}

### exploitation: Unpadded RSA Encryption Attack (command 2)

In an RSA Cryptosystem, the encryption formula is: If the special condition $m^{e} < n$ is satisfied, we have: And it follows that:

Documented artifact:
c = m^{e}

### exploitation: Unpadded RSA Encryption Attack (command 3)

In an RSA Cryptosystem, the encryption formula is: If the special condition $m^{e} < n$ is satisfied, we have: And it follows that:

Documented artifact:
m = c^{\frac{1}{e}}

### flag_recovery: Flag

<REDACTED_FLAG> Since the special condition $m^{3} < c$ is satisfied, we compute $m = c^{\frac{1}{3}}$ to get the flag:

```python
# soln.py
m = nth_root(c,3)
m = m.to_bytes((m.bit_length() + 7) // 8, byteorder='big').decode('utf-8')
print(m)
```

## Source

- Repository: `silly-lily/CTF-Writeups`
- Path: `2025_UTCTF/Crypto/RSA/README.md`
- Commit: `052e8f003ca8db06134b81e7b776fc086280b930`
- URL: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2025_UTCTF/Crypto/RSA/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
