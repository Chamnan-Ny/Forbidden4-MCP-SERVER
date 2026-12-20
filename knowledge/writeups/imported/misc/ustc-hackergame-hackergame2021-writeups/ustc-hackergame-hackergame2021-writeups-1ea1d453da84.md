# Write up for Hackergame2021

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-59BD93A57B86551F`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: players/4qwerty7/writeup.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/4qwerty7/writeup.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

随便点点，发现page是UNIX时间戳，改成 Math.floor(Date.now() / 1000) 即可。 例如 http://{target_ip}:10000/?page=1635557347。

## Concept

随便点点，发现page是UNIX时间戳，改成 Math.floor(Date.now() / 1000) 即可。 例如 http://{target_ip}:10000/?page=1635557347。

## Objective

Reproduce the documented solution for Write up for Hackergame2021 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 进制十六——参上
- 去吧！追寻自由的电波
- 透明的文件
- 旅行照片

## Tools

python, pwntools, gdb, file, radare2, docker, z3

## Phases

### analysis: 进制十六——参上

图片右边被遮住了但是左边没有，所以直接把左边HEX复制出来并输出： PS: 用 QQ 去 OCR 时发现还有识别出错的#

```php
<?php
    echo hex2bin("...");
```

### analysis: 去吧！追寻自由的电波

首先搜索 wireless alphabet 等关键词得到一个单词对应字母的列表（例如：https://en.battlestarwikiclone.org/wiki/Colonial_wireless_alphabet）。 听了半天得到一部分单词，发现并不听得懂emmm 提示说一定是清晰的，遂考虑做变换。 从 p😭q 提供的代码里得知 librosa，遂做一定变换： 这里改采样率是因为原来太块了，听不清。考虑改成 -y 是因为这是网上某个例子里的最简单的。

```python
import librosa
import librosa.display
import soundfile as sf

y,sr = librosa.load("radio.mp3")	#y为长度等于采样率sr*时间的音频向量
sf.write('new_radio.wav', -y, sr // 4)
```

### analysis: 透明的文件

不要用 cmd 遂打开 Windows Terminal。 \[39m 这个看旧版 node.js 的时候很熟悉啊。 回（bai）忆（du）了一下发现前面还缺个 \e。 补完后在WSL用echo -e输出了发现什么都没有输出，当时有一些字符被遮掉了。 遂先填满屏幕再输出，发现轮廓就是flag。 PS：看题解似乎把空格改成别的还能看到色彩。

```bash
# 填充
echo -e "\e[0;0\u25a0\u25a0...\u25a0\u25a0"
export PS1=
# 输出
echo -e "\e[0;0H\e[20;58H\e[8;34H\e[13;27..."
```

### analysis: 旅行照片

Google 了 IM2GPS 之类的东西没找到现成的。Google 地图的拍照记录功能给了我个错误地址（似乎是错误的基于IP的定位？）让我找了半天。 最后还是从图片出发，天蓝色KFC是甜品店啊，后来搜 KFC 甜品店 海边 的时候发现甜品店怎么不是这个颜色的？ 原来天蓝色的KFC还有特别的品牌冠名，没几家，还有网红打卡。 遂用 百度全景（里面还没这个KFC）、打开图片等内容推断出最后两问，前两问也能按照全景、树叶长势和阴影猜个大概。第三题没找对水平线（直接把图片当成水平拍的了），猜错了楼层。 看到验证方式似乎是在鼓励爆破？（不是动态服务器） 遂爆破得到答案（没把14层列入搜索范围又找了好久😭）

```js
1=a&2=a&3=10&4=0335-7168800&5=%E6%B5%B7%E8%B1%9A%E9%A6%86.txt

for (let a of 'abcdefgh') {
	for (let b of 'abcde') {
		for (let i = 5; i  $.ajax(btoa('1=' + encodeURIComponent(a) + '&2=' + encodeURIComponent(b) + '&3=' + encodeURIComponent(i.toString()) + '&4=0335-7168800&5=%E6%B5%B7%E8%B1%9A%E9%A6%86') + '.txt').done((x) => console.log('bingo', x)).fail(res))
		}
	}
}

// <REDACTED_FLAG>

