# yyuueexxiinngg

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8AF318BFDBA77BA1`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: players/yyuueexxiinngg/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/yyuueexxiinngg/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

此文章同时发布于记录下初次参加CTF的经历 - Hackergame 2021 - 星

## Concept

此文章同时发布于记录下初次参加CTF的经历 - Hackergame 2021 - 星

## Objective

Reproduce the documented solution for yyuueexxiinngg and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- FLAG 助力大红包
- Amnesia
- 图之上的信息
- 赛博厨房

## Tools

python

## Phases

### flag_recovery: FLAG 助力大红包

为好友助力时提交的表单里为前端获取到的IP，后端同样获取IP并于此IP对比，不符则不通过。说来前端是通过调用搜狐API获取当前IP，但此请求被广告屏蔽插件拦截了，导致没获取到，第一次点击按钮时返回 失败！错误的前端检测 IPv4 地址格式： ！ 还让我愣了下。手动POST几次可以发现后端确实进行了校验，那么就必须想办法欺骗后端了，由于搭过Nginx反代，其中不少次还是某代理。第一反应就是X-Forwarded-For和X-Real-IP这两个请求头，尝试构造X-Forwarded-For可发现通过了校验。 <REDACTED_FLAG>

```python
import requests
import time

uuid = "foobar"

for i in range(0, 256):
    ip = f'{i}.0.0.0'
    data = f'ip={ip}'
    headers = {
        'X-Forwarded-For': ip,
        'Content-Type': 'application/x-www-form-urlencoded',
    }
    response = requests.post(f'http://{target_ip}:10888/invite/{uuid}', headers=headers, data=data, verify=False)
    print(response.text)
    time.sleep(2)
```

### analysis: Amnesia

欸嘿，这题要C语言，我不会！ 轻度失忆 但IDA经验告诉我好像字符串都存在.rodata里，那不写字符串应该就没问题了。搜索下C语言的Hello, world!实例代码，先不输出字符串输出整数试试：printf("%d",1);。结果什么都没有输出，emmmmm，"%d"也是字符串。看下C的标准库，发现输出到stdout的还有int putchar(int char)。随即成功尝试输出一个字符。那么搜索一下关键词c putchar hello wolrd，Google没找到，倒是百度搜到了某CSDN文章，复制粘贴搞定此题。代码来自c语言putchar_6个变态的C语言Hello World程序-CSDN博客 <REDACTED_FLAG>

```c
#include 
int main(void)
{
    int x=0,y[14],*z=&y;*(z++)=0x48;*(z++)=y[x++]+0x1D;
    *(z++)=y[x++]+0x07;*(z++)=y[x++]+0x00;*(z++)=y[x++]+0x03;
    *(z++)=y[x++]-0x43;*(z++)=y[x++]-0x0C;*(z++)=y[x++]+0x57;
    *(z++)=y[x++]-0x08;*(z++)=y[x++]+0x03;*(z++)=y[x++]-0x06;
    *(z++)=y[x++]-0x08;*(z++)=y[x++]-0x43;*(z++)=y[x]-0x21;
    x=*(--z); while (y[x]!=NULL) putchar (y[x++]);
   return(0);
}
```

### analysis: 图之上的信息

定义好GraphQL后前端可以只查询自己关心的字段，且交互都是经由统一的入口。可以通过获取Schema来得到有哪些存在的数据，这里有篇不错的教程How to Retrieve a GraphQL Schema | by Mr. Thank You | Medium。 不过现有支持GraphQL的网络测试工具会自动获取这些信息，并提供方便的UI辅助。我用的是Insomnia。 可以看到除了面页中用到的note对象外以外还存在user。尝试获取user(id: 1)会发现并没有做权限控制。 <REDACTED_FLAG>

Documented artifact:
{
  user(id: 1) {
    username
    privateEmail
  }
}

### analysis: 赛博厨房

Level 0 一上来实属没搞懂要干什么，不过试试Level 0中的这几个实例就能明白了。 <REDACTED_FLAG> Level 1 <REDACTED_FLAG>

Documented artifact:
向右 1 步
拿起 73 个物品
向下 1 步
向左 1 步
放下 1 个物品
如果手上的物品大于等于 1 向上跳转 1 行

### analysis: minecRaft

其实一开始没想做这题，因为我没怎么玩过Minecraft，只是知道其有红石电路，但细节是一点都不知道。但是去排行榜一看大佬们一排都做了这题，来了兴趣看看这题到底是啥。 打开之后随便走走就看到第一个灯亮了，一开始以为是找规律，乱猜几次也看不出来什么规律。随之想看下代码灯亮是怎么触发的，看代码时注意到有个flag.js，赫然包含一个方法gyflagh()，查看下引用发现在index.html中是这么调用的： 好家伙，原来什么规律都没有，就等着解js呢。 第一行上来就能发现熟悉的套路，前段时间尝试解PHP混淆的时候刚遇到过将字符串全放数组再取用 记录下初次尝试解PHP混淆时的学习资料 - 星 (hoshi.tech)，结果js也是这个套路。从Console里直接打印完事。 套路出来了就解套，按照加密方法写解密就完事。 加密方法： 看循环条件，结合题目提到的需要最短序列，以及上面index.html中的条件语句cinput.length >= 32猜测flag就为32位，所以这个方法循环了4次。调用LongToBase16()可发现返回的都是8位字符串，将加密后的flag拆开解就可以了。 另外

```js
function printcinput() {
        let content = document.getElementById('spann');
        if (cinput[0] === 'M') {
            if (pressplateList[64].status === false) {
                pressplateList[64].TurnOn_redstone_lamp();
                pressplateList[64].status = true;
            }
        }
        if (cinput.length >= 32) {
            let tbool = gyflagh(cinput.join(''));
            if (tbool) {
                pressplateList[65].TurnOn_redstone_lamp();
                content.innerText = 'Congratulations!!!';
                return;
            }
            cinput.length = 0;
        }
        content.innerText = cinput.join('');
    }
