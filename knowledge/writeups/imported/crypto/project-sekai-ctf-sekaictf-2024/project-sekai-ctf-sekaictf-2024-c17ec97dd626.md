# Crypto / √163

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-229F14A7418D3312`
> Repository: project-sekai-ctf/sekaictf-2024
> Original path: crypto/sqrt163/solution/writeup_sqrt163.ipynb
> Source: https://github.com/project-sekai-ctf/sekaictf-2024/blob/e7c9183860a846dd2c4e0d1fd5d5a1fe468e1244/crypto/sqrt163/solution/writeup_sqrt163.ipynb
> License: GPL
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Sekaictf 2024
**Difficulty:** 

## Description

Public sekaictf 2024 write-up for Crypto / √163.

## Concept

Public sekaictf 2024 write-up for Crypto / √163.

## Objective

Reproduce the documented solution for Crypto / √163 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

sage

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** ells = [*primes(3, 128), 163]
p = 4 * prod(ells) - 1

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** %time pari.quadclassunit(-4*p)

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** order = 102019419125180345266808265

q3 = pari.Qfb(3, 2, (p + 1) // 3)
assert q3^order == q3^0

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** next(i for i in divisors(order) if q3^i == q3^0)

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** from tqdm import tqdm

dlogs = []
for ell in tqdm(ells[1:]):
    qfb = pari.Qfb(ell, 2, (p + 1) // ell)
    dlog = discrete_log(qfb, q3, order, operation=None, identity=q3^0, inverse=lambda x:x^-1, op=lambda a,b:a*b)
    dlogs.append(dlog)
print(f'{dlogs = }')

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** M = matrix(32)
M[0, 0] = order
M[1:-1, 1:-1] = identity_matrix(30)
M[1:-1, 0] = -vector(dlogs)
M[-1, -2] = mod(1/2, order)
M[-1, -1] = 2^1024 # Kannan embedding with large weight

# .change_ring(ZZ).LLL()
print(M.LLL()[-1][:-1])

## Source

- Repository: `project-sekai-ctf/sekaictf-2024`
- Path: `crypto/sqrt163/solution/writeup_sqrt163.ipynb`
- Commit: `e7c9183860a846dd2c4e0d1fd5d5a1fe468e1244`
- URL: https://github.com/project-sekai-ctf/sekaictf-2024/blob/e7c9183860a846dd2c4e0d1fd5d5a1fe468e1244/crypto/sqrt163/solution/writeup_sqrt163.ipynb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
