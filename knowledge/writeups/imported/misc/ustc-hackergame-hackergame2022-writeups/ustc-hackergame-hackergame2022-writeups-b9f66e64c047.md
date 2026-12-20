# Hackergame 2022 个人题解

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CBD4E033A28C07DA`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: players/liuly/hackergame.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/liuly/hackergame.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

很高兴拿了这题一血喵~ 1. 中国科学技术大学 NEBULA 战队（USTC NEBULA）是于何时成立的喵？ Google 搜索 nebula 战队 成立，第一条： 2. 请问这个 KDE 程序的名字是什么？ 可以获取到 lug 所有活动的资料，据此定位到对应视频 ~~虽然发音不是很清晰~~，但最后的 live 是可以听出来的，观察图片可以辨认出这应该是个视频处理软件，于是谷歌搜索 live kde linux video，得到答案 Kdenlive 3. Firefox 浏览器能在 Windows 2000 下运行的最后一个大版本号是多少？ 直接搜索 firefox 浏览器能在 windows 2000 就可以得到答案 12 4. 请找出在 Linux 内核 master 分支（torvalds/linux.git）下，首个变动此行为的 commit 的 hash 吧喵！ 在 Linux 的 Github 仓库中搜索 argc 并按时间排序，第二页就能找到对应 commit 5. 省略若干字，找到猫猫在连接的域名 根本不用管 md5 值，直接搜 ssh test server，找六个字母的就可以了 6. 网络通定价什么时候开始的喵 直接搜索 ustc 网络通 20元 不难找到一份 2010 年的通知： 但其实查看这个通知会发现网络通的这一定价和 2003 年的旧通知（网字〔2003〕1号《关于实行新的网络费用分担办法的通知》）一致，所以需要查找旧通知，在网络信息中心的官方文件 -> 网字文件（）中可以找到 发现该规定 2003 年 3 月 1 日起实行

## Concept

很高兴拿了这题一血喵~ 1. 中国科学技术大学 NEBULA 战队（USTC NEBULA）是于何时成立的喵？ Google 搜索 nebula 战队 成立，第一条： 2. 请问这个 KDE 程序的名字是什么？ 可以获取到 lug 所有活动的资料，据此定位到对应视频 ~~虽然发音不是很清晰~~，但最后的 live 是可以听出来的，观察图片可以辨认出这应该是个视频处理软件，于是谷歌搜索 live kde linux video，得到答案 Kdenlive 3. Firefox 浏览器能在 Windows 2000 下运行的最后一个大版本号是多少？ 直接搜索 firefox 浏览器能在 windows 2000 就可以得到答案 12 4. 请找出在 Linux 内核 master 分支（torvalds/linux.git）下，首个变动此行为的 commit 的 hash 吧喵！ 在 Linux 的 Github 仓库中搜索 argc 并按时间排序，第二页就能找到对应 commit 5. 省略若干字，找到猫猫在连接的域名 根本不用管 md5 值，直接搜 ssh test server，找六个字母的就可以了 6. 网络通定价什么时候开始的喵 直接搜索 ustc 网络通 20元 不难找到一份 2010 年的通知： 但其实查看这个通知会发现网络通的这一定价和 2003 年的旧通知（网字〔2003〕1号《关于实行新的网络费用分担办法的通知》）一致，所以需要查找旧通知，在网络信息中心的官方文件 -> 网字文件（）中可以找到 发现该规定 2003 年 3 月 1 日起实行

## Objective

Reproduce the documented solution for Hackergame 2022 个人题解 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- HeiLang
- Xcaptcha
- Xcaptcha (command 2)
- 猜数字

## Tools

netcat, python, objdump, file, git

## Phases

### analysis: HeiLang

写一个简易的 HeiLang 赋值语句到 python 的转译脚本即可，这里用的 Javascript 用转译出的代码替换原来代码，再执行新的 python 脚本即可得到 flag

```javascript
const parse = s => (
   s.split('\n').map((s) => {
       let [nums, ans] = s.split('=')
       nums = nums.trim().slice(2,-1).split('|')
       return nums.map((num) => `a[${num}] = ${ans}\n`).join('')
   }).join('\n')
)
```

### analysis: Xcaptcha

用 Javascript 脚本计算并模拟点击提交按钮，不能省略模拟提交的步骤，否则会被判超时 注意到这里需要元素定位，但是打开提交界面后一秒就会强制跳转走，看不了 DOM 结构 这个问题有很多种解决方法，这里采用点开新界面后控制面板输入： 通过 alert 阻塞脚本执行跳转 当然如果这道题用 Python 做的话是没有这个问题的

```javascript
// 网上抄的 JS 大整数加法，原始出处有点难以考证，这里直接用了
function sumStrings(a, b) {
  var res = "",
    c = 0;
  a = a.split("");
  b = b.split("");
  console.log(a);
  console.log(b);
  while (a.length || b.length || c) {
    c += ~~a.pop() + ~~b.pop();
    res = (c % 10) + res;
    c = c > 9;
  }
  return res.replace(/^0+/, "");
}

