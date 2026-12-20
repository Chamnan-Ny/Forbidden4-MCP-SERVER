# Double Trouble

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-37EB1FF5CC09B016`
> Repository: buetsec/Intra-CTF-2025
> Original path: crypto/Double Trouble/solv/README.md
> Source: https://github.com/buetsec/Intra-CTF-2025/blob/0281161ef26d339fd4eb90100d3d3f27362dc30e/crypto/Double%20Trouble/solv/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Intra CTF 2025
**Difficulty:** 

## Description

For any half $H \in \{\<REDACTED_FLAG>, \<REDACTED_FLAG>\}$ the server computes and prints: $$\<REDACTED_FLAG>_H = \<REDACTED_FLAG> \in H} \<REDACTED_FLAG>(\<REDACTED_FLAG>(\<REDACTED_FLAG> \cdot \<REDACTED_FLAG>))[1] \bmod p$$ where $\<REDACTED_FLAG> = \<REDACTED_FLAG>(\<REDACTED_FLAG> - \<REDACTED_FLAG>)$. Both Okamoto-Uchiyama (Toil) and ElGamal (Trouble) cryptosystems have homomorphic properties: Okamoto-Uchiyama is additively homomorphic: $\<REDACTED_FLAG>(c_1 \cdot c_2) \equiv m_1 + m_2 \pmod{p}$ ElGamal is multiplicatively homomorphic: $C_1 \cdot C_2 \equiv \<REDACTED_FLAG>(m_1 \cdot m_2)[1] \pmod{p}$ Using these properties, for every candidate $j \in \{0, \ldots, 4095\

## Concept

For any half $H \in \{\<REDACTED_FLAG>, \<REDACTED_FLAG>\}$ the server computes and prints: $$\<REDACTED_FLAG>_H = \<REDACTED_FLAG> \in H} \<REDACTED_FLAG>(\<REDACTED_FLAG>(\<REDACTED_FLAG> \cdot \<REDACTED_FLAG>))[1] \bmod p$$ where $\<REDACTED_FLAG> = \<REDACTED_FLAG>(\<REDACTED_FLAG> - \<REDACTED_FLAG>)$. Both Okamoto-Uchiyama (Toil) and ElGamal (Trouble) cryptosystems have homomorphic properties: Okamoto-Uchiyama is additively homomorphic: $\<REDACTED_FLAG>(c_1 \cdot c_2) \equiv m_1 + m_2 \pmod{p}$ ElGamal is multiplicatively homomorphic: $C_1 \cdot C_2 \equiv \<REDACTED_FLAG>(m_1 \cdot m_2)[1] \pmod{p}$ Using these properties, for every candidate $j \in \{0, \ldots, 4095\

## Objective

Reproduce the documented solution for Double Trouble and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
if __name__ == "__main__":
    for _ in range(5):
        charm(_)
    flag = open("flag.txt", "r").read()
    print(flag)
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
def charm(i):
    bits = 256
    toil = Toil(bits)
    trouble = Trouble(bits)
    n = toil.n
    g = toil.g
    print(f"Charm #{i+1}")
    print(f"{n = }")
    print(f"{g = }")
    print("7 ingredients to make the charm powerful")

    potion = []
    for _ in range(7):
        ingredients = list(map(int, input().strip().split()))

        if len(ingredients) != len(set(ingredients)):
            print("Shame cause it must be unique!")
            exit(1)
        if len(ingredients) & 1 != 0:
            print("Shame cause it must be even!")
            exit(1)

        potion.append(ingredients)

    secret_ingredient = getRandomRange(0, 4096)
    burn_and_bubble(secret_ingredient, potion, toil, trouble)
    guessing_ingredient = int(input("Time for the secret ingredient!\n"))

    if secret_ingredient == guessing_ingredient:
        print("Joy :D")
    else:
        print("Sorrow :(")
        exit(1)
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
def burn_and_bubble(secret_ingredient: int, potion: list, toil: Toil, trouble: Trouble):
    chant_of_toil = toil.encrypt(secret_ingredient - 0x1EE7C0DE)
    for ingredients in potion:
        burns = ingredients[: len(ingredients) // 2]
        bubbles = ingredients[len(ingredients) // 2 :]
        print(f"{bake_and_boil(chant_of_toil, burns, toil, trouble)}", end=" ")
        print(f"{bake_and_boil(chant_of_toil, bubbles, toil, trouble)}")
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
def bake_and_boil(chant_of_toil: int, chants: list, toil: Toil, trouble: Trouble):
    spell = 1
    for chant in chants:
        baked = toil.decrypt(chant * chant_of_toil)
        if baked is None:
            print("Shame cause your potion failed!")
            exit(1)
        spell *= trouble.encrypt(baked)[1]
        spell %= trouble.p
    return spell
```

## Source

- Repository: `buetsec/Intra-CTF-2025`
- Path: `crypto/Double Trouble/solv/README.md`
- Commit: `0281161ef26d339fd4eb90100d3d3f27362dc30e`
- URL: https://github.com/buetsec/Intra-CTF-2025/blob/0281161ef26d339fd4eb90100d3d3f27362dc30e/crypto/Double%20Trouble/solv/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
