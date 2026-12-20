# HackerGame2023 WriteUp

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D4336718C94561E7`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/lincw/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/lincw/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** Unknown
**Difficulty:** 

## Description

~~拿着手机伸向前方，大声喊出 Hackergame, 启动 就完事了~~ 按下F12，点击提交，发现有一个GET请求: https://*.hack-challenge.lug.ustc.edu.cn:13202/?similarity= ，改一下 similarity=100 就可以得到flag。

## Concept

~~拿着手机伸向前方，大声喊出 Hackergame, 启动 就完事了~~ 按下F12，点击提交，发现有一个GET请求: https://*.hack-challenge.lug.ustc.edu.cn:13202/?similarity= ，改一下 similarity=100 就可以得到flag。

## Objective

Reproduce the documented solution for HackerGame2023 WriteUp and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 组委会模拟器
- Git? Git!
- HTTP 集邮册
- HTTP 集邮册** (command 2)

## Tools

python, file, git, docker

## Phases

### analysis: **组委会模拟器**

查看网络链接发现网页会首先发起一次 getMessages 请求，返回包含消息列表和delay的json；每次点击撤回会发送一次 deleteMessage 请求；在请求结束后会发起一次 getflag 请求。由于每次撤回请求并没有携带状态，猜测服务端维护了一个timer。 写一个简单的js脚本可得到flag: 写Writeup的时候想了想，其实可以直接在网页上 setInterval 的。

Documented artifact:
const {setTimeout} = require("timers/promises")

const cookie = ""

async function deleteMessage(messageId, message, startTime) {
  await setTimeout(message.delay * 1000 + 500)
  const deltaTime = Date.now() - startTime
  const req = await fetch("http://{target_ip}:10021/api/deleteMessage", {
    "headers": {
      "accept": "application/json, text/plain, */*",
      "accept-language": "en,zh-CN;q=0.9,zh;q=0.8",
      "content-type": "application/json",
      "proxy-connection": "keep-alive",
      "cookie": cookie,
      "Referer": "http://{target_ip}:10021/",
      "Referrer-Policy": "strict-origin-when-cross-origin"
    },
    "body": `{\"id\":${messageId.toString()}}`,
    "method": "POST"
  })
  const data = await req.json()
  if (!data.success) {
    console.error({...message, deltaTime})
    throw new Error(data.error)
  }
  return data
}
function isFlagMessage(content) {
  const regex = /hack\[[a-z]*\]/
  return regex.test(content)
}