// 命名比较随意,直接复制粘贴了
const [a1, b1] = document
  .querySelectorAll("label")[0]
  .innerText.split(" ")[0]
  .split("+");
const [a2, b2] = document
  .querySelectorAll("label")[1]
  .innerText.split(" ")[0]
  .split("+");
const [a3, b3] = document
  .querySelectorAll("label")[2]
  .innerText.split(" ")[0]
  .split("+");

const sum1 = sumStrings(a1, b1);
const sum2 = sumStrings(a2, b2);
const sum3 = sumStrings(a3, b3);

document.querySelectorAll("input")[0].value = sum1;
document.querySelectorAll("input")[1].value = sum2;
document.querySelectorAll("input")[2].value = sum3;

// 模拟点击
document.querySelector("button").click();
```

### analysis: Xcaptcha (command 2)

用 Javascript 脚本计算并模拟点击提交按钮，不能省略模拟提交的步骤，否则会被判超时 注意到这里需要元素定位，但是打开提交界面后一秒就会强制跳转走，看不了 DOM 结构 这个问题有很多种解决方法，这里采用点开新界面后控制面板输入： 通过 alert 阻塞脚本执行跳转 当然如果这道题用 Python 做的话是没有这个问题的

```javascript
console.log(document.body.innerHtml); alert(1)
```

### analysis: 猜数字

源码的判断逻辑： 可以发现它没有用差的绝对值来判断猜测的准确性，而是用了不大于且不小于 如果对浮点数比较熟悉的话，就会知道有这样一个特殊的浮点数 NaN，不大于任何数也不小于任何数（因为它的语义是 Not a Number），而这题解析字符串输入的代码： 只是简单转化出浮点数 guess，没有判断 Double.isNaN() 所以直接输入 NaN，提交，即可获取 flag

```java
var isLess = previous  this.number + 1e-6 / 2;

var isPassed = !isLess && !isMore;
```

### analysis: 猜数字 (command 2)

源码的判断逻辑： 可以发现它没有用差的绝对值来判断猜测的准确性，而是用了不大于且不小于 如果对浮点数比较熟悉的话，就会知道有这样一个特殊的浮点数 NaN，不大于任何数也不小于任何数（因为它的语义是 Not a Number），而这题解析字符串输入的代码： 只是简单转化出浮点数 guess，没有判断 Double.isNaN() 所以直接输入 NaN，提交，即可获取 flag

```java
var guess = Double.parseDouble(event.asCharacters().getData());
```

### analysis: LaTeX 机器人

卡了最久的一道题，但做出来发现意外的简单 第一问直接谷歌 LaTeX 怎么包含文件即可： 第二问因为有特殊字符，所以需要告诉 LaTeX 把这些特殊字符当成普通字符处理 比赛前几天一直思维定势了，觉得 LaTeX 像别的编程语言一样，这种词法上的东西应该是语言层面约定好的，看了眼服务器脚本也没发现有什么问题，然后就卡住了（ 最后一天别的题目都不会做了再回头看这题，结果发现这个居然真的可以自定义。。。（通过 \catcode 命令） 最后构造出来的解： <REDACTED_FLAG> 嗯，确实挺 coooooool

Documented artifact:
\<REDACTED_FLAG>

### analysis: LaTeX 机器人 (command 2)

卡了最久的一道题，但做出来发现意外的简单 第一问直接谷歌 LaTeX 怎么包含文件即可： 第二问因为有特殊字符，所以需要告诉 LaTeX 把这些特殊字符当成普通字符处理 比赛前几天一直思维定势了，觉得 LaTeX 像别的编程语言一样，这种词法上的东西应该是语言层面约定好的，看了眼服务器脚本也没发现有什么问题，然后就卡住了（ 最后一天别的题目都不会做了再回头看这题，结果发现这个居然真的可以自定义。。。（通过 \catcode 命令） 最后构造出来的解： <REDACTED_FLAG> 嗯，确实挺 coooooool

Documented artifact:
\catcode`\#=12 \catcode`\_=12 \<REDACTED_FLAG>

