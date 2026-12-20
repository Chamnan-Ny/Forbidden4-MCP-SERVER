# HackerGame 2022 (by std:: Rb tree)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DE3A940752902985`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: players/rb_tree/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/rb_tree/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

1. 量子藏宝图: 因为我目前的方向就是量子计算相关的, 所以看到有量子计算的题还是有些心情愉悦的. 2. 置换魔群: 虽然这道题花了很长时间而且第三问依赖了一些玄学办法, 但是做完之后感觉这题设计的还是挺巧妙的. 3. 片上系统: 因为是 RISCV (doge)

## Concept

1. 量子藏宝图: 因为我目前的方向就是量子计算相关的, 所以看到有量子计算的题还是有些心情愉悦的. 2. 置换魔群: 虽然这道题花了很长时间而且第三问依赖了一些玄学办法, 但是做完之后感觉这题设计的还是挺巧妙的. 3. 片上系统: 因为是 RISCV (doge)

## Objective

Reproduce the documented solution for HackerGame 2022 (by std:: Rb tree) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- HeiLang
- Xcaptcha
- 猜数字
- 猜数字 (command 2)

## Tools

python, pwntools, file, ghidra, ida, radare2, git

## Phases

### analysis: HeiLang

作为一个不懂某些玄学经典控制理论的理工男, 我觉得这道题实在是太酷了. 往往最蠢的方法是最有效率的 (doge), 直接写一段脚本做 parsing:

```python
def solve(ss):
     ss = [s.strip() for s in ss.strip().split('|')]
     ss[0] = ss[0][2:]
     tail = ss[-1].split('] = ')
     ss[-1] = tail[0]
     target = int(tail[-1])
     ss = list(map(int, ss))
     return ss, target

def print_code(idxs, target):
     cs = ""
     for idx in idxs:
         cs += f"a[{idx}] = {target}"
     return cs
 

for line in sss.strip().split('\n'):
     line = line.strip()
     code = ""
     if line != "":
         idxs, target = solve(line)
         code += print_code(idxs, target)
```

### analysis: Xcaptcha

Humanity wastes about 500 years per day on CAPTCHAs. It’s time to end this madness!

```python
session = requests.Session()
session.get("http://{target_ip}:10047" + tok)
resp = session.get("http://{target_ip}:10047/xcaptcha")
text = resp.text
pattern = re.compile('\\d+\\+\\d+')
eq1, eq2, eq3 = pattern.findall(text)
session.post("http://{target_ip}:10047/xcaptcha", data={
    "captcha1": str(eval(eq1)), "captcha2": str(eval(eq2)), "captcha3": str(eval(eq3)), 
}).text
```

### analysis: 猜数字

这是我做过最坑的 CTF 题 qwq. 上来发现有 xxe 漏洞果断构造 payload 结果发现 /proc/self/environ 每个环境变量间是用 \x00 分隔的, 研究了一整天怎么绕过判断以及怎么 encode, 最后还去读了 XMLInputFactory 的源码. 卡了一天结果发现正解居然这么简单!!! 先说错误方法 (doge): 构造 xxe 引用外部实体. 以及 dtd 文件: 这种方法在这个题里不适用的原因是在 XMLInputFactor 会对引用的外部实体做 parsing, 确保其合法, \x00 没法通过检验, 就算是用 CDATA 包起来最后 java 向你的 ftp server 发请求的时候也去检查你的 url 是否合法, 目前也没有找到合适的 filtering 或 encoding 的方法, 因此 xxe 是行不通的. 再说正解, 就三个字母: NaN

Documented artifact:

    
    ">
    
    %dtd;
]>
0.5

### analysis: 猜数字 (command 2)

这是我做过最坑的 CTF 题 qwq. 上来发现有 xxe 漏洞果断构造 payload 结果发现 /proc/self/environ 每个环境变量间是用 \x00 分隔的, 研究了一整天怎么绕过判断以及怎么 encode, 最后还去读了 XMLInputFactory 的源码. 卡了一天结果发现正解居然这么简单!!! 先说错误方法 (doge): 构造 xxe 引用外部实体. 以及 dtd 文件: 这种方法在这个题里不适用的原因是在 XMLInputFactor 会对引用的外部实体做 parsing, 确保其合法, \x00 没法通过检验, 就算是用 CDATA 包起来最后 java 向你的 ftp server 发请求的时候也去检查你的 url 是否合法, 目前也没有找到合适的 filtering 或 encoding 的方法, 因此 xxe 是行不通的. 再说正解, 就三个字母: NaN

