# Mufanc

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-93945CAF43B2103A`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/Mufanc/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/Mufanc/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

~~大声喊出「Hackergame 启动」即可获得 flag~~ 先随便提交一次，然后把 url 里的 similarity 值改为 100 即可。

## Concept

~~大声喊出「Hackergame 启动」即可获得 flag~~ 先随便提交一次，然后把 url 里的 similarity 值改为 100 即可。

## Objective

Reproduce the documented solution for Mufanc and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 组委会模拟器
- 组委会模拟器 (command 2)
- JSON ⊄ YAML 1.2
- Git？Git！

## Tools

python, file, john, git, docker

## Phases

### analysis: 组委会模拟器

一开始写了个油猴脚本 但似乎不是很稳定，在某些情况下会超出 3s 限制，于是又搓了个 Python 脚本

```js
// ==UserScript==
// @name        Hackergame2023 组委会模拟器
// @namespace   Violentmonkey Scripts
// @match       http://{target_ip}:10021/
// @grant       none
// @version     1.0
// @author      Mufanc
// ==/UserScript==

(() => {
    const observer = new MutationObserver((records) => {
        for (const record of records) {
            for (const element of record.addedNodes) {
                if (!(element instanceof HTMLElement)) return
                const bubble = element.querySelector('.fakeqq-message__bubble')
                if (bubble && bubble.innerText.match(/hack\[[a-z]+]/)) {
                    bubble.click()
                }
            }
        }
    });

    function wait() {
        const container = document.querySelector('.fakeqq-container')
        if (container) {
            observer.observe(container, { childList: true, subtree: true })
        } else {
            setTimeout(wait)
        }
    }

    wait()
})()
```

### analysis: 组委会模拟器 (command 2)

一开始写了个油猴脚本 但似乎不是很稳定，在某些情况下会超出 3s 限制，于是又搓了个 Python 脚本

```py
import asyncio
import os
import re

import httpx

server = '{target_ip}:10021'
client = httpx.AsyncClient()

async def delete_message(delay, index, message):
    await asyncio.sleep(delay)
    response = (await client.post(f'http://{server}/api/deleteMessage', json={'id': index})).json()
    if response['success']:
        print(f'delete message {index}: {message}')
    else:
        raise Exception(response)

async def main():
    # login
    await client.get(f'http://{server}/api/checkToken', params={'token': os.environ['TOKEN']})

    # get messages
    messages = (await client.post(f'http://{server}/api/getMessages')).json()   

    # delete message
    delete_list = []

    for i, message in enumerate(messages['messages']):
        if not re.search(r'hack\[[a-z]+]', message['text']):
            continue

        delete_list.append(delete_message(message['delay'], i, message['text']))

    await asyncio.gather(*delete_list)

    # get flag
    print((await client.post(f'http://{server}/api/getflag')).json())

if __name__ == '__main__':
    asyncio.new_event_loop().run_until_complete(main())
```

### analysis: JSON ⊄ YAML 1.2

参考 Stack Overflow 上的 这个回答，构造 json 两个 flag 都可以拿到

**Expected:** {"num": 1e5, "obj": 233, "obj": "str"}

### analysis: Git？Git！

自己平时没少干这事（

```bash
git reflog | cat
ea49f0c HEAD@{0}: commit: Trim trailing spaces
15fd0a1 HEAD@{1}: reset: moving to HEAD~
505e1a3 HEAD@{2}: commit: Trim trailing spaces
15fd0a1 HEAD@{3}: clone: from https://github.com/dair-ai/ML-Course-Notes.git

git reset --hard 505e1a3
HEAD is now at 505e1a3 Trim trailing spaces