### analysis: 安全的在线测评

第一问很简单，评测脚本直接给了评测数据的文件位置： 所以直接把这个文件读出来输出就可以了，这里就略了（第二问代码兼容第一问） 主要问题是第二问动态数据： 可以发现把文件权限设置为了 700，只有所有者才能读取 当时在这里卡了很久，没想到很好的策略，但过了几天再看这道题后，发现第一问的 flag 一开始被我忽略了： <REDACTED_FLAG> 这个很明显和第一问对不上，第一问我们直接读取文件输出，并没有编译器什么事 那么，这就是第二问的提示了： 虽然我们的程序没有读取文件的权限，但是编译器有： 这里感觉也有点坑人，因为这里允许我们查看编译器的标准输出了，那么很容易想到直接 include "flag.py" 来根据编译报错看 flag 等策略，但实际上 flag.py 大概长这样： 这题预期解和编译器输出并没有什么关系，我在这里又卡了一两天 其实正确答案很容易想到，直接把所有的 out 文件都 include 进来，计算它们乘积，判断和标准输入读入的数字是否一致，但是怎么把这些文件 include 进字符串又是个大坑，如果你直接谷歌搜

```python
DATA = './data' 
...
os.path.join(DATA, 'static.out')
```

**Expected:** p = subprocess.run(
    ["gcc", "-w", "-O2", SRC, "-o", BIN],
    stdout=sys.stdout,
    stdin=subprocess.DEVNULL,
    stderr=subprocess.STDOUT
)

### analysis: 安全的在线测评 (command 2)

第一问很简单，评测脚本直接给了评测数据的文件位置： 所以直接把这个文件读出来输出就可以了，这里就略了（第二问代码兼容第一问） 主要问题是第二问动态数据： 可以发现把文件权限设置为了 700，只有所有者才能读取 当时在这里卡了很久，没想到很好的策略，但过了几天再看这道题后，发现第一问的 flag 一开始被我忽略了： <REDACTED_FLAG> 这个很明显和第一问对不上，第一问我们直接读取文件输出，并没有编译器什么事 那么，这就是第二问的提示了： 虽然我们的程序没有读取文件的权限，但是编译器有： 这里感觉也有点坑人，因为这里允许我们查看编译器的标准输出了，那么很容易想到直接 include "flag.py" 来根据编译报错看 flag 等策略，但实际上 flag.py 大概长这样： 这题预期解和编译器输出并没有什么关系，我在这里又卡了一两天 其实正确答案很容易想到，直接把所有的 out 文件都 include 进来，计算它们乘积，判断和标准输入读入的数字是否一致，但是怎么把这些文件 include 进字符串又是个大坑，如果你直接谷歌搜

```python
for i in range(N):
    inpaths.append(os.path.join(DATA, f'dynamic{i}.in'))
    outpaths.append(os.path.join(DATA, f'dynamic{i}.out'))

    os.chmod(inpaths[i], 0o700)
    os.chmod(outpaths[i], 0o700)
```

