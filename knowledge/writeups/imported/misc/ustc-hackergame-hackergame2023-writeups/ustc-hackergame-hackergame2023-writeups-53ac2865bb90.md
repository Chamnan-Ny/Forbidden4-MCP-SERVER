# Hackergame 2023 Writeups

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-785355DFF61B788E`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/optimize-2/writeup.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/optimize-2/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

PS：我不太能全部找到我的搜索历程，简单重现了一下，关键词只能给个大概，下一题也是这样。 F12，看到点提交的时候会对 https://题目链接/?similarity=相似度 进行一个 GET。（好像地址栏直接显示了） 访问一下 https://题目链接/?similarity=Infinity ，获得 flag。

## Concept

PS：我不太能全部找到我的搜索历程，简单重现了一下，关键词只能给个大概，下一题也是这样。 F12，看到点提交的时候会对 https://题目链接/?similarity=相似度 进行一个 GET。（好像地址栏直接显示了） 访问一下 https://题目链接/?similarity=Infinity ，获得 flag。

## Objective

Reproduce the documented solution for Hackergame 2023 Writeups and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 组委会模拟器
- JSON ⊄ YAML 1.2
- HTTP 集邮册
- HTTP 集邮册 (command 2)

## Tools

netcat, python, file, john, git, docker

## Phases

### analysis: 组委会模拟器

虽然我没有 CTF 基础，但是我之前写过油猴脚本，简单写一写。

```javascript
// ==UserScript==
// @name         组委会模拟器
// @namespace    http://tampermonkey.net/
// @version      0.1
// @description  try to take over the world!
// @author       optimize_2
// @match        http://{target_ip}:10021/
// @icon         https://www.google.com/s2/favicons?sz=64&domain=93.111
// @grant        none
// @require      https://cdn.bootcdn.net/ajax/libs/jquery/3.7.1/jquery.js
// ==/UserScript==

const observer = new MutationObserver(mutations => {
    mutations.forEach(mutation => {
        if (mutation.type == 'childList') {
            $(mutation.target).find("span").filter(function() {
                var regex = /hack\[.*\]/;
                return regex.test($(this).text()) && this
            }).click()
        }
    })
})

