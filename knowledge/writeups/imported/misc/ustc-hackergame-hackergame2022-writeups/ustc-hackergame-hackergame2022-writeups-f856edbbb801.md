# 矩阵之困

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-518204AEDA9F119A`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: official/矩阵之困/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/矩阵之困/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：math 题目分值：250 我看到矩阵就困 什么单位矩阵，什么爱因斯坦求和，即使只有这三行代码，我的脑子也像要爆炸了一样🤯 下载题目源代码 你可以 nc {target_ip} 10104 来与远程交互，或者点击下面的 "打开/下载题目" 按钮通过网页终端与远程交互。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？

## Concept

题目分类：math 题目分值：250 我看到矩阵就困 什么单位矩阵，什么爱因斯坦求和，即使只有这三行代码，我的脑子也像要爆炸了一样🤯 下载题目源代码 你可以 nc {target_ip} 10104 来与远程交互，或者点击下面的 "打开/下载题目" 按钮通过网页终端与远程交互。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？

## Objective

Reproduce the documented solution for 矩阵之困 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题解
- 题解 (command 2)
- 题解 (command 3)

## Tools

netcat, python

## Phases

### analysis: 题解

这道题的核心逻辑是以下三行： t2 中，np.identity(16, dtype=bool) 生成了一个 16x16 的单位矩阵，然后这个单位矩阵被 reshape 成 16x4x4，也就是说，把单位矩阵的每一行 16 个元素变成了 4x4 的矩阵。所以 t2 可以理解成是 16 个 4x4 矩阵，这 16 个矩阵每个矩阵都是只有一个元素为 1，其余元素为 0，16 个矩阵恰好对应 16 个为 1 的位置。 t3 把两个 t2 用 einsum 处理到了一起，根据 aij,bjk->abik 可以看出，是对 t2 的 16 种情况进行了一个双层的循环，循环内是进行了 ij,jk->ik 这个操作，也就是矩阵乘。 大概等价于这样的伪代码： 其中 @ 是矩阵乘法。 也就是说，t3 是一个乘法表，它记录了 16 种只有一个元素为 1 的 4x4 矩阵，乘以 16 种另一个只有一个元素为 1 的 4x4 矩阵，一共 256 种情况，矩阵乘的结果分别是什么。 题目要求 t3 和 t1 展开之后是相同的，我们来分析 t1 是什么。 如果把输入的矩阵切成的三块 d[:16]、d[16:32]、d[

```python
t1 = np.einsum('ax,bx,cx->abc', d[:16], d[16:32], d[32:]) % 2
t2 = np.identity(16, dtype=bool).reshape(16, 4, 4)
t3 = np.einsum('aij,bjk->abik', t2, t2)
```

### analysis: 题解 (command 2)

这道题的核心逻辑是以下三行： t2 中，np.identity(16, dtype=bool) 生成了一个 16x16 的单位矩阵，然后这个单位矩阵被 reshape 成 16x4x4，也就是说，把单位矩阵的每一行 16 个元素变成了 4x4 的矩阵。所以 t2 可以理解成是 16 个 4x4 矩阵，这 16 个矩阵每个矩阵都是只有一个元素为 1，其余元素为 0，16 个矩阵恰好对应 16 个为 1 的位置。 t3 把两个 t2 用 einsum 处理到了一起，根据 aij,bjk->abik 可以看出，是对 t2 的 16 种情况进行了一个双层的循环，循环内是进行了 ij,jk->ik 这个操作，也就是矩阵乘。 大概等价于这样的伪代码： 其中 @ 是矩阵乘法。 也就是说，t3 是一个乘法表，它记录了 16 种只有一个元素为 1 的 4x4 矩阵，乘以 16 种另一个只有一个元素为 1 的 4x4 矩阵，一共 256 种情况，矩阵乘的结果分别是什么。 题目要求 t3 和 t1 展开之后是相同的，我们来分析 t1 是什么。 如果把输入的矩阵切成的三块 d[:16]、d[16:32]、d[

```python
for i in range(16):
    for j in range(16):
        t3[i, j] = t2[i] @ t2[j]
```

### analysis: 题解 (command 3)

这道题的核心逻辑是以下三行： t2 中，np.identity(16, dtype=bool) 生成了一个 16x16 的单位矩阵，然后这个单位矩阵被 reshape 成 16x4x4，也就是说，把单位矩阵的每一行 16 个元素变成了 4x4 的矩阵。所以 t2 可以理解成是 16 个 4x4 矩阵，这 16 个矩阵每个矩阵都是只有一个元素为 1，其余元素为 0，16 个矩阵恰好对应 16 个为 1 的位置。 t3 把两个 t2 用 einsum 处理到了一起，根据 aij,bjk->abik 可以看出，是对 t2 的 16 种情况进行了一个双层的循环，循环内是进行了 ij,jk->ik 这个操作，也就是矩阵乘。 大概等价于这样的伪代码： 其中 @ 是矩阵乘法。 也就是说，t3 是一个乘法表，它记录了 16 种只有一个元素为 1 的 4x4 矩阵，乘以 16 种另一个只有一个元素为 1 的 4x4 矩阵，一共 256 种情况，矩阵乘的结果分别是什么。 题目要求 t3 和 t1 展开之后是相同的，我们来分析 t1 是什么。 如果把输入的矩阵切成的三块 d[:16]、d[16:32]、d[

```python
for i in range(16):
    for j in range(16):
        for k in range(16):
            for x in range(48):
                t1[i, j, k] += a[i, x] * b[j, x] * c[k, x]
            t1[i, j, k] %= 2
```

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `official/矩阵之困/README.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/矩阵之困/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
