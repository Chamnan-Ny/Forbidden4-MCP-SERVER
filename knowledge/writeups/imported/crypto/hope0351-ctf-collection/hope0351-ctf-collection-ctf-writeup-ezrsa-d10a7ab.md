# CTF Writeup - ezRSA

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-76C5F3C7E03AC8E6`
> Repository: Hope0351/CTF-collection
> Original path: 03-crypto/writeups/medium/ctf-writeup-ezrsa-ramadan-ctf-2026-f697fe98a224.md
> Source: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/03-crypto/writeups/medium/ctf-writeup-ezrsa-ramadan-ctf-2026-f697fe98a224.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Once n is factored into p and q, RSA decryption is standard:

## Concept

Reproduce the documented solution for CTF Writeup - ezRSA and recover the flag.

## Objective

Reproduce the documented solution for CTF Writeup - ezRSA and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution
- Solver (SageMath)
- Solver (SageMath) (command 2)
- Or use RsaCtfTool (recommended parallel approach)

## Tools

python, pycryptodome, sage

## Phases

### exploitation: Solution

Once n is factored into p and q, RSA decryption is standard:

Documented artifact:
φ(n) = (p - 1)(q - 1)
d = e⁻¹ mod φ(n)
m = cᵈ mod n
flag = bytes(m)

### exploitation: Solver (SageMath)

Perform the documented Solver (SageMath) step.

```text
#!/usr/bin/env sage
from sage.all import *
from Crypto.Util.number import long_to_bytes
import requests, sys
```

### exploitation: Solver (SageMath) (command 2)

Perform the documented Solver (SageMath) step.

Documented artifact:
n = 12139060964644731299616588431144357295893267399513044368168674423463865922105679298581275775928030934980825037505343533330532571920073270930494856617633446603701570111731333521968321149524054928051226723496783699003262124686452853097178492606004846446132558563235032863230996887915790170744047365490053682585227928502155463679243464129824500488865322057558073443748579179673923873951539414050323136771458433363878212559520936505989861408021168584818265882088807751868274225219033214124264482250739877294262244348169816175715334853867011387005662752280370313684398535181288043659304611812082202634455705893735722144691
e = 65537
c = 202706141651853947922736192250307361645558405217953111466429975197922287632440234392087474692326310583896161526988948072930538681228835394209683608818913804505666165135156170474039975532409809524535071720650943557934768052336625719514234638002201398413439320732831397255218960714183867146420771334078045519808773462726157122494891605334449554132527942271089925960625467285166217943917253479251965472304921419701387885912852462807896292042909701077371921928122734070392817660106141839044918354357546808573764100286719168481803618290534765940061579623089327688447091

### analysis: Or use RsaCtfTool (recommended parallel approach)

Perform the documented Or use RsaCtfTool (recommended parallel approach) step.

```bash
python3 RsaCtfTool.py --n  --e  --uncipher  --attack all
```

## Source

- Repository: `Hope0351/CTF-collection`
- Path: `03-crypto/writeups/medium/ctf-writeup-ezrsa-ramadan-ctf-2026-f697fe98a224.md`
- Commit: `e11efb67c3cc20678541ccef948f8fdc52ea764d`
- URL: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/03-crypto/writeups/medium/ctf-writeup-ezrsa-ramadan-ctf-2026-f697fe98a224.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
