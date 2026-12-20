# mcfx

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-45ECB7A3194570B5`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: players/mcfx/writeup.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/mcfx/writeup.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

古道热肠的出题人迅捷而准确地定位到了选手 M 口中的 Writeup 代码。定睛一看，其中充斥着各样精妙繁复的宏定义与模板类（此等混淆传闻只曾在 OI 竞赛中出现过）。 并没有精妙繁复的宏定义与模板类（（ 另外这个板子于今年加了一些功能，它变得更长了（（ 今年的 Writeup 代码没有一题出现了这个板子！

## Concept

古道热肠的出题人迅捷而准确地定位到了选手 M 口中的 Writeup 代码。定睛一看，其中充斥着各样精妙繁复的宏定义与模板类（此等混淆传闻只曾在 OI 竞赛中出现过）。 并没有精妙繁复的宏定义与模板类（（ 另外这个板子于今年加了一些功能，它变得更长了（（ 今年的 Writeup 代码没有一题出现了这个板子！

## Objective

Reproduce the documented solution for mcfx and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 透明的文件
- 旅行照片
- FLAG 助力大红包
- 轻度失忆

## Tools

netcat, python, pwntools, gdb, strings, uncompyle6, gmpy2, pycryptodome, z3, sage

## Phases

### analysis: 透明的文件

根据经验，看出是 ANSI转义序列，进而发现在每个 [ 前面缺了个 \033。 接下来再把空格替换成可显示的字符，就可以跑出来了。

```python
import sys

s = open('transparent.txt', 'r').read()
s = s.replace('[', '\033[').replace(' ', 'O')
sys.stdout.write(s)
```

### analysis: 旅行照片

先注意到了远处的港口，然后在有港口的城市里找了一大圈，没能发现。 然后注意到，这个肯德基的外墙是蓝色的，搜索“肯德基 蓝色外墙”得到一个结果：秦皇岛蒂芙尼蓝 kfc。 进一步搜索可以得到他的位置：新奥海底世界海豚馆，在地图上可以看到电话是 0335-7168800，而外墙上的字是“海豚馆”。 对于前三个题，可以直接爆破：

```python
import base64, requests
from urllib.parse import quote
from multiprocessing.dummy import Pool
from tqdm import tqdm

def bans(x, y, z, phone, p):
    return base64.b64encode(('1=%s&2=%s&3=%s&4=%s&5=%s' % (x, y, z, phone, quote(p))).encode()).decode()

def tryans(x):
    r = requests.get('http://{target_ip}:10055/%s.txt' % x)
    if r.status_code != 404:
        print(r.text)

anss = []
for i in 'abcdefgh':
    for j in 'abcde':
        for k in range(30):
            anss.append(bans(i, j, k, '0335-7168800', '海豚馆'))

for x in anss:
    if x == 'MT1iJjI9ZCYzPTIxJjQ9MDMzNS03MTY4ODAwJjU9JUU2JUI1JUI3JUU4JUIxJTlBJUU5JUE2JTg2':
        print('ok')

p = Pool(20)
list(tqdm(p.imap(tryans, anss), total=len(anss)))
```

### flag_recovery: FLAG 助力大红包

看到要传入 ip，惯例试了试 X-Forward-For，然后发现可行。于是写了个随机 ip 的程序。 然后经实验，每个 /8 只能助力一次，于是改了改程序：

```python
import requests
import random

for a in range(256):
    ip = '%d.0.0.0' % a
    headers = {'X-Forwarded-For': ip}
    r = requests.post('http://{target_ip}:10888/invite/xxx', data={'ip': ip}, headers=headers)
    print(r.text)