rg flag
README.md
19:
```

### analysis: 5 种状态码

200 OK 不解释 404 Not Found 不解释 400 BAD REQUEST 随便乱写一些内容，发出 414 Request-URI Too Large 请求非常长的路径 405 Not Allowed 请求方法 GET 换成 POST

**Expected:** GET /looo..........oong HTTP/1.1

### analysis: 没有状态……哈？

使用上古协议（HTTP 0.9），参考 MDN

**Expected:** GET /\n\n

### analysis: Docker For Everyone

很简单，添加 --privileged 然后重新 run 就好了

```bash
alpine:~$ docker run --privileged --rm -it -v $(readlink /flag):/flag alpine
/# cat /flag
<REDACTED_FLAG>
```

### analysis: 惜字如金 2.0

观察 cod_dict 每一行都少一个，根据以下约束： 以 <REDACTED_FLAG> 结尾 其它位置不能有多余的 } 可以给 cod_dict 补上缺位的字符： 运行一遍即可得到 flag

```python
cod_dict += ['nymeh1niwemflcir}echaet#']
cod_dict += ['a3g7}kidgojernoetlsup?h#']  
cod_dict += ['#ulw!f5soadrhwnrsnstnoeq']  
cod_dict += ['#ct{l-findiehaai{oveatas']  
cod_dict += ['#ty9kxborszstguyd?!blm-p']
```

### analysis: 🪐 流式星球

虽然不知道视频具体的长宽和帧数，但观察代码可以发现 bin 文件实际上是按照一帧一帧的顺序排列的。于是可以在一个合理的范围内枚举宽度，手动观察输出图像是否合理来确定实际宽度 观察所有输出，得到视频宽度为 427px，将代码中的 [:100000] 去掉再跑即可得到一张长图，可以在图片中找到 flag

```py
import cv2
import numpy as np

video = np.fromfile('video.bin', dtype=np.uint8)[:100000]

for w in range(200, 1000):
    h = len(video)  // w // 3
    cv2.imwrite(f'images/{w}.png', video[: w * h * 3].reshape((h, w, 3)))
```

### analysis: 🪐 流式星球 (command 2)

虽然不知道视频具体的长宽和帧数，但观察代码可以发现 bin 文件实际上是按照一帧一帧的顺序排列的。于是可以在一个合理的范围内枚举宽度，手动观察输出图像是否合理来确定实际宽度 观察所有输出，得到视频宽度为 427px，将代码中的 [:100000] 去掉再跑即可得到一张长图，可以在图片中找到 flag

```py
import cv2
import numpy as np

video = np.fromfile('video.bin', dtype=np.uint8)

for w in (427,):
    h = len(video)  // w // 3
    cv2.imwrite(f'images/{w}.png', video[: w * h * 3].reshape((h, w, 3)))
```

### analysis: 我的 POST

将 POST 拆开发送

```py
import socket

HOST = '{target_ip}'
PORT = 18080

message = f'''
POST / HTTP/1.1\r
Host: {HOST}:{PORT}\r
Content-Length: %d\r
\r
%s
'''.strip()

def do_post(data: str):
    sk = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sk.connect((HOST, PORT))

    raw = (message % (len(data), data)).encode()

    sk.sendall(raw[0:2])
    sk.sendall(raw[2:])

    resp = sk.recv(4096)
    print(resp.decode())
    sk.close()

do_post('YOUR_TOKEN')
```

### analysis: 我的 P、我的 GET

后两问需要用 Raw Socket 自己实现 TCP 协议 对于第二问，没有采用和官方一致的解法，而是通过紧急指针将第一个字节设置为紧急数据，绕过针对首字母 P 的检测；第三问则是设置 TCP 选项，将 GET / HTTP 塞进选项后面用于填充对齐的部分，从而通过检查

```c++
#include 
#include 
#include 

#include 

#include 
#include 
#include 
#include 
#include 

#define RESTART "/proc/self/exe"

class error {
private:
    const char* message;

public:
    explicit error(const char *message) : message(message) { }

    template
    friend T operator | (T value, error err);
};

template
T operator | (T value, error err) {
    if (value == -1) {
        perror(err.message);
        exit(1);
    }
    return value;
}

int random_port() {
    std::random_device dev;
    std::default_random_engine gen(dev());
    std::uniform_int_distribution distribution(0, 1000);
    return 20000 + distribution(gen);
}

struct pseudo_header {
    uint32_t src_addr;
    uint32_t dst_addr;
    uint8_t placeholder;
    uint8_t protocol;
    uint16_t tcp_length;
};

struct transmission_buffer {
    pseudo_header ph;
    char data[4096];
};

