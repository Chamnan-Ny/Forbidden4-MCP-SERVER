# Chaotic Grace

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7BF1AEDD1FC5C098`
> Repository: CaliphalHounds/nnctf2025_writeups
> Original path: crypto/Chaotic_Grace/solver/writeup.md
> Source: https://github.com/CaliphalHounds/nnctf2025_writeups/blob/6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692/crypto/Chaotic_Grace/solver/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

¿Fractales? ¿Teoría del caos? Parecen conceptos interesantes para construir un PRNG. Nota: Los puntos base del fractal son coordenadas enteras y la constante μ se expresa con cuatro decimales.

## Concept

¿Fractales? ¿Teoría del caos? Parecen conceptos interesantes para construir un PRNG. Nota: Los puntos base del fractal son coordenadas enteras y la constante μ se expresa con cuatro decimales.

## Objective

Reproduce the documented solution for Chaotic Grace and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Archivos
- Archivos (command 2)
- Envolvente convexa
- Recuperando los vértices reales

## Tools

python, file, pycryptodome

## Phases

### analysis: Archivos

chall.py output.txt

```python
from random import random, randrange
from os import urandom
from hashlib import sha256
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
import matplotlib.pyplot as plt

from secret import B, mu

assert 0 < B[0][0] <= 2**32 and 0 < B[0][1] <= 2**32
assert 0 < B[1][0] <= 2**32 and 0 < B[1][1] <= 2**32
assert 0 < B[2][0] <= 2**32 and 0 < B[2][1] <= 2**32
assert 0 < mu <= 1

N_POINTS = 10000

def generate_initial_point():
    u, v = random(), random()
    w = 1 - u if u + v <= 1 else 2 - u - v
    u, v = (u, v) if u + v <= 1 else (1 - u, 1 - v)
    w = 1 - u - v

    x = int(u*B[0][0] + v*B[1][0] + w*B[2][0])
    y = int(u*B[0][1] + v*B[1][1] + w*B[2][1])
    return x, y

def next_state(P, r):
    x = P[0] + (B[r][0] - P[0])*mu
    y = P[1] + (B[r][1] - P[1])*mu
    return x, y

def draw_points(points):
    xs, ys = zip(*points)
    plt.figure(figsize=(10,10))
    plt.scatter(xs, ys, s=1)
    plt.axis('off')
    plt.savefig('points.png', dpi=1200)

with open("flag.txt", "rb") as file:
    flag = file.read()

points = []
P = generate_initial_point()
points.append(P)

for i in range(N_POINTS - 1):
    r = randrange(3)
    P = next_state(P, r)
    points.append(P)

draw_points(points)

P = next_state(P, r)
key = sha256(str(P).encode()).digest()[:16]
iv = urandom(16)
cipher = AES.new(key, AES.MODE_CBC, iv=iv)
ct = cipher.encrypt(pad(flag, 16))

with open("output.txt", "w") as file:
    file.write(f"points = {str(points)}\n")
    file.write(f"ct = {str(ct)}\n")
    file.write(f"iv = {str(iv)}")
```

**Expected:** output.

### analysis: Archivos (command 2)

chall.py output.txt

```python
points = [(4031530528, 309205180), (4045298586.473, 309138160.4258), (4045907867.145217, 321587493.15691185), (4039044277.904369, 316170076.06761026), (4035146445.574491, 313093524.9025959), (4032932866.5943537, 311346351.4959842), ...]
ct = b'\xc4o\xdb\x7f\xce`|z\x0e\xfa\xe7`\xed1\xf1\xc2\x0f\xd97$n\xb1m\xbf\x13\xea*1\xf16<Y\xa7Y\x86\xb2\xdb\x9ccG/\x10&\xf6\x7f\x1f\x0c\xdd'
iv = b'\xe4\x03I3\xfc\x86\n\xcc\x83\xfe5t$\xd5\x1e%'
```

**Expected:** output.

### analysis: Envolvente convexa

En matemáticas, se define la envolvente convexa de un conjunto de puntos como el menor conjunto convexo que lo contiene. En este ejercicio, sería una superficie parecida a un triángulo que contiene todos los puntos dados. Calculando la envolvente convexa se puede obtener una aproximación de los vértices $B_r$, necesarios para conseguir una aproximación de la constante $\mu$. Obteniendo los vértices y la constante, se podrían calcular los tres puntos candidatos finales. Uno de ellos será la clave

```python
points_np = np.array(points, dtype=np.float32)
hull = ConvexHull(points_np)
vertices = points_np[hull.vertices].astype(np.float32).reshape(-1, 1, 2)