```

### analysis: 轻度失忆

不使用字符串字面量，就可以绕过 .data 段的限制。

```c
main() {
  char s[14];
  s[0] = 'H';
  s[1] = 'e';
  s[2] = 'l';
  s[3] = 'l';
  s[4] = 'o';
  s[5] = ',';
  s[6] = ' ';
  s[7] = 'w';
  s[8] = 'o';
  s[9] = 'r';
  s[10] = 'l';
  s[11] = 'd';
  s[12] = '!';
  s[13] = 0;
  puts(s);
}
```

### analysis: 记忆清除

这是一个非预期解。 最开始我考虑能不能让程序就从一大堆 0 上面运行过去，然后发现 0000 只有在 x86-64 才是有效的指令，于是这条路没了。 然后我研究能不能改段名，或者把 main 放到其他段，等等。然后看到了这个： 很可惜，程序的入口点 _start 还是在 .text 段，这么做还是会让程序无法执行。 卡了两天之后，我实在不会了，于是试图绕过删段。我猜测让硬盘空间爆炸，/tmp/play/seczero.bin 装不下整个 .text 段时，他就会无法正常工作，而实测确实如此： （1 << 24 是根据题目环境尝试出来的，刚好可以装下编译出的 binary） （至于尝试方法，每次乘 2 就行，能装下老 binary + dump 出的段说明也可以装下新的 binary）

```c
__attribute__((section(".plt"))) int main() {}
```

### analysis: 记忆清除 (command 2)

这是一个非预期解。 最开始我考虑能不能让程序就从一大堆 0 上面运行过去，然后发现 0000 只有在 x86-64 才是有效的指令，于是这条路没了。 然后我研究能不能改段名，或者把 main 放到其他段，等等。然后看到了这个： 很可惜，程序的入口点 _start 还是在 .text 段，这么做还是会让程序无法执行。 卡了两天之后，我实在不会了，于是试图绕过删段。我猜测让硬盘空间爆炸，/tmp/play/seczero.bin 装不下整个 .text 段时，他就会无法正常工作，而实测确实如此： （1 << 24 是根据题目环境尝试出来的，刚好可以装下编译出的 binary） （至于尝试方法，每次乘 2 就行，能装下老 binary + dump 出的段说明也可以装下新的 binary）

```c
#include 
__attribute__((section(".text"))) char s[1 << 24] = {0};
int main() { puts("Hello, world!"); }
```

### analysis: 图之上的信息

搜索到 GraphQL 相关攻击，找到 一篇文章，按这个来查询： 得到了所有可用的字段。 最后查询 {"query":"{ user(id:1) { privateEmail }}"} 即可得到 flag。

**Expected:** {__schema{<REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG>}}}fragment FullType on __Type{kind name description fields(includeDeprecated:true){name description <REDACTED_FLAG><REDACTED_FLAG>isDeprecated deprecationReason}<REDACTED_FLAG><REDACTED_FLAG>enumValues(includeDeprecated:true){name description isDeprecated deprecationReason}<REDACTED_FLAG>}fragment InputValue on __InputValue{name description <REDACTED_FLAG>defaultValue}fragment TypeRef on __Type{kind name <REDACTED_FLAG>}}}}}}}

### analysis: 加密的 U 盘

猜测改密码不会更改实际使用的密钥，遂如下操作： 即可得到 flag。

```bash
cp day1.img tmp.img
losetup -fP tmp.img
cryptsetup open /dev/loop13p1 test2 # 然后输入密码
cp day2.img tmp.img # 直接覆盖了
mount /dev/mapper/test2 /mnt/tmp
cat /mnt/tmp/flag.txt
```

### analysis: Level 2

每个程序运行时，锅里都会被重置，那么只能想办法让 128 个程序中的某一个恰好能做出菜谱。 而菜谱是根据所有程序的 hash 计算的，所以可以随机生成程序然后检查是否成功。 不难计算出成功概率是 $\frac{128}{32^6}\approx 1.2\times 10^{-7}$，在现代计算机上较快能枚举出来。 枚举完之后，可以调用页面下方的 debug 系列函数批量加入程序：

```js
require('./cybercook_1.js')
function genCode() {
    let res = '', ra = [];
    for (let i = 0; i < 6; i++) {
        let a = parseInt(Math.random() * 32) + 1;
        res += '向右 ' + a + ' 步\n';
        res += '拿起 1 个物品\n';
        res += '向左 ' + a + ' 步\n';
        res += '放下 1 个物品\n';
        ra.push(a - 1);
    }
    return [res, ra];
}
function chk() {
    codes = [];
    lss = [];
    for (let i = 0; i < 128; i++) {
        const [code, ls] = genCode();
        codes.push(code);
        lss.push(ls);
    }
    const vm = CyberCook.nextDay(2, codes)
    rp = vm.info().recipe
    for (let i = 0; i < 128; i++) {
        let flag = true
        for (let j = 0; j < 6; j++)
            flag &= rp[j] == lss[i][j]
        if (flag) return [codes, lss];
    }
    return [0, 0];
}
while (1) {
    const [codes, lss] = chk();
    if (codes != 0) {
        for (let i = 0; i < 128; i++) {
            console.log(i + ' ' + lss[i])
        }
        break;
    }
}
```

### analysis: Level 2 (command 2)

每个程序运行时，锅里都会被重置，那么只能想办法让 128 个程序中的某一个恰好能做出菜谱。 而菜谱是根据所有程序的 hash 计算的，所以可以随机生成程序然后检查是否成功。 不难计算出成功概率是 $\frac{128}{32^6}\approx 1.2\times 10^{-7}$，在现代计算机上较快能枚举出来。 枚举完之后，可以调用页面下方的 debug 系列函数批量加入程序：

```js
function genCode(s) {
    var res = '';
    for (var i = 0; i < 6; i++) {
        var a = s[i] + 1;
        res += '向右 ' + a + ' 步\n';
        res += '拿起 1 个物品\n';
        res += '向左 ' + a + ' 步\n';
        res += '放下 1 个物品\n';
    }
    return res;
}