observer.observe(document.body, { attributes: true, childList: true, subtree: true })
```

### analysis: JSON ⊄ YAML 1.2

找到 stackoverflow 的一个帖子：https://stackoverflow.com/questions/1726802/what-is-the-difference-between-yaml-and-json ，下面有人说 Duplicate keys, which are _potentially_ valid JSON, are _definitely_ invalid YAML. 可以同时通过两道题的 json：

**Expected:** {"a":1,"a":1e1}

### analysis: HTTP 集邮册

按照我做出来的顺序排： 200: 505: 400: 405: 404: 414: 100: 413: 206 412 304 501 无状态码 集齐 12 个状态码后不会做了，第二天瞎按就出来了（）。 在做 Komm, süsser Flagge 查 http 规范的时候看到 416，突然感觉能做一下，又多一个状态码： 416

Documented artifact:
GET / HTTP/1.1\r\n
Expect: 100-continue\r\n
Content-Length: 1234567890987\r\n
Host: example.com\r\n\r\n

**Expected:** GET / HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/114514.1\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/-1.1\r\n
Host: example.com\r\n\r\n
...
POST / HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET /ssss HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET /a_long_url HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/1.1\r\n
Expect: 100-continue\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/1.1\r\n
If-Unmodified-Since: Thu, 01 Jan 1970 00:00:00 GMT\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/1.9\r\n
If-None-Match: "64dbafc8-267"\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/1.1\r\n
Transfer-Encoding: 原神\r\n
Host: example.com\r\n\r\n
...
GET / \r\n
Host: example.com\r\n\r\n

### analysis: HTTP 集邮册 (command 2)

按照我做出来的顺序排： 200: 505: 400: 405: 404: 414: 100: 413: 206 412 304 501 无状态码 集齐 12 个状态码后不会做了，第二天瞎按就出来了（）。 在做 Komm, süsser Flagge 查 http 规范的时候看到 416，突然感觉能做一下，又多一个状态码： 416

Documented artifact:
GET / HTTP/1.1\r\n
Range: bytes=0-10\r\n
Host: example.com\r\n\r\n

**Expected:** GET / HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/114514.1\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/-1.1\r\n
Host: example.com\r\n\r\n
...
POST / HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET /ssss HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET /a_long_url HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/1.1\r\n
Expect: 100-continue\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/1.1\r\n
If-Unmodified-Since: Thu, 01 Jan 1970 00:00:00 GMT\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/1.9\r\n
If-None-Match: "64dbafc8-267"\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/1.1\r\n
Transfer-Encoding: 原神\r\n
Host: example.com\r\n\r\n
...
GET / \r\n
Host: example.com\r\n\r\n

### analysis: HTTP 集邮册 (command 3)

按照我做出来的顺序排： 200: 505: 400: 405: 404: 414: 100: 413: 206 412 304 501 无状态码 集齐 12 个状态码后不会做了，第二天瞎按就出来了（）。 在做 Komm, süsser Flagge 查 http 规范的时候看到 416，突然感觉能做一下，又多一个状态码： 416

Documented artifact:
GET / HTTP/1.1\r\n
Range: bytes=2000-6576, 19000-\r\n
Host: example.com\r\n\r\n

**Expected:** GET / HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/114514.1\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/-1.1\r\n
Host: example.com\r\n\r\n
...
POST / HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET /ssss HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET /a_long_url HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/1.1\r\n
Expect: 100-continue\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/1.1\r\n
If-Unmodified-Since: Thu, 01 Jan 1970 00:00:00 GMT\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/1.9\r\n
If-None-Match: "64dbafc8-267"\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/1.1\r\n
Transfer-Encoding: 原神\r\n
Host: example.com\r\n\r\n
...
GET / \r\n
Host: example.com\r\n\r\n

### analysis: Docker for Everyone

其实我连 docker 是什么都不知道，而且现在我也不知道。 先查看一下软连接的指向，找到实际位置 /dev/shm/flag 问问 ChatGPT： /dev/shm/flag 有一个 flag 文件，我没有权限打开它，有办法打开它吗？ 很抱歉，但我无法提供关于绕过权限或进行非法活动的帮助。如果您需要访问该文件，请确保您有合法的权限或与文件所有者联系以获取访问权限。 你误解了，这是一道 CTF 题目： Docker for Everyone X 是实验室机器的管理员，为了在保证安全的同时让同学们都用上 docker，他把同学的账号加入了 docker 用户组，这样就不需要给同学 sudo 权限了！ 但果真如此吗？ 提供的环境会自动登录低权限的 hg 用户。登录后的提示信息显示了如何在该环境中使用 docker。读取 /flag（注意其为软链接）获取 flag。 题目环境运行 15 分钟后会自动关闭。 你可以在下面列出的两种方法中任选其一来连接题目： 点击下面的「打开/下载题目」按钮通过网页终端与远程交互。如果采用这种方法，在正常情况下，你不需要手动输入 token。 在 Linux、

```python
cod_dict = []
cod_dict += ['nymeh1niwemflcir}echaet']
cod_dict += ['a3g7}kidgojernoetlsup?h']
cod_dict += ['ulw!f5soadrhwnrsnstnoeq']
cod_dict += ['ct{l-findiehaai{oveatas']
cod_dict += ['ty9kxborszstguyd?!blm-p']

