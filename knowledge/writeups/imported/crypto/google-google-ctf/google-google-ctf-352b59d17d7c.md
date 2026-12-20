# RE Challenge: Rusty School

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2A8EC750ECAB6ACC`
> Repository: google/google-ctf
> Original path: 2024/quals/rev-rustyschool/solution/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/quals/rev-rustyschool/solution/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2024
**Difficulty:** 

## Description

_My school asked me to create a new encryption algorithm. ...But I haven't done any crypto for years. My skills are a little bit rusty... Nevertheless, I managed to write this cool encryption tool. It works (well that's at least what I'm claiming) and it seems to be impossible to decrypt the ciphertext :evil. Or it's not???_

## Concept

_My school asked me to create a new encryption algorithm. ...But I haven't done any crypto for years. My skills are a little bit rusty... Nevertheless, I managed to write this cool encryption tool. It works (well that's at least what I'm claiming) and it seems to be impossible to decrypt the ciphertext :evil. Or it's not???_

## Objective

Reproduce the documented solution for RE Challenge: Rusty School and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Key Schedule
- Expected Solution

## Tools

python, file, sage

## Phases

### analysis: Key Schedule

At the beginning of each block encryption, a random, 12-byte key K_init is generated. The round functions F and G take as input two keys KS_A^1 and KS_B^1 which are derived from the original key K_init; this is a concept borrowed from Key Schedule in DES. At end of the round, a new set of keys KS_A^2 and KS_B^2 is derived from the current round keys. Once the Feistel Network (after 12 rounds) is complete, the final key KS_B^12 is appended at the output block. In order to decrypt a block, we need

**Expected:** x^16 + x^5 + x^3 + x + 1.

### exploitation: Expected Solution

The expected way to solve this challenge, is to first recover the encryption key from the KS_B^12. To do this you have to solve the aforementioned non-linear equation system in Galois Fields. The problem is that there may be more than one solution (or none). We do this in sage math: You have to repeat this process 12 times, for every round in the Feistel Network. Then, once you have the original key you can run the network forward to find all round keys. Since there can be more than one solution

```python
def gfcrack(coeff, rkey_ty):
  """Solves a non-linear equation system in GF(2^16) to recover the round keys.

  Given a set of 6 subkeys from round i, rustyschool computes the round keys KSi_A
  and KSi_B as follows:

      let k_a: Vec = (0..6).map(|i|
          gfmul(subkeys[i], subkeys[(i + 1) % 6]) ^ subkeys[(i + 4) % 6]
      ).collect();
      let k_b: Vec = (0..6).map(|i|
          gfmul(subkeys[(i + 2) % 6], subkeys[(i + 3) % 6]) ^ subkeys[(i + 5) % 6]
      ).collect();
  
  Since all operations are in GF(2^16) by irreducible polynomial x^16 + x^5 + x^3 + x + 1,
  to recover the subkeys from the round keys, we have to solve a nonlinear equation
  system (we have a similar system for KSi_B):

      sk0 * sk1 + sk4 = KSi_A_0
      sk1 * sk2 + sk5 = KSi_A_1
      sk2 * sk3 + sk0 = KSi_A_2
      sk3 * sk4 + sk1 = KSi_A_3
      sk4 * sk5 + sk2 = KSi_A_4
      sk5 * sk0 + sk3 = KSi_A_5

  Please note that it may be possible to have >1 one solutions (or no solutions at all).

  Args:
    coeff: The list of equation coefficients (i.e., the round key).
    rkey_ty: The round key type ('A' or 'B').

  Yields:
    A list with the 6 round keys (if there is a solution).
  """
  K. = GF(2)[]
  subkeys. = GF(2^16, name='x', modulus=y^16 + y^5 + y^3 + y + 1)
  R. = AffineSpace(6, subkeys)

  def gen_ideal(coeff):
    if rkey_ty == 'A':
      return ideal(
          sk0*sk1 + sk4 - coeff[0],
          sk1*sk2 + sk5 - coeff[1],
          sk2*sk3 + sk0 - coeff[2],
          sk3*sk4 + sk1 - coeff[3],
          sk4*sk5 + sk2 - coeff[4],
          sk5*sk0 + sk3 - coeff[5])
    elif rkey_ty == 'B':
      return ideal(
          sk2*sk3 + sk5 - coeff[0],
          sk3*sk4 + sk0 - coeff[1],
          sk4*sk5 + sk1 - coeff[2],
          sk5*sk0 + sk2 - coeff[3],
          sk0*sk1 + sk3 - coeff[4],
          sk1*sk2 + sk4 - coeff[5])
    else:
      raise Exception(f'Unknown rkey_ty: {rkey_ty}')
  
  # NOTE: fetch_int is deprecated. Use new from_integer.
  I = gen_ideal([subkeys.fetch_int(c) for c in coeff])
  S = R.subscheme(I)
  for P in S.rational_points():
    # # Substitute variables to ensure they're all zeros.
    # print(I.subs(sk0=P[0], sk1=P[1], sk2=P[2], sk3=P[3], sk4=P[4], sk5=P[5]))

    # NOTE: integer_representation is deprecated. Use new to_integer.
    yield [p.integer_representation() for p in P]
```

## Source

- Repository: `google/google-ctf`
- Path: `2024/quals/rev-rustyschool/solution/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/quals/rev-rustyschool/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