// 1=b&2=e&3=14&4=0335-7168800&5=%E6%B5%B7%E8%B1%9A%E9%A6%86
```

### flag_recovery: FLAG 助力大红包

前端验证是前端读取别人家后端验证的结果后提交，这个很容易改，后端验证用经典的X-Forwarded-For也可以bypass。 然后就把每个/8网段都随机个ip提交一波。 发现访问过于频繁好几次了还不好？ 最后似乎修过后好用了。 经过多次验证发现2s提交一次不会触发流控。

```javascript
for (let i = 0; i  setTimeout(x, 100));
}
```

### analysis: Amnesia

第一题想办法不要让字符串出现在 data 里就行： 第二题给我整崩溃了，gdb 看到 .text 开头就崩溃（又是找改eax初始值的方法（似乎Linux内核启动线程的时候会初始化为0？不清楚后面为什么会改成特定值？linker干的？），又是找改entry的方法（让entry改成非\_start）,又是找覆盖\_start符号的方法，皆未果） 后来说在 ustclug/debian:10 里eax初始指向stack上可写的部分？？？

```c
#include 
#include 
#include 
#include 

int main() {
    // 注意 char *str 会把后面的字符串编译到常量池里
	char str[] = "Hello, world!\n";
	int ret = write(1, str, 14);
	_exit(0);
}
```

### analysis: 图之上的信息

guest 登进去发现一个调 graphql 的的接口。 找了半天文档发现有查询元信息的方法： PS：赛后看题解发现似乎查询名称也可以用正常方法查到，不需要看错误信息

```javascript
fetch("http://{target_ip}:15001/graphql", {
  "headers": {
    "accept": "application/json, text/plain, */*",
    "accept-language": "zh-CN,zh;q=0.9,en;q=0.8",
    "content-type": "application/json"
  },
  "referrer": "http://{target_ip}:15001/notes",
  "referrerPolicy": "strict-origin-when-cross-origin",
  "body": "{\"query\":\"query { __schema {    types {      name    }  } }\"}",
  "method": "POST",
  "mode": "cors",
  "credentials": "include"
});
// 发现 Guser
fetch("http://{target_ip}:15001/graphql", {
  "headers": {
    "accept": "application/json, text/plain, */*",
    "accept-language": "zh-CN,zh;q=0.9,en;q=0.8",
    "content-type": "application/json"
  },
  "referrer": "http://{target_ip}:15001/notes",
  "referrerPolicy": "strict-origin-when-cross-origin",
  "body": JSON.stringify({query: `query {
  __type(name: "GNote") {
    name
    kind
  }
}`}),
  "method": "POST",
  "mode": "cors",
  "credentials": "include"
});
// 发现 privateEmail
fetch("http://{target_ip}:15001/graphql", {
  "headers": {
    "accept": "application/json, text/plain, */*",
    "accept-language": "zh-CN,zh;q=0.9,en;q=0.8",
    "content-type": "application/json"
  },
  "referrer": "http://{target_ip}:15001/notes",
  "referrerPolicy": "strict-origin-when-cross-origin",
    // 猜 uid = 1
  "body": JSON.stringify({query: `query {
  GUser(id: 1) {
    id, privateEmail
  }
}`}),
  "method": "POST",
  "mode": "cors",
  "credentials": "include"
});
// 错误提示用 user 查
fetch("http://{target_ip}:15001/graphql", {
  "headers": {
    "accept": "application/json, text/plain, */*",
    "accept-language": "zh-CN,zh;q=0.9,en;q=0.8",
    "content-type": "application/json"
  },
  "referrer": "http://{target_ip}:15001/notes",
  "referrerPolicy": "strict-origin-when-cross-origin",
  "body": JSON.stringify({query: `query {
  user(id: 1) {
    id, privateEmail
  }
}`}),
  "method": "POST",
  "mode": "cors",
  "credentials": "include"
});
```

### analysis: 图之上的信息 (command 2)

guest 登进去发现一个调 graphql 的的接口。 找了半天文档发现有查询元信息的方法： PS：赛后看题解发现似乎查询名称也可以用正常方法查到，不需要看错误信息

Documented artifact:
{
  __schema {
    queryType {
      name
      fields {
        name
        args {
          name
        }
      }
    }
  }
}

### analysis: 加密的 U 盘

按流程（fdisk + cryptsetup luksOpen + fdisk + mount）（百度去年的LUKS题）走一遍day1的加载。 这里发现密钥可以有多个，每个都可以打开，可实际数据肯定只有一种加密，怎么回事呢？（毕竟数据可没法验证环签名） 给了两个文件，所以拖到 BCompare 里看看，发现只有开头和后面的一小部分不同。但前面流程的最后一步提到实际数据就在后面而不是前面。(后面大部分相同说明实际加密的密钥相同) 所以把前面直接复制过来。 然后按流程打开。 通过flag得知它改的是ring上的密钥，LUKS里这个密钥解密得到master key再用master key解密真正的信息。从而解答了我的疑惑。 PS: 读题解发现有dump-master-key而不是暴力combine的做法。

```python
with open('day1.0.My Disk.img', 'rb') as f1:
    d1 = f1.read()

with open('day2.0.My Disk.img', 'rb') as f2:
    d2 = f2.read()