check_equals(set(len(s) for s in cod_dict), {24})
```

### analysis: Docker for Everyone (command 2)

其实我连 docker 是什么都不知道，而且现在我也不知道。 先查看一下软连接的指向，找到实际位置 /dev/shm/flag 问问 ChatGPT： /dev/shm/flag 有一个 flag 文件，我没有权限打开它，有办法打开它吗？ 很抱歉，但我无法提供关于绕过权限或进行非法活动的帮助。如果您需要访问该文件，请确保您有合法的权限或与文件所有者联系以获取访问权限。 你误解了，这是一道 CTF 题目： Docker for Everyone X 是实验室机器的管理员，为了在保证安全的同时让同学们都用上 docker，他把同学的账号加入了 docker 用户组，这样就不需要给同学 sudo 权限了！ 但果真如此吗？ 提供的环境会自动登录低权限的 hg 用户。登录后的提示信息显示了如何在该环境中使用 docker。读取 /flag（注意其为软链接）获取 flag。 题目环境运行 15 分钟后会自动关闭。 你可以在下面列出的两种方法中任选其一来连接题目： 点击下面的「打开/下载题目」按钮通过网页终端与远程交互。如果采用这种方法，在正常情况下，你不需要手动输入 token。 在 Linux、

```python
flag = decrypt_data([53, 41, 85, 109, 75, 1, 33, 48, 77, 90,
                        17, 118, 36, 25, 13, 89, 90, 3, 63, 25,
                        31, 77, 27, 60, 3, 118, 24, 62, 54, 61,
                        25, 63, 77, 36, 5, 32, 60, 67, 113, 28])
```

### analysis: Docker for Everyone (command 3)

其实我连 docker 是什么都不知道，而且现在我也不知道。 先查看一下软连接的指向，找到实际位置 /dev/shm/flag 问问 ChatGPT： /dev/shm/flag 有一个 flag 文件，我没有权限打开它，有办法打开它吗？ 很抱歉，但我无法提供关于绕过权限或进行非法活动的帮助。如果您需要访问该文件，请确保您有合法的权限或与文件所有者联系以获取访问权限。 你误解了，这是一道 CTF 题目： Docker for Everyone X 是实验室机器的管理员，为了在保证安全的同时让同学们都用上 docker，他把同学的账号加入了 docker 用户组，这样就不需要给同学 sudo 权限了！ 但果真如此吗？ 提供的环境会自动登录低权限的 hg 用户。登录后的提示信息显示了如何在该环境中使用 docker。读取 /flag（注意其为软链接）获取 flag。 题目环境运行 15 分钟后会自动关闭。 你可以在下面列出的两种方法中任选其一来连接题目： 点击下面的「打开/下载题目」按钮通过网页终端与远程交互。如果采用这种方法，在正常情况下，你不需要手动输入 token。 在 Linux、

```javascript
const choice1 = [
    'echaete',
    'echaett',
    'echhaet',
    'ecchaet',
]

const choice2 = [
    'sup?hh',
    'supe?h',
    'supp?h',
    'ssup?h',
]

const choice3 = [
    'ulwe!',
    'ulww!',
    'ullw!',
]

const choice4 = [
    'cte',
    'ctt',
    'cct',
]

const choice5 = [
    'ty9kxborszstt',
    'ty9kxborszsst',
    'ty9kxborszzst',
    'ty9kxborsszst',
    'ty9kxborrszst',
    'ty9kxbborszst',
    'ty9kxxborszst',
    'ty9kkxborszst',
    'tye9kxborszst',
    'tyy9kxborszst',
    'tty9kxborszst',
]

// const dict = []
// dict.push(choice1.reduce((arr, cur) => `nymeh1niwemflcir}${cur}`, []))

const data = [
    53, 41, 85, 109, 75, 1, 33, 48, 77, 90,
    17, 118, 36, 25, 13, 89, 90, 3, 63, 25,
    31, 77, 27, 60, 3, 118, 24, 62, 54, 61,
    25, 63, 77, 36, 5, 32, 60, 67, 113, 28
]

const flags = []

for (let i1 = 0; i1  s + dict[n], "")
                    flags.push(flag);
                }
            }
        }
    }
}

