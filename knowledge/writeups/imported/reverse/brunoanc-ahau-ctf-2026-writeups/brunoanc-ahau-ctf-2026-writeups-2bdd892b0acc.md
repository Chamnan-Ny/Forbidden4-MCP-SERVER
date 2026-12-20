# Quejas parce

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-35FBFFA1CF0C8189`
> Repository: brunoanc/ahau-ctf-2026-writeups
> Original path: reversing/quejas_parce/quejas_parce.md
> Source: https://github.com/brunoanc/ahau-ctf-2026-writeups/blob/3353491bacd5d51ee07ece74b7aea4c624d7bca8/reversing/quejas_parce/quejas_parce.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Este tipo de retos normalmente no vienen con flag incluida, eso o al creador se le olvidó meter la buena.

## Concept

Este tipo de retos normalmente no vienen con flag incluida, eso o al creador se le olvidó meter la buena.

## Objective

Reproduce the documented solution for Quejas parce and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Análisis
- Análisis (command 2)
- Análisis (command 3)
- Extracción

## Tools

python

## Phases

### analysis: Análisis

Primero ejecutamos el programa para observar su comportamiento: La salida fue: Esta flag, por supuesto, no es la real, así que continuamos con el análisis. Analizando el ejecutable encontramos que se trata de un PE de 32 bits. Buscando datos interesantes encontramos un bloque de 38 bytes cifrados: El programa los descifra mediante las siguientes operaciones, comenzando con el estado 0xC0FFEE11: Reproduciendo este algoritmo obtenemos exactamente la flag falsa del inicio: Siguiendo el flujo vemos

```bash
WINEDEBUG=-all wine quejas_parce.exe
```

**Expected:** e6 84 59 b1 37 fd 55 76 80 7b 6f c8 30 cd 95 f8
20 d1 fb a8 5f e8 37 0b 6f c4 6a a9 c2 b5 8b fe
e2 3b de 19 b0 b4

### analysis: Análisis (command 2)

Primero ejecutamos el programa para observar su comportamiento: La salida fue: Esta flag, por supuesto, no es la real, así que continuamos con el análisis. Analizando el ejecutable encontramos que se trata de un PE de 32 bits. Buscando datos interesantes encontramos un bloque de 38 bytes cifrados: El programa los descifra mediante las siguientes operaciones, comenzando con el estado 0xC0FFEE11: Reproduciendo este algoritmo obtenemos exactamente la flag falsa del inicio: Siguiendo el flujo vemos

Documented artifact:
20 211 196  67  90 117
 89  76 157 248 183 179
191  38 242 243  61 153
128 169  44   9 147 186
245  86  56  68 208  84
 52  69   1  90 153  13
<REDACTED_FLAG>
Fin del programa.

**Expected:** e6 84 59 b1 37 fd 55 76 80 7b 6f c8 30 cd 95 f8
20 d1 fb a8 5f e8 37 0b 6f c4 6a a9 c2 b5 8b fe
e2 3b de 19 b0 b4

### analysis: Análisis (command 3)

Primero ejecutamos el programa para observar su comportamiento: La salida fue: Esta flag, por supuesto, no es la real, así que continuamos con el análisis. Analizando el ejecutable encontramos que se trata de un PE de 32 bits. Buscando datos interesantes encontramos un bloque de 38 bytes cifrados: El programa los descifra mediante las siguientes operaciones, comenzando con el estado 0xC0FFEE11: Reproduciendo este algoritmo obtenemos exactamente la flag falsa del inicio: Siguiendo el flujo vemos

```c
state = state * 0x41c64e6d + 0x3039;
plain[i] = cipher[i] ^ ((state >> 16) & 0xff);
```

**Expected:** e6 84 59 b1 37 fd 55 76 80 7b 6f c8 30 cd 95 f8
20 d1 fb a8 5f e8 37 0b 6f c4 6a a9 c2 b5 8b fe
e2 3b de 19 b0 b4

### analysis: Extracción

El bloque cifrado utilizado por hotpath contiene los siguientes 39 bytes: Para reproducir el descifrado necesitamos el valor de QueryPerformanceFrequency(). Escribí un programa rápido para probarlo: Tras compilar y correr: La salida fue: Teniendo este valor, podemos intentar descifrar los bytes directamente: Al ejecutar el script, obtenemos la flag correcta.

```c
#include 
#include 

int main(void) {
    LARGE_INTEGER freq;

    QueryPerformanceFrequency(&freq);
    printf("%lld\n", freq.QuadPart);

    return 0;
}
```

**Expected:** 06 f9 cf 62 08 ae 7a 81 c5 fa 78 90 77 ca d2 0c
dc 45 f2 6d f5 88 49 9b 96 13 10 85 df 2b f4 09
fc 5a 7f 42 8f ba 81
...
10000000

### analysis: Extracción (command 2)

El bloque cifrado utilizado por hotpath contiene los siguientes 39 bytes: Para reproducir el descifrado necesitamos el valor de QueryPerformanceFrequency(). Escribí un programa rápido para probarlo: Tras compilar y correr: La salida fue: Teniendo este valor, podemos intentar descifrar los bytes directamente: Al ejecutar el script, obtenemos la flag correcta.

```bash
i686-w64-mingw32-gcc qpf.c -o qpf.exe
WINEDEBUG=-all wine qpf.exe
```

**Expected:** 06 f9 cf 62 08 ae 7a 81 c5 fa 78 90 77 ca d2 0c
dc 45 f2 6d f5 88 49 9b 96 13 10 85 df 2b f4 09
fc 5a 7f 42 8f ba 81
...
10000000

### analysis: Extracción (command 3)

El bloque cifrado utilizado por hotpath contiene los siguientes 39 bytes: Para reproducir el descifrado necesitamos el valor de QueryPerformanceFrequency(). Escribí un programa rápido para probarlo: Tras compilar y correr: La salida fue: Teniendo este valor, podemos intentar descifrar los bytes directamente: Al ejecutar el script, obtenemos la flag correcta.

```python
freq = 10_000_000
state = freq ^ 0xDE584819

encrypted = bytes.fromhex(
    "06 f9 cf 62 08 ae 7a 81 c5 fa 78 90 77 ca d2 0c "
    "dc 45 f2 6d f5 88 49 9b 96 13 10 85 df 2b f4 09 "
    "fc 5a 7f 42 8f ba 81"
)

plaintext = bytearray()

for byte in encrypted:
    state = (state * 0x41C64E6D + 0x3039) & 0xffffffff
    plaintext.append(byte ^ ((state >> 16) & 0xff))

print(plaintext.decode())
```

**Expected:** 06 f9 cf 62 08 ae 7a 81 c5 fa 78 90 77 ca d2 0c
dc 45 f2 6d f5 88 49 9b 96 13 10 85 df 2b f4 09
fc 5a 7f 42 8f ba 81
...
10000000

## Source

- Repository: `brunoanc/ahau-ctf-2026-writeups`
- Path: `reversing/quejas_parce/quejas_parce.md`
- Commit: `3353491bacd5d51ee07ece74b7aea4c624d7bca8`
- URL: https://github.com/brunoanc/ahau-ctf-2026-writeups/blob/3353491bacd5d51ee07ece74b7aea4c624d7bca8/reversing/quejas_parce/quejas_parce.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