Documented artifact:
">
%payload;
%send;

### analysis: LaTeX 机器人

又是一个谷歌题, 慢慢搜总能找到解法 第一问直接 \<REDACTED_FLAG> 第二问需要用一些魔法, 可以参考这个链接: https://github.com/swisskyrepo/PayloadsAllTheThings/tree/master/LaTeX%20Injection

Documented artifact:
$$ \catcode `\$=12 \catcode `\#=12 \catcode `\_=12 \catcode `\&=12 \<REDACTED_FLAG>

### analysis: 安全的在线测评

第一问没有限制权限可以在运行时读入文件, 也可以图省事用 #include 泄漏然后直接 puts 输出. 这里有个小妙招就是可以通过在 #include 前面各种花式 #define 泄漏绝大多数其他语言的代码文件 (其他文本文件就得看运气了). 第二问没做出来, 但猜测也是利用 #include 在编译期直接把数据编译进代码里, 但具体怎么做还没想到. (写这篇 wp 的时候比赛还没结束, 看不到官方给的思路).

Documented artifact:
#include "../data/static.out"
int main() {}

**Expected:** 9760010330994056474520934906037798583967354072331648925679551350152225627627480095828056866209615240305792136810717998501360021210258189625550663046239919
...
10684702576155937335553595920566407462823007338655463309766538118799757703957743543601066745298528907374149501878689338178500355437330403123549617205342471

### analysis: 安全的在线测评 (command 2)

第一问没有限制权限可以在运行时读入文件, 也可以图省事用 #include 泄漏然后直接 puts 输出. 这里有个小妙招就是可以通过在 #include 前面各种花式 #define 泄漏绝大多数其他语言的代码文件 (其他文本文件就得看运气了). 第二问没做出来, 但猜测也是利用 #include 在编译期直接把数据编译进代码里, 但具体怎么做还没想到. (写这篇 wp 的时候比赛还没结束, 看不到官方给的思路).

Documented artifact:
int x =
#include "../data/static.out"
int main() {}

**Expected:** 9760010330994056474520934906037798583967354072331648925679551350152225627627480095828056866209615240305792136810717998501360021210258189625550663046239919
...
10684702576155937335553595920566407462823007338655463309766538118799757703957743543601066745298528907374149501878689338178500355437330403123549617205342471

### flag_recovery: Flag 自动机

Windows 逆向题用 Kali 开 wine 跑 IDA Pro 老传统了 (doge). 先找到 sub_401510 这个函数, 发现 flag 被存到了 Box 指针中, 而给 Box 的函数赋值的函数张这样: sub_401EB8 和 sub_408290 中都没有什么东西, 可以确定核心逻辑在 loc_401C1A 这个函数中. 但出题人似乎对这个函数做了手脚, 使得 IDA 的 f5 会失效 (Binary Ninja 好一些, 但也没法完全分析对). 这时候干脆就别静态分析了, 直接 attach 一个 process 劫持执行流到下图中的第 21 行就可以了, 然后你就会惊喜的同级目录下发现多了一个文件, 点开一看, 嘶... <REDACTED_FLAG>

```c
char *sub_401F8A()
{
  char *Destination; // [esp+18h] [ebp-10h]
  ((void (*)(void))loc_401C1A)();
  sub_401EB8();
  sub_408290(&unk_40A1A5, (char)&Source);
  Destination = (char *)malloc(0x2Bu);
  strncpy(Destination, &Source, 0x2Bu);
  return Destination;
}
```

### analysis: 微积分计算小练习

这道题最大的难点在于由 JavaScript 在渲染页面时嵌入网页的 标签中的代码不会被执行, 但如果是个 标签的话, 其中的 onload 和 onerror 方法依旧会在图片加载出来或加载失败的时候被执行, 因此直接嵌入一个带 onerror 方法的 就可以了. 另外值得注意的一点就算如果你在用浏览器做题 (因为用脚本做的人肯定不会忘), 请注意要手动对 base64 编码的内容进行 url encode, 我也不知道什么时候开始以为 firefox 的地址栏会自动 encode url, 导致一直 Internal Server Fault...

Documented artifact:
:

### analysis: 蒙特卡罗轮盘赌

又到了 IOer 最喜欢的暴力打表环节! 分析题目, 发现 srand 的参数变动范围有限, 直接根据当前时间打一个 10000 行左右的表, 根据前两个数去表中查找后三个即可.