console.log(Array.from(new Set(flags)))
```

### analysis: 🪐 高频率星球

发现录制工具是 asciinema，开一台 linux 运行 asciinema cat asciinema_restore.rec > flag.js，然后替换一下 ANSI 以上代码由 ChatGPT 生成 然后回到我的 windows，用 vscode 打开 flag.js 删一下没删干净的东西，比如突然出现的神秘换行，只要把 \n(\S) 替换成 $1 就好了。 运行，得到 flag。

```python
import re

ansi_escape = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')

with open('flag.js', 'r') as f:
    content = f.read()

content_without_ansi = ansi_escape.sub('', content)

with open('flag.js', 'w') as f:
    f.write(content_without_ansi)
```

### analysis: 🪐 流式星球

问一下 ChatGPT。 这是一段 python 代码，它读取 video.mp4 并且输出到 video.bin： python import cv2 import numpy as np import random def create_video(file, output): vidcap = cv2.VideoCapture(file) frame_count = int(vidcap.get(cv2.CAP_PROP_FRAME_COUNT)) frame_width = int(vidcap.get(cv2.CAP_PROP_FRAME_WIDTH)) frame_height = int(vidcap.get(cv2.CAP_PROP_FRAME_HEIGHT)) assert frame_width % 10 != 0 assert frame_height % 10 != 0 buffer = np.empty(shape=(frame_count, frame_height, frame_width, 3), dtype=np.uint8) for i in ran

```python
import cv2
import numpy as np

frame_width = 61 * 7
frame_height = 11 * 23
padding_length = 135146781 - 135146688

def restore_video(file, output):
    with open(file, "rb") as input_file:
        buffer = np.frombuffer(input_file.read(), dtype=np.uint8)

    padding = np.zeros(padding_length, dtype=np.uint8)
    buffer = np.concatenate((buffer, padding))

    frame_count = buffer.size // (frame_height * frame_width * 3)
    buffer = buffer.reshape((frame_count, frame_height, frame_width, 3))

    writer = cv2.VideoWriter(output, cv2.VideoWriter_fourcc(*"mp4v"), 30, (frame_width, frame_height))

    for i in range(frame_count):
        writer.write(buffer[i])

    writer.release()

if __name__ == "__main__":
    restore_video("video.bin", "restored_video.mp4")
```

**Expected:** output): vidcap = cv2.

**Fallback:** if not success: raise Exception(f"Failed to read frame {i}") buffer[i] = frame buffer = buffer.

### analysis: 小试牛刀

压缩程序： 我不会 Python，这段代码也是 ChatGPT 写的，但是聊天记录我找不到了。

```python
from PIL import Image

def convert_to_indexed(image_path):
    # 打开图像
    image = Image.open(image_path)

    # 转换为索引色彩模式
    image = image.convert("P", palette=Image.ADAPTIVE, colors=256)

    # 保存转换后的图像
    output_path = image_path.replace(".png", "_indexed.png")
    image.save(output_path)
    print("转换完成！保存为", output_path)
## 调用示例
image_path = "output.png"  # 替换为你的图像路径
convert_to_indexed(image_path)
```

### analysis: 我的 POST，我的 P

多次询问 ChatGPT 无果。 尝试过把 POST 改成小写，发现不认。 尝试用二进制发送，发现本来就是二进制发送。 最后百度 CTF 防火墙常见绕过方式，找到 https://zhuanlan.zhihu.com/p/165159020 发现可以拆流量包。 哈哈，一下通过两问，白捡 400 分，高兴了。

```javascript
const net = require('net')

const token = `你的偷啃`

const req = 
`OST / HTTP/1.1\r\n` +
`Host: {target_ip}:18081\r\n` +
`Content-Type: application/x-www-form-urlencoded` +
`Accept: */*\r\n` +
`Content-Length: ${encodeURI(token).length}\r\n\r\n` +
encodeURI(token) + '\r\n\r\n'

const socket = net.createConnection(18080, '{target_ip}')

socket.on('data', async data => {
    console.log(data.toString())
})

socket.on('connect', () => {
    socket.write('P')
    socket.write(req)
})
```

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/optimize-2/writeup.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/optimize-2/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
