# Easy RSA

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0C379DF6EFE43161`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: official/Easy RSA/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/Easy%20RSA/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：math 题目分值：200 题目链接：src/Easy_RSA.py 自从 Hackergame 2018 公然揭露了大整数可以被神童口算分解的事实，RSA 在 hackergame 中已经只能处于低分值的地位了。如果不在其名称前面加上 Easy 这个单词，似乎就会显得完全对不起其他题目。 更何况，在本题的附件中，你还获得了构造 p 和 q 的方式。数理基础扎实的你应该可以轻松解决这些问题吧。

## Concept

题目分类：math 题目分值：200 题目链接：src/Easy_RSA.py 自从 Hackergame 2018 公然揭露了大整数可以被神童口算分解的事实，RSA 在 hackergame 中已经只能处于低分值的地位了。如果不在其名称前面加上 Easy 这个单词，似乎就会显得完全对不起其他题目。 更何况，在本题的附件中，你还获得了构造 p 和 q 的方式。数理基础扎实的你应该可以轻松解决这些问题吧。

## Objective

Reproduce the documented solution for Easy RSA and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- p 的求解
- q 的求解
- 密文求解

## Tools

python, gmpy2

## Phases

### analysis: p 的求解

通过题目描述可以看出，p 为 y 的阶乘模 x ，但由于 y 数值过大，直接求解会溢出。可以发现，x 为质数，并且 y 与 x 数值十分接近。 考虑使用 Wilson 定理：p 为素数时，满足： 故 所以对 p 的求解转换为求解逆元。

```python
def cal_p(x, y):
    p = 1
    temp = gmpy2.powmod(-1, 1, x)
    for i in range(y + 1, x):
        p = (p * gmpy2.invert(i, x)) % x
    value = (p * temp) % x
    return sympy.nextprime(value)
```

### analysis: q 的求解

即为应用 Euler 公式，这也是 RSA 算法的核心。 我们知道，密文 c 与明文 m 的关系为： 其中，n 为已知的模数，e 为公开的加密密钥，且根据题目可求得 n 的素因子，故可利用 n 的 Euler 函数求解 d : 代码如下：

```python
def cal_q(x, y):
    for i in range(9):
        x = sympy.prevprime(x)
    q = [x]
    for i in range(1, 10):
        q.append(sympy.nextprime(q[i - 1]))
    N = 1
    phi = 1
    for i in range(10):
        N = N * q[i]
        phi = phi * (q[i] - 1)
    d = gmpy2.invert(e, phi)
    value = gmpy2.powmod(y, d, N)
    return sympy.nextprime(value)
```

### analysis: 密文求解

已知 p 和 q ，求解密文就是一件简单的事情了。

```python
d = gmpy2.invert(e, (p - 1) * (q - 1))
m = gmpy2.powmod(c, d, p * q)
M = long_to_bytes(m)
print(M)
```

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `official/Easy RSA/README.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/Easy%20RSA/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
