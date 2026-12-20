# Par câble

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B7D729D1297C7A68`
> Repository: apoirrier/CTFs-writeups
> Original path: 404CTF2022/Misc/Cable.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Misc/Cable.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 404 CTF 2022
**Difficulty:** 

## Description

On nous donne un fichier texte qui contient des -1 et des 1. Le code Python suivant permet d'extraire les chiffres: Cela me permet par exemple de compter le nombre de caractères qu'on nous donne: il y en a 329, qui est un nombre premier. Je peux donc exclure le genre de codage par blocs de N caractères (type Baudot ou autre). J'ai ensuite pensé à divers encodages tels que le Morse (en traçant le graphe du signal, mais cela ne donne rien), UART ou I²C (sachant que le code contient probablement <REDACTED_FLAG>'ai essayé de voir s'il y avait des répétitions qui pourraient indiquer la présence de 404. Je me suis rendu compte ensuite que la taille du paquet était en fait un multiple de 8 bits plus 1. Ainsi, peut être qu'au lieu de considérer la valeur des bits, on regarde s'il y a eu changement ou non ?

## Concept

Reproduce the documented solution for Par câble and recover the flag.

## Objective

Reproduce the documented solution for Par câble and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

J'implémente donc ma solution en Python. Flag: .

```python
with open("Cable.txt", "r") as f:
    s = f.read()
data = [int(x) for x in s.strip().split(" ")]

bits = []
for i in range(1,len(data)):
    if data[i] == data[i-1]:
        bits.append('0')
    else:
        bits.append('1')
flag = [int("".join(bits[i:i+8]), 2) for i in range(0,len(bits),8)]
print(bytes(flag))
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `404CTF2022/Misc/Cable.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Misc/Cable.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
