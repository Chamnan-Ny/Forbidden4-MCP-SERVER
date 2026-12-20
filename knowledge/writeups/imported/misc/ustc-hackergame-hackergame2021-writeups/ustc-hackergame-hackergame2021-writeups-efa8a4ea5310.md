# Co-Program

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C167348578BAED8A`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: official/Co-Program/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/Co-Program/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：math 题目分值：Co-Login（250）+ Co-UnitTest（250） 从过去到未来、从代码到可执行文件、从输入到输出、从人类到计算机、从不变式到测试样例，这样的活动我们称之为 Program（编程）。熟悉范畴论的你听说了这一点，立刻意识到，那么，也应该有 Co-Program！ 你想成为世界上第一名 Co-Programmer，从未来向过去编程。你想到，早期有 36 位的计算机。那么，在 36 位计算机上编程是一种怎样的体验？抱着对这个问题的好奇心，你开始了 36 位计算机上的 Co-Program。 Co-Login 你找到了一台古老的 36 位计算机，但是必须有密码（flag）才能登录。幸运的是这台计算机有一个奇怪的密码恢复机制：连续输出 100 个 36 位无符号整数的运算表达式（加、减、乘、除、模、负数），每个表达式中可能含有变量，和这个表达式预期的运算结果。只要你可以在 2 分钟一口气连续 co-evaluate 出至少 90 个相应的变量赋值，就可以重置密码！作为 co-programmer，这应该难不倒你。 关于本题交互格式的说明 注意：并不会针对每个表达式反馈答案。只有在完成 100 轮回答后会给出一个总的判定结果。 你可以通过 nc {target_ip} 10700 来连接，也可以使用网页终端。 Co-UnitTest 成功重置了密码后，你可以 Co-Program 一个真正的程序了！通常来说，编写计算器的过程如下。 1. 编写一个计算器。 2. 随便运行一下，得出结果，手动验证，把验证过的结果作为单元测试。 作为一个真正的 Co

## Concept

题目分类：math 题目分值：Co-Login（250）+ Co-UnitTest（250） 从过去到未来、从代码到可执行文件、从输入到输出、从人类到计算机、从不变式到测试样例，这样的活动我们称之为 Program（编程）。熟悉范畴论的你听说了这一点，立刻意识到，那么，也应该有 Co-Program！ 你想成为世界上第一名 Co-Programmer，从未来向过去编程。你想到，早期有 36 位的计算机。那么，在 36 位计算机上编程是一种怎样的体验？抱着对这个问题的好奇心，你开始了 36 位计算机上的 Co-Program。 Co-Login 你找到了一台古老的 36 位计算机，但是必须有密码（flag）才能登录。幸运的是这台计算机有一个奇怪的密码恢复机制：连续输出 100 个 36 位无符号整数的运算表达式（加、减、乘、除、模、负数），每个表达式中可能含有变量，和这个表达式预期的运算结果。只要你可以在 2 分钟一口气连续 co-evaluate 出至少 90 个相应的变量赋值，就可以重置密码！作为 co-programmer，这应该难不倒你。 关于本题交互格式的说明 注意：并不会针对每个表达式反馈答案。只有在完成 100 轮回答后会给出一个总的判定结果。 你可以通过 nc {target_ip} 10700 来连接，也可以使用网页终端。 Co-UnitTest 成功重置了密码后，你可以 Co-Program 一个真正的程序了！通常来说，编写计算器的过程如下。 1. 编写一个计算器。 2. 随便运行一下，得出结果，手动验证，把验证过的结果作为单元测试。 作为一个真正的 Co

## Objective

Reproduce the documented solution for Co-Program and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 懒人做法
- 利用 if 分支
- 利用 if 分支 (command 2)
- 利用 if 分支 (command 3)

## Tools

netcat, python, z3

## Phases

### analysis: 懒人做法

简单来说：直接使用 SMT 求解器，如 Z3。只需要写一个解析器把算式翻译成 SMT 表达式可以处理的格式，然后和 nc 对接即可。 不熟悉 SMT 求解器？下面是一个简单介绍： 所谓的 SMT 求解器解决的大体上是这样的问题：输入一些约束条件，求解器自动根据这些约束找出一组满足的变量赋值。以 Z3Py 为例： 上面这段代码会打印出： 非常幸运的是，SMT 求解器都支持位向量（bit vector）！所以解出这道题只需要写一个脚本与 nc 对接，然后不断地自动求解即可。 最后，SMT 求解器的使用是非常值得掌握的技能，而且学起来也不难！强烈推荐学习！

```python
from z3 import *
x, y, z = Ints('x y z')
s = Solver()
s.add(x == 100 * y + z)
s.add(y > x)
s.add(x > z)
print(s.check())
print(s.model())
```

**Expected:** sat
[y = 1, z = -100, x = 0]

### analysis: 利用 if 分支

另一个可行的想法是利用 if 分支。先观察一组约束： 我们可以针对这组约束给出一个满足的表达式： 接着再看另一组约束： 又可以针对这组约束给出一个满足的表达式： 如何把这两个答案合起来呢？这时可以利用 if 区分这两组输入： 只需把这个想法扩展到 5 组约束即可。这种做法的难点显然在于怎么区分不同的分支，只要能快速找出分支条件，自然可以做出来。当然，只要知道有现成的 Synthesizer，就可以直接借助于这些工具的力量把这些难点搞定了。

Documented artifact:
x=1, y=2, ans=3

### analysis: 利用 if 分支 (command 2)

另一个可行的想法是利用 if 分支。先观察一组约束： 我们可以针对这组约束给出一个满足的表达式： 接着再看另一组约束： 又可以针对这组约束给出一个满足的表达式： 如何把这两个答案合起来呢？这时可以利用 if 区分这两组输入： 只需把这个想法扩展到 5 组约束即可。这种做法的难点显然在于怎么区分不同的分支，只要能快速找出分支条件，自然可以做出来。当然，只要知道有现成的 Synthesizer，就可以直接借助于这些工具的力量把这些难点搞定了。

Documented artifact:
ans=x+y

### analysis: 利用 if 分支 (command 3)

另一个可行的想法是利用 if 分支。先观察一组约束： 我们可以针对这组约束给出一个满足的表达式： 接着再看另一组约束： 又可以针对这组约束给出一个满足的表达式： 如何把这两个答案合起来呢？这时可以利用 if 区分这两组输入： 只需把这个想法扩展到 5 组约束即可。这种做法的难点显然在于怎么区分不同的分支，只要能快速找出分支条件，自然可以做出来。当然，只要知道有现成的 Synthesizer，就可以直接借助于这些工具的力量把这些难点搞定了。

Documented artifact:
x=2, y=1, ans=1

### analysis: 凑常数 + 整数分解

如果可以用常数，对约束 f(x[i], y[i]) = z[i] 可以随意构造出下面这样的解（这里换行了，实际上不能换行）： 于是想办法凑常数即可。观察到 （x!=0 时）: 于是可以先构造出质数表，然后根据利用整数的唯一分解就可以表示出所有的常数，最后构造出最简单的平凡解就搞定了。（但是实际上 nc 有输入长度限制，所以能不能做出来完全取决于常数好不好凑。）

Documented artifact:
if(x=x[0]&&y=y[0],
   z[0],
   ...
   if(x=x[3]&&y=y[3],
      z[3],
      z[4]))

### analysis: 凑常数 + 整数分解 (command 2)

如果可以用常数，对约束 f(x[i], y[i]) = z[i] 可以随意构造出下面这样的解（这里换行了，实际上不能换行）： 于是想办法凑常数即可。观察到 （x!=0 时）: 于是可以先构造出质数表，然后根据利用整数的唯一分解就可以表示出所有的常数，最后构造出最简单的平凡解就搞定了。（但是实际上 nc 有输入长度限制，所以能不能做出来完全取决于常数好不好凑。）

Documented artifact:
x-x=0
x/x=1
(x/x)+(x/x)=2
(x/x)+(x/x)+(x/x)=3
(x/x)+(x/x)+(x/x)+(x/x)+(x/x)=5

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `official/Co-Program/README.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/Co-Program/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
