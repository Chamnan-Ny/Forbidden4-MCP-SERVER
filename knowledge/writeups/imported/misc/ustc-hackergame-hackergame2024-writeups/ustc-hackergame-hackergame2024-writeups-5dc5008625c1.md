# 惜字如金 3.0

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2FC67B53E6FBA33C`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: official/惜字如金 3.0/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/惜字如金%203.0/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

In order to get th three flags, you need to complet three python sourc cod files procesed through XZRJification. Al th sourc cod files ar paded to 80 characters per lin with spaces befor XZRJification. Th server backend wil match th uploaded text files lin by lin, and output th flag if each lin matches th coresponding lin in th sourc cod fil befor XZRJification. Whether LF or CRLF is used, or whether an aditional lin break is aded at th end or not, ther wil b no efect on th matching results of uploaded files.

## Concept

In order to get th three flags, you need to complet three python sourc cod files procesed through XZRJification. Al th sourc cod files ar paded to 80 characters per lin with spaces befor XZRJification. Th server backend wil match th uploaded text files lin by lin, and output th flag if each lin matches th coresponding lin in th sourc cod fil befor XZRJification. Whether LF or CRLF is used, or whether an aditional lin break is aded at th end or not, ther wil b no efect on th matching results of uploaded files.

## Objective

Reproduce the documented solution for 惜字如金 3.0 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题目 B
- 题目 B (command 2)
- 题目 B (command 3)
- 题目 C

## Tools

python

## Phases

### analysis: 题目 B

题目 B 和 A 的区别在于第 7 行被「惜字如金化」的字符有点多——通过~~函数名等~~各种手段我们可以得知这个函数执行的是 ISO HDLC 标准的 CRC（循环冗余校验）算法，poly 对应的是降幂排列的 48 次模二同余多项式，B 代表系数为 1，b 代表系数为 0。 模二同余多项式在整系数多项式的基础上增加了一条规则：所有系数模二结果相同的多项式视为同一个多项式。换言之：179 - 148x + 276x² - 112x³ + 391x⁴ 和 1 + x⁴ 视为同一个多项式。自然地，所有模二同余多项式都可以化简为系数仅为 0 或 1 的标准形式的多项式。 我们复习一下在 ISO HDLC 标准的 CRC 算法下，给定 n 字节的输入和 k 次模二同余多项式，是如何得到 CRC 结果的： 1. 将给定的输入以小端序表示为一个 8n 比特的整数（高位用 0 补齐）： 例（n = 6）：b'HG2024' => 00110100 00110010 00110000 00110010 01000111 01001000 2. 在整数高位前增加 k 比特的 1，并将最低位的 k 比特取

Documented artifact:
{
  "wrong_hints": {
    "1": "Unmatched hash (d77759699022)",
    "2": ...
  }
}

### analysis: 题目 B (command 2)

题目 B 和 A 的区别在于第 7 行被「惜字如金化」的字符有点多——通过~~函数名等~~各种手段我们可以得知这个函数执行的是 ISO HDLC 标准的 CRC（循环冗余校验）算法，poly 对应的是降幂排列的 48 次模二同余多项式，B 代表系数为 1，b 代表系数为 0。 模二同余多项式在整系数多项式的基础上增加了一条规则：所有系数模二结果相同的多项式视为同一个多项式。换言之：179 - 148x + 276x² - 112x³ + 391x⁴ 和 1 + x⁴ 视为同一个多项式。自然地，所有模二同余多项式都可以化简为系数仅为 0 或 1 的标准形式的多项式。 我们复习一下在 ISO HDLC 标准的 CRC 算法下，给定 n 字节的输入和 k 次模二同余多项式，是如何得到 CRC 结果的： 1. 将给定的输入以小端序表示为一个 8n 比特的整数（高位用 0 补齐）： 例（n = 6）：b'HG2024' => 00110100 00110010 00110000 00110010 01000111 01001000 2. 在整数高位前增加 k 比特的 1，并将最低位的 k 比特取

```python
u = int.from_bytes(bytes.fromhex('d77759699022'), 'little') # 38003638106071
```

### analysis: 题目 B (command 3)

题目 B 和 A 的区别在于第 7 行被「惜字如金化」的字符有点多——通过~~函数名等~~各种手段我们可以得知这个函数执行的是 ISO HDLC 标准的 CRC（循环冗余校验）算法，poly 对应的是降幂排列的 48 次模二同余多项式，B 代表系数为 1，b 代表系数为 0。 模二同余多项式在整系数多项式的基础上增加了一条规则：所有系数模二结果相同的多项式视为同一个多项式。换言之：179 - 148x + 276x² - 112x³ + 391x⁴ 和 1 + x⁴ 视为同一个多项式。自然地，所有模二同余多项式都可以化简为系数仅为 0 或 1 的标准形式的多项式。 我们复习一下在 ISO HDLC 标准的 CRC 算法下，给定 n 字节的输入和 k 次模二同余多项式，是如何得到 CRC 结果的： 1. 将给定的输入以小端序表示为一个 8n 比特的整数（高位用 0 补齐）： 例（n = 6）：b'HG2024' => 00110100 00110010 00110000 00110010 01000111 01001000 2. 在整数高位前增加 k 比特的 1，并将最低位的 k 比特取

```python
from sympy import sqrt_mod

