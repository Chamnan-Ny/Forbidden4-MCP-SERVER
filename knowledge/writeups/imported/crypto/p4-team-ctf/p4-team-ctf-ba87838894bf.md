# last crypto 50

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A942EEC841D34A66`
> Repository: p4-team/ctf
> Original path: 2015-12-05-seccon/last_crypto_50/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-12-05-seccon/last_crypto_50/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** 2015 12 05 Seccon
**Difficulty:** 

## Description

Last Challenge (Thank you for playing) (Misc/Crypto, 50p) PL ENG Dostajemy do rozwiązania prost szyfr podstawieniowy. Na podsatwie pierwszej pary plaintext-ciphertext generujemy mapę podstawień a następnie dekodujemy flagę: <REDACTED_FLAG>

## Concept

Last Challenge (Thank you for playing) (Misc/Crypto, 50p) PL ENG Dostajemy do rozwiązania prost szyfr podstawieniowy. Na podsatwie pierwszej pary plaintext-ciphertext generujemy mapę podstawień a następnie dekodujemy flagę: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for last crypto 50 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ENG version

## Tools

python

## Phases

### analysis: ENG version

We get a very simple substitution cipher to solve. Using the first plaintext-ciphertext pair we genrate a substitution map and the we decode the flag: <REDACTED_FLAG>

```python
data1 = "PXFR}QIVTMSZCNDKUWAGJB{LHYEO"
res1 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ{}"
sub = dict(zip(data1, res1))
print("".join([sub[letter] for letter in "A}FFDNEA}}HDJN}LGH}PWO"]))
```

## Source

- Repository: `p4-team/ctf`
- Path: `2015-12-05-seccon/last_crypto_50/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-12-05-seccon/last_crypto_50/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
