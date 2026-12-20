# 置换魔群

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-73C9BEAF61F14E4A`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: official/置换魔群/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/置换魔群/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：math 题目分值：置换群上的 RSA（200）+ 置换群上的 DH（200）+ 置换群上的超大离散对数（300） 小 A 最近在鏖战密码学和代数学基础，密码学上有置乱和置乱阶，代数学基础老师又恰好讲了交错群（置换群） $A_n$：对 n 个元素的置乱操作。小 A 仔细一琢磨，这俩好像是一个玩意？之后代数学基础老师从置换群讲到最大的散在单群——魔群（monster group）与一个神奇的数——魔群的阶 M：808017424794512875886459904961710757005754368000000000，不仅牵扯到了傅里叶级数的展开系数，甚至还扯出了宇宙起源的弦论，也就是赫赫有名的“魔群月光猜想”。这时候，喜欢捣鼓物理的小 A 不淡定了，果然世界的终极本质还是数学，要好好研究一下群论了，就从置换群开始吧，毕竟任何一个群都能嵌入某个置换群。 小 A 首先把置换群的基本概念都烂熟于心，置换群的每一个元素都是一次置乱操作，比如 $$ A = \<REDACTED_FLAG> 1 & 2 & 3 & 4 \newline 2 & 4 & 3 & 1 \<REDACTED_FLAG> $$ 上述置换代表着，位置 1 的元素经过置换后到位置 2，位置 2 的元素经过置换后到位置 4，位置 3 元素不变，位置 4 元素经过置换后到位置 1。其实上述置换由两个小置换构成： $A = (1 \rightarrow 2 \rightarrow 4 \rightarrow 1), (3 \rightarrow 3)$，标准化记为 $A=(1,2,4)(3)$，这就是 4 阶置换群 $A

## Concept

题目分类：math 题目分值：置换群上的 RSA（200）+ 置换群上的 DH（200）+ 置换群上的超大离散对数（300） 小 A 最近在鏖战密码学和代数学基础，密码学上有置乱和置乱阶，代数学基础老师又恰好讲了交错群（置换群） $A_n$：对 n 个元素的置乱操作。小 A 仔细一琢磨，这俩好像是一个玩意？之后代数学基础老师从置换群讲到最大的散在单群——魔群（monster group）与一个神奇的数——魔群的阶 M：808017424794512875886459904961710757005754368000000000，不仅牵扯到了傅里叶级数的展开系数，甚至还扯出了宇宙起源的弦论，也就是赫赫有名的“魔群月光猜想”。这时候，喜欢捣鼓物理的小 A 不淡定了，果然世界的终极本质还是数学，要好好研究一下群论了，就从置换群开始吧，毕竟任何一个群都能嵌入某个置换群。 小 A 首先把置换群的基本概念都烂熟于心，置换群的每一个元素都是一次置乱操作，比如 $$ A = \<REDACTED_FLAG> 1 & 2 & 3 & 4 \newline 2 & 4 & 3 & 1 \<REDACTED_FLAG> $$ 上述置换代表着，位置 1 的元素经过置换后到位置 2，位置 2 的元素经过置换后到位置 4，位置 3 元素不变，位置 4 元素经过置换后到位置 1。其实上述置换由两个小置换构成： $A = (1 \rightarrow 2 \rightarrow 4 \rightarrow 1), (3 \rightarrow 3)$，标准化记为 $A=(1,2,4)(3)$，这就是 4 阶置换群 $A

## Objective

Reproduce the documented solution for 置换魔群 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 置换群上的 Pohlig Hellman 算法
- Landau's function
- 贪婪策略

## Tools

netcat, python, pycryptodome, sage

## Phases

### analysis: 置换群上的 Pohlig Hellman 算法

我们首先来看 $A_5$ 上简单的例子， $A = (1,3)(2,4,5)$ ，对于位置不变的置换，我们将缺省，比如单位置换（不变置换）: $A =(1)(2)(3)(4)(5)=()$ ，考虑 e = 1，2，3，4，5，6 $$ \<REDACTED_FLAG> & A^1 = (1,3)(2,4,5) \\ & A^2 = (2,5,4)\\ & A^3 = (1,3) \\ & A^4 = (2,4,5)\\ & A^5 = (1,3)(2,5,4) \\ & A^6 = () \<REDACTED_FLAG> $$ 我们单独观察单个的小置换可以发现，(1,3) 的周期为 2，(2,4,5) 的周期为 3，所以 A 的阶是 6： 对于初始的 (1,3)，1 置换到 3， $A^2$ 置换就变成 1 置换 3 再置换到 1，也即是 1 置换到 1，周而复始； 对于初始的 (2,4,5)，2 置换到 4， $A^2$ 置换就变成 2 置换 4 再置换到 5，也就是 2 置换到 5， $A^3$ 就变成 2 置换到 2，周而复始。 因此，一般性的结论就是，我们考虑 $A$ 每个长度为 $l_i$

**Expected:** [(e, sub_element**e) for sub_element in g.standard_tuple for e in range(len(sub_element))]

### analysis: Landau's function

考虑 $A_n$ 上一个置乱的阶，从互不相关小置乱的乘积的标准形式来看是最清晰的，我们只考虑小置乱的长度，记置乱 A 的长度数组为： $[l_1,l_2,..,l_k]$ ，那么求 $A_n$ 的最大置乱阶的问题就等价于下面问题（lcm：最大公倍数）： $$ Landu(n) =Maxmize \quad lcm(l_1,l_2,...,l_k)\\ s.t. \quad \sum l_i = n, l_i,k \in Z^+ $$ 最优解有下面两种性质几种情况： 小置换长度 $l_i$ 不是素数的次幂之外的合数，否则 $l\_i = a\*b$ （非平凡分解），由于 $b^a,a^b\ge a\*b,a,b>=2$ 恒成立，并且在于其他数做 LCM 时， $a^b,b^a$ 之一的结果肯定不小于 $a\*b$ 的结果，因此最优解里面一定不存在上述合数。 $Landu(n)$ 一定可以表示为 $Landu(n)= <REDACTED_FLAG> lcm(p^k,Landu(n-p^k))$ （最优子结构） 有了上面的结论就可以类似 01 背包问题愉快地动态规划了，背包的容量是 n，里面

```python
def aupton(N): # compute terms a(0)..a(N)
    V = [1 for j in range(N+1)]
    for i in primerange(2, N+1):
        for j in range(N, i-1, -1):
            hi = V[j]
            pp = i
            while pp <= j:
                hi = max((pp if j==pp else V[j-pp]*pp), hi)
                pp *= i
            V[j] = hi
    return V
