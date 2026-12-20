# Renversons la tour!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-51530D608C84EC98`
> Repository: apoirrier/CTFs-writeups
> Original path: 404CTF2022/Reverse/Tour.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Reverse/Tour.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** 404 CTF 2022
**Difficulty:** 

## Description

On nous donne le code Python suivant: Notre mot de passe passe par trois fonctions, et une comparaison est effectuée avec une chaîne constante. Il faut donc inverser chaque fonction.

## Concept

Reproduce the documented solution for Renversons la tour! and recover the flag.

## Objective

Reproduce the documented solution for Renversons la tour! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 5/6 snippets parsed; none executed.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)
- Ligne 3

## Tools

python, file

## Phases

### exploitation: Solution

On remarque que pour tour3, les valeurs initiales de mdp ne sont en fait pas utilisées, et qu'il s'agit de simples assignements. On peut donc inverser la fonction en inversant chaque opération d'assignement: Pour tour2, l'entrée est password et la sortie new. On remarque que int('qkdj', base=27) - int('QKDJ', base=31) + 267500 vaut en fait 0: ainsi, à chaque tour de boucle, i vaut toujours 0, password.index(password[i]) vaut également 0, et le premier élément de password est ajouté à new ainsi q

```python
def invert3(mdp):
    password = [0] * len(mdp)
    for i in range(len(mdp)):
        password[i], password[len(password)-i-1] =  ord(mdp[len(password) - i -1 ]) - i%4, ord(mdp[i]) - i%4
    return password
```

### exploitation: Solution (command 2)

On remarque que pour tour3, les valeurs initiales de mdp ne sont en fait pas utilisées, et qu'il s'agit de simples assignements. On peut donc inverser la fonction en inversant chaque opération d'assignement: Pour tour2, l'entrée est password et la sortie new. On remarque que int('qkdj', base=27) - int('QKDJ', base=31) + 267500 vaut en fait 0: ainsi, à chaque tour de boucle, i vaut toujours 0, password.index(password[i]) vaut également 0, et le premier élément de password est ajouté à new ainsi q

```python
def invert2(new):
    return new[::2]
```

### exploitation: Solution (command 3)

On remarque que pour tour3, les valeurs initiales de mdp ne sont en fait pas utilisées, et qu'il s'agit de simples assignements. On peut donc inverser la fonction en inversant chaque opération d'assignement: Pour tour2, l'entrée est password et la sortie new. On remarque que int('qkdj', base=27) - int('QKDJ', base=31) + 267500 vaut en fait 0: ainsi, à chaque tour de boucle, i vaut toujours 0, password.index(password[i]) vaut également 0, et le premier élément de password est ajouté à new ainsi q

```python
def invert1(s):
    return "".join([chr(x) for x in s[::-1]])
```

### analysis: Ligne 3

Pas de difficulté ici, on charge la fonction puis on l'appelle et on met le résultat dans une variable. Ce bout de code correspond à inp = input()

**Expected:** 0 LOAD_GLOBAL              0 (input)
2 CALL_FUNCTION            0
4 STORE_FAST               0 (inp)

### analysis: Lignes 5 à 8

Ici on charge des constantes et on les assigne à des variables, la dernière étant une liste.

Documented artifact:
6 LOAD_CONST               1 (True)
8 STORE_FAST               1 (s)

10 LOAD_CONST               2 ('')
12 STORE_FAST               2 (n)

14 LOAD_CONST               2 ('')
16 STORE_FAST               3 (p)

18 BUILD_LIST               0
20 LOAD_CONST               3 ((88, 1, 140, 1, 203, 208, 89, 207, 132, 191, 178, 110, 138, 132, 210, 1, 140, 156, 138, 140, 191, 187, 89, 89, 187, 1, 208, 231, 161, 235, 178, 188, 187, 132, 187))
22 LIST_EXTEND              1
24 STORE_FAST               4 (f)

### analysis: Lignes 5 à 8 (command 2)

Ici on charge des constantes et on les assigne à des variables, la dernière étant une liste.

```python
s = True
n = ''
p = ''
f = [88, 1, 140, 1, 203, 208, 89, 207, 132, 191, 178, 110, 138, 132, 210, 1, 140, 156, 138, 140, 191, 187, 89, 89, 187, 1, 208, 231, 161, 235, 178, 188, 187, 132, 187]
```

### analysis: Lignes 10 à 12

On a un d'abord un branchement, s'il est vrai les instructions 34 à 44 sont effectuées, sinon on continue le programme. Le code correspondant est:

Documented artifact:
26 LOAD_FAST                0 (inp)
28 LOAD_CONST               2 ('')
30 COMPARE_OP               2 (==)
32 POP_JUMP_IF_FALSE       46

34 LOAD_GLOBAL              1 (print)
36 LOAD_CONST               4 ('Nope')
38 CALL_FUNCTION            1
40 POP_TOP

42 LOAD_FAST                1 (s)
44 RETURN_VALUE

### analysis: Lignes 10 à 12 (command 2)

On a un d'abord un branchement, s'il est vrai les instructions 34 à 44 sont effectuées, sinon on continue le programme. Le code correspondant est:

```python
if inp == '':
    print('Nope')
    return 1
```

### analysis: Lignes 14 et 15

