# Hackllebarde ransomware [4/4]

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-22D77FD1FC1A2679`
> Repository: apoirrier/CTFs-writeups
> Original path: 404CTF2022/Crypto/Ransomware4.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Crypto/Ransomware4.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `prng`
**Platform:** 404 CTF 2022
**Difficulty:** 

## Description

Le fichier est un réel ransomware: il encrypte le fichier flag.txt. A nous de le décrypter. Heureusement pour nous, la clé de chiffrement est générée à partir de rand, qui n'est pas un réel générateur aléatoire mais qui est pseudo-aléatoire. Ainsi, connaître la graine (seed) qui a été utilisée nous permet de décoder l'intégralité du fichier. Par ailleurs, nous savons que le fichier PDF clair commence probablement par %PDF, donc cela nous permet de connaître la première clé utilisée.

## Concept

Reproduce the documented solution for Hackllebarde ransomware [4/4] and recover the flag.

## Objective

Reproduce the documented solution for Hackllebarde ransomware [4/4] and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Comment fonctionne le générateur
- Solution

## Tools

python, file, pycryptodome

## Phases

### analysis: Comment fonctionne le générateur

Le générateur est initialisé avec initstate(seed, array, 27);. Ne connaissant pas la fonction, je suis allé regarder les sources. Initialize the state information in the given array of N bytes for future random number generation. Based on the number of bytes we are given, and the break values for the different R.N.G.'s, we choose the best (largest) one we can and set things up for it. Ici, la valeur donnée est 27. Or, les break values sont 8, 32, 64, 128, 256. Cela signifie donc qu'on a un génér

```c
if (buf->rand_type == TYPE_0)
{
    int32_t val = ((state[0] * 1103515245U) + 12345U) & 0x7fffffff;
    state[0] = val;
    *result = val;
}
```

### exploitation: Solution

Je pensais avoir besoin de faire un brute force pour avoir l'intégralité du state (puisqu'on utilise que 4 bytes), mais en fait le state fait 4 bytes. Donc l'exploit est immédiat: Flag:

```python
from Crypto.Util.number import bytes_to_long, long_to_bytes

with open("flag.pdf.enc", "rb") as f:
    encrypted = f.read()

# Copie en Python du LCG
def rand(state):
    return (1103515245*state + 12345) & 0x7fffffff

# Décrypte une fois le state trouvé
def decrypt(state):
    with open("flag_dec.pdf", "wb") as f:
        for i in range(0,len(encrypted),4):
            key = long_to_bytes(state).rjust(4, b'\x00')
            for j in range(4):
                f.write(bytes([encrypted[i+j] ^ key[3-j]]))
            state = rand(state)

# Calcul du state initial:
ptxt = b"%PDF"
key = [0] * 4
for j in range(4):
    key[3-j] = encrypted[j] ^ ptxt[j]
key = bytes_to_long(bytes(key))

decrypt(key)
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `404CTF2022/Crypto/Ransomware4.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Crypto/Ransomware4.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
