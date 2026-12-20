# Convocatoria Extraordinaria

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-91EA7AFBE1788D86`
> Repository: CaliphalHounds/nnctf2025_writeups
> Original path: hardware_rf/Convocatoria_Extraordinaria/solver/writeup.md
> Source: https://github.com/CaliphalHounds/nnctf2025_writeups/blob/6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692/hardware_rf/Convocatoria_Extraordinaria/solver/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Mientras seguíamos desempolvando cajas del desván, encontramos un sobre arrugado con un título en letras rojas: "Ejercicio de Admisión – Convocatoria Extraordinaria 2002”. Dentro había un diagrama extraño: un circuito hecho con transistores, cables y ocho entradas, como si formara un auténtico laberinto electrónico. Al final del esquema, una única salida. Me contó que cuando era joven, este circuito se usaba como ejercicio base para superar la asignatura de "Fundamentos y Estructura de Computadores". Según él, resolverlo era casi un hito de superación, ya que conseguías superar una de las peores asignaturas de la carrera. Como mi tío sabe que tengo el título de ingeniero informático recién s

## Concept

Mientras seguíamos desempolvando cajas del desván, encontramos un sobre arrugado con un título en letras rojas: "Ejercicio de Admisión – Convocatoria Extraordinaria 2002”. Dentro había un diagrama extraño: un circuito hecho con transistores, cables y ocho entradas, como si formara un auténtico laberinto electrónico. Al final del esquema, una única salida. Me contó que cuando era joven, este circuito se usaba como ejercicio base para superar la asignatura de "Fundamentos y Estructura de Computadores". Según él, resolverlo era casi un hito de superación, ya que conseguías superar una de las peores asignaturas de la carrera. Como mi tío sabe que tengo el título de ingeniero informático recién s

## Objective

Reproduce the documented solution for Convocatoria Extraordinaria and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Archivos
- Simplificación del circuito
- Simplificación del circuito (command 2)

## Tools

python

## Phases

### analysis: Archivos

laberinto.png inputs.csv

Documented artifact:
A,B,C,D,E,F,G,H
0,1,1,1,1,1,1,0
0,0,0,1,0,0,1,1
1,1,0,1,1,1,1,0
0,0,0,1,1,1,0,0
0,1,0,1,1,1,1,0
0,1,1,0,0,0,1,0
1,0,1,1,0,1,0,1

...

### analysis: Simplificación del circuito

Si nos fijamos, a la izquierda contamos con 7 bloques bien definidos con la siguiente lógica combinacional: $$ \text{XOR}(A,B) = (A \land \lnot B) \lor (\lnot A \land B) $$ Esta expresión lógica corresponde con una representación de la puerta lógica XOR como suma de productos. Teniendo esto en mente, el circuito se puede simplificar aún más: Una vez reducido el número de puertas lógicas, podemos emular el comportamiento del circuito en Python. Sin embargo, aún es posible simplificarlo más. A raí

```python
import csv

def parity(bits):
    return sum(bits) % 2

def majority3(a, b, c):
    return 1 if (a + b + c) >= 2 else 0

def binary_to_text(binario):
    chars = [chr(int(binario[i:i+8], 2)) for i in range(0, len(binario), 8)]
    return ''.join(chars)

def main():
    filename = "entradas.csv"
    bin_result = ""

    with open(filename, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:

            A = int(row['A'])
            B = int(row['B'])
            C = int(row['C'])
            D = int(row['D'])
            E = int(row['E'])
            F = int(row['F'])
            G = int(row['G'])
            H = int(row['H'])

            bits = [A, B, C, D, E, F, G, H]
            p = parity(bits)
            salida = majority3(A, H, p)
            bin_result += str(salida)

    print(f"\n[!] Binario en bruto: {bin_result}")
    print(f"\n[!] Mensaje final: {binary_to_text(bin_result)}")

if __name__ == "__main__":
    main()
```

**Expected:** ❯ python script.py

[!] Mensaje final: Beep, beeep, beeeeeeep ¡Enhorabuena! Has demostrado ser capaz de aprobar la asignatura de "Fundamentos y Estructura de Computadores". Espero que al menos hayas repasado qué son y cómo funcionan las puertas lógicas, la paridad de bits y la importancia de las funciones de mayoría. Has pasado la prueba, la flag es tuya <REDACTED_FLAG> beeeeeeep, beeep, beep.

### analysis: Simplificación del circuito (command 2)

Si nos fijamos, a la izquierda contamos con 7 bloques bien definidos con la siguiente lógica combinacional: $$ \text{XOR}(A,B) = (A \land \lnot B) \lor (\lnot A \land B) $$ Esta expresión lógica corresponde con una representación de la puerta lógica XOR como suma de productos. Teniendo esto en mente, el circuito se puede simplificar aún más: Una vez reducido el número de puertas lógicas, podemos emular el comportamiento del circuito en Python. Sin embargo, aún es posible simplificarlo más. A raí

```python
import pandas as pd

def calculate_F(A, B, C, D, E, F, G, H):
    xor_all = A ^ B ^ C ^ D ^ E ^ F ^ G ^ H
    output = ((xor_all & H) | (A & H)) | (A & xor_all)
    return output

def binary_to_text(binario):
    chars = [chr(int(binario[i:i+8], 2)) for i in range(0, len(binario), 8)]
    return ''.join(chars)

def main():
    df = pd.read_csv("inputs.csv")

    bits = ""
    for _, row in df.iterrows():
        A, B, C, D, E, F, G, H = [int(x) for x in row]
        output = calculate_F(A, B, C, D, E, F, G, H)
        bits += str(output)

    print(f"\n[!] Binario en bruto: {bits}")

    flag = binary_to_text(bits)
    print(f"\n[!] Mensaje final: {flag}")

if __name__ == "__main__":
    main()
```

**Expected:** ❯ python script.py

[!] Mensaje final: Beep, beeep, beeeeeeep ¡Enhorabuena! Has demostrado ser capaz de aprobar la asignatura de "Fundamentos y Estructura de Computadores". Espero que al menos hayas repasado qué son y cómo funcionan las puertas lógicas, la paridad de bits y la importancia de las funciones de mayoría. Has pasado la prueba, la flag es tuya <REDACTED_FLAG> beeeeeeep, beeep, beep.

## Source

- Repository: `CaliphalHounds/nnctf2025_writeups`
- Path: `hardware_rf/Convocatoria_Extraordinaria/solver/writeup.md`
- Commit: `6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692`
- URL: https://github.com/CaliphalHounds/nnctf2025_writeups/blob/6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692/hardware_rf/Convocatoria_Extraordinaria/solver/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
