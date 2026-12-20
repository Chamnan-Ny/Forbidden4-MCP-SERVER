# 企鹅拼盘

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-150D80C77D9662A6`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: official/企鹅拼盘/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/企鹅拼盘/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：math 题目分值：这么简单我闭眼都可以！（100）+ 大力当然出奇迹啦~（150）+ 这个拼盘。。能靠掀桌子弄乱吗？（350） 这是一个可爱的企鹅滑块拼盘。（觉得不可爱的同学可以换可爱的题做） 和市面上只能打乱之后拼回的普通滑块拼盘不同，这个拼盘是自动打乱拼回的。一次游戏可以帮助您体验到 16/256/4096 次普通拼盘的乐趣。 每一步的打乱的方式有两种，选择哪一种则由您的输入（长度为 4/16/64 的 0/1 序列）的某一位决定。如果您在最后能成功打乱这个拼盘，您就可以获取到 flag 啦，快来试试吧wwwwww 你可以在下面列出的两种方法中任选其一来连接题目： 点击下面的 "打开/下载题目" 按钮通过网页终端与远程交互。如果采用这种方法，在正常情况下，你不需要手动输入 token。 在 Linux、macOS、WSL 或 Git Bash 等本地终端中使用 stty raw -echo; nc {target_ip} 11011; stty sane 命令来连接题目。如果采用这种方法，你必须手动输入 token（复制粘贴也可）。注意，输入的 token 不会被显示，输入结束后按 Ctrl-J 即可开始题目。 本地终端或网页终端至少需要 120x33 的大小。 如果想要本地直接运行源代码，需要使用 Python 3.10 及以上版本。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？ 题目代码：下载

## Concept

题目分类：math 题目分值：这么简单我闭眼都可以！（100）+ 大力当然出奇迹啦~（150）+ 这个拼盘。。能靠掀桌子弄乱吗？（350） 这是一个可爱的企鹅滑块拼盘。（觉得不可爱的同学可以换可爱的题做） 和市面上只能打乱之后拼回的普通滑块拼盘不同，这个拼盘是自动打乱拼回的。一次游戏可以帮助您体验到 16/256/4096 次普通拼盘的乐趣。 每一步的打乱的方式有两种，选择哪一种则由您的输入（长度为 4/16/64 的 0/1 序列）的某一位决定。如果您在最后能成功打乱这个拼盘，您就可以获取到 flag 啦，快来试试吧wwwwww 你可以在下面列出的两种方法中任选其一来连接题目： 点击下面的 "打开/下载题目" 按钮通过网页终端与远程交互。如果采用这种方法，在正常情况下，你不需要手动输入 token。 在 Linux、macOS、WSL 或 Git Bash 等本地终端中使用 stty raw -echo; nc {target_ip} 11011; stty sane 命令来连接题目。如果采用这种方法，你必须手动输入 token（复制粘贴也可）。注意，输入的 token 不会被显示，输入结束后按 Ctrl-J 即可开始题目。 本地终端或网页终端至少需要 120x33 的大小。 如果想要本地直接运行源代码，需要使用 Python 3.10 及以上版本。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？ 题目代码：下载

## Objective

Reproduce the documented solution for 企鹅拼盘 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题解
- 题解 (command 2)
- 题解 (command 3)

## Tools

netcat, python, git, sage

## Phases

### analysis: 题解

这道题，其实原本要长不少。这道题的背景，可能也比大多数人想像中的要更深刻一些。只不过因为作者是一只习惯于和 DDL 搏斗的咕咕鸟，而且还被要求在截止期限之前写好 exp，所以之前所计划的题目的大半（还包括一个应该很好看的 flutter 前端）全部被鸽了。不过意外的是这个三小时极限糊出来的 TUI 似乎反响还不错。 当然这也会造成一些缺憾，比如有选手不知道怎么输入字符串，没想到远程 terminal 也可以使用鼠标之类的事情。还可能有同学在不了解原理的前提下也能做出本题，而那些被第二问 flag 指引去老实学习的同学可能反而无从下手。窃以为 Hackergame 出题人根本上是一个服务性质的工作，负责向选手提供引导以及为选手创造发挥其才智的空间，维持比赛的公平性以保证选手参赛的正面反馈和游戏体验。从这一点来说本题无疑并没有做到其最开始设计时应该做到的程度，在此反省也希望看到本段文字的其他出题人引以为戒（~~不要当 DDL 战士了~~）。 在阅读正式题解之前，尚有兴趣的选手可以试试一道 附加题。规则不变，但是这道题因为运行时间过久（跑完一次大概需要 2min）故而没有加入正式的题目中。附

```python
A=AlternatingGroup(15)
C=A([(1,2,3,4,5,6),(7,8,9,10,11),(12,13,14,15)]).conjugacy_class()
cons = []
while len(cons) < 32:
    a=C.unrank(randint(0,100000))
    if a.inverse() not in C:
        continue
    b=C.unrank(randint(0,100000))
    if b.inverse() not in C:
        continue
    c=a*b*a.inverse()*b.inverse()
    if c in C and c.inverse() in C:
        cons.append((a,b))
