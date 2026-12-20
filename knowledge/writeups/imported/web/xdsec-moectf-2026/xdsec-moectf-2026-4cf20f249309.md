# SandBox 入门指北

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BD8ACA56AD78C26B`
> Repository: XDSEC/MoeCTF_2026
> Original path: challenges/sandbox/ez_ban_ja1l/入门指北.md
> Source: https://github.com/XDSEC/MoeCTF_2026/blob/2142bcfa264b78022aeb44c6eb187a6e2956c071/challenges/sandbox/ez_ban_ja1l/入门指北.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** MoeCTF 2026
**Difficulty:** 

## Description

SandBox，中文常译作"沙箱"，是一种把程序关进"笼子"里运行的机制——让程序以为自己拥有完整的世界，实际上能摸到的边界早已被划定好。系统层面（比如内核用 seccomp 限制系统调用）有沙箱，语言层面同样有沙箱：限制你能用的关键字、清空你能调用的内置函数，把一段代码的能力收缩到极小的范围里。 当我动笔写这篇入门指北的时候，其实犯了难——沙箱这个话题不太容易找到一条主线讲清楚。不过没关系，本文不贪多，专注讲清楚语言层沙箱这一块，也就是大家在 CTF 里更常遇到的形态：以 Python 的 pyjail 为代表。系统层的沙箱（seccomp、namespace 这些）和它关系紧密，但更多归属于 Pwn 方向的知识体系，这里就不展开了，感兴趣的话可以去找 Pwn 方向的资料深入学习。 语言层沙箱和安全方向的关系非常紧密，几乎是 Misc/Web 方向绕不开的一环。出题人把一个语言的执行环境"剪秃"，只留下极少的字符、极少的函数，你要做的就是在这个被剪秃的世界里，重新拼凑出执行任意代码的能力。这个过程逼着你去深挖一门语言平时根本不会注意到的角角落落——某种意义上，玩沙箱比单纯背语法更能让你理解一门语言。 接下来，正文部分就是一篇完整的 Pyjail 入门——你会看到python沙箱长什么样、怎么搭本地环境练手，以及几类最基础也最常用的"越狱手段"。

## Concept

SandBox，中文常译作"沙箱"，是一种把程序关进"笼子"里运行的机制——让程序以为自己拥有完整的世界，实际上能摸到的边界早已被划定好。系统层面（比如内核用 seccomp 限制系统调用）有沙箱，语言层面同样有沙箱：限制你能用的关键字、清空你能调用的内置函数，把一段代码的能力收缩到极小的范围里。 当我动笔写这篇入门指北的时候，其实犯了难——沙箱这个话题不太容易找到一条主线讲清楚。不过没关系，本文不贪多，专注讲清楚语言层沙箱这一块，也就是大家在 CTF 里更常遇到的形态：以 Python 的 pyjail 为代表。系统层的沙箱（seccomp、namespace 这些）和它关系紧密，但更多归属于 Pwn 方向的知识体系，这里就不展开了，感兴趣的话可以去找 Pwn 方向的资料深入学习。 语言层沙箱和安全方向的关系非常紧密，几乎是 Misc/Web 方向绕不开的一环。出题人把一个语言的执行环境"剪秃"，只留下极少的字符、极少的函数，你要做的就是在这个被剪秃的世界里，重新拼凑出执行任意代码的能力。这个过程逼着你去深挖一门语言平时根本不会注意到的角角落落——某种意义上，玩沙箱比单纯背语法更能让你理解一门语言。 接下来，正文部分就是一篇完整的 Pyjail 入门——你会看到python沙箱长什么样、怎么搭本地环境练手，以及几类最基础也最常用的"越狱手段"。

## Objective

Reproduce the documented solution for SandBox 入门指北 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Pyjail难不难？
- 如何入门Pyjail？
- 理解Pyjail题目的基础"越狱手段"！

## Tools

netcat, python, pwntools

## Phases

### analysis: Pyjail难不难？

对Python新生来说，是非常具有挑战性的题目。先补Python基础，Pyjail的题通常会涉及到一些魔术方法之类的技巧，因此熟悉Python的语法是必要的，但一点基础也没有也不用担心，本次比赛提供了Python入门的题目，你可以先去了解，跟着题目学习，在解题的时候取逐渐理解Python。 对有一定Python经验的选手，每一个Pyjail题目，就像是解一个Puzzle，与出题人斗智斗勇说是。🤔 对大佬：我起了，一payload秒了，有什么好说的？。🐍 值得注意的是，Pyjail难度跨越很大——有的题目一行秒杀，有的需要精心构造利用链，组合各种绕过手段，更有的需要关注Python版本，甚至Cpython底层机制。🤓 好在，基础的Payload还是比较好懂的，只要你看懂下面一行代码，就成功步入Pyjail的世界了(笑\~ 可以在自己本地尝试一下 Ciallo\~(∠·ω＜)\~☆

```python
__import__('os').system('whoami')
```

### analysis: 如何入门Pyjail？

1. 先学好Python基础 知道什么是类，实例，继承关系，以及那些带下划线的魔术方法，比如class,subclasses 等等 会看报错信息！很多时候报错信息能提示你的代码哪里出了问题，这是非常重要的线索哦 (\*^ω^\*) 2\. 搭建本地实验环境 和pwn，web一样，有的时候你不需要直接就去怼靶机。把题目代码复制到本地，自己在本地玩一玩。毕竟有的题目print都不给你，你自己本地那就想怎么print就怎么print了。本地都通不过，远程更没戏嘛\~ 3\. 学会用 nc 连接远程靶机 本地调通之后，最终还是要去远程靶机上把 flag 抠出来。Pyjail 题目大多以 nc 的形式给出连接方式nc（netcat）就是用来和远程服务建立一个简单的 TCP 连接的小工具，连上之后你就能像在本地交互一样，把 payload 输进去拿到回显。Linux/WSL 下一般自带 nc，Windows侧在本次入门题目中会教怎么用nc连接环境，请移步从此开始-nc篇，连接形式一般如下： 连上之后，远程那头跑的就是被沙箱关起来的 Python 解释器，你输入的每一行都会被当场拿去执行（或者被拦下

```bash
moeops@foo:~$ nc 127.0.0.1 9999
```

### analysis: 理解Pyjail题目的基础"越狱手段"！

字符过滤了怎么办？ 以下介绍一些手段： 1. 拼接 如果是ban了一个单词，比如'os'，我们可以把'os'拆成'o' 和 's' ，'o' + 's'就是os，就不会被检测到了。 2. 函数 Python中有一个内置函数chr，他能把一个整数转换成对应的字符，比如'o' 的ascii码是111，那么chr(111)的结果就是'o'，这招同样可以用于数字字符被ban，比如通过ord('o')获取数字111。 3. 编码 有的时候，chr不让你用怎么办，那就编码，Python的字符是支持16进制，8进制的，比如111的16进制是6f，那么'\\x6f'就是'o'，同理，8进制'\\157'也是'o'，可以自己尝试print一下 ) 4\. 规范化 Python3有字符规范化规则，NFKC，比如，在未经特殊处理的情况下，Python会认为breakpoint()和𝘣𝘳𝘦𝘬𝘢𝘱𝘰𝘪𝘯𝘵()都是调用函数breakpoint，所以，即使有些场景禁用了却大多数字符，我们依旧可以使用这个特性来进行绕过 还有很多很多绕过手段！就等大家自行探索吧\~ 探测环境 一些Python的内置函数，可以告诉我们当

```python
obj.__class__ # 获取对象obj的类
cls.__base__  # 获取类cls的直接父类
cls.__subclasses__() # 获取类cls的所有直接子类
```

**Expected:** [].__class__.__base__.__subclasses__()[158].__init__.__globals__['__builtins__']

## Source

- Repository: `XDSEC/MoeCTF_2026`
- Path: `challenges/sandbox/ez_ban_ja1l/入门指北.md`
- Commit: `2142bcfa264b78022aeb44c6eb187a6e2956c071`
- URL: https://github.com/XDSEC/MoeCTF_2026/blob/2142bcfa264b78022aeb44c6eb187a6e2956c071/challenges/sandbox/ez_ban_ja1l/入门指北.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
