# ezdlp

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7B52B7133C1520D9`
> Repository: perfectblue/ctf-writeups
> Original path: 2022/n1ctf-2022/ezdlp/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/n1ctf-2022/ezdlp/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2022
**Difficulty:** 

## Description

Public 2022 write-up for ezdlp.

## Concept

Reproduce the documented solution for ezdlp and recover the flag.

## Objective

Reproduce the documented solution for ezdlp and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

gmpy2, pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```py
from output import messages, enc
from tqdm import tqdm
import random
from gmpy2 import *
from multiprocessing import Pool

a = 2 ** 2
n = mpz(131158523227880830085100826212925738665356578827561846263073537503153187073136528966506785633847097997799377037969243883439723340886038624250936927221630287086602285835045356221763554989140952262353930420392663280482277832613695689454662506372252641564106136178637816827646124189347219273164844809807934422046441)

for p in tqdm(range(2 ** 24 + 1, 2 ** 25, 2)):
    if not is_prime(p):
        continue
    a = pow(a, mpz(p), n)

def func(x):
    if not is_prime(x):
        return
    wow = pow(a, x, n)
    res = gcd(wow - 1, n)
    if res != 1 and res != n:
        print(res)
        return res
    return

with Pool() as p:
    r = tqdm(p.imap(func, p.map(func, range(2 ** 31 + 1, 2 ** 32, 2))), total=2 ** 30)
    print("Done")
    print(list(r))
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```py
from output import messages, enc
from Crypto.Util.number import *

flag_enc = enc[-1]
n = 131158523227880830085100826212925738665356578827561846263073537503153187073136528966506785633847097997799377037969243883439723340886038624250936927221630287086602285835045356221763554989140952262353930420392663280482277832613695689454662506372252641564106136178637816827646124189347219273164844809807934422046441
q = 12980311456459934558628309999285260982188754011593109633858685687007370476504059552729490523256867881534711749584157463076269599380216374688443704196597025947
res = GF(q)(flag_enc).log(GF(q)(0x10001))

print(res)
print(long_to_bytes(res2))
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2022/n1ctf-2022/ezdlp/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/n1ctf-2022/ezdlp/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
