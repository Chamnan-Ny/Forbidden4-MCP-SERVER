# Crypto / Squares vs. Cubes

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B8935EA3EDAF174C`
> Repository: project-sekai-ctf/sekaictf-2024
> Original path: crypto/squares-vs-cubes/solution/writeup_squares_vs_cubes.ipynb
> Source: https://github.com/project-sekai-ctf/sekaictf-2024/blob/e7c9183860a846dd2c4e0d1fd5d5a1fe468e1244/crypto/squares-vs-cubes/solution/writeup_squares_vs_cubes.ipynb
> License: GPL
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Sekaictf 2024
**Difficulty:** 

## Description

Public sekaictf 2024 write-up for Crypto / Squares vs. Cubes.

## Concept

Public sekaictf 2024 write-up for Crypto / Squares vs. Cubes.

## Objective

Reproduce the documented solution for Crypto / Squares vs. Cubes and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** from Crypto.Util.number import *

N = 971595721854019828628615615017444441126972049861721919804650748956780330711738883850893578496682360269992967877297127697576058755312276200741875803573585991285233284914491706368343846715439256237081908869230865886958788762329285313718959672196276247129196169037451863998490464128507918694684507097909017184901228089232855846158466183201817999895969739099922731532019488375643507692950137182165343058081768739955140783288068932955389241444220341756630754111528329
x0 = 876109414445200693942780122447130198715617327245210003691718863445602069564038517389140064990864490313532871436265756866577297330290644620759373445897899109765043898283242788124662572864645397818592934943785928195400967184172895983230251337985109919606230175001954620146468979251636282771470284029057994940471937771655239423755477099852763589929784346263099076428682549669842607587918541106052870503282533914729197176554161582155483992266361658934610957703589148
x1 = 7123211064539758545126524915475254664872710194912733005325770535377248505542052920482733614018341983617302352349568139110906309099667389406139005633862863209471009050416257144555580329483476253098085637807972626127463019732776

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** def polypow(base, exp, mod):
    return (mod.parent().quo(mod)(base) ** exp).lift()

𝜁 = polygen(Zmod(N))
p = gcd(N, ZZ((polypow(𝜁**3 - m1, N, 𝜁**2 - m0) + x0 - x1).monic()[0]**2 - m0))
print(f'{p = }')

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** qrf = ZZ(-(polypow(𝜁**3 + p**3 - m1, N, 𝜁**2 + p**2 - m0) + x0 - x1).monic()[0])
print(f'{qrf = }')

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** qr = N//p
q_approx = bytes_to_long(b'<REDACTED_FLAG>' + bytes(122)) * qr // qrf
print(f'{q_approx = }')

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** y = Zmod(qr)['y'].gen()
q = ZZ((y*(y-qrf))(y=y+q_approx).small_roots(X = 2**464, epsilon=0.08)[0]) + q_approx
print(f'{q = }')

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** print(long_to_bytes(qrf * q // qr))

## Source

- Repository: `project-sekai-ctf/sekaictf-2024`
- Path: `crypto/squares-vs-cubes/solution/writeup_squares_vs_cubes.ipynb`
- Commit: `e7c9183860a846dd2c4e0d1fd5d5a1fe468e1244`
- URL: https://github.com/project-sekai-ctf/sekaictf-2024/blob/e7c9183860a846dd2c4e0d1fd5d5a1fe468e1244/crypto/squares-vs-cubes/solution/writeup_squares_vs_cubes.ipynb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
