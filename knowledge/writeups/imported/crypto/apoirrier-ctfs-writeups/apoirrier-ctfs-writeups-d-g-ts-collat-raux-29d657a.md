# Dégâts collatéraux

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B5FFC8B530DF71CA`
> Repository: apoirrier/CTFs-writeups
> Original path: 404CTF2022/Crypto/DegatsCollateraux.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Crypto/DegatsCollateraux.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 404 CTF 2022
**Difficulty:** 

## Description

Nous sommes en position de MitM entre deux interlocuteurs: un émetteur et un oracle. L'émetteur et l'oracle partagent une paire clé privée/publique (x, y) avec y = g^x [p] où g est un générateur de (Z/pZ)* et x a 1024 bits. On nous fournit les paramètres publics (g, p, y). L'émetteur encrypte le flag avec AES-CBC en utilisant une clé et IV dérivés de x, et on nous fournit ce ciphertext enc. Ensuite, l'émetteur peut envoyer des messages "à la PGP" à l'oracle: il choisit une session_key telle que session_key ait 16 bytes et sum(session_key) % 31 == 0. il encrypte le flag avec AES-CBC (avec un IV inconnu partagé avec l'oracle) en utilisant session_key comme clé: on obtient le chiffré cipher, qui ne nous est pas donné. il encrypte session_key avec le chiffrement d'El-Gamal. Le chiffré ciphered_key ne nous est pas donnée non plus. L'émetteur envoie alors (g,p,y), cipher, ciphered_key, et nous

## Concept

Reproduce the documented solution for Dégâts collatéraux and recover the flag.

## Objective

Reproduce the documented solution for Dégâts collatéraux and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 5/6 snippets parsed; none executed.

## Indicators

- Solution
- Généralisation
- Généralisation (command 2)
- Généralisation (command 3)

## Tools

python, pwntools, pycryptodome

## Phases

### exploitation: Solution

Le but ici est de retrouver chaque bit de la clé x un par un. La fonction EGDecrypt est la suivante: Ainsi, l'oracle effectue le calcul c1 * c0 ^ (-x) [p] et vérifie si: le résultat est correctement bourré (padding correct); le texte clair est une session_key valide. Si ces deux conditions sont réunies, on atteint le commentaire (et donc on a un temps long), sinon on a un temps court.

```python
def EGDecrypt( c0, c1, g, p, x ):
    m1 = (c1 * pow(c0, -x, p)) % p
    m = unpad(long_to_bytes(m1), 16)
    return m
```

### analysis: Généralisation

L'objectif est de généraliser l'observation ci-dessus afin de retrouver les 1024 bits de la clé. Supposons qu'on ait trouvé les bits 0, ..., k-1 de x. Alors de manière générale, on peut écrire: où X est un entier, b est un bit et x_known est la partie de la clé que l'on connaît. Comme pour le bit 0, je souhaite trouver (c0, c1, p) tel que c1 * c0 ^ (-x) [p] soit une clé valide si b == 0 et invalide si b == 1. Cela signifie que je souhaite trouver un invc0 = c0^(-1) d'ordre exactement 2^(k+1): ce

Documented artifact:
x = 2^(k+1) * X + 2^k * b + x_known

### analysis: Généralisation (command 2)

L'objectif est de généraliser l'observation ci-dessus afin de retrouver les 1024 bits de la clé. Supposons qu'on ait trouvé les bits 0, ..., k-1 de x. Alors de manière générale, on peut écrire: où X est un entier, b est un bit et x_known est la partie de la clé que l'on connaît. Comme pour le bit 0, je souhaite trouver (c0, c1, p) tel que c1 * c0 ^ (-x) [p] soit une clé valide si b == 0 et invalide si b == 1. Cela signifie que je souhaite trouver un invc0 = c0^(-1) d'ordre exactement 2^(k+1): ce

Documented artifact:
c0 ^ (-x) = invc0 ^ x = (invc0 ^ (2^(k+1)))^X * (invc0 ^ (2^k))^b * invc0^x_known

### analysis: Généralisation (command 3)

L'objectif est de généraliser l'observation ci-dessus afin de retrouver les 1024 bits de la clé. Supposons qu'on ait trouvé les bits 0, ..., k-1 de x. Alors de manière générale, on peut écrire: où X est un entier, b est un bit et x_known est la partie de la clé que l'on connaît. Comme pour le bit 0, je souhaite trouver (c0, c1, p) tel que c1 * c0 ^ (-x) [p] soit une clé valide si b == 0 et invalide si b == 1. Cela signifie que je souhaite trouver un invc0 = c0^(-1) d'ordre exactement 2^(k+1): ce

Documented artifact:
c1 * c0 ^ (-x) = session_key * (invc0 ^ (2^k))^b

### analysis: Partie 1: trouver le groupe

Perform the documented Partie 1: trouver le groupe step.

```python
from Crypto.Util.number import getPrime, isPrime

p = 4
while not isPrime(p):
    p = 1 + (getPrime(1024) > 1025
```

### analysis: Partie 2: précalculer les c0

Perform the documented Partie 2: précalculer les c0 step.

```python
e = pow(3,q,p)
order = 1025

Nbits = 1024 # number of bits of the key

# precomputing the bases
c0_precomputed = [pow(e,-(1 << (order - i)),p) for i in range(1,Nbits+1)]
```

### analysis: Partie 3: choisir une session_key valide

Perform the documented Partie 3: choisir une session_key valide step.

```python
from session import *

sesskey = b""
while not is_session_key_valid(sesskey):
    sesskey = urandom(16)
sesskey = bytes_to_long(pad(sesskey, 16))
```

### analysis: Partie 4: retrouver la clé

Perform the documented Partie 4: retrouver la clé step.

```python
from pwn import *
import time

time_threshold = 0.5
def call_oracle(sh, p, c0, c1):
    sh.recvuntil(b">")
    sh.sendline("(1,{},1)".format(p).encode())
    sh.recvuntil(b">")
    sh.sendline("({}, {})".format(c0,c1).encode())
    sh.recvuntil(b">")
    sh.sendline(b"")
    t = time.time()
    sh.recvuntil(b"ue:\n")
    tot_time = time.time() - t
    if tot_time >= time_threshold:
        return 0 # long time so valid key so 0
    return 1

sh = remote("challenge.404ctf.fr", 30762)

sh.recvuntil(b"question:\n")
enc = sh.readline().decode()
print(enc)

# recover key bit by bit
known_key = 0
for k in range(Nbits):
    # the oracle will compute c1*c0^-x
    c0 = c0_precomputed[k]
    c1 = (sesskey * pow(c0, known_key, p)) % p

    b = call_oracle(sh, p, c0, c1)
    print(b, end="")
    known_key |= (b << k)
```

### analysis: Partie 5: enjoy

Flag:

```python
print(decrypt_flag(enc, known_key))
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `404CTF2022/Crypto/DegatsCollateraux.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Crypto/DegatsCollateraux.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