```

### analysis: 贪婪策略

题目中上界的的生成方法，思路就是不管三七二十一，先产生 $A_n$ 上的一个最大阶为 $O_1$ 的元素 $g_1$ ，由于 $g_1$ 用到了 n 以内的某些素数、素数的次幂，所以我们第二次找最大阶元素的时候，需要重新更新一个物品（素数、素数次幂）的价值（权重），价值的更新策略如下：如果 $O_1$ 里面包含了素因子 $p^k$ （k 取最大的那个），那么: $\forall\ i\le k：Value(p^i) = 1$ $\forall\ i\gt k：Value(p^i) = p^{i-k}$ 更新物品价值后，再求解一次背包问题，得到第二个元素的最大阶 $O_2$ ，根据 $O_2$ 产生基底 $g_2$。纯粹的贪婪策略，最后为了防止直接分解这个上界得到泄露结果，最终的 bound 经过下面盲化处理：bound = lcm(O1,O2) + randint(1, lcm(O1,O2)//100)。连续通过 15 轮的概率是 $0.99^{15} \approx 0.87$。 代码如下（之前用 C 写的，抄过来有点丑）

```python
# sage 9.5
# For python you can use the `factorint` from sympy instead of `factor`
# from sympy import factorint
# factor = lambda x: list(factorint(x).items())
from math import sqrt,gcd
from Crypto.Util.number import *
from sympy import nextprime

def PrimeN(n):
    a = [0]*(n+1)
    a[0] = a[1] = 0
    for i  in range(2,n+1):
        a[i] = 1
    for i in range(2,int(sqrt(n)+1)):
        mul = 2
        if (a[i] == 0):
            continue
        while (i * mul = 0 and MX[j] < MX[j - temp] * prime_pows[temp]):
                        MX[j] = MX[j - temp] * prime_pows[temp]
                    temp *= i
                    
        res.append(MX[-1])
        res_facts = factor(res[-1])
        # renew the item weights
        for f in res_facts:
            p_f =f[0]**f[1]
            j = f[0]
            while j < n:
                if j <= p_f:
                    prime_pows[j] = 1
                else:
                    prime_pows[j] = min(j//p_f,prime_pows[j])
                j*=f[0]
    return res
```

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `official/置换魔群/README.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/置换魔群/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