var ss = [[1, 8, 31, 27, 7, 13], [7, 12, 21, 14, 27, 23], [10, 21, 31, 5, 2, 12], [26, 2, 24, 8, 17, 5], [11, 3, 4, 21, 17, 14], [29, 28, 22, 6, 24, 0], [28, 6, 22, 31, 0, 12], [2, 7, 18, 21, 22, 28], [24, 24, 21, 5, 22, 7], [1, 12, 19, 29, 12, 31], [31, 21, 27, 25, 6, 9], [19, 15, 30, 24, 23, 2], [28, 12, 25, 11, 7, 1], [27, 1, 18, 15, 24, 14], [10, 14, 6, 13, 25, 20], [0, 21, 20, 10, 25, 9], [5, 26, 19, 12, 6, 18], [4, 13, 8, 5, 5, 15], [18, 9, 18, 8, 11, 7], [8, 2, 24, 15, 1, 3], [17, 13, 2, 19, 1, 28], [8, 7, 24, 31, 15, 16], [9, 31, 9, 25, 12, 2], [19, 7, 9, 1, 20, 8], [25, 2, 21, 13, 10, 30], [13, 29, 22, 4, 29, 24], [14, 24, 20, 19, 5, 10], [27, 9, 30, 28, 23, 11], [25, 2, 1, 5, 9, 11], [24, 13, 17, 4, 19, 0], [9, 16, 11, 27, 28, 24], [26, 26, 22, 9, 26, 20], [16, 11, 19, 23, 16, 17], [4, 22, 31, 0, 31, 27], [4, 11, 25, 11, 18, 27], [6, 13, 11, 6, 3, 10], [25, 14, 28, 6, 17, 6], [19, 2, 4, 6, 6, 30], [31, 9, 12, 10, 28, 20], [4, 29, 12, 18, 13, 13], [1, 15, 5, 30, 18, 27], [25, 10, 8, 20, 6, 13], [28, 12, 0, 12, 25, 31], [24, 14, 11, 20, 13, 2], [13, 4, 24, 5, 27, 30], [28, 6, 25, 25, 26, 14], [30, 14, 29, 17, 26, 6], [1, 24, 7, 10, 5, 2], [9, 16, 8, 14, 8, 25], [13, 20, 11, 21, 10, 21], [6, 3, 24, 18, 27, 10], [23, 23, 30, 2, 15, 16], [28, 8, 12, 21, 25, 17], [1, 9, 10, 31, 6, 0], [7, 8, 30, 13, 5, 26], [15, 30, 13, 28, 2, 20], [1, 2, 25, 30, 22, 7], [2, 24, 7, 3, 6, 26], [14, 8, 4, 29, 31, 14], [4, 4, 31, 19, 12, 31], [25, 7, 31, 29, 2, 23], [29, 19, 5, 27, 5, 23], [23, 22, 5, 30, 22, 11], [3, 23, 4, 28, 10, 5], [28, 8, 16, 6, 1, 29], [21, 24, 14, 19, 15, 10], [24, 22, 16, 12, 9, 20], [15, 29, 12, 27, 26, 13], [24, 28, 9, 11, 10, 19], [28, 1, 19, 30, 31, 6], [25, 18, 21, 20, 16, 3], [13, 21, 15, 18, 19, 26], [4, 5, 27, 18, 28, 31], [18, 23, 4, 4, 12, 13], [16, 0, 16, 17, 30, 15], [29, 14, 15, 23, 30, 27], [6, 4, 8, 2, 0, 4], [28, 15, 30, 14, 11, 12], [29, 4, 18, 15, 11, 19], [15, 5, 22, 11, 19, 3], [9, 1, 10, 11, 26, 15], [22, 11, 0, 22, 14, 24], [29, 23, 19, 18, 14, 10], [14, 0, 20, 16, 11, 11], [28, 7, 12, 17, 5, 15], [4, 27, 19, 6, 24, 26], [5, 6, 19, 7, 22, 17], [30, 9, 25, 10, 13, 8], [8, 7, 2, 22, 24, 20], [4, 12, 20, 16, 4, 27], [27, 10, 27, 14, 6, 30], [25, 14, 30, 8, 28, 24], [4, 4, 9, 1, 22, 30], [12, 20, 15, 30, 26, 9], [19, 9, 26, 29, 2, 11], [22, 21, 26, 18, 22, 12], [11, 29, 8, 10, 1, 28], [15, 1, 2, 17, 22, 5], [28, 24, 6, 7, 8, 18], [8, 0, 21, 3, 24, 14], [28, 21, 23, 7, 30, 11], [29, 11, 11, 11, 17, 25], [1, 29, 14, 20, 7, 14], [2, 15, 31, 0, 3, 19], [2, 28, 30, 17, 16, 12], [12, 29, 31, 18, 24, 28], [11, 8, 18, 28, 15, 6], [18, 24, 23, 20, 22, 28], [4, 31, 14, 21, 17, 10], [17, 15, 9, 17, 12, 4], [18, 4, 23, 16, 3, 0], [6, 13, 8, 14, 19, 27], [25, 5, 16, 29, 6, 0], [5, 4, 6, 10, 22, 10], [2, 15, 18, 4, 8, 29], [24, 20, 17, 23, 23, 31], [22, 29, 10, 14, 20, 27], [2, 29, 0, 10, 16, 23], [7, 22, 21, 25, 9, 6], [14, 30, 30, 11, 30, 1], [3, 27, 8, 24, 0, 31], [1, 8, 11, 17, 7, 6], [10, 31, 5, 28, 5, 30], [28, 16, 11, 2, 20, 19], [21, 5, 29, 0, 11, 29], [31, 8, 26, 22, 14, 25], [28, 29, 13, 27, 5, 20], [31, 31, 21, 18, 24, 19]];
for (i = 0; i < 128; i++)debugSaveProgram('a' + i, genCode(ss[i]));
```

### analysis: Level 3

执行题目给出的示例可以发现一个有趣的事情：放下的盘子在程序执行完之后不会被重置。于是我们可以利用盘子传递信息。 而第一个锅的位置是 56 也有很强的提示性：$56=7\times 8$，前面的空位刚好可以用二进制存下每个物品的编号。 但是实际上很难把 56 个空位全都用来存储物品编号。如果不在代码里用临时变量存储当前在处理第几个物品，就需要对这八个物品分别编写代码，每个物品将只有 9 条代码的空间，显然是不够的。而维护了临时变量，就不能把 56 个空位都用来存编号了。 我最后选择的方案是存储 7 个物品，每个物品用 7 bit 存储编号，再用 1 bit 存储是否被处理了。每次找到第一个没有被处理的物品，然后按照编号拿到一定个数的物品，再循环到那个物品的位置，拿起来放进锅里。而最后剩下的那个物品可以类似上一问，爆破 hash。

```js
const fs = require('fs');

