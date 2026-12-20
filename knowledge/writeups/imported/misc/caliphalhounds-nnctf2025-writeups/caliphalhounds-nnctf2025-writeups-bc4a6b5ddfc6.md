# Quantum Beauty

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-33EC055BE997F798`
> Repository: CaliphalHounds/nnctf2025_writeups
> Original path: misc/Quantum_Beauty/solver/writeup.md
> Source: https://github.com/CaliphalHounds/nnctf2025_writeups/blob/6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692/misc/Quantum_Beauty/solver/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Una vez dije que la belleza es como un lienzo en blanco, esperando ser pintado con las perspectivas de cada mirada... Pues ahora, más que nunca, esa belleza late como un lienzo hecho de probabilidades. Sus capas guardan silencios y pequeños ruidos, pinceladas que apenas rozan la superficie y dejan, entre pliegues y sombras, señales para quien sabe mirar.

## Concept

Una vez dije que la belleza es como un lienzo en blanco, esperando ser pintado con las perspectivas de cada mirada... Pues ahora, más que nunca, esa belleza late como un lienzo hecho de probabilidades. Sus capas guardan silencios y pequeños ruidos, pinceladas que apenas rozan la superficie y dejan, entre pliegues y sombras, señales para quien sabe mirar.

## Objective

Reproduce the documented solution for Quantum Beauty and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Archivos
- Iterando sobre los qubits

## Tools

python, file, pycryptodome

## Phases

### analysis: Archivos

chall.py circuit.qpy

```python
from qiskit import QuantumCircuit, QuantumRegister, qpy
from PIL import Image
import math

def neqr_encode(image, flag):
    width, height = image.size
    pixels = list(image.getdata())
    assert width == height
    n = int(math.log2(width))
    
    qr_color = QuantumRegister(8)
    qr_position = QuantumRegister(2*n)
    qr_aux = QuantumRegister(2*n - 2)
    
    qc = QuantumCircuit(qr_color, qr_position, qr_aux)

    for qb in qr_position:
        qc.h(qb)

    for Y in range(2**n):
        for X in range(2**n):
            pixel = format(Y, f'0{n}b') + format(X, f'0{n}b')
            
            for i, bit in enumerate(pixel):
                if bit == '0':
                    qc.x(qr_position[i])

            pixel_bits = format(pixels[Y * width + X], f'08b')

            for i in range(8):
                if i == 0 and flag != "":
                    bit = flag[0]
                    flag = flag[1:]
                else:
                    bit = pixel_bits[7 - i]

                if bit == '1':
                    qc.mcx(qr_position, qr_color[i], qr_aux)
            
            for i, bit in enumerate(pixel):
                if bit == '0':
                    qc.x(qr_position[i])

    return qc

def main():
    image = Image.open('beauty.png').convert('L')

    with open('flag.txt', 'rb') as file:
        flag = file.read()

    qc = neqr_encode(image, ''.join(format(byte, '08b') for byte in flag))

    with open('circuit.qpy', 'wb') as file:
        qpy.dump(qc, file)

if __name__ == '__main__':
    main()
```

**Expected:** Circuito cuántico codificado con Qiskit.

### analysis: Iterando sobre los qubits

Para extraer los bits de la flag, debemos seguir los siguientes pasos: Saltar todas las puertas h, ya que son la preparación inicial en la que se ponen en superposición los qubits de posición y no contienen información relevante. Analizar cada bloque correspondiente a un píxel. Dentro de cada bloque se encuentra primero una serie de compuertas x que sirven para invertir los qubits de posición cuando hace falta seleccionar los píxeles con coordenadas que contienen ceros. Se ignoran. Aquí llega el

```python
from qiskit import qpy
from Crypto.Util.number import long_to_bytes

with open("circuit.qpy", "rb") as file:
    qc = qpy.load(file)[0]

qr_color, qr_position, qr_aux = qc.qregs

flag = ""
i = 0
while i < len(qc.data) and qc.data[i][0].name == 'h':
        i += 1

while i < len(qc.data):
        while i < len(qc.data) and qc.data[i][0].name == 'x' and qc.data[i][1][0] in set(qr_position):
            i += 1

        if i < len(qc.data) and qc.data[i][0].name == 'mcx' and qc.data[i][1][-1] == qr_color[0]:
            flag += '1'
            i += 1
        else:
            flag += '0'

        while i < len(qc.data) and qc.data[i][0].name == 'mcx':
            i += 1

        while i < len(qc.data) and qc.data[i][0].name == 'x' and qc.data[i][1][0] in set(qr_position):
            i += 1

flag = flag[:100*8]
print(long_to_bytes(int(flag, 2)))
```

## Source

- Repository: `CaliphalHounds/nnctf2025_writeups`
- Path: `misc/Quantum_Beauty/solver/writeup.md`
- Commit: `6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692`
- URL: https://github.com/CaliphalHounds/nnctf2025_writeups/blob/6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692/misc/Quantum_Beauty/solver/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
