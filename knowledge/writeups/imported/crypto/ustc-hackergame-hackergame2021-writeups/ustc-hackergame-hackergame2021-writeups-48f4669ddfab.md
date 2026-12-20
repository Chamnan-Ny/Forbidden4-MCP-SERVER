# 签到

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ED2316840D9F32FD`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: players/bipy/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/bipy/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

如公式无法显示可移步博客 bipy.me 签到 进制十六——参上 去吧！追寻自由的电波 猫咪问答 Pro Max 卖瓜 透明的文件 旅行照片 FLAG 助力大红包 Amnesia 轻度失忆 图之上的信息 Easy RSA 加密的 U 盘 赛博厨房 Level 0 Level 1 助记词 第一顿大餐 马赛克 minecRaft

## Concept

如公式无法显示可移步博客 bipy.me 签到 进制十六——参上 去吧！追寻自由的电波 猫咪问答 Pro Max 卖瓜 透明的文件 旅行照片 FLAG 助力大红包 Amnesia 轻度失忆 图之上的信息 Easy RSA 加密的 U 盘 赛博厨房 Level 0 Level 1 助记词 第一顿大餐 马赛克 minecRaft

## Objective

Reproduce the documented solution for 签到 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 轻度失忆
- 轻度失忆 (command 2)
- 附件
- p

## Tools

netcat, python, file, docker, audacity, gmpy2, pycryptodome

## Phases

### analysis: 轻度失忆

清空 ELF 文件的 .data 和 .rodata 段会发生什么呢？ 试了一下，貌似是变量值都被清空了，因此这个 Hello, world! 无法被程序保存——那只要把数据存到别的段不就好了嘛！ 于是，搜索得知如何指定段： 最后代码就长这样子： 提交，成功拿到 flag 记忆清除 第二问，试了几种方式都不行 没有理论基础完全靠硬猜恐怕不可能做出来，溜了

```c
__attribute__((section("name")))
```

### analysis: 轻度失忆 (command 2)

清空 ELF 文件的 .data 和 .rodata 段会发生什么呢？ 试了一下，貌似是变量值都被清空了，因此这个 Hello, world! 无法被程序保存——那只要把数据存到别的段不就好了嘛！ 于是，搜索得知如何指定段： 最后代码就长这样子： 提交，成功拿到 flag 记忆清除 第二问，试了几种方式都不行 没有理论基础完全靠硬猜恐怕不可能做出来，溜了

```c
#include
char s[14] __attribute__((section("bipy"))) = "Hello, world!";
char fs[3] __attribute__((section("bipy"))) = "%s";
int main() {
    printf(fs, s);
    return 0;
}
```

### analysis: 附件

观察可知，本题核心在于求出 p 和 q 的值，然后解密这个密文 c 即可

```python
import math
import sympy
from Crypto.Util.number import *

e = 65537

def get_p():
    x = 11124440021748127159092076861405454814981575144744508857178576572929321435002942998531420985771090167262256877805902135304112271641074498386662361391760451
    y = 11124440021748127159092076861405454814981575144744508857178576572929321435002942998531420985771090167262256877805902135304112271641074498386662361391661439
    value_p = sympy.nextprime((math.factorial(y)) % x)  # Hint：这里直接计算会溢出，请你仔细观察 x 和 y 的特征
    return value_p

def get_q():
    value = [getPrime(256)]
    for i in range(1, 10):
        value.append(sympy.nextprime(value[i - 1]))
    print("value[-1] = ", value[-1])
    # value[-1] = 80096058210213458444437404275177554701604739094679033012396452382975889905967
    n = 1
    for i in range(10):
        n = n * value[i]
    q = getPrime(512)
    value_q = pow(q, e, n)
    print("value_q = ", value_q)
    # value_q = 5591130088089053683141520294620171646179623062803708281023766040254675625012293743465254007970358536660934858789388093688621793201658889399155357407224541324547522479617669812322262372851929223461622559971534394847970366311206823328200747893961649255426063204482192349202005330622561575868946656570678176047822163692259375233925446556338917358118222905050574458037965803154233167594946713038301249145097770337253930655681648299249481985768272321820718607757023350742647019762122572886601905212830744868048802864679734428398229280780215896045509020793530842541217790352661324630048261329493088812057300480085895399922301827190211956061083460036781018660201163819104150988531352228650991733072010425499238731811243310625701946882701082178190402011133439065106720309788819
    return sympy.nextprime(q)