require('./cybercook_1.js')

for (let T = 200; ; T++) {
    const codes = []

    for (let i = 0; i < 56; i++) {
        const code = '向下 1 步\n向右 ' + i + ' 步\n放下盘子'
        const code0 = '向下 1 步\n放下盘子'
        codes.push(i ? code : code0);
    }

    const code = fs.readFileSync("q4_5.txt").toString('utf-8')
    codes.push(code.replace('NNN', T.toString()))

    const vm = CyberCook.nextDay(3, codes)
    if (vm.info().recipe[0] == 127) {
        console.log(T);
        break;
    }
}
```

### analysis: Level 3 (command 2)

执行题目给出的示例可以发现一个有趣的事情：放下的盘子在程序执行完之后不会被重置。于是我们可以利用盘子传递信息。 而第一个锅的位置是 56 也有很强的提示性：$56=7\times 8$，前面的空位刚好可以用二进制存下每个物品的编号。 但是实际上很难把 56 个空位全都用来存储物品编号。如果不在代码里用临时变量存储当前在处理第几个物品，就需要对这八个物品分别编写代码，每个物品将只有 9 条代码的空间，显然是不够的。而维护了临时变量，就不能把 56 个空位都用来存编号了。 我最后选择的方案是存储 7 个物品，每个物品用 7 bit 存储编号，再用 1 bit 存储是否被处理了。每次找到第一个没有被处理的物品，然后按照编号拿到一定个数的物品，再循环到那个物品的位置，拿起来放进锅里。而最后剩下的那个物品可以类似上一问，爆破 hash。

```js
debugDeleteProgram('示例 1')
debugDeleteProgram('示例 2')
debugDeleteProgram('示例 3')
for (let i = 0; i > j & 1) debugRunProgram(app.programs[i * 8 - 8 + (7 - j)]);
    }
}
debugRunProgram(app.programs[56]);
```

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `players/mcfx/writeup.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/mcfx/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
