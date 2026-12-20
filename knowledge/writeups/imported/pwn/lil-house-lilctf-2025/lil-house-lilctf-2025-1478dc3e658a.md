# Linear

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-23823C68DB2C0C0C`
> Repository: Lil-House/LilCTF-2025
> Original path: challenges/crypto-linear/README.md
> Source: https://github.com/Lil-House/LilCTF-2025/blob/edc97b93dfd2835a3de33409556141894865a0f8/challenges/crypto-linear/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** LilCTF 2025
**Difficulty:** 

## Description

出题的时候是从解法倒推题目，大概也能猜到有更简单的解法，就只卡了一下时间。 提供一个思路，解法不唯一： 首先题目给出的关系是 $$ Ax = b $$ 那么 $Ax$ 的左核就是 $b$ 的左核，即 $\ker(Ax)=\ker(b)$，那么 $\ker(b)Ax = O$，这样 $x$ 就存在于 $\ker(b)A$ 的右核中，$x$ 又特别小，所以做个 LLL 就出来了。

## Concept

出题的时候是从解法倒推题目，大概也能猜到有更简单的解法，就只卡了一下时间。 提供一个思路，解法不唯一： 首先题目给出的关系是 $$ Ax = b $$ 那么 $Ax$ 的左核就是 $b$ 的左核，即 $\ker(Ax)=\ker(b)$，那么 $\ker(b)Ax = O$，这样 $x$ 就存在于 $\ker(b)A$ 的右核中，$x$ 又特别小，所以做个 LLL 就出来了。

## Objective

Reproduce the documented solution for Linear and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

python, pwntools, sage

## Phases

### analysis: Writeup

出题的时候是从解法倒推题目，大概也能猜到有更简单的解法，就只卡了一下时间。 提供一个思路，解法不唯一： 首先题目给出的关系是 $$ Ax = b $$ 那么 $Ax$ 的左核就是 $b$ 的左核，即 $\ker(Ax)=\ker(b)$，那么 $\ker(b)Ax = O$，这样 $x$ 就存在于 $\ker(b)A$ 的右核中，$x$ 又特别小，所以做个 LLL 就出来了。

```python
from pwn import *
from sage.all import *

conn = process(["python3", "task.py"])
A = eval(conn.recvline().decode().strip())
b = eval(conn.recvline().decode().strip())

A = Matrix(ZZ, A)
b = Matrix(ZZ, b).T

ker_b = b.kernel().basis_matrix()
A = ker_b*A
ker_A = A.transpose().kernel().basis_matrix()
ker_A = ker_A.LLL()

solution = [abs(int(i)) for i in ker_A[0]]
conn.sendline(' '.join(map(str, solution)).encode())
conn.recvline()
flag = conn.recvline().decode('utf-8').strip()
print(flag)

conn.close()
```

## Source

- Repository: `Lil-House/LilCTF-2025`
- Path: `challenges/crypto-linear/README.md`
- Commit: `edc97b93dfd2835a3de33409556141894865a0f8`
- URL: https://github.com/Lil-House/LilCTF-2025/blob/edc97b93dfd2835a3de33409556141894865a0f8/challenges/crypto-linear/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
