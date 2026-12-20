# A l'envers

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7D66E228FFAFA396`
> Repository: AnouarVision/ctf-writeups
> Original path: FCSC/2022/Misc/AL'Envers/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/FCSC/2022/Misc/AL'Envers/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Connectez-vous au service distant et pour chaque chaîne de caractères reçue, vous devez renvoyer la chaîne de caractères contenant les caractères dans l’ordre inverse. Exemple : pour la chaîne ANSSI, vous devez renvoyer ISSNA (note : le respect de la casse est important). The server sends strings prefixed by >>> and expects them back reversed (case-sensitive). Rounds increase progressively: short words (e.g. ANSSI) up to random 32+ character strings. Manual completion is infeasible due to latency and the number of required rounds.

## Concept

Connectez-vous au service distant et pour chaque chaîne de caractères reçue, vous devez renvoyer la chaîne de caractères contenant les caractères dans l’ordre inverse. Exemple : pour la chaîne ANSSI, vous devez renvoyer ISSNA (note : le respect de la casse est important). The server sends strings prefixed by >>> and expects them back reversed (case-sensitive). Rounds increase progressively: short words (e.g. ANSSI) up to random 32+ character strings. Manual completion is infeasible due to latency and the number of required rounds.

## Objective

Reproduce the documented solution for A l'envers and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Initial reconnaissance
- 3. Exploit

## Tools

netcat, python, pwntools, strings

## Phases

### recon: 1. Initial reconnaissance

Manual connection with nc to fingerprint the protocol: Protocol identified: Server sends >>> Client must reply with Server replies Well done, continue! and advances to next round Wrong or too slow response → Ooops. Bye bye. After N correct rounds → flag

```bash
nc localhost 4000
>>> ANSSI
ISSNA
Well done, continue!
>>> Agence
ecnegA
Well done, continue!
...
Ooops. Bye bye.
```

### exploitation: 3. Exploit

Example exploit output:

```python
#!/usr/bin/env python3
from pwn import *

conn = remote("localhost", 4000)

while True:
    line = conn.recvline().decode().strip()
    if line.startswith(">>> "):
        conn.sendline(line[4:][::-1].encode())
    elif "FCSC{" in line:
        print(line)
        break
    elif "Bye" in line:
        break

conn.close()
```

**Expected:** [+] Opening connection to localhost on port 4000: Done
FCSC{...}
[*] Closed connection to localhost port 4000

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `FCSC/2022/Misc/AL'Envers/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/FCSC/2022/Misc/AL'Envers/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
