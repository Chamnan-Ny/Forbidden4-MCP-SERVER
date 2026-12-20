# Le Discret Napier

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-54ED76A6A4DB78B8`
> Repository: apoirrier/CTFs-writeups
> Original path: BrigitteFriang/LeDiscretNapier.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/BrigitteFriang/LeDiscretNapier.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

On fait chauffer SageMath pour disposer des constructions classiques de théorie des nombres. On remarque rapidement quelque chose d'intéressant : en regardant l'ordre de Z/NZ, on voit qu'il est factorisable en de nombreux petits facteurs. Si vous n'êtes pas familiers avec la crypto, vous vous demandez peut-être pourquoi c'est intéressant ?

## Concept

Reproduce the documented solution for Le Discret Napier and recover the flag.

## Objective

Reproduce the documented solution for Le Discret Napier and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/4 snippets parsed; none executed.

## Indicators

- Comment casser un logarithme discret ?
- Comment casser un logarithme discret ? (command 2)
- Le problème des sous-groupes dans Z/pZ
- Le problème des sous-groupes dans Z/pZ (command 2)

## Tools

python, sage

## Phases

### analysis: Comment casser un logarithme discret ?

On fait chauffer SageMath pour disposer des constructions classiques de théorie des nombres. On remarque rapidement quelque chose d'intéressant : en regardant l'ordre de Z/NZ, on voit qu'il est factorisable en de nombreux petits facteurs. Si vous n'êtes pas familiers avec la crypto, vous vous demandez peut-être pourquoi c'est intéressant ?

```python
N = 207419578609033051199924683129295125643
Z = Integers(N) # Le corps Z/NZ

a = C(183512102249711162422426526694763570228)
b = C(17)
```

### analysis: Comment casser un logarithme discret ? (command 2)

On fait chauffer SageMath pour disposer des constructions classiques de théorie des nombres. On remarque rapidement quelque chose d'intéressant : en regardant l'ordre de Z/NZ, on voit qu'il est factorisable en de nombreux petits facteurs. Si vous n'êtes pas familiers avec la crypto, vous vous demandez peut-être pourquoi c'est intéressant ?

```python
print(factor(N-1)) # N est premier, donc l'ordre de Z/NZ est N-1.
```

### analysis: Le problème des sous-groupes dans Z/pZ

C'est un problème qui est décrit notamment dans ce très bon papier (#3.5. Attacks on composite-order subgroups). L'idée est la suivante. On note q l'ordre de b à factoriser. Si q est factorisable en de nombreux petits facteurs, on peut résoudre le logarithme pour chacun des sous-groupes d'ordre les facteurs de q. Concrèment, l'algorithme suivant permet de résoudre le logarithme : Si on récapitule, on a a = b ^ x, donc (g ^ (q / p)) ^ x_p = ap = (g ^ (q/p)) ^ x, soit x = x_p [p]. Il ne reste donc

```python
q = Z(b).multiplicative_order()
g = b # b est par définition le générateur du sous-groupe de son ordre.
xps = []
ps = []
for p in factor(q): # p est de la forme (facteur, exposant)
    print(p)
    ap = a ^ (q / p[0]) # La valeur de a dans le sous-groupe d'ordre p[0]
    gp = g ^ (q / p[0]) # Un générateur du sous-groupe d'ordre p[0]
    xp = ap.log(gp) # Sage peut résoudre parce que l'ordre de gp est petit, contrairement à l'ordre de g qui lui est énorme.
    xps.append(xp)
    ps.append(p[0])
```

### analysis: Le problème des sous-groupes dans Z/pZ (command 2)

C'est un problème qui est décrit notamment dans ce très bon papier (#3.5. Attacks on composite-order subgroups). L'idée est la suivante. On note q l'ordre de b à factoriser. Si q est factorisable en de nombreux petits facteurs, on peut résoudre le logarithme pour chacun des sous-groupes d'ordre les facteurs de q. Concrèment, l'algorithme suivant permet de résoudre le logarithme : Si on récapitule, on a a = b ^ x, donc (g ^ (q / p)) ^ x_p = ap = (g ^ (q/p)) ^ x, soit x = x_p [p]. Il ne reste donc

```python
x = CRT_list(xps, ps)
print(x)
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `BrigitteFriang/LeDiscretNapier.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/BrigitteFriang/LeDiscretNapier.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
