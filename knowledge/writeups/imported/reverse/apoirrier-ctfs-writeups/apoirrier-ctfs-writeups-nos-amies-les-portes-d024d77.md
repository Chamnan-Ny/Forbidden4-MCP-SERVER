# Nos amies les portes

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F3A3DEFFCAA4AB09`
> Repository: apoirrier/CTFs-writeups
> Original path: 404CTF2022/Reverse/Portes.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Reverse/Portes.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** 404 CTF 2022
**Difficulty:** 

## Description

On nous fournit un fichier .circ et deux fichiers de donnée. Le fichier .circ indique qu'il faut l'ouvrir avec Logisim. Je télécharge donc le logiciel et j'ouvre le fichier. On voit ici un circuit logique. Seulement, il s'agit uniquement d'une partie du circuit complet (une fonction). On peut trouver toutes les fonctions sur l'onglet à gauche. Le circuit numéro 0 est le circuit principal. On voit ici deux appareils de RAM: il s'agit de la donnée qui est fournie avec le fichier circ, on peut donc effectuer Clic Droit -> Load Image et charger la donnée. On voit aussi une clock qui permet d'avoir une cadence et d'effectuer des opérations par cycle. Elle incrémente un compteur (à gauche de la mémoire) qui va permettre de lire la mémoire case par case. La barre blanche en haut est un clavier: on peut utiliser l'outil main pour cliquer dessus et entrer des caractères. Enfin, la zone grise à dr

## Concept

Reproduce the documented solution for Nos amies les portes and recover the flag.

## Objective

Reproduce the documented solution for Nos amies les portes and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

Le code suivant permet de simuler le circuit, je brute force alors caractère par caractère. Flag:

```python
def load_data(filename):
    with open(filename) as f:
        f.readline()
        data = f.read().replace("\n", " ").strip()
    return [int(x, 16) for x in data.split(" ")]

data1 = load_data("set1")
data2 = load_data("set2")

z = 0

def permute(x, perm):
    y = 0
    for i in perm[::-1]:
        y = y > i) & 1)
    return y

def ror(x, n):
    mask = (1 > n) | ((x & mask) = 11:
        return x
    if c == 1:
        return (x+y)&0xff
    if c == 2:
        return permute(x, [6,7,0,5,2,1,4,3])
    if c == 3:
        return ((x&0xf) * ((x&0xf0) >> 4)) & 0xff
    if c == 4:
        return x^y
    if c == 5:
        return func5(x,y)
    if c == 6:
        return (0xff - x) + 1
    if c == 7:
        return 0xff - x
    if c == 8:
        if x == y:
            return x
        if x  y:
            return x^y
        return (x+y)&0xff
    if c == 10:
        return permute(x, list(range(8))[::-1])
    print("C", c)

known = ''
alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789abcdefghijklmnopqrstuvwxyz_!"

def p(x):
    if x&(1 >4)
        if data2[i] & 1:
            if x != z:
                return False
            if current == len(known):

possibles = ['a']
while(len(possibles) > 0):
    possibles = []
    for i in range(33,128):
        if test(known + chr(i)):
            possibles.append(chr(i))
    if len(possibles) > 1:
        print(possibles)
    if len(possibles) > 0:
        known += possibles[0]
    print(known)
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `404CTF2022/Reverse/Portes.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Reverse/Portes.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