class tcp_custom {
private:
    int fd = -1;
    transmission_buffer buffer;
    sockaddr_in local, remote;
    const char *options = nullptr;
    int options_len = 0;
    int data_len = 0;
    int seq = 0, ack_seq = 0;

    void update_ph() {
        buffer.ph = {
            .src_addr = local.sin_addr.s_addr,
            .dst_addr = remote.sin_addr.s_addr,
            .placeholder = 0,
            .protocol = IPPROTO_TCP,
            .tcp_length = htons(sizeof(tcphdr) + options_len + data_len)
        };
    }

    uint16_t checksum() {
        auto *ptr = (uint16_t *) &buffer;
        int len = sizeof(pseudo_header) + ntohs(buffer.ph.tcp_length);

        int sum = 0;

        while (len > 1) {
            sum += ntohs(*ptr++);
            len -= 2;
        }

        if (len == 1) {
            sum += ntohs(*(uint8_t *) ptr);
        }

        while (sum >> 16) {
            sum = (sum >> 16) + (sum & 0xFFFF);
        }

        return (uint16_t) htons(~sum);
    }

    void send(const char *data, tcphdr *override) {
        auto *tcph = (tcphdr *) buffer.data;
        memset(tcph, 0, sizeof(tcphdr));
        tcph->source = local.sin_port;
        tcph->dest = remote.sin_port;
        tcph->seq = htonl(seq);
        tcph->doff = (sizeof(tcphdr) + options_len) / 4;
        tcph->window = htons(65535);

        if (override) {
            override->syn && (tcph->syn = 1);
            override->psh && (tcph->psh = 1);
            override->ack && (tcph->ack = 1);
            override->urg && (tcph->urg = 1);
        }

        if (tcph->ack) {
            tcph->ack_seq = htonl(ack_seq);
        }

        data_len = data ? strlen(data) : 0;

        // copy options and data
        options_len && memcpy(buffer.data + sizeof(tcphdr), options, options_len);
        data_len && memcpy(buffer.data + sizeof(tcphdr) + options_len, data, data_len);

        // calculate checksum
        update_ph();
        tcph->check = checksum();

        sendto(fd, buffer.data, sizeof(tcphdr) + options_len + data_len, 0, (sockaddr *) &remote, sizeof(sockaddr)) | error("sendto");
        seq += tcph->syn ? 1 : data_len;
    }

    int recv() {
        int count;

        for (;;) {
            count = recvfrom(fd, buffer.data, sizeof(buffer.data), 0, nullptr, nullptr) | error("recvfrom");

            auto *header = (tcphdr *) (buffer.data + sizeof(iphdr));
            if (header->dest == local.sin_port) {
                ack_seq = ntohl(header->seq) + 1;
                break;
            }
        }

        count -= sizeof(iphdr);
        memcpy(buffer.data, buffer.data + sizeof(iphdr), count);  // trim IP header

        return count;
    }

public:
    explicit tcp_custom(int fd) : fd(fd) {
        memset(&buffer, 0, sizeof(buffer));
    }

    void bind(const char *addr, int port) {
        local = {
            .sin_family = AF_INET,
            .sin_port = htons(port),
            .sin_addr = {
                .s_addr = inet_addr(addr)
            }
        };
    }

    void connect(const char *addr, int port) {
        remote = {
            .sin_family = AF_INET,
            .sin_port = htons(port),
            .sin_addr = {
                .s_addr = inet_addr(addr)
            }
        };
    }

    void set_options(const char *opts, int length) {
        options = opts;
        options_len = length;
    }

    void handshake() {
        tcphdr override;
        memset(&override, 0, sizeof(override));

        override.syn = 1;

        send(nullptr, &override);
        recv();

        override.syn = 0;
        override.ack = 1;

        send(nullptr, &override);
    }

    void send_data(char *buf, int urg = 0) {
        tcphdr override;
        memset(&override, 0, sizeof(override));
        override.ack = 1;
        override.psh = 1;
        override.urg = urg;
        send(buf, &override);
        recv();  // ack
    }

    void recv_data(char *buf) {
        memset(buffer.data, 0, sizeof(buffer.data));
        int count = recv()
```

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/Mufanc/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/Mufanc/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