(async () => {
  const req = await fetch("http://{target_ip}:10021/api/getMessages", {
    "headers": {
      "accept": "application/json, text/plain, */*",
      "accept-language": "en,zh-CN;q=0.9,zh;q=0.8",
      "proxy-connection": "k

### analysis: **Git? Git!**

一眼reflog（~~这种错我犯过好多次了~~ 首先在题目的git环境中执行 git reflog 可以得到: 发现 505e1a3 就是对应的那个git commit. git checkout 505e1a3 过去，即可在 readme.md 里找到flag。

Documented artifact:
ea49f0c (HEAD -> main) HEAD@{0}: commit: Trim trailing spaces
15fd0a1 (origin/main, origin/HEAD) HEAD@{1}: reset: moving to HEAD~
505e1a3 HEAD@{2}: commit: Trim trailing spaces
15fd0a1 (origin/main, origin/HEAD) HEAD@{3}: clone: from https://github.com/dair-ai/ML-Course-Notes.git
(END)

### analysis: **HTTP 集邮册**

挨个浏览MDN 关于 HTTP Response Codes的文档可得： 关于无状态码，在搜索后发现HTTP/0.9 是没有 status line 设计的，而NGINX依然支持HTTP/0.9，所以输入 即可拿到flag。

Documented artifact:
1.200
GET / HTTP/1.1\r\n
Host: example.com\r\n\r\n

2.404
GET /gdfhgdsh HTTP/1.1\r\n
Host: example.com\r\n\r\n

3.405
POST / HTTP/1.1\r\n
Host: example.com\r\n\r\n

4.505
POST / HTTP/2.0\r\n
Host: example.com\r\n\r\n

5.400
GET /index.html HTTP/1.1
Host: www.example.com

6.100
GET / HTTP/1.1\r\n
Host: example.com\r\n
Expect: 100-continue\r\n\r\n

7.412
HEAD / HTTP/1.1\r\n
Host: example.com\r\n
If-Match: "33a64df551425fcc55e4d42a148795d9f25f89d4"\r\n\r\n

8.304
GET / HTTP/1.1\r\n
Host: www.example.com\r\n
If-None-Match: "64dbafc8-267"\r\n\r\n

9.413
GET / HTTP/1.1\r\n
Host: example.com\r\n
Content-Type: video/h264\r\n
Content-Length: 1234567890987\r\n\r\n

10.206
GET / HTTP/1.1\r\n
Host: example.com\r\n
Range: bytes=200-1000\r\n\r\n

11.414
GET /{random_16k_chars} HTTP/1.1\r\n
Host: example.com\r\n\r\n

12.416
GET / HTTP/1.1\r\n
Host: example.com\r\n
Range: bytes=99999-100000000\r\n\r\n

### analysis: **HTTP 集邮册** (command 2)

挨个浏览MDN 关于 HTTP Response Codes的文档可得： 关于无状态码，在搜索后发现HTTP/0.9 是没有 status line 设计的，而NGINX依然支持HTTP/0.9，所以输入 即可拿到flag。

Documented artifact:
GET /\r\n\r\n

### analysis: **Docker for Everyone**

非特权容器也算是个老生常谈的问题了，在 docker run 的同时 mount flag 文件就可以在容器内 cat /flag 。

```bash
docker run -it --mount type=bind,source=/flag,target=/flag alpine
```

### analysis: **惜字如金 2.0**

看过程序后，发现确实和去年的题没有什么关系。 分析程序发现关键是复原 code_dict ，每一行都有一个字符被 XZRJification 掉了。看起来是可以找到唯一解的，不过做题的时候懒了，直接交给GPT暴力解了（ 虽然这样干没剪枝结果有点多[1]，不过大多数是重复的，稍微找寻一下就找到了正确的flag，非常成功，可喜可贺！ [1]: 一共132560个解

Documented artifact:
const fs = require('node:fs')
const cliProgress = require('cli-progress')
const { log } = require('node:console')
const alphabets = [
    'A', 'B', 'C', 'D', 'E', 'F',
    'G', 'H', 'I', 'J', 'K', 'L',
    'M', 'N', 'O', 'P', 'Q', 'R',
    'S', 'T', 'U', 'V', 'W', 'X',
    'Y', 'Z'
]

const consonantAlphabets = alphabets
    .filter((alphabet) => !['A', 'E', 'I', 'O', 'U'].includes(alphabet))
    .map(alphabet => alphabet.toLowerCase())

let code_dict = []
code_dict.push('nymeh1niwemflcir}echaet')
code_dict.push('a3g7}kidgojernoetlsup?h')
code_dict.push('ulw!f5soadrhwnrsnstnoeq')
code_dict.push('ct{l-findiehaai{oveatas')
code_dict.push('ty9kxborszstguyd?!blm-p')

const decodeMap = [53, 41, 85, 109, 75, 1, 33, 48, 77, 90,
    17, 118, 36, 25, 13, 89, 90, 3, 63, 25,
    31, 77, 27, 60, 3, 118, 24, 62, 54, 61,
    25, 63, 77, 36, 5, 32, 60, 67, 113, 28]

function checkXZRJCount(word) {
    let possibilities = []
    word = word.split('')
    word.forEach((letter, index, arr) => {
        if (consonantAlphabets.includes(letter.toLowerCase())) {
            possibilities.push(arr.toSpliced(index, 0, letter.toLowerCase()))
            possibilities.push(arr.toSpliced(index, 0, letter.toU

### analysis: **流式星球**

把 create_video.py 交给ChatGPT就可以得到 decode.py 。 但是不知道视频的宽高怎么办呢？ 事实上 480x320 已经足够我们连蒙带猜得到flag了： 不过在做题的时候，由于typo，我依然没拿到正确的flag。那么怎么办呢？笨办法当然是一个一个看（ 最后发现854x641的时候可以正确辨认出flag： ~~看MyGo看的~~

```python
import cv2
import numpy as np

def recreate_video(input_file, output_file, frame_width, frame_height):
    # 读取二进制数据
    with open(input_file, "rb") as file:
        buffer = np.fromfile(file, dtype=np.uint8)

    # 确定帧的大小
    frame_size = frame_width * frame_height * 3  # 3 代表 RGB

    # 计算缺少的数据量并尝试补全
    missing_data = frame_size - (len(buffer) % frame_size)
    if missing_data < frame_size:
        buffer = np.concatenate((buffer, np.zeros(missing_data, dtype=np.uint8)))

    # 重塑数据为视频帧
    frame_count = len(buffer) // frame_size
    buffer = buffer.reshape((frame_count, frame_height, frame_width, 3))

    # 初始化视频写入器
    out = cv2.VideoWriter(
        output_file, cv2.VideoWriter_fourcc(*"mp4v"), 30, (frame_width, frame_height)
    )

    # 将帧写入视频
    for i in range(frame_count):
        out.write(buffer[i])

    out.release()

if __name__ == "__main__":
    recreate_video("video.bin", f"recreated_video.mp4", frame_width=480, frame_height=320)
    # 假设我们知道原始视频的宽度和高度
```

### analysis: **流式星球** (command 2)

把 create_video.py 交给ChatGPT就可以得到 decode.py 。 但是不知道视频的宽高怎么办呢？ 事实上 480x320 已经足够我们连蒙带猜得到flag了： 不过在做题的时候，由于typo，我依然没拿到正确的flag。那么怎么办呢？笨办法当然是一个一个看（ 最后发现854x641的时候可以正确辨认出flag： ~~看MyGo看的~~

```python
for j in range(360, 720):
        i = int(j * 4 / 3)
        recreate_video("video.bin", f"recreated_video{i}x{j}.mp4", frame_width=i, frame_height=j)
    # for i in range(635,645):
    #     for j in range(475,485):
    #         # if i % 10 == 0 or j % 10 ==0:
    #         #     continue
    #         recreate_video("video.bin", f"recreated_video{i}x{j}.mp4", frame_width=i, frame_height=j)
```

### flag_recovery: **Komm, süsser Flagge**

原来这题还有附件啊，啊哈哈 第一问： 检索到了这个回答，提到了这个commit，看了半天没看懂（ 最后还是GPT告诉我可以考虑把POST分开来发： 第二问： 搜索发现这个 tutorial ，照着学了一会儿，然后发现题目给的 "0 >> 22 & 0x3C @ 12 >> 26 @ 0 >> 24 = 0x50" 和这题给的demo有点像啊。那么是哪里不一样呢？答案是少了 &0x3C 部分，发现这一部分刚好是 TCP reseverd bits 的位置。那么答案就很简单了，只要想办法构造一个 reseverd bits 全1的请求就可以了。 但是构造这个请求花了不少时间，由于阿斌的计网成绩并不理想，只能依赖搜索引擎和GPT来得到答案。搜索得到了这个答案，提到有三种可能的解。由于阿斌还是Linux苦手，在进行了若干次尝试后，不得不放弃了抓包并修改的想法，转为构造TCP包。 查阅文档并使用GPT后写出来了这个（姑且能用的）的程序： 一开始我还是在macOS上跑这个脚本的，抓包发现总会有一个RST发出去，但是搜索发现在macOS上好像没什么办法可以阻挡他。于是就换了 Arch 用 iptab

```jsx
import { Socket } from 'node:net';

const client = new Socket()
client.connect(18080, '{target_ip}')

client.on('data', (data) => console.log(data.toString()))

client.write('PO')
client.write("ST / HTTP/1.1\r\nHost: example.com\r\nContent-Length: 99\r\nContent-Type: application/x-www-form-urlencoded\r\n\r\n{TOKEN}\r\n");
```

### flag_recovery: **Komm, süsser Flagge** (command 2)

原来这题还有附件啊，啊哈哈 第一问： 检索到了这个回答，提到了这个commit，看了半天没看懂（ 最后还是GPT告诉我可以考虑把POST分开来发： 第二问： 搜索发现这个 tutorial ，照着学了一会儿，然后发现题目给的 "0 >> 22 & 0x3C @ 12 >> 26 @ 0 >> 24 = 0x50" 和这题给的demo有点像啊。那么是哪里不一样呢？答案是少了 &0x3C 部分，发现这一部分刚好是 TCP reseverd bits 的位置。那么答案就很简单了，只要想办法构造一个 reseverd bits 全1的请求就可以了。 但是构造这个请求花了不少时间，由于阿斌的计网成绩并不理想，只能依赖搜索引擎和GPT来得到答案。搜索得到了这个答案，提到有三种可能的解。由于阿斌还是Linux苦手，在进行了若干次尝试后，不得不放弃了抓包并修改的想法，转为构造TCP包。 查阅文档并使用GPT后写出来了这个（姑且能用的）的程序： 一开始我还是在macOS上跑这个脚本的，抓包发现总会有一个RST发出去，但是搜索发现在macOS上好像没什么办法可以阻挡他。于是就换了 Arch 用 iptab

```python
from scapy.all import *

# 设置目标IP地址和端口
target_ip = "{target_ip}"
target_port = 18081

# 构建一个IP包
ip = IP(dst=target_ip)

# 构建一个TCP包
tcp = TCP(sport=RandShort(), dport=target_port, flags="S")

# 发送TCP握手包
tcp_synack = sr1(ip/tcp)

# 构建HTTP GET请求
get_request = "POST / HTTP/1.1\r\nHost: " + target_ip + "\r\nContent-Length: 99\r\nContent-Type: application/x-www-form-urlencoded\r\n\r\n{TOKEN}\r\n"

# 设置TCP响应和ACK
tcp = TCP(sport=tcp_synack[TCP].dport, dport=target_port, flags="A", seq=tcp_synack[TCP].ack, ack=tcp_synack[TCP].seq + 1)
tcp.reserved = 7

# 发送HTTP GET请求
send(ip/tcp/Raw(load=get_request))
```

### flag_recovery: **Komm, süsser Flagge** (command 3)

原来这题还有附件啊，啊哈哈 第一问： 检索到了这个回答，提到了这个commit，看了半天没看懂（ 最后还是GPT告诉我可以考虑把POST分开来发： 第二问： 搜索发现这个 tutorial ，照着学了一会儿，然后发现题目给的 "0 >> 22 & 0x3C @ 12 >> 26 @ 0 >> 24 = 0x50" 和这题给的demo有点像啊。那么是哪里不一样呢？答案是少了 &0x3C 部分，发现这一部分刚好是 TCP reseverd bits 的位置。那么答案就很简单了，只要想办法构造一个 reseverd bits 全1的请求就可以了。 但是构造这个请求花了不少时间，由于阿斌的计网成绩并不理想，只能依赖搜索引擎和GPT来得到答案。搜索得到了这个答案，提到有三种可能的解。由于阿斌还是Linux苦手，在进行了若干次尝试后，不得不放弃了抓包并修改的想法，转为构造TCP包。 查阅文档并使用GPT后写出来了这个（姑且能用的）的程序： 一开始我还是在macOS上跑这个脚本的，抓包发现总会有一个RST发出去，但是搜索发现在macOS上好像没什么办法可以阻挡他。于是就换了 Arch 用 iptab

```python
from scapy.all import *

# 设置目标IP地址和端口
target_ip = "{target_ip}"  # 替换为你的目标IP
target_port = 18082

# 构建一个IP包
ip = IP(dst=target_ip)

class IPOption_HTTP_GET(IPOption):
    name = "GETHTTP"
    option = 99  # 自定义选项类型，选择一个未被使用的值
    fields_desc = [
        ByteEnumField("option", 99, {99: "GETHTTP"}),
        ByteField("length", 12),  # 类型(1) + 长度(1) + 数据(10)
        StrFixedLenField("data", b"\x00" * 10, 10),  # 10字节的自定义数据
    ]

ip.options = IPOption_HTTP_GET(data=b"GET / HTTP")
print(ip.show())
# 构建一个TCP包
tcp = TCP(sport=RandShort(), dport=target_port, flags="S")

# 发送TCP握手包
tcp_synack = sr1(ip / tcp)

# 构建HTTP GET请求
# get_request = "GET / HTTP"
get_request = (
    "POST / HTTP/1.1\r\nHost: "
    + target_ip
    + "\r\nContent-Length: 99\r\nContent-Type: application/x-www-form-urlencoded\r\n\r\n{TOKEN}\r\n"
)

# 设置TCP响应和ACK
tcp = TCP(
    sport=tcp_synack[TCP].dport,
    dport=target_port,
    flags="A",
    seq=tcp_synack[TCP].ack,
    ack=tcp_synack[TCP].seq + 1,
)

# 发送HTTP GET请求
send(ip / tcp / Raw(load=get_request))
```

### flag_recovery: **为什么要打开 /flag 😡**

第一问： 既然是LD_PRELOAD注入，那么只要静态链接就注入不到我啦。 用GO写一个简单的程序，交叉编译上传即可： 之后在看第二问的时候发现用rust也能达到这样的效果，可是明明是动态链接的诶，不懂rust。 第二问：查到了TOCTOU，但是再往后就没有头绪了。

```go
package main

import (
	"fmt"
	"log"
	"os"
)

func main() {
	filePath := "/flag"

	data, err := os.ReadFile(filePath)
	if err != nil {
		log.Fatalf("Failed to read from file: %v", err)
	}

	fmt.Println(string(data))
}
```

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/lincw/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/lincw/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
