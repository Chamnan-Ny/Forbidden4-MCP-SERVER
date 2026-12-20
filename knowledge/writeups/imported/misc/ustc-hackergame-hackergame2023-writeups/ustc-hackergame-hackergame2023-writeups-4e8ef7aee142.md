# 小 Z 的谜题

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-025DCA645883A745`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: official/小 Z 的谜题/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/official/小%20Z%20的谜题/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：math 题目分值：Easy（200）+ Medium（200）+ Hard（300） 方程之中 变量如锁链相扣 约束交织成网 组合间蕴藏古老的秘密 在变量的森林中追寻 足迹遍历每一个角落 在约束的花丛中舞蹈 影子覆盖每一寸土地 和谐之美指引着方向 我们终将找到自己的答案 下载题目源代码 你可以通过 nc {target_ip} 10098 来连接，或者点击下面的「打开/下载题目」按钮通过网页终端与远程交互。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？

## Concept

题目分类：math 题目分值：Easy（200）+ Medium（200）+ Hard（300） 方程之中 变量如锁链相扣 约束交织成网 组合间蕴藏古老的秘密 在变量的森林中追寻 足迹遍历每一个角落 在约束的花丛中舞蹈 影子覆盖每一寸土地 和谐之美指引着方向 我们终将找到自己的答案 下载题目源代码 你可以通过 nc {target_ip} 10098 来连接，或者点击下面的「打开/下载题目」按钮通过网页终端与远程交互。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？

## Objective

Reproduce the documented solution for 小 Z 的谜题 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题解
- 题解 (command 2)
- 题解 (command 3)

## Tools

netcat, python, z3, sage

## Phases

### analysis: 题解

这道题 idea 是 @zzh1996 的，我负责 implementation。 首先阅读源代码理解谜题的逻辑，发现本质是一个三维积木问题： 通过查找三维积木问题相关资料，可以知道这个谜题是 conway puzzle 的变体。Stage 1 的约束在求解时可以忽略，得到解之后再进行排序就可以通过检查。把网络上搜到的解答简单做一下变形就可以得到 flag1，而 flag2 和 flag3 有比较严格的 score 范围限制，通过尝试可以发现手动构造是很难达到的，需要使用搜索算法来找到符合要求的解。 flag2 可以使用简单的搜索算法（例如 DFS）来得到。考虑到 score 很低，可以尝试把一些小方块合并成大方块来减少搜索量。 flag3 不能通过合并方块来减少搜索量。通过计算体积之和可以发现所有积木刚好可以覆盖全部空间，于是可以把问题转化为精确覆盖问题。把空间的每个单元格以及每个积木作为一个元素，元素被选取代表对应的单元格被占有或者该积木被使用。一个积木及其覆盖的单元格就构成了一个元素的集合，枚举每个积木及其所有摆放方法就可以得到一系列集合，那么目标就是从这一系列集合中选出一部分集

```python
import itertools

# 可以摆放积木的三维空间的每一维的长度
bound = 5
# 每一种积木的形状（每一维的长度）
constraints = ((1, 1, 3), (1, 2, 2), (1, 2, 4), (1, 4, 4), (2, 2, 2), (2, 2, 3))
# 每一种积木的数量
count = [3, 4, 2, 2, 2, 3]
# 积木的总数量（16）
num_constraints = sum(count)
# 问题的维度（3）
num_dims = len(constraints[0])
# 存储积木的摆放方式（离原点最近与最远的两个顶点的坐标）
# arrange[i][j][k] 代表第 i 个积木的第 k 个顶点（k=0,1）的第 j 维度（j=0,1,2）的坐标值
# k=2 时值一定是 -1
arrange = [[[0 for k in range(3)] for j in range(num_dims)] for i in range(num_constraints)]
print('Input a string:')
# 读取积木的摆放方式并检查积木在三维空间边界内
s = (c for c in input().strip())
for i in range(num_constraints):
    for j in range(num_dims):
        for k in range(3):
            if k == 2:
                arrange[i][j][k] = -1
            else:
                number = int(next(s))
                assert 0 = 157:
    print(open('/flag3').read())