```

### analysis: 题解 (command 2)

这道题，其实原本要长不少。这道题的背景，可能也比大多数人想像中的要更深刻一些。只不过因为作者是一只习惯于和 DDL 搏斗的咕咕鸟，而且还被要求在截止期限之前写好 exp，所以之前所计划的题目的大半（还包括一个应该很好看的 flutter 前端）全部被鸽了。不过意外的是这个三小时极限糊出来的 TUI 似乎反响还不错。 当然这也会造成一些缺憾，比如有选手不知道怎么输入字符串，没想到远程 terminal 也可以使用鼠标之类的事情。还可能有同学在不了解原理的前提下也能做出本题，而那些被第二问 flag 指引去老实学习的同学可能反而无从下手。窃以为 Hackergame 出题人根本上是一个服务性质的工作，负责向选手提供引导以及为选手创造发挥其才智的空间，维持比赛的公平性以保证选手参赛的正面反馈和游戏体验。从这一点来说本题无疑并没有做到其最开始设计时应该做到的程度，在此反省也希望看到本段文字的其他出题人引以为戒（~~不要当 DDL 战士了~~）。 在阅读正式题解之前，尚有兴趣的选手可以试试一道 附加题。规则不变，但是这道题因为运行时间过久（跑完一次大概需要 2min）故而没有加入正式的题目中。附

```python
class BP:
    def __init__(self, A=A, C=C, bits=[], p0s=[], p1s=[], v=None):
        self.A = A
        self.C = C
        self.bits = bits.copy()
        self.p0s = p0s.copy()
        self.p1s = p1s.copy()
        self.v = v

    def single(self, bit, v=None):
        while v == None:
            vv = self.C.unrank(randint(0,100000))
            if vv.inverse() in vv.conjugacy_class():
                v = vv
        self.v = v
        self.bits.append(bit)
        self.p0s.append(self.A.identity())
        self.p1s.append(v)
        assert v != self.A.identity()

    def __invert__(self):
        v = self.v.inverse()
        bp = BP(A=self.A,C=self.C,bits=self.bits,p0s=self.p0s,p1s=self.p1s,v=v)
        bp.p0s[-1] = bp.p0s[-1]*v
        bp.p1s[-1] = bp.p1s[-1]*v
        return bp

    def _conjugate(self,dest):
        assert dest in self.v.conjugacy_class()
        a = self.v
        l = list(reduce(lambda a,b: list(a)+list(b), sorted(a.cycle_tuples(), key=lambda x: len(x))))
        li = list(reduce(lambda a,b: list(a)+list(b), sorted(dest.cycle_tuples(), key=lambda x: len(x))))
        lb = []
        for i in range(1,16):
            if i not in li:
                li.append(i)
        for i in range(1,16):
            if i not in l:
                l.append(i)
        for i in range(1,16):
            lb.append(li[l.index(i)])
        b=Permutation(lb)
        if b not in self.A:
            l = list(list(sorted(a.cycle_tuples(), key=lambda x: len(x))[0])[1:])+[list(sorted(a.cycle_tuples(), key=lambda x: len(x))[0])[0]]+list(reduce(lambda a,b: list(a)+list(b), sorted(a.cycle_tuples(), key=lambda x: len(x))[1:]))
            lb = []
            for i in range(1,16):
                if i not in l:
                    l.append(i)
            for i in range(1,16):
                lb.append(li[l.index(i)])
            b=Permutation(lb)
        b=self.A(b).inverse()

        bp = BP(A=self.A,C=self.C,bits=self.bits,p0s=self.p0s,p1s=self.p1s,v=self.v)
        bp.v = b*bp.v*b.inverse()
        bp.p0s[0] = b*bp.p0s[0]
        bp.p1s[0] = b*bp.p1s[0]
        bp.p0s[-1] = bp.p0s[-1]*b.inverse()
        bp.p1s[-1] = bp.p1s[-1]*b.inverse()

        assert bp.v == dest
        return bp

    def _inverse(self):
        return self._conjugate(self.v.inverse())

    def __add__(self,other):
        bp = BP(A=self.A,C=self.C,bits=self.bits,p0s=self.p0s,p1s=self.p1s,v=self.v)
        bp.bits += other.bits
        bp.p0s += other.p0s
        bp.p1s += other.p1s
        bp.v = bp.v*other.v
        return bp

    def __and__(self,other):
        va, vb = choice(cons)
        a=self._conjugate(va)
        b=other._conjugate(vb)
        bp = a+b+a._inverse()+b._inverse()
        return bp

    def __or__(self,other):
        return ~((~self)&(~other))

    def __xor__(self,other):
        return (self&~other)|(~self&other)

    def evaluate(self, bits):
        v = self.A.identity()
        for i in range(len(self.bits)):
            if bits[self.bits[i]]:
                v = v*self.p1s[i]
            else:
                v = v*self.p0s[i]
        assert v==self.A.identity() or v==self.v
        return v==self.v