On commence à avoir des instructions un peu plus complexes. Les instructions 46 à 54 sont de simples appels de fonction qui donnent range(len(inp)), et on le donne comme itérateur pour la boucle for (et le (to 92) signifie que lorsque la boucle est terminée, on passe à l'instruction 92). On a ensuite la boucle for, dont la variable d'itération est k. On peut regarder l'état des deux stacks à chaque instruction: So basically the code is equivalent to:

Documented artifact:
>>  46 LOAD_GLOBAL              2 (range)
    48 LOAD_GLOBAL              3 (len)
    50 LOAD_FAST                0 (inp)
    52 CALL_FUNCTION            1
    54 CALL_FUNCTION            1
    56 GET_ITER
>>  58 FOR_ITER                32 (to 92)
    60 STORE_FAST               5 (k)

    62 LOAD_FAST                2 (n)
    64 LOAD_FAST                0 (inp)
    66 LOAD_GLOBAL              4 (int)
    68 LOAD_GLOBAL              3 (len)
    70 LOAD_FAST                0 (inp)
    72 CALL_FUNCTION            1
    74 LOAD_FAST                5 (k)
    76 BINARY_SUBTRACT
    78 LOAD_CONST               5 (1)
    80 BINARY_SUBTRACT
    82 CALL_FUNCTION            1
    84 BINARY_SUBSCR
    86 INPLACE_ADD
    88 STORE_FAST               2 (n)
    90 JUMP_ABSOLUTE           58

### analysis: Lignes 14 et 15 (command 2)

On commence à avoir des instructions un peu plus complexes. Les instructions 46 à 54 sont de simples appels de fonction qui donnent range(len(inp)), et on le donne comme itérateur pour la boucle for (et le (to 92) signifie que lorsque la boucle est terminée, on passe à l'instruction 92). On a ensuite la boucle for, dont la variable d'itération est k. On peut regarder l'état des deux stacks à chaque instruction: So basically the code is equivalent to:

```python
for k in range(len(inp)):
    n += inp[len(inp) - k - 1]
```

### analysis: Ligne 17

sets d to the given list.

Documented artifact:
>>  92 BUILD_LIST               0
    94 LOAD_CONST               6 ((159, 44, 176, 145, 103, 133, 49, 97, 113, 136, 184, 60, 85, 69, 64, 186, 182, 37, 56, 170, 19, 108, 152, 183, 41, 197, 252, 77, 35, 127, 198, 43, 148, 48, 46, 62, 15, 139, 95, 9, 38, 73, 160, 175, 226, 254, 129, 211, 132, 7, 90, 208, 187, 164, 158, 201, 116, 93, 54, 87, 126, 128, 16, 50, 244, 12, 4, 188, 166, 59, 235, 28, 199, 92, 216, 192, 231, 51, 61, 39, 220, 180, 204, 210, 178, 75, 17, 91, 143, 94, 34, 70, 222, 125, 131, 195, 33, 223, 242, 156, 232, 140, 67, 24, 111, 141, 162, 66, 45, 207, 138, 202, 89, 122, 191, 1, 110, 203, 241, 196, 82, 72, 76, 161, 117, 88, 105, 147, 119, 6, 157, 249, 168, 81, 32, 224, 237, 5, 146, 27, 80, 57, 42, 102, 172, 219, 114, 8, 31, 26, 238, 30, 212, 106, 221, 240, 118, 149, 165, 65, 83, 154, 151, 96, 36, 253, 250, 100, 74, 21, 189, 169, 239, 142, 173, 217, 181, 86, 29, 68, 155, 115, 225, 135, 0, 130, 101, 112, 206, 185, 227, 245, 18, 58, 243, 137, 20, 99, 3, 2, 233, 22, 55, 11, 13, 214, 84, 200, 47, 190, 205, 209, 53, 194, 229, 171, 248, 230, 109, 234, 236, 98, 213, 247, 150, 104, 79, 134, 71, 144, 25, 218, 107, 179, 124, 167, 251, 14, 78, 193, 40, 163, 123, 10, 246, 120, 23, 174

### analysis: Lignes 19 et 20

Encore une boucle for, et on peut à nouveau effectuer une analyse des stacks pour savoir ce qui se passe à chaque tour de boucle: Le code équivalent est donc:

Documented artifact:
100 LOAD_GLOBAL              2 (range)
    102 LOAD_GLOBAL              3 (len)
    104 LOAD_FAST                0 (inp)
    106 CALL_FUNCTION            1
    108 CALL_FUNCTION            1
    110 GET_ITER
>>  112 FOR_ITER                32 (to 146)
    114 STORE_FAST               7 (i)

    116 LOAD_FAST                3 (p)
    118 LOAD_GLOBAL              5 (chr)
    120 LOAD_FAST                6 (d)
    122 LOAD_GLOBAL              4 (int)
    124 LOAD_GLOBAL              6 (ord)
    126 LOAD_FAST                2 (n)
    128 LOAD_FAST                7 (i)
    130 BINARY_SUBSCR
    132 CALL_FUNCTION            1
    134 CALL_FUNCTION            1
    136 BINARY_SUBSCR
    138 CALL_FUNCTION            1
    140 INPLACE_ADD
    142 STORE_FAST               3 (p)
    144 JUMP_ABSOLUTE          112

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `404CTF2022/Reverse/Tour.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Reverse/Tour.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