u2, u1, u0 = 241818181881667, 279270832074457, 202208575380941
rhs = u1 ** 2 - 4 * u2 * (u0 - u) # -80838759903649378693179388311
lhs_sqrt = sqrt_mod(rhs, 1 << 48, all_roots=True) # [2327539748973, 138409948606355, 143065028104301, 279147436961683]
```

### analysis: 题目 C

题目 C 在题目 B 的基础上修改了第 20 行，使得 u2, u1, u0 分别为 0xDFFFFFFFFFFF, 0xFFFFFFFFFFFF, 0xFFFFFFFFFFFF，而被「惜字如金化」的全部为 F 或 f 字符，可能的情况共有 1 << 32 种，每一种均需通过向服务端发送请求方可确认是否正确，因此选手是根本无法推测出来的： 我们还有没有什么别的办法呢？ 如果选手试着还原了源代码并试图开启一个 HTTP 服务，选手应该会发现根目录生成了一堆 ????????.txt 的文件，和装有 flag 的 answer_c.txt 根本无法分辨——那么我们有没有什么办法在「正统」的访问方式外访问 answer_c.txt 呢？通过阅读源代码可以发现，.txt 前的部分对应某个 Base85 后的结果，我们可以把 b'answer_c' 以 Base85 的形式还原为 b'q\xd3\xdb\xb1\xa7\xd0'，对应的小端序整数为 229418662089585，并通过和题目 B 类似的过程可以得到某个「CRC 结果」对应的余式 r(x)： r(x) = x + x⁵ + x¹

```python
# 以下均为第 20 行可能的情况
    u2, u1, u0 = 0xDFFffFFFFfff, 0xFfFfFFfFFffF, 0xFFFffffFFFfF                 
    u2, u1, u0 = 0xDFfFFFFfFfFf, 0xFffFfFFFffFF, 0xFFfFfffFFfFf                 
    u2, u1, u0 = 0xDFffFffFFFfF, 0xFfFFFfFfFFff, 0xFFFFfFfFffFf                 
    u2, u1, u0 = 0xDFfffFffFFFf, 0xFFfFFfffFFfF, 0xFfFFFFFfFfFf                 
    u2, u1, u0 = 0xDFFFFffFfFfF, 0xFffFfFfFffFf, 0xFFFFFFfffFFF                 
    ...
```

### analysis: 题目 C (command 2)

题目 C 在题目 B 的基础上修改了第 20 行，使得 u2, u1, u0 分别为 0xDFFFFFFFFFFF, 0xFFFFFFFFFFFF, 0xFFFFFFFFFFFF，而被「惜字如金化」的全部为 F 或 f 字符，可能的情况共有 1 << 32 种，每一种均需通过向服务端发送请求方可确认是否正确，因此选手是根本无法推测出来的： 我们还有没有什么别的办法呢？ 如果选手试着还原了源代码并试图开启一个 HTTP 服务，选手应该会发现根目录生成了一堆 ????????.txt 的文件，和装有 flag 的 answer_c.txt 根本无法分辨——那么我们有没有什么办法在「正统」的访问方式外访问 answer_c.txt 呢？通过阅读源代码可以发现，.txt 前的部分对应某个 Base85 后的结果，我们可以把 b'answer_c' 以 Base85 的形式还原为 b'q\xd3\xdb\xb1\xa7\xd0'，对应的小端序整数为 229418662089585，并通过和题目 B 类似的过程可以得到某个「CRC 结果」对应的余式 r(x)： r(x) = x + x⁵ + x¹

```python
from sympy import ZZ
from sympy.polys.galoistools import gf_gcdex