```

### analysis: 题解 (command 3)

这道题，其实原本要长不少。这道题的背景，可能也比大多数人想像中的要更深刻一些。只不过因为作者是一只习惯于和 DDL 搏斗的咕咕鸟，而且还被要求在截止期限之前写好 exp，所以之前所计划的题目的大半（还包括一个应该很好看的 flutter 前端）全部被鸽了。不过意外的是这个三小时极限糊出来的 TUI 似乎反响还不错。 当然这也会造成一些缺憾，比如有选手不知道怎么输入字符串，没想到远程 terminal 也可以使用鼠标之类的事情。还可能有同学在不了解原理的前提下也能做出本题，而那些被第二问 flag 指引去老实学习的同学可能反而无从下手。窃以为 Hackergame 出题人根本上是一个服务性质的工作，负责向选手提供引导以及为选手创造发挥其才智的空间，维持比赛的公平性以保证选手参赛的正面反馈和游戏体验。从这一点来说本题无疑并没有做到其最开始设计时应该做到的程度，在此反省也希望看到本段文字的其他出题人引以为戒（~~不要当 DDL 战士了~~）。 在阅读正式题解之前，尚有兴趣的选手可以试试一道 附加题。规则不变，但是这道题因为运行时间过久（跑完一次大概需要 2min）故而没有加入正式的题目中。附

```python
def optimize(self):
    for i in range(len(self.bits)-1):
        if self.bits[i] == self.bits[i+1]:
            self.bits.pop(i+1)
            self.p0s[i] = self.p0s[i]*self.p0s.pop(i+1)
            self.p1s[i] = self.p1s[i]*self.p1s.pop(i+1)
            self.optimize()
            break
    for i in range(len(self.bits)-1):
        if self.p0s[i+1] == self.p1s[i+1]:
            self.bits.pop(i+1)
            self.p0s[i] = self.p0s[i]*self.p0s.pop(i+1)
            self.p1s[i] = self.p1s[i]*self.p1s.pop(i+1)
            self.optimize()
            break
```

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `official/企鹅拼盘/README.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/企鹅拼盘/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
