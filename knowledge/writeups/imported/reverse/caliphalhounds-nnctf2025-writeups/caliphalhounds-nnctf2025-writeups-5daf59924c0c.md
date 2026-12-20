# Flaagcrypt

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-502B33F6EFC475C4`
> Repository: CaliphalHounds/nnctf2025_writeups
> Original path: rev/Flaagcrypt/solver/writeup.md
> Source: https://github.com/CaliphalHounds/nnctf2025_writeups/blob/6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692/rev/Flaagcrypt/solver/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

He desarrollado mi primer malware, sin embargo, este está diseñado para ser la peor pesadilla de un jugador de CTFs. Flag que vea el malware, flag que se merienda. ¿Podrás sacar la flag del malware? Nota: Este malware va a intentar encriptar todos los ficheros que tengan la palabra 'flag' en el nombre, en la misma carpeta en la que se encuentra el malware. Se recomienda precaución a la hora de ejecutarlo. No es recursivo buscando ficheros.

## Concept

He desarrollado mi primer malware, sin embargo, este está diseñado para ser la peor pesadilla de un jugador de CTFs. Flag que vea el malware, flag que se merienda. ¿Podrás sacar la flag del malware? Nota: Este malware va a intentar encriptar todos los ficheros que tengan la palabra 'flag' en el nombre, en la misma carpeta en la que se encuentra el malware. Se recomienda precaución a la hora de ejecutarlo. No es recursivo buscando ficheros.

## Objective

Reproduce the documented solution for Flaagcrypt and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Archivos
- Obtención de la flag
- Obtención de la flag (command 2)

## Tools

curl, python

## Phases

### analysis: Archivos

flagcrypt

**Expected:** Binario ELF

### flag_recovery: Obtención de la flag

Con lo anterior, procedimos a realizar peticiones al servidor. Una solicitud sin cabeceras a https://challs.caliphalhounds.com:22833/asdow90qwmfuisd devuelve un error 404. Añadiendo las cabeceras que se ven en el binario, nos devuelve la siguiente: ddi~lqF>Uif>|9Uy;9gzXoUoY~_|EEUk{_CCC++;;+;w Aplicando el XOR con 0xA: flag: <REDACTED_FLAG>

```python
endpoint = "asdow90qwmfuisd"
url = decoded_url + endpoint

user_agent = ""

headers = {
    "Content-Type": "application/json",
    "hfhasiw0sd": "reject",
    "flag1": "damela",
    "flag----2": "damelaflag",
    "flag3": "flagplis",
    "flag-4": "flag_portfalplis",
    "flag89": "damelflag",
    "flag-6": "daniel",
    "xx---flag69---xx": "Mira mama, estoy en la tele",
    "User-Agent": user_agent
}

import requests

resp = requests.get(url, headers=headers)
flag_enc = resp.text
print(flag_enc)
```

### flag_recovery: Obtención de la flag (command 2)

Con lo anterior, procedimos a realizar peticiones al servidor. Una solicitud sin cabeceras a https://challs.caliphalhounds.com:22833/asdow90qwmfuisd devuelve un error 404. Añadiendo las cabeceras que se ven en el binario, nos devuelve la siguiente: ddi~lqF>Uif>|9Uy;9gzXoUoY~_|EEUk{_CCC++;;+;w Aplicando el XOR con 0xA: flag: <REDACTED_FLAG>

```python
host_obf = [ 0x1, 0x10, 0x3, 0x15, 0x3, 0x17, 0x1d, 0x50, 0x6, 0x12, 0xd, 0x8, 0x0, 0x40, 0x9, 0x0, 0x7, 0x1a, 0x1e, 0x19, 0x5, 0x8, 0x50, 0xb, 0x47, 0x57, 0xe, 0x17, 0x48, 0xa, 0x5, 0x5e, 0xe, 0xa, 0xb, 0x5e, 0x52, 0x40, 0x4b ]
key = "idwe9823nsadsnjaksnqdd8d29jdfij3489fasdpkwdkoqk2390kasd"

decoded_url = "".join([ chr(url_char ^ ord(key[i])) for i, url_char in enumerate(host_obf) ])

endpoint = "asdow90qwmfuisd"
url = decoded_url + endpoint

print(url)

user_agent = ""

headers = {
    "Content-Type": "application/json",
    "hfhasiw0sd": "reject",
    "flag1": "damela",
    "flag----2": "damelaflag",
    "flag3": "flagplis",
    "flag-4": "flag_portfalplis",
    "flag89": "damelflag",
    "flag-6": "daniel",
    "Xx-Skibidi-Xx": "Mira mama, estoy en la tele",
    "User-Agent": user_agent
}

import requests

url = f'http://localhost:5000/{endpoint}'
resp = requests.get(url, headers=headers)
flag_enc = resp.text
print(flag_enc)

flag_key = 0x0A

decoded_flag = "".join([ chr(ord(char_flag) ^ flag_key) for char_flag in flag_enc ])
print(decoded_flag)
```

## Source

- Repository: `CaliphalHounds/nnctf2025_writeups`
- Path: `rev/Flaagcrypt/solver/writeup.md`
- Commit: `6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692`
- URL: https://github.com/CaliphalHounds/nnctf2025_writeups/blob/6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692/rev/Flaagcrypt/solver/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