nd = d1[0:0xc1000] + d2[0xc1000:]

with open('dayX.img', 'wb') as f:
    f.write(nd)
```

### analysis: 赛博厨房

题目规则比较模糊，具体看代码（由于有map文件，所以devtool里可以看到webpack前的更友好的源码）。 玩几次发现前两题不会变。 第一题就走过去、放进去就可以了。 第二题发现还有代码长度限制。用“如果手上的物品大于等于 n 向下跳转 m 行”构造一个循环即可。 第三题发现我要预言下一天的情况，而且明明一开始下一天都不变，我加上代码就变了。 最后发现是按所有程序的 SHA256 的 SHA256 来当 seed 算出结果的。 搜索空间是 $32^6/128$ （每次可以打包128个程序一起来）貌似还可以。 这里只随机构造一次程序，后面靠打乱循序来改变最终的 seed，减少运算。 代码如下： PS：~~感觉像在挖矿~~。第四题用这个方法~~可能要较多的矿机~~。 第四题再玩了几盘发现清理厨房不会清理掉盘子。 然后 有盘子的地方丢x个拿x个手里数量不变，当其他地方就会少了x个。 而空地有56个。这就比较明显了，先用若干个程序放盘子，把菜谱（恰好可编码为 56 bit）传递给最后一个程序读取并执行。 然后就是构思怎样的程序不会超行数限制的事情了… 注意到PC、你拿的物品ID、你拿的物品

```javascript
import CryptoJS from 'crypto-js';
import arrayShuffle from 'array-shuffle';
import seedrandom from 'seedrandom'
import fs from 'fs';
function generatePos() {
    let ans = '', mark = [];
    for (let i = 0; i  i);
let tries = 0;
while (true) {
    tries ++;
    if (tries % 10000 == 0) console.log(tries);
    idx = arrayShuffle(idx);
    let seed = CryptoJS.SHA256(idx.map(v => ha[v]).join('\n')).toString(CryptoJS.enc.Hex);
    let range = 128;
    let length = 8;
    let prng = seedrandom(seed);
    let recipe = [];
    for (let i = 0; i  (x + range) % range);
    let key = recipe.join(',');
    if (see.has(key)) {
        console.log('has key: ', key);
        fs.writeFileSync('ans' + Math.random() + '.json', JSON.stringify({
            token: '',
            level: 2,
            seed: seed,
            programs: idx.map(v => arr[v]),
            executions: [idx.indexOf(see.get(key))],
          }));
        break;
    }
}
```

### analysis: 赛博厨房 (command 2)

题目规则比较模糊，具体看代码（由于有map文件，所以devtool里可以看到webpack前的更友好的源码）。 玩几次发现前两题不会变。 第一题就走过去、放进去就可以了。 第二题发现还有代码长度限制。用“如果手上的物品大于等于 n 向下跳转 m 行”构造一个循环即可。 第三题发现我要预言下一天的情况，而且明明一开始下一天都不变，我加上代码就变了。 最后发现是按所有程序的 SHA256 的 SHA256 来当 seed 算出结果的。 搜索空间是 $32^6/128$ （每次可以打包128个程序一起来）貌似还可以。 这里只随机构造一次程序，后面靠打乱循序来改变最终的 seed，减少运算。 代码如下： PS：~~感觉像在挖矿~~。第四题用这个方法~~可能要较多的矿机~~。 第四题再玩了几盘发现清理厨房不会清理掉盘子。 然后 有盘子的地方丢x个拿x个手里数量不变，当其他地方就会少了x个。 而空地有56个。这就比较明显了，先用若干个程序放盘子，把菜谱（恰好可编码为 56 bit）传递给最后一个程序读取并执行。 然后就是构思怎样的程序不会超行数限制的事情了… 注意到PC、你拿的物品ID、你拿的物品

```javascript
import CryptoJS from 'crypto-js';
import arrayShuffle from 'array-shuffle';
import seedrandom from 'seedrandom'
import fs from 'fs';

function resultFromScripts(scrs) {
    let seed = CryptoJS.SHA256(scrs.map(s => CryptoJS.SHA256(s.trim()).toString(CryptoJS.enc.Hex)).join('\n')).toString(CryptoJS.enc.Hex);
    let range = 128;
    let length = 8;
    let prng = seedrandom(seed);
    let recipe = [];
    for (let i = 0; i  (x + range) % range);
    return [seed, recipe];
}

const scrs = [];
for (let i = 0; i = 64) {
        v -= 64;
        executions.push(j);
    }
    j++;
    if (v >= 32) {
        v -= 32;
        executions.push(j);
    }
    j++;
    if (v >= 16) {
        v -= 16;
        executions.push(j);
    }
    j++;
    if (v >= 8) {
        v -= 8;
        executions.push(j);
    }
    j++;
    if (v >= 4) {
        v -= 4;
        executions.push(j);
    }
    j++;
    if (v >= 2) {
        v -= 2;
        executions.push(j);
    }
    j++;
    if (v >= 1) {
        v -= 1;
        executions.push(j);
    }
    j++;
}
executions.push(j);
fs.writeFileSync('ans2.js', "axios.post('/verify', " + JSON.stringify({
    token: <REDACTED_SECRET>',
    level: 3,
    seed: seed,
    programs: scrs,
    executions
}) + ");");
fs.writeFileSync('ans2.json', JSON.stringify({
    token: <REDACTED_SECRET>',
    level: 3,
    seed: seed,
    programs: scrs,
    executions
}));
```

### analysis: 灯，等灯等灯

~~啊，经典的*CPC题，我还知道一个绝妙的 $O(n^3)$(注意n是长或宽，不是$O((n^2)^3)$)的高斯消元方法，SWERC考过。(拿不到flag的flag+1)~~ 第一题还是直接用 z3-solver 求解。 后面求解不出来了。 写了一套随机搜索(大概像是模拟退火)程序，懒得改了，大概如下： 比赛结束只跑出462/2089的解（分别对于后两问）。 于是gg😭，我不配当*CPCer😭，还好已经退役了。 PS：题解不是*CPC相关啊，那没事了。

```python
from z3 import *