# this destroyes the rsa cryptosystem
p = get_p()
q = get_q()

m = int.from_bytes(open("flag.txt", "rb").read(), "big")
c = pow(m, e, p * q)
print("c = ", c)
# c = 110644875422336073350488613774418819991169603750711465190260581119043921549811353108399064284589038384540018965816137286856268590507418636799746759551009749004176545414118128330198437101472882906564195341277423007542422286760940374859966152871273887950174522820162832774361714668826122465471705166574184367478
```

### analysis: p

p 由两个质数阶乘取模得到，其中： $$ x=11124440021748127159092076861405454814981575144744508857178576572929321435002942998531420985771090167262256877805902135304112271641074498386662361391760451 $$ $$ y=11124440021748127159092076861405454814981575144744508857178576572929321435002942998531420985771090167262256877805902135304112271641074498386662361391661439 $$ 我们需要计算的 $p$： $$ p=y!\bmod{x} $$ 由于 $y$ 非常大，想计算他的阶乘是不可能的，因此需要观察其特征： $$ y=x-99012 $$ 没错，$x$ 和 $y$ 的差很小，可以使用 Wilson 定理来计算阶乘取模 参考资料 威尔逊定理 - OI-Wiki Wilson's t

```python
x = 11124440021748127159092076861405454814981575144744508857178576572929321435002942998531420985771090167262256877805902135304112271641074498386662361391760451
y = 11124440021748127159092076861405454814981575144744508857178576572929321435002942998531420985771090167262256877805902135304112271641074498386662361391661439

res = x - 1
for i in range(y + 1, x):
    res = (res * pow(i, x - 2, x)) % x

print(res)
# res = 10569944080090591401315432556965818857327680380269154543273468441025963038065648915158194147019839932524599260058098616377893091051396090650574162446875193

p = sympy.nextprime(res)
```

### analysis: q

由附件，首先生成了一个随机 256 bit 的质数，然后求得了接下来 9 个质数，共计 10 个连续的质数 通过注释的第 10 个质数，即可倒推出他的前 9 个质数 随后将这 10 个质数相乘，得到 $n_{10}$，随后计算了 $value_q$： 这里由于我们知道所有的质因子，所以直接算出对应的 $d_{10}$： 然后使用 $d_{10}$ 和 $n_{10}$ 将 $q$ 解密： 根据附件代码，再取下一个质数，得到： $$ q=10477925992460766451892208516181598312750484426056814542870756188277177949099084361476539803367804757559880919838828678145609717295215924948786830953571811 $$ 这样 $p$ 和 $q$ 就都到手了，问题迎刃而解 首先计算出 $d$ ： 然后解密 $c$ 得到 $m$： 转成字符串，flag 到手

```python
# q 为随机 512 bit 质数
q = getPrime(512)
# 根据 e 和 n_10 将 q 加密
value_q = pow(q, e, n)
```

### analysis: q (command 2)

由附件，首先生成了一个随机 256 bit 的质数，然后求得了接下来 9 个质数，共计 10 个连续的质数 通过注释的第 10 个质数，即可倒推出他的前 9 个质数 随后将这 10 个质数相乘，得到 $n_{10}$，随后计算了 $value_q$： 这里由于我们知道所有的质因子，所以直接算出对应的 $d_{10}$： 然后使用 $d_{10}$ 和 $n_{10}$ 将 $q$ 解密： 根据附件代码，再取下一个质数，得到： $$ q=10477925992460766451892208516181598312750484426056814542870756188277177949099084361476539803367804757559880919838828678145609717295215924948786830953571811 $$ 这样 $p$ 和 $q$ 就都到手了，问题迎刃而解 首先计算出 $d$ ： 然后解密 $c$ 得到 $m$： 转成字符串，flag 到手

```python
phi = 1
for i in range(10):
    phi = phi * (value[i] - 1)

d = gmpy2.invert(e, phi)
```

### analysis: q (command 3)

由附件，首先生成了一个随机 256 bit 的质数，然后求得了接下来 9 个质数，共计 10 个连续的质数 通过注释的第 10 个质数，即可倒推出他的前 9 个质数 随后将这 10 个质数相乘，得到 $n_{10}$，随后计算了 $value_q$： 这里由于我们知道所有的质因子，所以直接算出对应的 $d_{10}$： 然后使用 $d_{10}$ 和 $n_{10}$ 将 $q$ 解密： 根据附件代码，再取下一个质数，得到： $$ q=10477925992460766451892208516181598312750484426056814542870756188277177949099084361476539803367804757559880919838828678145609717295215924948786830953571811 $$ 这样 $p$ 和 $q$ 就都到手了，问题迎刃而解 首先计算出 $d$ ： 然后解密 $c$ 得到 $m$： 转成字符串，flag 到手

```python
q = pow(value_q, d, n)

