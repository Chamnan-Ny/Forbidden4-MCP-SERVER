# CSL 个人题解

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-48F850B529D4DC06`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: players/CSL/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/CSL/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

可以发现数字识别结果就是通过 query 参数 result 传递的，所以直接地址栏把查询改成 ?result=2022 后提交即可获得 flag 。

## Concept

可以发现数字识别结果就是通过 query 参数 result 传递的，所以直接地址栏把查询改成 ?result=2022 后提交即可获得 flag 。

## Objective

Reproduce the documented solution for CSL 个人题解 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Rclone 里的 flag
- HeiLang
- Xcaptcha
- 猜数字

## Tools

netcat, python, pwntools, strings, file, radare2, git

## Phases

### flag_recovery: Rclone 里的 flag

学习 rlone 的文档，可以知道配置文件中的 pass 为了防止意外打开文件而看到明文密码而特意没有使用明文，没有真正意义上的加密。 这串文本可以通过 echo "secretpassword" | rclone obscure - 生成。 具体实现可以通过查看 rlone 的源代码得知。 虽然没有提供命令行接口来解出明文，但它在连接服务器时肯定是用来作为登录凭据。 从代码中可以找到这个解密的函数，写一个命令行接口的就能自己解出明文就能得到 flag。 代码

```go
// Copyright (C) 2012 by Nick Craig-Wood http://www.craig-wood.com/nick/

// Permission is hereby granted, free of charge, to any person obtaining a copy
// of this software and associated documentation files (the "Software"), to deal
// in the Software without restriction, including without limitation the rights
// to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
// copies of the Software, and to permit persons to whom the Software is
// furnished to do so, subject to the following conditions:

// The above copyright notice and this permission notice shall be included in
// all copies or substantial portions of the Software.

// THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
// IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
// FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
// AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
// LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
// OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
// THE SOFTWARE.

package main

import (
    "bufio"
    "crypto/aes"
    "crypto/cipher"
    "crypto/rand"
    "encoding/base64"
    "errors"
    "fmt"
    "log"
    "os"
)

// crypt internals
var (
    cryptKey = []byte{
        0x9c, 0x93, 0x5b, 0x48, 0x73, 0x0a, 0x55, 0x4d,
        0x6b, 0xfd, 0x7c, 0x63, 0xc8, 0x86, 0xa9, 0x2b,
        0xd3, 0x90, 0x19, 0x8e, 0xb8, 0x12, 0x8a, 0xfb,
        0xf4, 0xde, 0x16, 0x2b, 0x8b, 0x95, 0xf6, 0x38,
    }
    cryptBlock cipher.Block
    cryptRand  = rand.Reader
)

// crypt transforms in to out using iv under AES-CTR.
//
// in and out may be the same buffer.
//
// Note encryption and decryption are the same operation
func crypt(out, in, iv []byte) error {
    if cryptBlock == nil {
        var err error
        cryptBlock, err = aes.NewCipher(cryptKey)
        if err != nil {
            return err
        }
    }
    stream := cipher.NewCTR(cryptBlock, iv)
    stream.XORKeyStream(out, in)
    return nil
}

// Reveal an obscured value
func Reveal(x string) (string, error) {
    ciphertext, err := base64.RawURLEncoding.DecodeString(x)
    if err != nil {
        return "", fmt.Errorf("base64 decode failed when revealing password - is it obscured?: %w", err)
    }
    if len(ciphertext) < aes.BlockSize {
        return "", errors.New("input too short when revealing password - is it obscured?")
    }
    buf := ciphertext[aes.BlockSize:]
    iv := ciphertext[:aes.BlockSize]
    if err := crypt(buf, buf, iv); err != nil {
        return "", fmt.Errorf("decrypt failed when revealing password - is it obscured?: %w", err)
    }
    return string(buf), nil
}

// MustReveal reveals an obscured value, exiting with a fatal error if it failed
func MustReveal(x string) string {
    out, err := Reveal(x)
    if err != nil {
        log.Fatalf("Reveal failed: %v", err)
    }
    return out
}

func main() {
    fi, _ := os.Stdin.Stat()
    var obfuscated string
    if os.Args[1] == "-" && (fi.Mode()&os.ModeCharDevice) == 0 {
        scanner := bufio.NewScanner(os.Stdin)
        if scanner.Scan() {
            obfuscated = scanner.Text()
        }
        if err := scanner.Err(); err != nil {
            log.Fatal(err)
        }
    } else {
        obfuscated = os.Args[1]
    }
    // Reveal the password
    revealed := MustReveal(obfuscated)
    fmt.Println(revealed)
}
```

### analysis: HeiLang

把题目中的 python 代码改成正确的语意。 代码

```python
#!/usr/bin/env python3
from hashlib import sha256

