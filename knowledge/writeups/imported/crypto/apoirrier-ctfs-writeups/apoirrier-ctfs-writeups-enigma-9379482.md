# Enigma

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0957F70F586F5E2C`
> Repository: apoirrier/CTFs-writeups
> Original path: 404CTF2022/Crypto/Enigma.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Crypto/Enigma.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 404 CTF 2022
**Difficulty:** 

## Description

On nous donne comme promis une implémentation en Python et une en C++, et on nous donne un indice concernant l'indice de coïncidence. D'abord un petit rappel sur le fonctionnement d'Enigma (en particulier la machine M3). Enigma est une machine composée d'un clavier et d'une série de lampes. Lorsqu'on appuie sur une touche du clavier, une série de mécanismes s'enclenche et permet d'allumer l'une des lampe, qui correspond à la lettre chiffrée. Enigma permet donc ainsi un chiffrement polyalphabétique: les lettres sont chiffrées une par une, avec une clé différente pour chaque lettre. Le mécanisme de la machine est composé de: 3 rotors (Walzen), un réflecteur (Umkehrwalze), un tableau de connections (Eintrittswalze). Il y a le choix parmi 5 rotors (notés I, II, III, IV, V), et le mécanisme interne de chaque rotor peut avoir 26 positions (Ringstellung). Il y a également le choix parmi 2 réfle

## Concept

Reproduce the documented solution for Enigma and recover the flag.

## Objective

Reproduce the documented solution for Enigma and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Cryptanalyse
- Trouver le plugboard

## Tools

python, radare2

## Phases

### analysis: Cryptanalyse

Grâce à cet article, j'ai appris qu'on pouvait décorréler la recherche de la configuration des rotors et réflecteur avec la recherche du tableau de connections. En effet, l'argument est que le tableau de connections n'effectue qu'une substitution des lettres, ce qui permet d'utiliser l'indice de coïncidence pour trouver la bonne configuration des rotors et réflecteur. Par ailleurs, le code Python donné nous fournit le Ringstellung utilisé pour chaque rotor, dans le 3e membre du triplet: Ainsi, l

```python
from enigma import *
import itertools

TEXT = open("chiffre.txt").read().strip()
TEXT = TEXT[:500] # Pour accélerer le calcul, je ne prends que les 500 premiers caractères, ce qui est probablement largement suffisant pour l'indice de coïncidence
limit = 0.045 # Je ne prends que les solutions ayant un indice de coïncidence plus élevé.
N2 = float(len(TEXT) * (len(TEXT) - 1))
limit_int = int(limit*N2)

def coincidence(text):
    occurences = [0] * 26
    for c in text:
        occurences[ord(c) - ord('A')]+=1
    n = 0
    for x in occurences:
        n += x*(x-1)
    return n

# La fonction suivante décrypte le message avec les paramètres donnés en argument et retourne l'indice de coïncidence
def test_config(reflector_type, left_rotor_type, middle_rotor_type, right_rotor_type,
                left_rotor_config, middle_rotor_config, right_rotor_config,
			    left_rotor_initial, middle_rotor_initial, right_rotor_initial, plugboard):
    l_rotor = Rotor(left_rotor_type, left_rotor_config, left_rotor_initial)
    m_rotor = Rotor(middle_rotor_type, middle_rotor_config, middle_rotor_initial)
    r_rotor = Rotor(right_rotor_type, right_rotor_config, right_rotor_initial)

    ref = Reflector(reflector_type)

    plug = Plugboard(plugboard)

    e = Enigma(l_rotor, m_rotor, r_rotor, ref, plug)
    c = e.encrypt(TEXT)
    return coincidence(c)

# Test de toutes les configurations
def all_configs():
    rotors = [R1, R2, R3, R4, R5]
    reflectors = [B, C]

    for reflector in [reflectors[0]]:
        for left_rotor_type in [rotors[3]]:
            for middle_rotor_type in rotors:
                if left_rotor_type == middle_rotor_type:
                    continue
                for right_rotor_type in rotors:
                    if left_rotor_type == right_rotor_type or middle_rotor_type == right_rotor_type:
                        continue
                    print("Configuration:", left_rotor_type[0], middle_rotor_type[0], right_rotor_type[0])
                    for letters in itertools.product(alphabet, repeat=3):
                        current = test_config(reflector, left_rotor_type, middle_rotor_type, right_rotor_type,
                                              letters[0], letters[1], letters[2],
                                              left_rotor_type[2][0], middle_rotor_type[2][0], right_rotor_type[2][0], "")
                        if current > limit_int:
                            print(float(current)/N2, reflector, left_rotor_type[0], middle_rotor_type[0], right_rotor_type[0], letters)

all_configs()
```

**Expected:** R1 = \
    ("I",
     'EKMFLGDQVZNTOWYHXUSPAIBRCJ',
     ['Q'])
R2 = \
    ("II",
     'AJDKSIRUXBLHWTMCQGZNPYFVOE',
     ['E'])
R3 = \
    ("III",
     'BDFHJLCPRTXVZNYEIWGAKMUSQO',
     ['V'])
R4 = \
    ("IV",
     'ESOVPZJAYQUIRHXLNFTGKDCMWB',
     ['J'])
R5 = \
    ("V",
     'VZBRGITYUPSDNHLXAWMJQOFECK',
     ['Z'])

### analysis: Trouver le plugboard

Finalement, pour trouver le plugboard, j'essaie toutes les combinaisons de 2 lettres, et je prends l'indice de coïncidence le plus élevé. Cela me donne rapidement la combinaison RV, en revanche difficile de trouver la suivante avec cette méthode. Cependant, j'arrive déjà à distinguer du texte français: Un peu de guessing me donne le début: Flag:

**Expected:** URGENTNOUSAGIZXJLSANSTROISJOURSVOTRECOSXOKQPERALOISEAUDEMALHEURRZEFEKWIRMAISJAIMECETEXTEDUHZZVYCZUOAMBABGAPIGYBMAJTCAYORCAXDRAAGVDCBSBRGASWSDNJXXZHRDREJSXYMMNNMTIRPNJQKMBNWWKIRLEDUCATIONQUOIQUERKMHKQSJEUNEILSAVAITMODERERBDADTJSIONSILNAFFECTAITRIETXPCDKOULAITPOINTTOUJOURSALBYEERISONETSAVAITRESPECTEOMEOEHBLESSEDESHOMMESONETAJFZHQQNEDEVOIRQUAVECBEAUCOBXCNLERITILNINSULTATJAMAISDHQOIORAILLERIESACESPROPOSWMJUIKESSIROMPUSSITUMULTUEJHTROBMEDISANCESTEMERAIRESRMQREZCISIONSIGNORANTESACENONNGVPINADESGROSSIERESACEABIAGZUITDEPARO
...
URGENT NOUS AGIRONS DANS TROIS JOURS VOTRE CONTACT SERA L OISEAU DE MALHEUR ...

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `404CTF2022/Crypto/Enigma.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Crypto/Enigma.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
