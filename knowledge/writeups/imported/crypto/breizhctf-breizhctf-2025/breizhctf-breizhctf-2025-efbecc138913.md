# BreizhCTF 2025 | Write-up : Demi-tour [Crypto]

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8A5175CDF7AF2DAB`
> Repository: BreizhCTF/breizhctf-2025
> Original path: crypto/demi-tour/solve/WRITEUP.md
> Source: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/crypto/demi-tour/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Breizhctf 2025
**Difficulty:** 

## Description

Si tu regardes ce fichier depuis GitHub.com, regarde plutôt le fichier : WRITEUP.pdf. En effet, le markdown GitHub n'est pas interopérable avec les visionneurs markdown usuels...

## Concept

Si tu regardes ce fichier depuis GitHub.com, regarde plutôt le fichier : WRITEUP.pdf. En effet, le markdown GitHub n'est pas interopérable avec les visionneurs markdown usuels...

## Objective

Reproduce the documented solution for BreizhCTF 2025 | Write-up : Demi-tour [Crypto] and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Objectif
- sanitize
- sanitize` (command 2)
- Résolution

## Tools

python, sage

## Phases

### analysis: Objectif

L'objectif de ce challenge est de réussir à pré-image la fonction hash(). Analysons, *petit pas par petit pas*, cette fonction.

```python
def hash(msg: str):
    msg = msg.encode()
    msg = sanitize(msg, l)

    x = vector(Zn, msg)
    A = Matrix(Zn, k, l, get_a())

    return bytes(A*x)
```

### analysis: `sanitize`

Voici le fonctionnement de cette fonction : 1. Le message - après avoir été paddé avec PKCS #7 - est groupé en blocs de 16 octets. 2. Les blocs sont tous XORés entre eux dans out. 3. La variable out est convertie dans une base à 5 éléments puis tronquée au $l\<REDACTED_FLAG>$ élément (i.e. elle est convertit en un vecteur de $[\beta]^{l}$) ; c'est cette version tronquée qui est retournée. L'entrée de cette fonction est une chaîne d'octets de longueur 16 (cf. assert du fichier chal.sage), et la sortie

```python
def sanitize(a: bytes, l: int):
    a = pad(a, BLOCK_LEN)
    out = b"\x00"*BLOCK_LEN

    for i in range(0, len(a), BLOCK_LEN):
        out = xor(out, a[i:i+BLOCK_LEN])

    return btq(out)[:l]
```

### analysis: `sanitize` (command 2)

Voici le fonctionnement de cette fonction : 1. Le message - après avoir été paddé avec PKCS #7 - est groupé en blocs de 16 octets. 2. Les blocs sont tous XORés entre eux dans out. 3. La variable out est convertie dans une base à 5 éléments puis tronquée au $l\<REDACTED_FLAG>$ élément (i.e. elle est convertit en un vecteur de $[\beta]^{l}$) ; c'est cette version tronquée qui est retournée. L'entrée de cette fonction est une chaîne d'octets de longueur 16 (cf. assert du fichier chal.sage), et la sortie

```bash
>>> log(256**16, 2) # Taille en bits de l'ensemble de départ
128.0
>>> log(5**50, 2)   # Taille en bits de l'ensemble d'arrivé
116.09640474436812
```

### exploitation: Résolution

Une implémentation complète de la solution est disponible dans le fichier* solve.sage TL;DR Nous allons construire la matrice qui a pour noyau l'ensemble des $x \in \mathbb{Z}_{n}^k$ tel que $h = Ax \pmod n$. Ensuite, nous allons lancer LLL() sur la matrice engendrant ce noyau afin de chercher une petite solution (et oui, nous cherchons un $\mathbf{x}$ petit). Magie (ou pas ...) : le petit $\mathbf{x}$ que nous cherchons sera dans la matrice réduite. On bruteforce pour reverse sanitize(). Fini.

```python
L = block_matrix([A, -h, n*identity_matrix(k)])
kerL = L.right_kernel().matrix()
llled = kerL.LLL()

for idx, vec in enumerate(llled.rows()):
    vec = vec[:l]

    if all([v in range(-beta, beta+1) for v in vec]):
        x = list(vec)
        break
```

## Source

- Repository: `BreizhCTF/breizhctf-2025`
- Path: `crypto/demi-tour/solve/WRITEUP.md`
- Commit: `a01a4f3b2a3c6df7f89a9176078272046fc1e118`
- URL: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/crypto/demi-tour/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
