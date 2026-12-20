# Hackergame 2022 Writeups

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5AD283E503836DDB`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: players/lxdlam/writeups.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/lxdlam/writeups.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

今年又来了，由于这次很多题目 fuzz 部分非常多，本拍脑袋选手蒙出来不少可以做的东西，分数+排名都比去年好了很多，很开心。

## Concept

今年又来了，由于这次很多题目 fuzz 部分非常多，本拍脑袋选手蒙出来不少可以做的东西，分数+排名都比去年好了很多，很开心。

## Objective

Reproduce the documented solution for Hackergame 2022 Writeups and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- HeiLang
- Xcaptcha
- 猜数字
- 猜数字 (command 2)

## Tools

curl, python, pwntools, file, cyberchef, git, sage

## Phases

### analysis: HeiLang

%s/|/,/g，然后把前面的实现改成： 直接跑就出结果了。

```python
class A:
    def __init__(self):
        self.a = [0] * 10000

    def __setitem__(self, idx, val):
        if isinstance(idx, int):
            self.a[idx] = val
        elif isinstance(idx, tuple):
            for item in idx:
                self.a[item] = val

# a = [0] * 10000
a = A()

# ...

if __name__ == "__main__":
    get_flag(a.a)
```

### analysis: Xcaptcha

打开点进去，页面一闪而过，用 requests + BeautifulSoup 交互式 parse 一下页面，然后把答案提交了就行。

```python
import requests
from bs4 import BeautifulSoup

URL = "http://{target_ip}:10047"
TOKEN = """"""

if __name__ == "__main__":
    s = requests.session()
    r = s.get(URL, params={"token": TOKEN})
    r = s.get(f"{URL}/xcaptcha")
    soup = BeautifulSoup(r.text, features="html.parser")
    answers = map(lambda x: eval(x.string.rstrip(" 的结果是？")),
                  soup.findAll("label"))
    data = {}
    for idx, answer in enumerate(answers):
        data[f"<REDACTED_FLAG>"] = answer

    r = s.post(f"{URL}/xcaptcha", data=data)
    print(r.text)
```

### analysis: 猜数字

一开始是猜可能要多线程撞 ConcurrentHashMap 或者是 XML Encoding 上搞些花活，最后发现： 根据 IEEE 754 标准，NaN 上的一切比较都是 false，这里的答案解析方式是接受 NaN 的，而 NaN 后 isLess 和 isMore 就恒为 false，然后就绕过去了。 去网页上试了试，发现不接受非数字输入，所以最后 curl 两行流了。

```java
var guess = Double.parseDouble(event.asCharacters().getData());
var isLess = guess  this.number + 1e-6 / 2;
var isPassed = !isLess && !isMore;
```

### analysis: 猜数字 (command 2)

一开始是猜可能要多线程撞 ConcurrentHashMap 或者是 XML Encoding 上搞些花活，最后发现： 根据 IEEE 754 标准，NaN 上的一切比较都是 false，这里的答案解析方式是接受 NaN 的，而 NaN 后 isLess 和 isMore 就恒为 false，然后就绕过去了。 去网页上试了试，发现不接受非数字输入，所以最后 curl 两行流了。

```bash
export TOKEN=''
curl 'http://{target_ip}:18000/state' -H "Authorization: Bearer ${TOKEN}" --data-raw 'NaN'
curl -H "Authorization: Bearer ${TOKEN}" 'http://{target_ip}:18000/state'
```

### analysis: 特殊字符混入

根据文档，\input 的操作跟 C 的 #include 很像，直接把内容从文件 copy 过来然后当文档的一部分编译。搜了很久怎么在 document 里面插入新的 document 然后引入 \verbatiminput，然后发现一个命令 \catcode，可以修改一个字符的 category code，那直接把 # 和 _ 都改成字符的类型就可以了。

Documented artifact:
\catcode`\_=11 \catcode`\#=11 \<REDACTED_FLAG>}

### analysis: 动态数据

重新审计判题脚本，发现实际的数据生成是脚本里面做的，然后 gcc 也是脚本起的，所以 gcc 有读数据的权限。想办法从编译下手。 首先第一个想到的是 #include，但是 #include 从工作原理上来说会对文件做操作，而 dynamic.out 都是两行的大数字，不是标准 C 文件，调了半个小时放弃。 然后胡乱搜索，最终发现了这篇文章，里面提到可以用 .incbin 这个 inline asm 编译期包含文件。 然后这题就做完了？没有。由于我的汇编水平相比去年长进十分有限（$|\Delta| < \epsilon$），我照着这篇文章和 Stackoverflow 的好多回答抄的代码都 crash 了。然后我搜到了这个项目，发现是 500 行的 header-only，直接 copy 交了，然后 WA 了。重新读了遍代码，发现是没判断输入，一把子全输出了,~~直接把打 ACM 的经验全部扔了~~，改改然后 fuzz 一下就过了。

```c
// 这里应该有上面仓库提到的 .h