_, B_est = minEnclosingTriangle(vertices)
B_est = B_est.reshape(3, 2).tolist()
```

### analysis: Recuperando los vértices reales

Una vez recuperada la $\mu$ exacta calcular los vértices reales es trivial: $$B_{r,x} = \<REDACTED_FLAG>}{\mu} + <REDACTED_FLAG>$$ $$B_{r,y} = \<REDACTED_FLAG>}{\mu} + <REDACTED_FLAG>$$ Para terminar, calculamos los siguientes tres puntos candidatos, derivamos de ellos la clave privada y desciframos la flag. flag: <REDACTED_FLAG>

```python
from scipy.spatial import ConvexHull
from cv2 import minEnclosingTriangle
import numpy as np
import math
from hashlib import sha256
from Crypto.Cipher import AES

points = [(4031530528, 309205180), (4045298586.473, 309138160.4258), (4045907867.145217, 321587493.15691185), (4039044277.904369, 316170076.06761026), (4035146445.574491, 313093524.9025959), (4032932866.5943537, 311346351.4959842), ...]

points_np = np.array(points, dtype=np.float32)
hull = ConvexHull(points_np)
vertices = points_np[hull.vertices].astype(np.float32).reshape(-1, 1, 2)

_, B_est = minEnclosingTriangle(vertices)
B_est = B_est.reshape(3, 2).tolist()

mus = []

for i in range(100):
    x0, y0 = points[i]
    x1, y1 = points[i+1]

    for B in B_est:
        Bx, By = B
        mux = (x1 - x0) / (Bx - x0)
        muy = (y1 - y0) / (By - y0)
        mus.append(round(mux, 4))
        mus.append(round(muy, 4))

mu = max(mus, key=mus.count)

B = []

for i in range(100):
    x0, y0 = points[i]
    x1, y1 = points[i+1]

    Bx = ((x1 - x0) / mu) + x0
    By = ((y1 - y0) / mu) + y0

    if [round(Bx), round(By)] not in B:
        B.append([round(Bx), round(By)])

def next_state(P, r):
    x = P[0] + (B[r][0] - P[0])*mu
    y = P[1] + (B[r][1] - P[1])*mu
    return x, y

ct = b'\xc4o\xdb\x7f\xce`|z\x0e\xfa\xe7`\xed1\xf1\xc2\x0f\xd97$n\xb1m\xbf\x13\xea*1\xf16<Y\xa7Y\x86\xb2\xdb\x9ccG/\x10&\xf6\x7f\x1f\x0c\xdd'
iv = b'\xe4\x03I3\xfc\x86\n\xcc\x83\xfe5t$\xd5\x1e%'

for r in range(3):
    key = sha256(str(next_state(points[-1], r)).encode()).digest()[:16]
    cipher = AES.new(key, AES.MODE_CBC, iv=iv)
    m = cipher.decrypt(ct)
    print(m)
```

## Source

- Repository: `CaliphalHounds/nnctf2025_writeups`
- Path: `crypto/Chaotic_Grace/solver/writeup.md`
- Commit: `6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692`
- URL: https://github.com/CaliphalHounds/nnctf2025_writeups/blob/6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692/crypto/Chaotic_Grace/solver/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