```

### analysis: minecRaft (command 2)

其实一开始没想做这题，因为我没怎么玩过Minecraft，只是知道其有红石电路，但细节是一点都不知道。但是去排行榜一看大佬们一排都做了这题，来了兴趣看看这题到底是啥。 打开之后随便走走就看到第一个灯亮了，一开始以为是找规律，乱猜几次也看不出来什么规律。随之想看下代码灯亮是怎么触发的，看代码时注意到有个flag.js，赫然包含一个方法gyflagh()，查看下引用发现在index.html中是这么调用的： 好家伙，原来什么规律都没有，就等着解js呢。 第一行上来就能发现熟悉的套路，前段时间尝试解PHP混淆的时候刚遇到过将字符串全放数组再取用 记录下初次尝试解PHP混淆时的学习资料 - 星 (hoshi.tech)，结果js也是这个套路。从Console里直接打印完事。 套路出来了就解套，按照加密方法写解密就完事。 加密方法： 看循环条件，结合题目提到的需要最短序列，以及上面index.html中的条件语句cinput.length >= 32猜测flag就为32位，所以这个方法循环了4次。调用LongToBase16()可发现返回的都是8位字符串，将加密后的flag拆开解就可以了。 另外

```js
function gyflagh(_0x111955) {
    const _0x50051f = _0x22517d; // const _0x22517d = _0x2c9e; // _0x2c9e -> _0x381b -> ['encrypt'...];
    let _0x3b790d = _0x111955[_0x50051f(0x1a8)](_0x50051f(0x1b7));
    if (_0x3b790d === _0x50051f(0x1aa))
        return !![];
    return ![];
}
```

### analysis: minecRaft (command 3)

其实一开始没想做这题，因为我没怎么玩过Minecraft，只是知道其有红石电路，但细节是一点都不知道。但是去排行榜一看大佬们一排都做了这题，来了兴趣看看这题到底是啥。 打开之后随便走走就看到第一个灯亮了，一开始以为是找规律，乱猜几次也看不出来什么规律。随之想看下代码灯亮是怎么触发的，看代码时注意到有个flag.js，赫然包含一个方法gyflagh()，查看下引用发现在index.html中是这么调用的： 好家伙，原来什么规律都没有，就等着解js呢。 第一行上来就能发现熟悉的套路，前段时间尝试解PHP混淆的时候刚遇到过将字符串全放数组再取用 记录下初次尝试解PHP混淆时的学习资料 - 星 (hoshi.tech)，结果js也是这个套路。从Console里直接打印完事。 套路出来了就解套，按照加密方法写解密就完事。 加密方法： 看循环条件，结合题目提到的需要最短序列，以及上面index.html中的条件语句cinput.length >= 32猜测flag就为32位，所以这个方法循环了4次。调用LongToBase16()可发现返回的都是8位字符串，将加密后的flag拆开解就可以了。 另外

```js
function gyflagh(input) {
    const _getStringFunc = getStringFunc;
    let encryptResult = input.encrypt('1356853149054377');
    if (encryptResult === '6fbde674819a59bfa12092565b4ca2a7a11dc670c678681daf4afb6704b82f0c') return true;
    return false;
}
```

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `players/yyuueexxiinngg/README.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/yyuueexxiinngg/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
