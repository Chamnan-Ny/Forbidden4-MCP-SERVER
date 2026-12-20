# Si tu regardes ce fichier depuis GitHub.com, regarde plutôt le fichier

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-38B3F38476BF7078`
> Repository: BreizhCTF/breizhctf-2025
> Original path: crypto/demi-tour/solve/WRITEUP.pdf
> Source: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/crypto/demi-tour/solve/WRITEUP.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Breizhctf 2025
**Difficulty:** 

## Description

• [𝛽] : l’ensemble {−𝛽, −𝛽 + 1, … , 0, … , 𝛽 − 1, 𝛽} . 𝑘 • 𝐸 : l’ensemble des vecteurs de taille 𝑘 à coeﬀicients dans 𝐸 . 𝑘×𝑙 • 𝐸 : l’ensemble des matrices de taille 𝑘 × 𝑙 à coeﬀicients dans 𝐸 . • ℤ : l’anneau des entiers modulo 𝑛 , aussi noté ℤ/𝑛ℤ . 𝑛 Si x est un vecteur de taille 𝑛 , alors 𝑥 , 𝑥 , … , 𝑥 sont ses coordonnées. 1 2 𝑛

## Concept

• [𝛽] : l’ensemble {−𝛽, −𝛽 + 1, … , 0, … , 𝛽 − 1, 𝛽} . 𝑘 • 𝐸 : l’ensemble des vecteurs de taille 𝑘 à coeﬀicients dans 𝐸 . 𝑘×𝑙 • 𝐸 : l’ensemble des matrices de taille 𝑘 × 𝑙 à coeﬀicients dans 𝐸 . • ℤ : l’anneau des entiers modulo 𝑛 , aussi noté ℤ/𝑛ℤ . 𝑛 Si x est un vecteur de taille 𝑛 , alors 𝑥 , 𝑥 , … , 𝑥 sont ses coordonnées. 1 2 𝑛

## Objective

Reproduce the documented solution for Si tu regardes ce fichier depuis GitHub.com, regarde plutôt le fichier and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Objectif
- Objectif (command 2)
- 2. Les blocs sont tous XORés entre eux dans
- 3. La variable

## Tools

python, sage

## Phases

### analysis: Objectif

L’objectif de ce challenge est de réussir à pré-image la fonction . Analysons, petit pas par petit pas , cette fonction. Voici le fonctionnement de cette fonction :

```python
def
hash
(msg:
str
):
msg
=
msg.encode()
msg
=
sanitize(msg, l)
```

**Expected:** hash()
...
x
=
vector(Zn, msg)
A
=
Matrix(Zn, k, l, get_a())
...
return
bytes
(A
*
x)
...
sanitize
...
for
i
in
range
(
0
,
len
(a), BLOCK_LEN):
out
=
xor(out, a[i:i
+
BLOCK_LEN])
...
return
btq(out)[:l]

### analysis: Objectif (command 2)

L’objectif de ce challenge est de réussir à pré-image la fonction . Analysons, petit pas par petit pas , cette fonction. Voici le fonctionnement de cette fonction :

```python
def
sanitize(a:
bytes
, l:
int
):
a
=
pad(a, BLOCK_LEN)
out
=
b"\x00"
*
BLOCK_LEN
```

**Expected:** hash()
...
x
=
vector(Zn, msg)
A
=
Matrix(Zn, k, l, get_a())
...
return
bytes
(A
*
x)
...
sanitize
...
for
i
in
range
(
0
,
len
(a), BLOCK_LEN):
out
=
xor(out, a[i:i
+
BLOCK_LEN])
...
return
btq(out)[:l]

### analysis: 2. Les blocs sont tous XORés entre eux dans

.

**Expected:** out

### analysis: 3. La variable

est convertie dans une base à 5 éléments puis tronquée au 𝑙 -ème élément (i.e. elle est convertit en 𝑙 un vecteur de [𝛽] ) ; c’est cette version tronquée qui est retournée. L’entrée de cette fonction est une chaîne d’octets de longueur 16 (cf. du fichier ), et la sortie, un vecteur 𝑙 de [𝛽] . 1 Cette fonction induit une légère compression - 12 bits - donc rien de méchant, elle ne sera pas dure à reverser avec du bruteforce (en effet, nous avons une condition d’arrêt : le format du flag). Analyso

```python
>>> log(256**16, 2) # Taille en bits de l'ensemble de départ
128.0
>>> log(5**50, 2)
# Taille en bits de l'ensemble d'arrivé
116.09640474436812
```

**Expected:** out
...
assert
...
chal.sage
...
hash()
...
A*x

### analysis: ∈ ℤ

: la matrice constante (cf. fichier ), et x ∈ [𝛽] : notre message après passage dans la fonction 𝑛 𝑘 . Le hash h est lui un élément de ℤ , obtenu par le produit : Ax ( mod 𝑛) . 𝑛 𝑙 Le problème qui consiste à retrouver x dans [𝛽] (comprendre : trouver un x avec uniquement des petits coeﬀicients ; dans [𝛽] ) à partir de A et h , s’appelle le ISIS (pour Inhomogeneous Secret Integer Solution). Dans notre cas, le paramètrage est faible, nous devons alors résoudre un ISIS de petite dimension, ce qui e

**Expected:** A.txt
...
sanitize()
...
LLL
BKZ

### exploitation: Résolution

Une implémentation complète de la solution est disponible dans le fichier

**Expected:** solve.sage

### analysis: TL;DR

𝑘 Nous allons construire la matrice qui a pour noyau l’ensemble des 𝑥 ∈ ℤ tel que ℎ = 𝐴𝑥 ( mod 𝑛) . 𝑛 Ensuite, nous allons lancer sur la matrice engendrant ce noyau afin de chercher une petite solution (et oui, nous cherchons un x petit). Magie (ou pas …) : le petit x que nous cherchons sera dans la matrice réduite. On bruteforce pour reverse . Fini. Si je construis la matrice :

**Expected:** LLL()
...
sanitize()

### analysis: 𝐿 = (

A ∣ − h ∣ 𝑛 I ) 𝑘 𝑥 1 ⎛ ⎞ 𝑥 ⎜ ⎟ 2 ⎜ ⎟ ⎜ ⎟ ⋮ ⎜ ⎟ ⎜ ⎟ 𝑥 ⎜ ⎟ 𝑙 ⎜ ⎟ ⎜ ⎟ On remarque, en developpant le produit matriciel, qu’avec 𝑦 = 1 , le produit Ay = 0 (ssi les 𝑞 sont bien choisis pour ⎜ ⎟ 𝑖 ⎜ ⎟ ⎜ ⎟ 𝑞 ⎜ ⎟ 1 ⎜ ⎟ 𝑞 ⎜ ⎟ 2 ⎜ ⎟ ⎜ ⎟ ⋮ 𝑞 ⎝ ⎠ 𝑙 retirer ou ajouter le bon nombre de fois le module 𝑛 ). Le vecteur y se trouve donc dans le noyau de L . Il suﬀit maintenant de calculer ce noyau. Étant donné que y a une petite norme, l’application de ou sur la matrice engendrant ce noyau nous permettra de retr

**Expected:** LLL()
BKZ()
...
L
=
block_matrix([A,
-
h, n
*
identity_matrix(k)])
kerL
=
L.right_kernel().matrix()
llled
=
kerL.LLL()
...
for
idx, vec
in
enumerate
(llled.rows()):
vec
=
vec[:l]
...
if
all
([v
in
range
(
-
beta, beta
+
1
)
for
v
in
vec]):
x
=
list
(vec)
break

## Source

- Repository: `BreizhCTF/breizhctf-2025`
- Path: `crypto/demi-tour/solve/WRITEUP.pdf`
- Commit: `a01a4f3b2a3c6df7f89a9176078272046fc1e118`
- URL: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/crypto/demi-tour/solve/WRITEUP.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
