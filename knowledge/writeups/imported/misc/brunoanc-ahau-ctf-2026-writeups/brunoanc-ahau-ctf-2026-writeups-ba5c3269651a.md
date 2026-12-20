# Casino del tiempo

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-76205673DBADC00F`
> Repository: brunoanc/ahau-ctf-2026-writeups
> Original path: ai/casino_del_tiempo/casino_del_tiempo.md
> Source: https://github.com/brunoanc/ahau-ctf-2026-writeups/blob/3353491bacd5d51ee07ece74b7aea4c624d7bca8/ai/casino_del_tiempo/casino_del_tiempo.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

En este casino los que predicen el futuro ganan. nc {target_ip} 5001

## Concept

En este casino los que predicen el futuro ganan. nc {target_ip} 5001

## Objective

Reproduce the documented solution for Casino del tiempo and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Análisis
- Análisis (command 2)
- Extracción
- Extracción (command 2)

## Tools

netcat, python

## Phases

### analysis: Análisis

Al conectarnos, el servidor muestra: Primero intenté conectarme varias veces, para verificar si aparecían los mismos 3 números iniciales. Así fue, por lo que podemos concluir que los números no dependían de un estado que cambiara en cada conexión, como el tiempo real actual. Intenté inicialmente poner números aleatorios, como 0, 0, 0, 0, 0. Descubrí que el servidor no valida los números uno por uno al introducirlos, lo hace hasta el final de introducir los cinco. Al fallar, el servidor proporcio

Documented artifact:
╔══════════════════════════════════════════╗
║           CASINO AHAU 2077           ║
╚══════════════════════════════════════════╝

Últimos resultados: 35, 10, 23

La casa te dará la flag si predices los próximos 5 números.
Introduce cinco números del 0 al 36, uno por uno.
Número 1/5
>

**Expected:** La casa gana. Checa el comando /tiempo e inténtalo otra vez.
...
Hora de apertura: 2026-08-27 05:28 UTC

### analysis: Análisis (command 2)

Al conectarnos, el servidor muestra: Primero intenté conectarme varias veces, para verificar si aparecían los mismos 3 números iniciales. Así fue, por lo que podemos concluir que los números no dependían de un estado que cambiara en cada conexión, como el tiempo real actual. Intenté inicialmente poner números aleatorios, como 0, 0, 0, 0, 0. Descubrí que el servidor no valida los números uno por uno al introducirlos, lo hace hasta el final de introducir los cinco. Al fallar, el servidor proporcio

```python
import random

base = 1787808480

for second in range(60):
    seed = base + second

    random.seed(seed)
    values = [random.randint(0, 36) for _ in range(3)]

    if values == [35, 10, 23]:
        print("Seed:", seed)
```

**Expected:** La casa gana. Checa el comando /tiempo e inténtalo otra vez.
...
Hora de apertura: 2026-08-27 05:28 UTC

### analysis: Extracción

Teniendo la seed, podemos encontrar los siguientes valores: Esto nos da: Por lo tanto, los siguientes números a introducir en el casino son 33, 25, 11, 23 y 18. Al conectarnos de nuevo e introducir estos números, el servidor regresó la flag.

```python
import random

random.seed(1787808536)

for _ in range(8):
    print(random.randint(0, 36))
```

### analysis: Extracción (command 2)

Teniendo la seed, podemos encontrar los siguientes valores: Esto nos da: Por lo tanto, los siguientes números a introducir en el casino son 33, 25, 11, 23 y 18. Al conectarnos de nuevo e introducir estos números, el servidor regresó la flag.

Documented artifact:
35
10
23
33
25
11
23
18

## Source

- Repository: `brunoanc/ahau-ctf-2026-writeups`
- Path: `ai/casino_del_tiempo/casino_del_tiempo.md`
- Commit: `3353491bacd5d51ee07ece74b7aea4c624d7bca8`
- URL: https://github.com/brunoanc/ahau-ctf-2026-writeups/blob/3353491bacd5d51ee07ece74b7aea4c624d7bca8/ai/casino_del_tiempo/casino_del_tiempo.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
