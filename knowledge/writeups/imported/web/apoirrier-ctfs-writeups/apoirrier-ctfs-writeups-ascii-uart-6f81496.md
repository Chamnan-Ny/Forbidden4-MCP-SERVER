# ASCII UART

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-190785A62BD06756`
> Repository: apoirrier/CTFs-writeups
> Original path: BrigitteFriang/ASCII_UART.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/BrigitteFriang/ASCII_UART.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

N'étant pas familier avec le protocole UART, je me renseigne sur le web. Le premier résultat explique très bien le protocole. L'image la plus importante est la suivante: Par défaut, la ligne est en haut voltage (bit 1). Puis quand un paquet arrive, le ligne devient basse: c'est le start bit. Suivent ensuite 5 à 9 bits de data, puis un partity bit qui agit comme code de validation, et enfin au moins un stop bit (un bit en voltage haut). Le parity bit contient le XOR de tous les data bits du paquet. Cependant, un bit UART ne correspond pas à un bit de notre fichier ascii_uart.raw dont la fréquence d'échantillonnage est probablement beaucoup plus élevée. L'objectif est d'abord de trouver cette

## Concept

Reproduce the documented solution for ASCII UART and recover the flag.

## Objective

Reproduce the documented solution for ASCII UART and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/3 snippets parsed; none executed.

## Indicators

- Fréquence d'échantillonnage
- Fréquence d'échantillonnage (command 2)
- Automatiser le décryptage

## Tools

python

## Phases

### analysis: Fréquence d'échantillonnage

En parcourant les bytes du fichier grâce à la commande hexdump -C ascii_uart.raw, j'observe qu'il y a des successions de groupes de bytes qui ont l'air de nature différente: les bytes au dessus et en dessous de 0x80. Pour vérifier cela, je trace un graphe des bytes avec Python: J'obtiens bien deux types de bytes. Comme le sujet indique que les bytes sont sur 8 bits signés, ceux supérieurs à 127 sont en fait négatifs et ceux inférieurs sont positifs. Cela concorde probablement avec le fait que la

```python
import matplotlib.pyplot as plt
import numpy as np

with open("ascii_uart.raw", 'rb') as f:
    data = f.read()

plt.figure()
plt.plot(list(range(len(data))), list(data))
plt.show()
```

### analysis: Fréquence d'échantillonnage (command 2)

En parcourant les bytes du fichier grâce à la commande hexdump -C ascii_uart.raw, j'observe qu'il y a des successions de groupes de bytes qui ont l'air de nature différente: les bytes au dessus et en dessous de 0x80. Pour vérifier cela, je trace un graphe des bytes avec Python: J'obtiens bien deux types de bytes. Comme le sujet indique que les bytes sont sur 8 bits signés, ceux supérieurs à 127 sont en fait négatifs et ceux inférieurs sont positifs. Cela concorde probablement avec le fait que la

```python
data = [1 if x <= 127 else 0 for x in data]
```

### analysis: Automatiser le décryptage

Le code python suivant automatise le décodage. Tant que la ligne est à 1, on continue. Puis quand elle passe à 0, on vérifie si on a bien un startbit, et si c'est le cas on le décrypte. Si le bit de parité n'est pas correct, on drop complètement le paquet. Le programme nous écrit le flag. Flag: <REDACTED_FLAG>

```python
import matplotlib.pyplot as plt
import numpy as np

import os
dir_path = os.path.dirname(os.path.realpath(__file__))
os.chdir(dir_path)
print(os.getcwd())

with open("ascii_uart.raw", 'rb') as f:
    data = f.read()

data = [1 if x = len(data):
        print()
        break
    
    # start bit
    b = int(np.round(np.average(data[i:i+PERIOD])))
    if b != 0:
        # Faux start bit
        i += 1
        continue
    i += PERIOD

    # data
    parity = 0
    s = 0
    for j in range(8):
        b = int(np.round(np.average(data[i:i+PERIOD])))
        parity += b
        s += (b << j)
        i += PERIOD

    # Parity bit
    b = int(np.round(np.average(data[i:i+PERIOD])))
    if b != parity % 2: #Parity bit incorrect
        i += (2*PERIOD)
        continue
    i += PERIOD

    # Stop bit
    b = int(np.round(np.average(data[i:i+PERIOD])))
    i += PERIOD
    if b == 1:
        print(chr(s), end="")
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `BrigitteFriang/ASCII_UART.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/BrigitteFriang/ASCII_UART.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