a = [0] * 10000
s='''
# Omit the code .....
'''
for line in s.strip().split('\n'):
    items = line[line.find('['):line.find(']')]
    num = int(line[line.find('=') + 1:].strip())
    for item in items.split('|'):
        a[int(item.strip())] = num
```

### analysis: Xcaptcha

从请求历史中可以发现每次的验证码是不一样的，而且必须要 1 秒内解决，超时和计算结果错误都是无法通过的。~~所以只要真的 1 秒做出来就行了呗。~~ 根据我很久以前比赛抢报名自动填表单的经验，使用 Tampermonkey 写一个 userscript 一秒填写表单得到 flag 。 代码

```javascript
// ==UserScript==
// @name         Userscript
// @namespace    http://tampermonkey.net/
// @version      0.1
// @description  auto complete xcaptcha
// @author       cubercsl
// @match        http://{target_ip}:10047/xcaptcha
// @icon         https://www.google.com/s2/favicons?sz=64&domain=tampermonkey.net
// @grant        CC-BY-NC-SA-4.0
// ==/UserScript==

(function() {
    'use strict';
    for (var i = 0; i < 3; i++) {
        var expr = document.getElementsByTagName("label")[i].innerHTML;
        expr = expr.substring(0, expr.lastIndexOf(' '));
        var item = expr.split('+');
        document.getElementById("captcha" + (i + 1)).value = BigInt(item[0]) + BigInt(item[1]);
    }
    document.getElementById('submit').click();
})();
```

### analysis: 猜数字

观察代码，发现随机是密码学安全的，应该不能爆出种子。但是再仔细观察程序中判断猜对的方式为： 那满足条件的数除了在精度范围内的浮点数外还可以是 NaN。 所以只需要想个办法绕过前端的验证，猜一个 NaN 就可以一次“猜对”了。 一种可以绕过前端验证的方式是把 submit 按钮里面的 disabled 给干掉，就能什么都不输入就提交了。

```java
var isLess = guess  this.number + 1e-6 / 2;

var isPassed = !isLess && !isMore;
```

### analysis: 动态数据

直接从编译错误里看是行不通了，而且运行时肯定也是无法读到数据的，只能在编译阶段把数据偷到代码里。 尝试了好多方法基于 #include 的方法都不行，最后在C++怎么把任意文本文件include成全局字符数组？—— Max Xing 的回答里找到了一个可行的方式。 代码

```c
// SPDX-License-Identifier: CC-BY-NC-SA-4.0

#include 
#include 

#define EMBED_STR(name, path)                \
  extern const char name[];                  \
  asm(".section .rodata, \"a\", @progbits\n" \
      #name ":\n"                            \
      ".incbin \"" path "\"\n"               \
      ".byte 0\n"                            \
      ".previous\n");

EMBED_STR(static_in,   "./data/static.in");
EMBED_STR(dynamic0_in, "./data/dynamic0.in");
EMBED_STR(dynamic1_in, "./data/dynamic1.in");
EMBED_STR(dynamic2_in, "./data/dynamic2.in");
EMBED_STR(dynamic3_in, "./data/dynamic3.in");
EMBED_STR(dynamic4_in, "./data/dynamic4.in");

EMBED_STR(static_out,   "./data/static.out");
EMBED_STR(dynamic0_out, "./data/dynamic0.out");
EMBED_STR(dynamic1_out, "./data/dynamic1.out");
EMBED_STR(dynamic2_out, "./data/dynamic2.out");
EMBED_STR(dynamic3_out, "./data/dynamic3.out");
EMBED_STR(dynamic4_out, "./data/dynamic4.out");

#define CHECK(buffer, input, output)        \
    do {                                    \
        if (!strcmp(buffer, input)) {       \
            puts(output);                   \
        }                                   \
    } while(0)

char buf[1024];

