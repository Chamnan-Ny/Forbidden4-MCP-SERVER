# solve neobeo

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4F0AA5C4ADA45896`
> Repository: project-sekai-ctf/sekaictf-2024
> Original path: crypto/master-spark/solution/solve_neobeo.py
> Source: https://github.com/project-sekai-ctf/sekaictf-2024/blob/e7c9183860a846dd2c4e0d1fd5d5a1fe468e1244/crypto/master-spark/solution/solve_neobeo.py
> License: GPL
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Sekaictf 2024
**Difficulty:** 

## Description

io = process(['sage', 'challenge.sage'])

## Concept

io = process(['sage', 'challenge.sage'])

## Objective

Use the documented solve neobeo script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve neobeo
- crypto

## Tools

pwntools, sage

## Phases

### analysis: Review the documented script

io = process(['sage', 'challenge.sage'])

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve neobeo

Run the documented solve neobeo script with challenge-specific values.

```python
from sage.all import *
from pwn import *
from tqdm import tqdm

ps = [10424184328164303749975368099, 15965198267244792396666133003, 20682075839508686386414509803, 24163276117715523594103520923, 35037799134674725872693340027, 45395771814531405813321488107]

# io = process(['sage', 'challenge.sage'])
io = remote("master-spark.chals.sekai.team", 1337, ssl=True)
print(io.recvline().strip().decode())
io.sendlineafter(b"solution: ", input().strip().encode())

io.sendlines([str(p).encode() for p in ps])
dlogs = []
orders = []

def get_point():
    x, y = eval(io.readline())
    return EllipticCurve([0, (y**2-x**3-x)/x**2, 0, 1, 0])(x, y)

for p in tqdm(ps):
    F,j = GF(p**2, 'j', [1,0,1]).objgen()
    io.readuntil(b'>')
    P, Q = get_point(), get_point()
    orders.append(P.order())
    dlogs.append(P.discrete_log(Q))
    
for ds in cartesian_product([[d,-d] for d in dlogs]):
    try:
        c = crt(list(ds), orders)
        if c.nbits() <= 256:
            break
    except:
        pass
    
io.sendline(str(c).encode())
print(io.readall())
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `project-sekai-ctf/sekaictf-2024`
- Path: `crypto/master-spark/solution/solve_neobeo.py`
- Commit: `e7c9183860a846dd2c4e0d1fd5d5a1fe468e1244`
- URL: https://github.com/project-sekai-ctf/sekaictf-2024/blob/e7c9183860a846dd2c4e0d1fd5d5a1fe468e1244/crypto/master-spark/solution/solve_neobeo.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
