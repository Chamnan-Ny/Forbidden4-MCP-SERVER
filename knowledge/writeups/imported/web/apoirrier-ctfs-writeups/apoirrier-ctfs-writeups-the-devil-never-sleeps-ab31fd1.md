# The Devil Never Sleeps

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6363CAF1C88EF868`
> Repository: apoirrier/CTFs-writeups
> Original path: TMUCTF2021/Web/TheDevilNeverSleeps.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TMUCTF2021/Web/TheDevilNeverSleeps.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** TMUCTF 2021
**Difficulty:** 

## Description

If we go to the website, we are greeted with the following: To get sleeping pills, navigate to /sleepingpill. To get the flag, navigate to /flag. Going to /sleepingpill gives us a pill key (a public key) and a sleeping pill (a JWT token): By going to /flag we see that there is a missing Pill Header, so we add a Pill header with our token using Postman. Another error message tells us we need to prepend Bearer, so let's do that. Of course we don't get the flag back.

## Concept

Reproduce the documented solution for The Devil Never Sleeps and recover the flag.

## Objective

Reproduce the documented solution for The Devil Never Sleeps and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, pycryptodome

## Phases

### exploitation: Solution

We need to understand what the token does. Let's decode it with jwt.io. We learn the verification algorithm is RS256 and the payload is the following: We need to modify this payload. First we want to crack the RSA key. To that end, I open the RSA key given: Then I give the modulus to factordb and I get the factorization immediately. Thus I can construct the private key: Then I use jwttool to modify my JWT: I leave the algorithm part as it is, change sleep to true, update earliest timestamp to cu

```python
{
  "fresh": false,
  "iat": 1631547392,
  "jti": "b4259535-382a-4f8b-8f16-a8693625082e",
  "type": "access",
  "sub": "devil",
  "nbf": 1631547392,
  "exp": 1631548292,
  "sleep": "false",
  "danger": "true"
}
```

**Expected:** returned token on Postman.

### exploitation: Solution (command 2)

We need to understand what the token does. Let's decode it with jwt.io. We learn the verification algorithm is RS256 and the payload is the following: We need to modify this payload. First we want to crack the RSA key. To that end, I open the RSA key given: Then I give the modulus to factordb and I get the factorization immediately. Thus I can construct the private key: Then I use jwttool to modify my JWT: I leave the algorithm part as it is, change sleep to true, update earliest timestamp to cu

```python
from Crypto.PublicKey import RSA

f = open('pill_key.pub','r')
key = RSA.import_key(f.read())
print(key.n)
print(key.e)
```

**Expected:** returned token on Postman.

### exploitation: Solution (command 3)

We need to understand what the token does. Let's decode it with jwt.io. We learn the verification algorithm is RS256 and the payload is the following: We need to modify this payload. First we want to crack the RSA key. To that end, I open the RSA key given: Then I give the modulus to factordb and I get the factorization immediately. Thus I can construct the private key: Then I use jwttool to modify my JWT: I leave the algorithm part as it is, change sleep to true, update earliest timestamp to cu

```python
from Crypto.PublicKey import RSA
from Crypto.Util.number import *

f = open('pill_key.pub','r')
key = RSA.import_key(f.read())

p = 6864797660130609714981900799081393217269435300143305409394463459185543183397656052122559640661454554977296311391480858037121987999716643812574028291115057151
q = 531137992816767098689588206552468627329593117727031923199444138200403559860852242739162502265229285668889329486246501015346579337652707239409519978766587351943831270835393219031728127

phi = (p-1)*(q-1)
d = inverse(key.e, phi)

priv_key = RSA.construct((key.n, key.e, d))
with open('pill_key.priv', 'wb') as g:
    g.write(priv_key.export_key())
```

**Expected:** returned token on Postman.

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `TMUCTF2021/Web/TheDevilNeverSleeps.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TMUCTF2021/Web/TheDevilNeverSleeps.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