print(q)
# 10477925992460766451892208516181598312750484426056814542870756188277177949099084361476539803367804757559880919838828678145609717295215924948786830953570263

q = sympy.nextprime(q)
```

### analysis: Level 0

简单的编程模拟器，这一关菜谱会有0, 1 和 1, 0 两种情况，准备好两种程序即可：

```bash
# 0，1
向右 1 步
拿起 1 个物品
向下 1 步
向左 1 步
放下 1 个物品
向右 2 步
向上 1 步
拿起 1 个物品
向下 1 步
向左 2 步
放下 1 个物品

# 1，0
向右 2 步
拿起 1 个物品
向下 1 步
向左 2 步
放下 1 个物品
向右 1 步
向上 1 步
拿起 1 个物品
向下 1 步
向左 1 步
放下 1 个物品
```

### analysis: Level 1

需要拿 73 个 0 号物品，而程序最多只能有 72 行，因此写一个循环即可： No Win! 后面两关尝试修改 js，结果发现 flag 是服务端下发的，遂作罢

```bash
# 73
向右 1 步
拿起 73 个物品
向下 1 步
向左 1 步
放下 1 个物品
如果手上的物品大于等于 1 向上跳转 1 行
```

### analysis: 第一顿大餐

其实就是 Java 的一个 RESTful API，抓包拿到 API 然后观察源代码，发现需要在一个循环里面运行 600 ms 以上，随后马上注意到 Phrase 这个 record 里面有个 sleep 函数 又注意到储存容器使用的是 LinkedHashSet，那插入数据时肯定就会调用Phrase 自己 override 的 hashCode() 方法： 又注意到这个方法把时间戳放进去做 hash 运算了，因此只需要在一个请求中发送重复的 32 个字符串，由于每一个字符串，时间戳和用户都一致，自然会 hash 冲突，共计调用32次 equals()，每次睡 20 ms，即可达到 600 ms 拿到 flag 第二顿大餐 一样的系统，要做到 9000 ms 需要构造 32 个满足在 HashSet 里面位置冲撞但不相同的 Phrase，这样 Set 退化成链表之后每次插入调用平均 15 次 equals() java int pos = (n - 1) & ((h = Objects.hash(text, time, user)) ^ (h >>> 16)); 尝试构造了一会，一想到

```java
@Override
public boolean equals(Object o)
{
    if (o instanceof Phrase that)
    {
        try
        {
            TimeUnit.MILLISECONDS.sleep(EQUALS_DURATION_MILLIS); // TODO: remove it since it is for debugging
        }
        catch (InterruptedException e)
        {
            throw new RuntimeException(e);
        }
        return that.text.equals(this.text) && that.time.equals(this.time) && that.user.equals(this.user);
    }
    return false;
}
```

### analysis: 第一顿大餐 (command 2)

其实就是 Java 的一个 RESTful API，抓包拿到 API 然后观察源代码，发现需要在一个循环里面运行 600 ms 以上，随后马上注意到 Phrase 这个 record 里面有个 sleep 函数 又注意到储存容器使用的是 LinkedHashSet，那插入数据时肯定就会调用Phrase 自己 override 的 hashCode() 方法： 又注意到这个方法把时间戳放进去做 hash 运算了，因此只需要在一个请求中发送重复的 32 个字符串，由于每一个字符串，时间戳和用户都一致，自然会 hash 冲突，共计调用32次 equals()，每次睡 20 ms，即可达到 600 ms 拿到 flag 第二顿大餐 一样的系统，要做到 9000 ms 需要构造 32 个满足在 HashSet 里面位置冲撞但不相同的 Phrase，这样 Set 退化成链表之后每次插入调用平均 15 次 equals() java int pos = (n - 1) & ((h = Objects.hash(text, time, user)) ^ (h >>> 16)); 尝试构造了一会，一想到

```java
@Override
public int hashCode()
{
    return Objects.hash(this.text, this.time, this.user);
}
```

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `players/bipy/README.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/bipy/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
