# john pollard

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1007BD1A179F0107`
> Repository: Dvd848/CTFs
> Original path: 2019_picoCTF/john_pollard.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_picoCTF/john_pollard.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** picoCTF
**Difficulty:** 

## Description

Sometimes RSA certificates are breakable Hints: The flag is in the format <REDACTED_FLAG>

## Concept

Sometimes RSA certificates are breakable Hints: The flag is in the format <REDACTED_FLAG>

## Objective

Reproduce the documented solution for john pollard and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)

## Tools

openssl

## Phases

### exploitation: Solution:

Let's extract the public key from the attached certificate: The modulus is really small, we can probably factor it. We can use the FactorDB API: Or YAFU: The flag: <REDACTED_FLAG>.

```bash
root@kali:/media/sf_CTFs/pico/john_pollard# openssl x509 -pubkey -noout -in cert.pem > key.pub
root@kali:/media/sf_CTFs/pico/john_pollard# openssl rsa -pubin -in key.pub -text
RSA Public-Key: (53 bit)
Modulus: 4966306421059967 (0x11a4d45212b17f)
Exponent: 65537 (0x10001)
writing RSA key
-----BEGIN PUBLIC KEY-----
MCIwDQYJKoZIhvcNAQEBBQADEQAwDgIHEaTUUhKxfwIDAQAB
-----END PUBLIC KEY-----
```

**Expected:** {
    "id":       "4966306421059967",
    "status":   "FF",
    "factors":[
        ["67867967", 1],
        ["73176001",1]
    ]
}

### exploitation: Solution: (command 2)

Let's extract the public key from the attached certificate: The modulus is really small, we can probably factor it. We can use the FactorDB API: Or YAFU: The flag: <REDACTED_FLAG>.

```bash
root@kali:/media/sf_CTFs/pico/john_pollard# yafu "factor(4966306421059967)"

fac: factoring 4966306421059967
fac: using pretesting plan: normal
fac: no tune info: using qs/gnfs crossover of 95 digits
div: primes less than 10000
fmt: 1000000 iterations
Total factoring time = 0.0189 seconds

***factors found***

P8 = 73176001
P8 = 67867967

ans = 1
```

**Expected:** {
    "id":       "4966306421059967",
    "status":   "FF",
    "factors":[
        ["67867967", 1],
        ["73176001",1]
    ]
}

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_picoCTF/john_pollard.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_picoCTF/john_pollard.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