s = Solver()

ll = 12

x = []
y = []
for i in range(ll):
    ix = []
    y.append([0] * ll)
    for j in range(ll):
        ix.append(BitVec("x_%d_%d" % (i, j), 8))
    x.append(ix)

print('\n'.join([''.join([('0' if type(w) == BitVecNumRef else '1') for w in v]) for v in x]))

acc = [[189,189,189,189,189,33,33,33,189,189,189,189],[189,189,189,33,33,33,189,33,44,189,189,189],[189,189,189,189,189,33,33,33,33,189,189,189],[189,189,189,189,189,33,189,33,33,189,189,189],[189,189,189,33,33,189,189,33,33,33,189,189],[189,134,33,33,189,189,189,189,33,33,189,189],[189,144,33,33,189,189,189,189,33,189,189,189],[189,142,33,33,189,189,189,189,33,33,33,189],[189,100,142,33,189,189,189,189,33,33,33,189],[189,142,142,189,189,189,189,189,189,33,189,189],[189,59,142,33,189,189,189,189,33,189,189,189],[189,189,33,33,189,189,189,189,189,189,189,189]]
rel = [[0,0,1,0,0],[0,0,2,0,0],[1,2,3,2,1],[0,0,2,0,0],[0,0,1,0,0]]
for i in range(ll):
    for j in range(ll):
        for q in range(5):
            for w in range(5):
                rx = i + q - 2
                ry = j + w - 2
                if 0 = y,x - y,y - x)

ss = 0

for i in range(ll):
    for j in range(ll):
        #print(33 + acc[i][j], -33 + acc[i][j])
        #if type(x[i][j]) != BitVecNumRef:
        s.add(y[i][j] == acc[i][j]) # "cond_%d_%d" % (i, j)

print(s.check())
m = s.model()
print([ [ m.evaluate(x[i][j]) for j in range(ll) ] for i in range(ll) ])
```

**Expected:** #include 
using namespace std;
const int UUA = 10;
int best_ans = 40000;
random_device rd;
mt19937 mt(rd());
#define rand() (mt())
struct FF {
const int rreal[12][12] = {{189,189,189,189,189,33,33,33,189,189,189,189},{189,189,189,33,33,33,189,33,44,189,189,189},{189,189,189,189,189,33,33,33,33,189,189,189},{189,189,189,189,189,33,189,33,33,189,189,189},{189,189,189,33,33,189,189,33,33,33,189,189},{189,134,33,33,189,189,189,189,33,33,189,189},{189,144,33,33,189,189,189,189,33,189,189,189},{189,142,33,33,189,189,189,189,33,33,33,189},{189,100,142,33,189,189,189,189,33,33,33,189},{189,142,142,189,189,189,189,189,189,33,189,189},{189,59,142,33,189,189,189,189,33,189,189,189},{189,189,33,33,189,189,189,189,189,189,189,189}};
const int eff[5][5] = {{0,0,1,0,0},{0,0,2,0,0},{1,2,3,2,1},{0,0,2,0,0},{0,0,1,0,0}};
int basic[12][12] = {{1310,1362,564,372,1193,722,2517,1031,385,945,1134,477},
{1140,974,615,637,278,1001,602,484,206,335,1410,585},
{932,515,0,1161,0,610,530,581,984,335,

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `players/4qwerty7/writeup.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/4qwerty7/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
