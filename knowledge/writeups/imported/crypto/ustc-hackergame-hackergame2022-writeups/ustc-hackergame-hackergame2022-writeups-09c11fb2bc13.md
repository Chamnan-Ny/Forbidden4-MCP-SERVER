# 惜字如金

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CE0C173F1ED9678D`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: official/惜字如金/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/惜字如金/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Ther ar two tasks named HS384 and RS384, which need you to generat signatures for files. Sucesfuly generating 3 signatures for each task wil lead you to th coresponding flag. W also provid you with two scripts to help you complet thes two tasks - of cours, th two scripts hav been already procesed respectively through XZRJification.

## Concept

Ther ar two tasks named HS384 and RS384, which need you to generat signatures for files. Sucesfuly generating 3 signatures for each task wil lead you to th coresponding flag. W also provid you with two scripts to help you complet thes two tasks - of cours, th two scripts hav been already procesed respectively through XZRJification.

## Objective

Reproduce the documented solution for 惜字如金 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- HS384
- HS384 (command 2)
- RS384

## Tools

python, sage

## Phases

### analysis: HS384

题目的第一问是用来带大家了解惜字如金这套机制是如何出题的。 首先我们看一眼 HS384 中的 HMAC Secret： Secret 的长度明明是 11，怎么会是 39 呢——自然是有 28 个字符被惜字如金掉了。假设 Secret 全部为小写字母（当然我一开始并没有意识到需求额外增加这个假设，于是后面只能补公告，在此向补公告前试图解答此题的选手表达我的歉意），我们经过分析，能够得出 Secret 的可能形式是 us(s*)t(t*)c(c*)(e?).ed(d*)u.c(c*)n(n*)。接下来遍历所有可能的情况（约六十多万种）就可以了： 解出 Secret 后直接使用该 Secret 签名即可。 附注：文件中 HS384-original.py 是 HS384.py 经惜字如金化处理前的文件。

```py
# import secret
secret = b'ustc.edu.cn'
check_equals(len(secret), 39)
```

### analysis: HS384 (command 2)

题目的第一问是用来带大家了解惜字如金这套机制是如何出题的。 首先我们看一眼 HS384 中的 HMAC Secret： Secret 的长度明明是 11，怎么会是 39 呢——自然是有 28 个字符被惜字如金掉了。假设 Secret 全部为小写字母（当然我一开始并没有意识到需求额外增加这个假设，于是后面只能补公告，在此向补公告前试图解答此题的选手表达我的歉意），我们经过分析，能够得出 Secret 的可能形式是 us(s*)t(t*)c(c*)(e?).ed(d*)u.c(c*)n(n*)。接下来遍历所有可能的情况（约六十多万种）就可以了： 解出 Secret 后直接使用该 Secret 签名即可。 附注：文件中 HS384-original.py 是 HS384.py 经惜字如金化处理前的文件。

```py
#!/usr/bin/python3

import hashlib, re

possibilities = []

for e1 in [0, 1]:
  for e2 in [0, 1]:
    for s in range(e_subtracted := 28 - e1 - e2):
      for t in range(s_subtracted := e_subtracted - s):
        for c1 in range(t_subtracted := s_subtracted - t):
          for d in range(c1_subtracted := t_subtracted - c1):
            for c2 in range(d_subtracted := c1_subtracted - d):
              possibilities.append((s, t, c1, e1, d, c2, n := d_subtracted - c2, e2))

for s, t, c2, e1, d, c2, n, e2 in possibilities:
  key = f"us{s * 's'}t{t * 't'}c{c1 * 'c'}{e1 * 'e'}.ed{d * 'd'}u.c{c2 * 'c'}n{n * 'n'}{e2 * 'e'}"
  hash = re.sub('(?<=[a-f])e(?![a-f])', '', re.sub('([a-f])\\1*', '\\1', hashlib.sha384(key.encode()).hexdigest()))
  if hash == 'ec18f9dbc4aba825c7d4f9c726db1cb0d0babf47fa170f33d53bc62074271866a4e4d1325dc27f644fdad': print(key, hash)
```

### analysis: RS384

题目的第二问其实是 Coppersmith 方法的使用：把题目里的 p 和 q 猜出来。 通过对 RS384 的分析，我们可以得出：p 使用的是 32 进制编码，是通过遍历 a.b.c.d.e.f.g.h.i.j.k.l.m.n.o.p.q.r.s.t.u.v.w.x.y.z 使用 . 分隔后的短语列表生成的。p 在 32 进制下的长度是 77，从短语列表的第二个短语开始。为方便对应短语和数字，我们后面使用大写字母对应每个 32 进制的数。 我们可以得出 p 在 32 进制下的形式是： 并且不难得出： 我们立刻就能注意到 p 中有三段是重复的——换言之，我们可以定义 x、a、和 b，使其满足 a * x + b = p： 这里只有 x 是未知的，但 x 相较 p 而言又是非常小的数（数量级只约为 p 的三分之一）——这便是 Coppersmith 方法（Coppersmith 相关攻击 - CTF Wiki）的用武之地了。在本题中 f(x) = x + (b * a⁻¹) 为我们需要构造的多项式（mod n）。选手如果已经在自己的电脑上安装过 SageMath 的话，可以直接求解： 解

Documented artifact:
n = Integer(''.join(['255877945206268685758225801673342',
                     '992785361646269587137135214853754',
                     '886550982035142794210497165877879',
                     '580039847242541662956641303821238',
                     '094690165291113510002309824919965',
                     '575769641924765055087675446404464',
                     '357056205595528275052777855000807']))

a, b = 2 ** 260 + 2 ** 130 + 1, 31 * (2 ** 255 + 2 ** 125)
P. = PolynomialRing(Zmod(n))
f = x + b * inverse_mod(a, n)

x0 = f.small_roots(beta=0.5)[0]
p = Integer(a * x0 + b)
print(p, n // p)

**Expected:** p = BCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHIJKLMNOPQRSTUVWXYZ # 32 进制
...
A = E = I = O = U = 31
...
x = 0000000000000000000000000000000000000000000000000000BCDEFGHIJKLMNOPQRSTUVWXYZ # 32 进制

a = 2 ** 260 + 2 ** 130 + 1
  = 00000000000000000000000010000000000000000000000000100000000000000000000000001 # 32 进制

b = 31 * (2 ** 255 + 2 ** 125)
  = 0000000000000000000000000A0000000000000000000000000A0000000000000000000000000 # 32 进制

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `official/惜字如金/README.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/惜字如金/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