```c
#include 
#include 
#include 

const int N = 400000;

double calc_pi()
{
    int M = 0;
    for (int j = 0; j < N; j++) {
        double x = (double) rand() / RAND_MAX;
        double y = (double) rand() / RAND_MAX;
        if (x * x + y * y < 1) { M++; }
    }
    return (double) M / N * 4;
}

int main()
{
    unsigned base = time(0);
    unsigned target = base + 30000;

    for (unsigned seed = base; seed < target; seed++) {
        srand(seed);
        double pis[5];
        printf("%u: ", seed);
        for (int i = 0; i < 5; i++) {
            pis[i] = calc_pi();
            printf("%1.5lf, ", pis[i]);
        }
        printf("\n");
    }
}
```

### analysis: 惜字如金

第一问是个阅读理解题, 读懂了就有分, 读不懂就没分. 做法就算暴力撞 hash.

```python
from hashlib import sha384
from operator import contains

def check_if(secret):
    hash = sha384(secret.encode()).hexdigest()
    if contains(hash, 'd1325d'):
        print(f'{secret} :: \n    {hash}')

for s in range(29):
    for t in range(29 - s):
        for c1 in range(29 - s - t):
            for d in range(29 - s - t - c1):
                for c2 in range(29 - s - t - c1 - d):
                    rest = 28 - s - t - c1 - d - c2
                    base1 = "us" + ('s' * s) + "t" + ('t' * t) + "c" + ('c' * c1)
                    base2 =  ".ed" + ('d' * d) + "u.c" + ('c' * c2) + "n"

                    case1 = base1 + base2 + 'n' * rest
                    check_if(case1)

                    rest -= 1
                    if rest < 0: continue
                    case2 = base1 + 'e' + base2 + 'n' * rest
                    case3 = base1 + base2+ 'n' * rest + 'e'
                    check_if(case2)
                    check_if(case3)

                    rest -= 1
                    if rest < 0: continue
                    case4 = base1 + 'e' + base2 + 'n' * rest + 'e'
                    check_if(case4)
```

### analysis: 置换魔群

Permutation Group - Wikipedia IO Wiki - 置换群 根据 RSA 算法的原理, 有: $$ \<REDACTED_FLAG> & c = m^e \\ & m = c^d = m^{ed} \\ \<REDACTED_FLAG> $$ 由于置换群内的元素符合结合律, 因此需要求一个整数 $d$, 使得: $$ ed \equiv 1 \mod k $$ $k$ 为置换 $m$ 的周期, 即 $m^k = m$. 根据 $m = c^d$ 可知, $c$ 和 $m$ 周期相同, 所以这里我们只需要求出 $c$ 的周期即可. 根据置换的轮换分解, 一个置换群中任意非幺元元素可以在不计顺序意义下唯一地分解为不交轮换之积 (证明请参考知乎文章). 不难发现, 一个置换的周期就是其分解出的所有轮换周期的最小公倍数, 这样就可以在 $O(n)$ 时间内轻易求出 $c$ 和 $m$ 的周期 $k$ 了. 然后我们可以通过 exgcd 求出 $e$ 关于周期 $k$ 的乘法逆元 $d$, 最后通过 $m = c^d$ 解出名文 $m$

```python
from typing import *
from math import factorial, gcd
from permutation_group import PermutationElement, PermutationGroup

def lcm(a, b):
    return (a * b) // gcd(a, b)

def exgcd(a: int, b: int, arr: List[int]) -> int:
    if b == 0:
        arr[0] = 1
        arr[1] = 0
        return a
    g = exgcd(b, a % b, arr)
    t = arr[0]
    arr[0] = arr[1]
    arr[1] = t - int(a / b) * arr[1]
    return g

def inv(a: int, n: int) -> int:
    arr = [0, 1]
    gcd = exgcd(a, n, arr)
    if gcd == 1:
        return (arr[0] % n + n) % n
    else:
        return -1

def get_interval(e: PermutationElement) -> int:
    interval = 1
    for length in [len(t) for t in e.standard_tuple]:
        interval = lcm(interval, length)
    return interval

def decrypt(cipher: PermutationElement, e = 65537) -> PermutationElement:
    interval = get_interval(cipher)
    d = inv(e, interval)
    return cipher ** d
```

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `players/rb_tree/README.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/rb_tree/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