int main() {
    fgets(buf, 1024, stdin);
    CHECK(buf, static_in, static_out);
    CHECK(buf, dynamic0_in, dynamic0_out);
    CHECK(buf, dynamic1_in, dynamic1_out);
    CHECK(buf, dynamic2_in, dynamic2_out);
    CHECK(buf, dynamic3_in, dynamic3_out);
    CHECK(buf, dynamic4_in, dynamic4_out);
}
```

### flag_recovery: Flag 自动机

打开这个程序玩了一会儿。~~笑死，发现按钮根本点不到。~~ 尝试把窗口缩到很小，看看随机移动的按钮能不能只在窗口范围内随机，强行点到，发现也不行。 尝试用 win32api 直接对着按钮的句柄发送点击事件，然后得到提示框说我不是“超级管理员”。 反汇编后定位到弹出这段消息的代码，发现有一处奇怪的跳转，在它的附近有个 Congratulations，并打开 flag_machine.txt 写入 flag 的步骤。 稍加分析后猜测这是在给父窗口传递按钮点击事件时调用到的。 Msg 0x111 是 WM_COMMAND；arg_8 是在判断按钮点击事件所点击的按钮，“狠心夺取” 对应 3。 最后会判断一个特别的的参数 lParam，需要设成 0x1bf52 （怎么是 114514）才能正确跳转。 构造对应的消息发送给主窗口即可得到 flag 。 代码 花絮 最开始我还尝试直接修改程序二进制中的某个字节，尝试将 jz 改为 jnz，但这样是不行的。 似乎强行跳转至 Congratulations 分支后 lParam 仍然被用到了，也可能是我的操作不太对。

```python
# SPDX-License-Identifier: CC-BY-NC-SA-4.0

import win32con
import win32gui
hwnd = win32gui.FindWindow(None, "flag 自动机")
win32gui.SendMessage(
    hwnd,                           # hWnd
    win32con.WM_COMMAND,            # Msg
    win32con.BN_CLICKED << 16 | 3,  # wParam
    0x1bf52                         # lParam
)
```

### analysis: 微积分计算小练习

做一遍练习，拿了 100 分，~~然而其实并没有什么用~~。 发现分享链接上面的 share?result=MTAwOkNTTA== 有点像 base64 后的内容。解码后发现是 100:CSL。 直接把这个链接提交肯定无法拿到 flag，提交一个 0 分的链接和一个 100 分的链接，都是输出网页上的结果后就退出了。 读完 bot 代码，可以发现 flag 被放在 document.cookie 中，需要用一个 XSS 来偷 cookie 的内容在页面上展示。 可以用经典的 img onerror 来 XSS。 一个可行 payload 是： 和 :CSL 拼接后 base64 作为 result 参数提交可得到 flag 。

Documented artifact:
""

### analysis: 杯窗鹅影

通过 explorer.exe 可以发现，即便是没有设置 Z:\ 的映射，也能从一个 / 的驱动器能看到。点击后再去地址栏可以看到地址为 \\?\unix。 用 C 语言写一个程序打开并读取 \\?\unix\flag1 后输出得到 flag。 既然都能目录穿越了， execve 调 \\?\unix\readflag 就能拿到另一个了。 flag1 代码 flag2 代码

```c
// SPDX-License-Identifier: CC-BY-NC-SA-4.0

#include 

int main() {
    FILE *fp = fopen("\\\\?\\unix\\flag1", "r");
    char buf[256];
    fgets(buf, 256, (FILE*)fp);
    puts(buf);
    fclose(fp);
}
```

### analysis: 杯窗鹅影 (command 2)

通过 explorer.exe 可以发现，即便是没有设置 Z:\ 的映射，也能从一个 / 的驱动器能看到。点击后再去地址栏可以看到地址为 \\?\unix。 用 C 语言写一个程序打开并读取 \\?\unix\flag1 后输出得到 flag。 既然都能目录穿越了， execve 调 \\?\unix\readflag 就能拿到另一个了。 flag1 代码 flag2 代码

```c
// SPDX-License-Identifier: CC-BY-NC-SA-4.0

#include 

int main() {
    char *argv[] = {"\\\\?\\unix\\readflag", 0};
    execve(argv[0], NULL, NULL);
}
```

### analysis: 蒙特卡罗轮盘赌

发现交互时使用的种子是 time(0) + clock()，前者是当前时间戳，后者几乎在 $1000$ 到 $2000$ 之间。 所以在某个时间段内可能的使用的种子是十分有限的。 将下发的代码稍作修改，枚举当前时间开始的足量的种子（实战中我使用了 $1000$ 到 $10000$），并输出前两次蒙特卡罗的结果。 正式交互时，考虑先让两局，根据前两局反馈的正确答案从之前保存的结果中找到这次生成所使用的种子，这样就几乎能保证后三次是正确的了。 代码

```cpp
// SPDX-License-Identifier: CC-BY-NC-SA-4.0

