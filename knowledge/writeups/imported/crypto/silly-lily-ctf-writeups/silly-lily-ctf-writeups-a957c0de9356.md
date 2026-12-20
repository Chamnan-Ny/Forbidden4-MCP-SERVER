# server.py main()

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9A864E1A520E1841`
> Repository: silly-lily/CTF-Writeups
> Original path: 2023_Cyber_Apocalypse/crypto/SmallStEps/README.md
> Source: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2023_Cyber_Apocalypse/crypto/SmallStEps/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2023 Cyber Apocalypse
**Difficulty:** 

## Description

As you continue your journey, you must learn about the encryption method the aliens used to secure their communication from eavesdroppers. The engineering team has designed a challenge that emulates the exact parameters of the aliens’ encryption system, complete with instructions and a code snippet to connect to a mock alien server. Your task is to break it. Challenge Files: README.md, server.py, solver.py

## Concept

Reproduce the documented solution for server.py main() and recover the flag.

## Objective

Reproduce the documented solution for server.py main() and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Documented command 1

## Tools

netcat, python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
# server.py main()
class RSA:

    def __init__(self):
        self.q = getPrime(256)
        self.p = getPrime(256)
        self.n = self.q * self.p
        self.e = 3

    def encrypt(self, plaintext):
        plaintext = bytes_to_long(plaintext)
        return pow(plaintext, self.e, self.n)
```

## Source

- Repository: `silly-lily/CTF-Writeups`
- Path: `2023_Cyber_Apocalypse/crypto/SmallStEps/README.md`
- Commit: `052e8f003ca8db06134b81e7b776fc086280b930`
- URL: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2023_Cyber_Apocalypse/crypto/SmallStEps/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