#include 

INCTXT(stt, "./data/static.out");
INCTXT(dy0, "./data/dynamic0.out");
INCTXT(dy1, "./data/dynamic1.out");
INCTXT(dy2, "./data/dynamic2.out");
INCTXT(dy3, "./data/dynamic3.out");
INCTXT(dy4, "./data/dynamic4.out");

INCTXT(sttIn, "./data/static.in");
INCTXT(dy0In, "./data/dynamic0.in");
INCTXT(dy1In, "./data/dynamic1.in");
INCTXT(dy2In, "./data/dynamic2.in");
INCTXT(dy3In, "./data/dynamic3.in");
INCTXT(dy4In, "./data/dynamic4.in");

int main() {
  char input[2000];
  scanf("%s", input);
  int l = strlen(input);
  input[l] = '\n';
  input[l + 1] = '\0';
  if (strcmp(input, gsttInData) == 0) {
    printf("%s", gsttData);
    return 0;
  }
  if (strcmp(input, gdy0InData) == 0) {
    printf("%s", gdy0Data);
    return 0;
  }
  if (strcmp(input, gdy1InData) == 0) {
    printf("%s", gdy1Data);
    return 0;
  }
  if (strcmp(input, gdy2InData) == 0) {
    printf("%s", gdy2Data);
    return 0;
  }
  if (strcmp(input, gdy3InData) == 0) {
    printf("%s", gdy3Data);
    return 0;
  }
  if (strcmp(input, gdy4InData) == 0) {
    printf("%s", gdy4Data);
    return 0;
  }
}
```

### analysis: 微积分计算小练习

看了下执行脚本，应该是需要通过 XSS 给 cookie 弄出来。试了下容器里没有网，掉头看第一个页面。 第一个页面里随便玩了几次，发现输入相同的 input 吐出来的结果是一样的，把 result= 后面的 value 拖进 CyberChef 然后 URL decode 了一下，自动检测出来是 base64 过后的 score:username 数据。 审计了一下前端代码，发现这两个地方直接做的 HTML 拼接，那都有注入点。fuzz 了一下得到一个可行的 payload： 转成 base64，encoding 完了拼一下链接，交了就过了。

Documented artifact:
xss:123

### flag_recovery: flag1

拉了个镜像，随便写了个读文件的代码，编译完交了就过了……

```c
#include 

int main() {
  FILE *f = fopen("/flag1", "r");

  int c = fgetc(f);
  while (c != EOF) {
    putchar(c);
    c = fgetc(f);
  }
  fclose(f);
}
```

### flag_recovery: flag2

Wine 本身并不是搞了个 sandbox 或者 vm 之类的东西，而是相当于当你调用 Win32api 的时候，link 到的库是 Wine 的库，Wine 提供了这些函数在 Linux 下的等价（或者说勉强能用）的实现，然后直接跑，而至于原生 Linux 函数就直接 passthrough 了。 虽然这些我都知道，但是做的非常磕绊。因为第一问给了我一个错觉，以为直接 syscall 就行了，尝试直接 execve，发现跑不起来，然后尝试了一众 Windows API，比如 CreateProcess, ShellExecute 等等，都找不到资源，然后根据第一问的 flag 尝试去遍历文件夹，还把运行环境给摸透了，但是最后就是跑不起来，一度让我怀疑自己是不是方向走远了。 最后翻了翻去年自己的题解找灵感，发现好像还可以试试汇编直接 call syscall，又把 x86 syscall 表翻了出来，照着抄了下就过了……

```c
#include 

int main() {
  asm("mov $0x0b, %eax; mov $.LC0, %ebx; mov $0, %ecx; mov $0, %edx; int $0x80; "
      ".LC0: .string \"/readflag\"");
}
```

### analysis: 蒙特卡罗轮盘赌

拉了镜像跑了下，发现后面 clock() 的数值大概在 1000 上下，写了个模拟从 0~2000 各模拟了一遍，然后跟题目交互了一下，一次过。

```c
#include 
#include 
#include 
#include 

double rand01() { return (double)rand() / RAND_MAX; }

void monte_carlo(unsigned int seed, int count) {
  srand(seed);
  printf("%u: ", seed);

  for (int i = 0; i = 3) {
    int timestamp = (int)strtol(argv[1], NULL, 10);
    int count = (int)strtol(argv[2], NULL, 10);
    monte_carlo(timestamp, count);
  }
}
```

### analysis: HS384

给定了惜字如金化的 secret 和 sha384 后的结果，字典很小可以直接枚举然后爆，写个脚本几秒就算出来了。 本届最谜语人题目，我一开始直接爆了所有可见 ascii 字符，看榜上这么多人过得飞快寻思也不是都有超算啊，然后看了下补充说明，猜测是这样，然后 fuzz 了两个小时过了。

```python
from hashlib import sha384
from hmac import digest
from base64 import urlsafe_b64encode
from os import getcwd, path