elif score <= 136:
    print(open('/flag2').read())
else:
    print(open('/flag1').read())
```

### analysis: 题解 (command 2)

这道题 idea 是 @zzh1996 的，我负责 implementation。 首先阅读源代码理解谜题的逻辑，发现本质是一个三维积木问题： 通过查找三维积木问题相关资料，可以知道这个谜题是 conway puzzle 的变体。Stage 1 的约束在求解时可以忽略，得到解之后再进行排序就可以通过检查。把网络上搜到的解答简单做一下变形就可以得到 flag1，而 flag2 和 flag3 有比较严格的 score 范围限制，通过尝试可以发现手动构造是很难达到的，需要使用搜索算法来找到符合要求的解。 flag2 可以使用简单的搜索算法（例如 DFS）来得到。考虑到 score 很低，可以尝试把一些小方块合并成大方块来减少搜索量。 flag3 不能通过合并方块来减少搜索量。通过计算体积之和可以发现所有积木刚好可以覆盖全部空间，于是可以把问题转化为精确覆盖问题。把空间的每个单元格以及每个积木作为一个元素，元素被选取代表对应的单元格被占有或者该积木被使用。一个积木及其覆盖的单元格就构成了一个元素的集合，枚举每个积木及其所有摆放方法就可以得到一系列集合，那么目标就是从这一系列集合中选出一部分集

```python
import itertools
import math
from sage.combinat.dlx import *

blocks = ((1, 1, 3),) * 3 + ((1, 2, 2),) * 4 + ((1, 2, 4),) * 2 + ((1, 4, 4),) * 2 + ((2, 2, 2),) * 2 + ((3, 2, 2),) * 3
target = (5, 5, 5)
assert sum(math.prod(i) for i in blocks) == math.prod(target)
matrix = []
table = []
for block_idx, block_size in enumerate(blocks):
    for p in set(itertools.permutations(sorted(block_size))):
        for x0 in range(target[0]):
            for y0 in range(target[1]):
                for z0 in range(target[2]):
                    if not (x0 + p[0] = 157 and not flag3:
        flag3 = True
        flag = 'flag3'
    if flag:
        print(flag, ''.join([str(arrange[i][j][k]) for i in range(len(blocks)) for j in range(len(blocks[0])) for k in range(2)]))
        if flag1 and flag2 and flag3:
            break
```

### analysis: 题解 (command 3)

这道题 idea 是 @zzh1996 的，我负责 implementation。 首先阅读源代码理解谜题的逻辑，发现本质是一个三维积木问题： 通过查找三维积木问题相关资料，可以知道这个谜题是 conway puzzle 的变体。Stage 1 的约束在求解时可以忽略，得到解之后再进行排序就可以通过检查。把网络上搜到的解答简单做一下变形就可以得到 flag1，而 flag2 和 flag3 有比较严格的 score 范围限制，通过尝试可以发现手动构造是很难达到的，需要使用搜索算法来找到符合要求的解。 flag2 可以使用简单的搜索算法（例如 DFS）来得到。考虑到 score 很低，可以尝试把一些小方块合并成大方块来减少搜索量。 flag3 不能通过合并方块来减少搜索量。通过计算体积之和可以发现所有积木刚好可以覆盖全部空间，于是可以把问题转化为精确覆盖问题。把空间的每个单元格以及每个积木作为一个元素，元素被选取代表对应的单元格被占有或者该积木被使用。一个积木及其覆盖的单元格就构成了一个元素的集合，枚举每个积木及其所有摆放方法就可以得到一系列集合，那么目标就是从这一系列集合中选出一部分集

Documented artifact:
$ time python3 dlx.py 
flag1 010103010235012435021303023503024535121434130445150104231504254545350445351202351324352502353524
flag3 010103011504020135021545121434130201130212132502150423154524240235252435254545350302353502450235
flag2 010103011504020135021545121434130102130223131202132403154504230435254545350203350235352403352435

real    2m29.550s
user    2m29.542s
sys     0m0.004s

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `official/小 Z 的谜题/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/official/小%20Z%20的谜题/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
