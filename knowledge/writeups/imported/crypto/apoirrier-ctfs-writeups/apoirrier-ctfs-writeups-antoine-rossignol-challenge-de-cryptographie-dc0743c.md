# Antoine Rossignol - challenge de cryptographie

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0DD485FFED351CEA`
> Repository: apoirrier/CTFs-writeups
> Original path: BrigitteFriang/crypto.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/BrigitteFriang/crypto.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Le challenge de cryptographie est introduit par Antoine Rossignol. Le fichier echange.txt est le suivant: Antoine Rossignol 29/09/2020 : "Un des nos agents a intercepté du matériel de chiffrement et un message chiffré émis par Evil Chems qui doit contenir des informations capitales sur la livraison de produits chimiques." Agent 40 30/09/2020 : "OK, on s'occupe de démonter le matériel pour analyse." Agent 40 08/10/2020 : "C'est plus compliqué que prévu! Le processeur ne fait qu'échanger des données avec un circuit intégré dédié (ASIC). On suppose qu'il contient l'algorithme de chiffrement et que la clé y est stockée en dur." Antoine Rossignol 08/10/2020 : " Envoyez en urgence l'ASIC à Eve Descartes d'ESIEE-Paris pour une rétro-conception matérielle" Agent 40 12/10/2020 : "Eve Descartes a bien reçu le circuit. Elle s'en occupe en priorité." Antoine Rossignol 23/10/2020 : "Voici le compte-r

## Concept

Reproduce the documented solution for Antoine Rossignol - challenge de cryptographie and recover the flag.

## Objective

Reproduce the documented solution for Antoine Rossignol - challenge de cryptographie and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Décodage de l'archive chiffrée
- Trouver le mot de passe du PDF (encore)
- Trouver le code d'accès

## Tools

python, pycryptodome

## Phases

### analysis: Décodage de l'archive chiffrée

En lisant le texte et le pdf, on comprend que le message secret a été chiffré à l'aide d'une ASIC. L'algorithme est un standard connu, et la clé est rentrée en dur dans la carte électronique et est décrite dans le fichier layout.pdf. Elle est composée de 256 bits (un bit par microfusible). Sachant qu'il s'agit d'un standard connu avec une clé de 256 bits, nous penchons pour AES. Il s'agit d'une crypto hardware donc le mode d'opération est probablement ECB. L'objectif est donc d'ouvrir le fichier

```python
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

key = ["1011111010111010", "1010110011011111", "1100110111001010", "1100100111011111", "1011101010111100", "1011110111011111", "1101111111011111", "1101111111011111", "1101111111011111", "1101111111011111", "1101111111011111", "1101111111011111", "1101111111011111", "1101111111011111", "1101111111011111", "1101111111011111"]

with open("archive_chiffree", "rb") as f:
    ctxt = f.read()

real_key = 0
i = 0
for j in range(16):
    for k in range(16):
        # Test de toutes possibilités: 
        # Changer 15-j  j ou 15-k  k ou j  k
        real_key += ((1 - int(key[15-j][15-k])) << i)
        i += 1

key = real_key.to_bytes(32, byteorder='big')
print(key)

cipher = AES.new(key, AES.MODE_ECB)
ptxt = cipher.decrypt(ctxt)

with open('sol', 'wb') as f:
    f.write(ptxt)
```

### analysis: Trouver le mot de passe du PDF (encore)

Le fichier ZIP contient deux fichiers PDF, dont l'un est protégé par mot de passe. L'autre fichier contient l'information suivante: Il s'agit d'une équation linéare de degré 1 en x^3. Les moduli sont premiers (donc premiers entre eux), par conséquent le CRT (ou théorème des restes chinois) permet de trouver une solution. Puis on bruteforce la solution pour la racine cubique. On trouve finalement x = 5622, ce qui permet d'ouvrir le PDF. Note: j'ai initialement trouvé une autre solution qui vérifi

```python
# Code pour le CRT trouvé sur internet: https://rosettacode.org/wiki/Chinese_remainder_theorem#Python_3.6
from functools import reduce
def chinese_remainder(n, a):
    sum = 0
    prod = reduce(lambda a, b: a*b, n)
    for n_i, a_i in zip(n, a):
        p = prod // n_i
        sum += a_i * mul_inv(p, n_i) * p
    return sum % prod

def mul_inv(a, b):
    b0 = b
    x0, x1 = 0, 1
    if b == 1: return 1
    while a > 1:
        q = a // b
        a, b = b, a%b
        x0, x1 = x1 - q * x0, x0
    if x1 < 0: x1 += b0
    return x1
 
def bf_root(a,n):
    for i in range(n):
        if pow(i, 3, n) == a:
            return i
 
if __name__ == '__main__':
    n = [8387, 9613, 7927]
    a = [573, 98, 2726]
    y = chinese_remainder(n,a)
    x = bf_root(y, n[0]*n[1]*n[2])
    print(x)
```

### analysis: Trouver le code d'accès

Le PDF dont nous venons de trouver le mot de passe contient le document suivant: Il s'agit d'inverser chaque caractère ASCII dans le corps de Galois GF(256) donné. La librairie Python pyfinite permet d'effectuer très simplement des opérations dans les corps de Galois, le script Python trouve ainsi le mot de passe. Aller à l'url indiquée nous redirige vers la plateforme du CTF.

```python
from pyfinite import ffield
# GF(2^8) avec polynome X^8 + X^4 + X^3 + X + 1
F = ffield.FField(8, gen=0b100011011)
cipher = bytes.fromhex("AF3A5E20A63AD0")

ptxt = []
for i in cipher:
    ptxt.append(F.Inverse(i))

print(bytes(ptxt))
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `BrigitteFriang/crypto.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/BrigitteFriang/crypto.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