def traverse(candidate, count, fixed=False):
    if len(candidate) == 1:
        if fixed:
            yield candidate * count
            if count > 1:
                yield candidate * (count - 1) + 'e'
            return
        for i in range(1, count + 1):
            yield candidate * i
            if i > 1:
                yield candidate * (i - 1) + 'e'
    else:
        sz = count - len(candidate) + 1
        can, nxt = candidate[0], candidate[1:]
        for i in range(1, sz + 1):
            lhs = can * i
            for rhs in traverse(nxt, count - i, fixed):
                yield lhs + rhs

def xzrj(s):
    return '.'.join(map(xzrj_part, s.split('.')))

def xzrj_part(s):
    ret = [s[0]]
    for i in range(1, len(s)):
        if s[i] in 'aeiou.0123456789':
            ret.append(s[i])
        elif s[i] != ret[-1]:
            ret.append(s[i])

    if len(s) > 1:
        if ret[-1] == 'e' and ret[-2] not in 'aeiou.0123456789':
            ret = ret[:-1]
    return ''.join(ret)

# ustc.edu.cn
def get_key():
    for first in traverse('stc', 31):
        for second in traverse('d', 32 - len(first)):
            for third in traverse('cn',
                                  34 - len(first) - len(second),
                                  fixed=True):
                key = 'u' + '.'.join([first, f'e{second}u', third])
                if xzrj(key) == 'ustc.edu.cn' and '62074271866' in sha384(
                        key.encode()).hexdigest():
                    return key

if __name__ == "__main__":
    key = get_key()
    print(f'key={key}, sha348(key)={sha384(key.encode()).hexdigest()}')

    for _ in range(3):
        file = input('input a path: ')
        with open(path.join(getcwd(), file), 'rb') as f:
            print('digest: ',
                  urlsafe_b64encode(digest(key.encode(), f.read(), sha384)))
```

### analysis: 置换群上的 DSA

给定对称群 $S_n$，随机选一个元素 $s\in S_n$，然后给定 $n$ 和 $s^e, e=65537$，求 $s$。 首先是对称群的一些非常好用的性质： 考虑对称群上元素的两行置换写法，其实两行交换一下就是逆元，开销非常小。 元素的阶 $\sigma(s)$，也就是 $(\mathbb{Z}/{n}\mathbb{Z})^\times$ 上的 $\phi(n)$，实际上将群写成轮换形式，就是对轮换长度求一下最小公倍数，同时还有 $s^{\sigma(s)}=\text{id}$。 群上的乘法其实就是对元素做交换，虽然有左右乘的关系，但是本题都是 $s$ 的倍数，所以可以直接搞。 然后其实是解一个很简单的问题。由于 $e$ 一定跟元素的阶 $\sigma(s^e)$ 互质，而这个群的阶又至少能整除 $s$ 的阶，我们可以尝试构造式子： $$ (s^e)^p\times s^{q\sigma(s^e)}=s, \<REDACTED_FLAG>\ p, q\in\mathbb{Z} $$ 注意到 $s^{q\sigma(s)}=s^{q\sigma(s^e)}=\text{id}$，提一下

```python
from pwn import remote
import json
from sympy import gcdex
from sage.all import *

def task1(remote: remote):
    print("[+] Start task 1.")
    remote.sendlineafter(
        b'Hi, welcome to permutation world. Choose one challenge to solve.\n> 1. RSA in permutation group.\n> 2. DHKE in permutation group.\n> 3. DHKE++ in permutation group.\n> other: exit()\n\n> your choice: ',
        b'1',
        timeout=1)
    remote.recvuntil(
        b'Since the order of the permutation group can be computed easily, the RSA cryptography is not safe in this gruop.\nAnyway, I decide to give this flag to you for free. Just get it!\n',
        timeout=1)
    for i in range(15):
        line = remote.recvline().decode()
        n = int(line.split(',')[0][24:])
        print(f"[+] Round {i+1}: n = {n}")
        remote.recvuntil(b'[+] my encrypted secret is here: \n')
        secret = <REDACTED_SECRET>
        print(f"[+] Round {i+1}: secret[:10] = {secret[:10]}")

        ## CORE
        Sn = SymmetricGroup(n)
        secret = <REDACTED_SECRET>
        a = gcdex(65537, secret.order())[0]
        ans = bp(Sn.identity(), secret if a > 0 else secret.inverse(), abs(a))

        print(f"[+] Round {i+1}: ans[:10] = {ans.domain()[:10]}")
        remote.sendlineafter(
            b'[+] Prove that you own the secret (a list like [1,2,3]): \n> your answer: ',
            json.dumps(ans.domain()).encode(),
            timeout=1)
        line = remote.recvline()
        if line != b'Good job\n':
            print(f"[!] Round {i+1}: Failed! line = {line}")
            return

    print(f'[+] All done!')
    print(f'[+] Remain bytes: {remote.recv()}')
```

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `players/lxdlam/writeups.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/lxdlam/writeups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
