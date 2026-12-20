# La fonte des hashs

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-486164E558490890`
> Repository: apoirrier/CTFs-writeups
> Original path: 404CTF2022/Crypto/FontedesHash.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Crypto/FontedesHash.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 404 CTF 2022
**Difficulty:** 

## Description

On nous donne le code Python suivant: Il s'agit d'un code obfusqué, mais on peut facilement retrouver le code source en remplaçant la dernière ligne par un print: On peut maintenant analyser le code source. La fonction de hachage est la suivante: Elle est composée de deux phases: une phase de compression avec la fonction phase1 qui xor les blocks de 32 bytes pour n'en avoir plus qu'un; une phase de substitution et transpositions avec les fonctions phase2 et sbox_ope. Avec un peu de chance, le flag fait moins de 32 caractères, et donc la phase de compression ne fait rien, et on peut peut être inverser la seconde phase.

## Concept

Reproduce the documented solution for La fonte des hashs and recover the flag.

## Objective

Reproduce the documented solution for La fonte des hashs and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python

## Phases

### exploitation: Solution

J'ai donc choisi d'inverser chaque sous-fonction une par une. Pour commencer, la fonction sbox_ope remplace chaque byte b par sbox[b], on cherche donc les antécédents par sbox. Ici, on espère que le tableau soit injectif, et donc on prend juste la première valeur. Inverser la fonction phase2 revient à effectuer les mêmes opérations XOR dans l'ordre inverse: J'ajoute aussi une fonction d'aide pour convertir l'héxadécimal en binaire: Avec tout cela, on peut inverser la fonction de hachage ! Flag:

```python
def rev_sbox(binary):
    tmp = []
    for i in range(len(binary)):
        idx = sbox.index(binary[i])
        tmp.append(bin(idx)[2:].zfill(8))
    return tmp
```

### exploitation: Solution (command 2)

J'ai donc choisi d'inverser chaque sous-fonction une par une. Pour commencer, la fonction sbox_ope remplace chaque byte b par sbox[b], on cherche donc les antécédents par sbox. Ici, on espère que le tableau soit injectif, et donc on prend juste la première valeur. Inverser la fonction phase2 revient à effectuer les mêmes opérations XOR dans l'ordre inverse: J'ajoute aussi une fonction d'aide pour convertir l'héxadécimal en binaire: Avec tout cela, on peut inverser la fonction de hachage ! Flag:

```python
def rev2(binary):
    for i in range(len(binary)-1,0,-1):
        for j in range(i):
            binary[i] = xor(binary[i], binary[j])
```

### exploitation: Solution (command 3)

J'ai donc choisi d'inverser chaque sous-fonction une par une. Pour commencer, la fonction sbox_ope remplace chaque byte b par sbox[b], on cherche donc les antécédents par sbox. Ici, on espère que le tableau soit injectif, et donc on prend juste la première valeur. Inverser la fonction phase2 revient à effectuer les mêmes opérations XOR dans l'ordre inverse: J'ajoute aussi une fonction d'aide pour convertir l'héxadécimal en binaire: Avec tout cela, on peut inverser la fonction de hachage ! Flag:

```python
def hex2bits(s):
    binary = []
    for i in range(0,len(s),2):
        binary.append(bin(int(s[i:i+2], 16))[2:].zfill(8))
    return binary
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `404CTF2022/Crypto/FontedesHash.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Crypto/FontedesHash.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