#include 
#include 
#include 
#include 

double rand01() {
    return (double)rand() / RAND_MAX;
}

int test(int seed) {
    printf("seed: %d ->", seed);
    srand(seed);
    int games = 2;
    int win = 0;
    int lose = 0;
    for (int i = games; i > 0; i--) {
        int M = 0;
        int N = 400000;
        for (int j = 0; j < N; j++) {
            double x = rand01();
            double y = rand01();
            if (x*x + y*y < 1) M++;
        }
        double pi = (double)M / N * 4;
        printf(" %1.5f", pi);
    }
    puts("");
}

int main() {
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);
    int x = time(0); 
    for (int i = x + 1000; i < x + 10000; i++) {
        test(i);
    }
}
```

### analysis: HS384

先尝试运行给的辅助签名小程序。~~笑死，根本跑不起来。~~ 根据常识把一些显然被去掉的字符补上，最后发现有两处无法直接还原。 分别是签名用的私钥（长度和程序中的断言不符）和私钥的 sha384 （和标准的 sha384 结果长度不同）。 DFS 搜出私钥被惜字如金化前情况，爆破出来即可完成签名。 求解代码 签名代码

```python
# SPDX-License-Identifier: CC-BY-NC-SA-4.0

import re

from hashlib import sha384
from hmac import digest

pat = re.compile(r'^ec+e?18f+9d+')

def dfs(s, result):
    if (len(result) > 39):
        return
    if not s:
        if len(result) == 39:
            result_sha384 =sha384(result.encode('utf-8')).hexdigest()
            if pat.match(result_sha384):
                print(result, result_sha384)
        return
    if s[0] in 'aeiou.':
        dfs(s[1:], result + s[0])
    elif s[0] == '?':
        dfs(s[1:], result + 'e')
        dfs(s[1:], result)
    else:
        for i in range(1, 40):
            if len(result) + i > 39:
                break
            dfs(s[1:], result + s[0] * i)

dfs('ustc?.edu.cn?', '')
```

### analysis: HS384 (command 2)

先尝试运行给的辅助签名小程序。~~笑死，根本跑不起来。~~ 根据常识把一些显然被去掉的字符补上，最后发现有两处无法直接还原。 分别是签名用的私钥（长度和程序中的断言不符）和私钥的 sha384 （和标准的 sha384 结果长度不同）。 DFS 搜出私钥被惜字如金化前情况，爆破出来即可完成签名。 求解代码 签名代码

```python
#!/usr/bin/python3
# SPDX-License-Identifier: CC-BY-NC-SA-4.0

# The size of the file may reduce after XZRJification

from base64 import urlsafe_b64encode
from hashlib import sha384
from hmac import digest
from sys import argv

def check_equals(left, right):
    # check whether left == right or not
    if left != right: raise Exception(f'check_euqals fail {left} != {right}')

def sign(file: str):
    with open(file, 'rb') as f:
        # import secret
        # secret = b'ustc.edu.cn'
        secret = b'usssttttttce.edddddu.ccccccnnnnnnnnnnnn'
        check_equals(len(secret), 39)
        # check secret hash
        # secret_sha384 = 'ec18f9dbc4aba825c7d4f9c726db1cb0d0babf47f' +\
        #                 'a170f33d53bc62074271866a4e4d1325dc27f644fdad'
        secret_sha384 = 'eccc18f9dbbc4aba825c7d4f9cccce726db1cb0d0babffe47f' + \
                        'a170fe33d53bc62074271866a4e4d1325dc27f644fddad'
        check_equals(sha384(secret).hexdigest(), secret_sha384)
        # generate the signature
        return digest(secret, f.read(), sha384)

if __name__ == '__main__':
    try:
        # check some obvious things
        check_equals('create', 'cre' + 'ate')
        check_equals('referrer', 'refer' + 'rer')
        # generate the signature
        check_equals(len(argv), 2)
        sign_b64 = urlsafe_b64encode(sign(argv[1]))
        print('HS384 sign:', sign_b64.decode('utf-8'))
    except (SystemExit, Exception) as e:
        print(e)
        print('Usag' + 'e: HS384.py ')
```

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `players/CSL/README.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/CSL/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