px = ZZ.map([1, 0, 0, 0, 1, 1, 0, 1, 0,
                0, 0, 1, 1, 1, 1, 0, 1,
                1, 0, 0, 1, 1, 0, 0, 0,
                0, 1, 0, 0, 1, 0, 1, 1,
                1, 0, 1, 1, 1, 1, 1, 1,
                1, 0, 0, 1, 1, 1, 1, 1])

qx = [ZZ(1)] + [ZZ(0)] * 504 # 考虑 8n - 8m + 48 = 504 的情况

sx, tx, gcd = gf_gcdex(px, qx, 2, ZZ)
```

### analysis: 题目 C (command 3)

题目 C 在题目 B 的基础上修改了第 20 行，使得 u2, u1, u0 分别为 0xDFFFFFFFFFFF, 0xFFFFFFFFFFFF, 0xFFFFFFFFFFFF，而被「惜字如金化」的全部为 F 或 f 字符，可能的情况共有 1 << 32 种，每一种均需通过向服务端发送请求方可确认是否正确，因此选手是根本无法推测出来的： 我们还有没有什么别的办法呢？ 如果选手试着还原了源代码并试图开启一个 HTTP 服务，选手应该会发现根目录生成了一堆 ????????.txt 的文件，和装有 flag 的 answer_c.txt 根本无法分辨——那么我们有没有什么办法在「正统」的访问方式外访问 answer_c.txt 呢？通过阅读源代码可以发现，.txt 前的部分对应某个 Base85 后的结果，我们可以把 b'answer_c' 以 Base85 的形式还原为 b'q\xd3\xdb\xb1\xa7\xd0'，对应的小端序整数为 229418662089585，并通过和题目 B 类似的过程可以得到某个「CRC 结果」对应的余式 r(x)： r(x) = x + x⁵ + x¹

```python
from sympy import ZZ
from sympy.polys.galoistools import gf_add, gf_gcdex, gf_mul, gf_rem, gf_sub

px = ZZ.map([1, 0, 0, 0, 1, 1, 0, 1, 0,
                0, 0, 1, 1, 1, 1, 0, 1,
                1, 0, 0, 1, 1, 0, 0, 0,
                0, 1, 0, 0, 1, 0, 1, 1,
                1, 0, 1, 1, 1, 1, 1, 1,
                1, 0, 0, 1, 1, 1, 1, 1])

rx = ZZ.map([0, 1, 0, 1, 0, 1, 0, 1,
             1, 1, 1, 1, 0, 0, 1, 1,
             1, 1, 0, 0, 1, 1, 1, 1,
             0, 0, 0, 1, 0, 0, 1, 1,
             0, 1, 0, 0, 0, 0, 0, 0,
             0, 0, 1, 0, 0, 0, 1, 0])

def make_collision(input: bytes, n: int, m: int) -> bytes | None:
    assert len(input) == n and m >= 6
    # n₀(x) from input
    int_input = int.from_bytes(input, 'little')
    int_input = (int_input | (0xFFFFFFFFFFFF > j) & 1) for j in range(8 * m, 8 * n + 48)]
    # q(x) = x ** (8n - 8m + 48)
    qx = [ZZ(1)] + [ZZ(0)] * (8 * n - 8 * m + 48)
    # s(x), t(x), gcd(p(x), q(x))
    sx, tx, gcd = gf_gcdex(px, qx, 2, ZZ)
    # m(x) = mod((r(x) - n₀(x)) * t(x), p(x))
    mx = gf_rem(gf_mul(gf_sub(rx, n0x, 2, ZZ), tx, 2, ZZ), px, 2, ZZ)
    for i in range(2 ** (8 * m - 48)):
        # u(x): any polynomial whose highest factor is lower than 8m - 48
        ux = [ZZ((i >> j) & 1) for j in range(8 * m - 48)]
        # n(x) = (u(x) * p(x) + m(x)) * q(x) + n₀(x)
        nx = gf_add(gf_mul(gf_add(gf_mul(ux, px, 2, ZZ), mx, 2, ZZ), qx, 2, ZZ), n0x, 2, ZZ)
        # output from n(x)
        int_output = sum(int(nx[j]) << (8 * n + 48 + j - len(nx)) for j in range(len(nx)))
        int_output = (int_output & ~(0xFFFFFFFFFFFF << (8 * n))) ^ 0xFFFFFFFFFFFF
        output = int_output.to_bytes(n, 'little')
        if b'\r' not in output and b'\n' not in output:
            return output
    return None
```

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `official/惜字如金 3.0/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/惜字如金%203.0/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
