# XOR revenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5185BF61FA5527D6`
> Repository: XDSEC/MoeCTF_2026
> Original path: writeups/jcshan709/writeup/XOR_revenge.md
> Source: https://github.com/XDSEC/MoeCTF_2026/blob/2142bcfa264b78022aeb44c6eb187a6e2956c071/writeups/jcshan709/writeup/XOR_revenge.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** MoeCTF 2026
**Difficulty:** 

## Description

先看源代码： 定义了两个数组 COEFF 和 INIT， 之后使用 gen_key 来生成 key， 最后用 key 进行 XOR 流加密得到密文。 我们知道，对于 XOR 流加密，只需要将密文再做一次加密，就可以得到明文。 因此我们的目标就是：算出 key。

## Concept

先看源代码： 定义了两个数组 COEFF 和 INIT， 之后使用 gen_key 来生成 key， 最后用 key 进行 XOR 流加密得到密文。 我们知道，对于 XOR 流加密，只需要将密文再做一次加密，就可以得到明文。 因此我们的目标就是：算出 key。

## Objective

Reproduce the documented solution for XOR revenge and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 代码分析
- 矩阵快速幂
- 解出 flag

## Tools

python, pycryptodome, sage

## Phases

### analysis: 代码分析

先看源代码： 定义了两个数组 COEFF 和 INIT， 之后使用 gen_key 来生成 key， 最后用 key 进行 XOR 流加密得到密文。 我们知道，对于 XOR 流加密，只需要将密文再做一次加密，就可以得到明文。 因此我们的目标就是：算出 key。

```python
from Crypto.Util.number import long_to_bytes

flag = b'<REDACTED_FLAG>'

# just a normal big prime
M = 2**521 - 1

COEFF = [3, 5, 7, 11, 13, 17, 36]
INIT  = [1, 2, 3, 4, 5, 6, 7]

def gen_key(n):
    f = INIT[:]
    if n < 7:
        return f[n]
    for _ in range(7, n + 1):
        nxt = sum(COEFF[j] * f[6 - j] for j in range(7)) % M
        f = f[1:] + [nxt]
    return f[6]

n = 10**25
key = gen_key(n)
enc = bytes([x ^ y for x, y in zip(flag, long_to_bytes(key))])
# b'lz\xb0T\xeb\x18\xec\xcfQ\x8bv#\x17t\xf0\xc7\xdaM\x87\xf5sr\xef\xd0\xfc3.\xdc%\xaaf\xf4\xd1\xc8\xb7\xef'
```

### analysis: 矩阵快速幂

矩阵快速幂本质上和标量的快速幂是一样的，只不过还要算上矩阵乘法的开销。 有了以上知识，我们不难写出一套快速幂算法：

```python
# 快速计算 a**exp % mod 的结果
# 这里 exp 和 mod 必须是整数
def quick_pow(a, exp: int, mod: int):
    ans = 1
    while exp:
        if exp & 1:
            ans = ans * a % mod
        a = a * a % mod
        exp >>= 1
    return ans
```

### flag_recovery: 解出 flag

打开 python，进行计算即可： <REDACTED_FLAG> 拿下 flag！

```python
from Crypto.Util.number import *
from sage.all import *

def quick_pow(a, exp: int, mod: int):
    ans = 1
    while exp:
        if exp & 1:
            ans = ans * a % mod
        a = a * a % mod
        exp >>= 1
    return ans

A = matrix(7, 7)
A.set_row(0, [3, 5, 7, 11, 13, 17, 36])
for i in range(6):
    A[i+1,i] = 1

v = vector([*range(7, 0, -1)])
n = 10**25
M = 2**521 - 1
enc = b'lz\xb0T\xeb\x18\xec\xcfQ\x8bv#\x17t\xf0\xc7\xdaM\x87\xf5sr\xef\xd0\xfc3.\xdc%\xaaf\xf4\xd1\xc8\xb7\xef'

ans = quick_pow(A, n, M) * v % M
key = ans[6]
flag = bytes([x ^ y for x, y in zip(enc, long_to_bytes(key))])

print(flag.decode())
```

## Source

- Repository: `XDSEC/MoeCTF_2026`
- Path: `writeups/jcshan709/writeup/XOR_revenge.md`
- Commit: `2142bcfa264b78022aeb44c6eb187a6e2956c071`
- URL: https://github.com/XDSEC/MoeCTF_2026/blob/2142bcfa264b78022aeb44c6eb187a6e2956c071/writeups/jcshan709/writeup/XOR_revenge.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