**Expected:** p = subprocess.run(
    ["gcc", "-w", "-O2", SRC, "-o", BIN],
    stdout=sys.stdout,
    stdin=subprocess.DEVNULL,
    stderr=subprocess.STDOUT
)

### analysis: 安全的在线测评 (command 3)

第一问很简单，评测脚本直接给了评测数据的文件位置： 所以直接把这个文件读出来输出就可以了，这里就略了（第二问代码兼容第一问） 主要问题是第二问动态数据： 可以发现把文件权限设置为了 700，只有所有者才能读取 当时在这里卡了很久，没想到很好的策略，但过了几天再看这道题后，发现第一问的 flag 一开始被我忽略了： <REDACTED_FLAG> 这个很明显和第一问对不上，第一问我们直接读取文件输出，并没有编译器什么事 那么，这就是第二问的提示了： 虽然我们的程序没有读取文件的权限，但是编译器有： 这里感觉也有点坑人，因为这里允许我们查看编译器的标准输出了，那么很容易想到直接 include "flag.py" 来根据编译报错看 flag 等策略，但实际上 flag.py 大概长这样： 这题预期解和编译器输出并没有什么关系，我在这里又卡了一两天 其实正确答案很容易想到，直接把所有的 out 文件都 include 进来，计算它们乘积，判断和标准输入读入的数字是否一致，但是怎么把这些文件 include 进字符串又是个大坑，如果你直接谷歌搜

```python
import os

flag1 = "<REDACTED_FLAG>"
flag1 = "<REDACTED_FLAG>"

path1 = "dev/shm/flag1"
path2 = "dev/shm/flag2"

...
# 后面大概是读取 flag 并删除 flag 文件，没再看了

# 关于我是怎么搞到这个文件的，这是个悲伤的故事
# 当时利用评测结果逐个 bit 传输数据才爬了这么多
```

**Expected:** p = subprocess.run(
    ["gcc", "-w", "-O2", SRC, "-o", BIN],
    stdout=sys.stdout,
    stdin=subprocess.DEVNULL,
    stderr=subprocess.STDOUT
)

### analysis: 微积分计算小练习

阅读后端代码，发现逻辑是在打开页面之前把 flag 藏到了 document.cookie 里，这很显然就是 XSS 攻击了 bot.py 中最后打印出的值是： 所以我们构造脚本，提前把元素内容改成 cookie 值就可以了 姓名输入 随后提交 url 即可获取 flag

```python
greeting = driver.execute_script(f"return document.querySelector('#greeting').textContent")
score = driver.execute_script(f"return document.querySelector('#score').textContent")
```

### analysis: 杯窗鹅影

最近刚把主力环境切换成 WSL，所以一开始没做这道题，但稍微看了看 Wine 之后发现原理很简单： Wine 能够在 Linux 上执行 Windows 程序的原理是封装了 WinAPI，但与此同时 Wine 并没有禁止 Linux syscall，所以想办法执行 Linux 系统调用即可 谷歌搜索 Wine + Linux syscall 可以得到一串代码： 两问只要根据需要替换 shellcode 就可以了 第一问搜索 read file shellcode 把搜索结果里的 shellcode 的表示路径的 ASCII 码替换即可： 第二问搜索 execve shellcode，同理替换表示路径的部分即可： 按照题目说明编译，提交就可以过了

```c
#include 
#include 

unsigned char shellcode[] =
    "......";

int WINAPI WinMain(HINSTANCE hInstance, HINSTANCE hPrevInstance,
                   LPSTR lpCmdLine, int nShowCmd) {
    LPVOID exec_buffer = VirtualAlloc(NULL, sizeof(shellcode), MEM_COMMIT,
                                      PAGE_EXECUTE_READWRITE);
    void (*pcode)() = (void (*)())exec_buffer;

    memcpy(exec_buffer, shellcode, sizeof(shellcode));
    pcode();

    return 0;
}
```

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `players/liuly/hackergame.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/liuly/hackergame.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
