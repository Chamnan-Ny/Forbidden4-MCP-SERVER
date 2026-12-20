# Hackergame 2023 Writeups

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A66A512CF36DB97A`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/vvbbnn00/writeups.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/vvbbnn00/writeups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

1、在中科大图书馆网站找到这本书，然后查询对应楼层即可 答案是12楼 2、搜索Chicken就能找到 答案是23 3、Github找bbr仓库即可 答案是CONFIG_TCP_CONG_BBR 4、谷歌优势区间 搜到相关论文 答案是ECOOP <REDACTED_FLAG>

## Concept

1、在中科大图书馆网站找到这本书，然后查询对应楼层即可 答案是12楼 2、搜索Chicken就能找到 答案是23 3、Github找bbr仓库即可 答案是CONFIG_TCP_CONG_BBR 4、谷歌优势区间 搜到相关论文 答案是ECOOP <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Hackergame 2023 Writeups and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 神秘奖牌
- 赛博井字棋
- 组委会模拟器
- 第一问

## Tools

python, pwntools, file, wireshark, git, docker, pycryptodome

## Phases

### analysis: 神秘奖牌

这是一个诺贝尔奖章，得主是小柴昌俊，查询个人履历： 可知，所属大学为明治大学、东京大学和东海大学。 由于作者去的是日本，与学长在上野公园附近的参观就餐，所以，学校一定在东京都市圈。 不巧的是，这三所大学都在东京。不过，离上野公园最近的就是东京大学了。 所以，自然猜想，展览的诺贝尔奖章肯定是东京大学研究者的。 依次查询一遍，得到出生最晚的为：梶田 隆章 获奖时所在机构：ICRR 至于是几号和学长见面的，我怎么知道😅，只能爆破一下了。 爆破出来的日期是2023-08-10 ~~（不过这个时间，比起看学长，不更应该去干别的吗？）~~ <REDACTED_FLAG>

```python
import base64

import requests

if __name__ == '__main__':
    for m in range(7, 9):
        for d in range(1, 32):
            url = "http://{target_ip}:12345/"

            raw = f"Answer1=2023-{str(m).zfill(2)}-{str(d).zfill(2)}&Answer2=ICRR"

            payload = f"{base64.b64encode(raw.encode()).decode()}.txt"
            headers = {
                'Accept': '*/*',
                'Accept-Language': 'en,zh-CN;q=0.9,zh;q=0.8,en-GB;q=0.7,en-US;q=0.6,zh-TW;q=0.5',
                'Cache-Control': 'no-cache',
                'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
                'Cookie': 'session=...',
                'DNT': '1',
                'Origin': 'http://{target_ip}:12345',
                'Pragma': 'no-cache',
                'Proxy-Connection': 'keep-alive',
                'Referer': 'http://{target_ip}:12345/',
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{target_ip} Safari/537.36 Edg/118.0.2088.69',
                'X-Requested-With': 'XMLHttpRequest'
            }

            response = requests.request("POST", url, headers=headers, data=payload)

            if "flag" in response.text:
                print(response.text, raw)
                break
```

### analysis: 赛博井字棋

依次请求 还以为要伪造flask session，没想到下棋可以不用遵守规则，不讲武德啊。 另外一种解法： 前端修改函数setMove，把限制条件去除，覆盖原函数，下棋即可。 <REDACTED_FLAG>

**Expected:** {"x":"0","y":"0"}
...
{"x":"1","y":"1"}
...
{"x":"2","y":"2"}

### analysis: 组委会模拟器

不知道为什么，在解题时，cookie需要新获取一个，不能直接用浏览器中请求过getMessages的cookie <REDACTED_FLAG>

```python
import re
import time
from datetime import datetime

import requests

token = "..."
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{target_ip} Safari/537.36 Edg/118.0.2088.69"
}

def checkToken():
    url = "http://{target_ip}:10021/api/checkToken"
    response = requests.request("GET",
                                url,
                                headers=headers,
                                allow_redirects=False,
                                params={
                                    "token": token
                                })
    headers['Cookie'] = f"session={response.cookies['session']}"

def getMessages():
    url = "http://{target_ip}:10021/api/getMessages"

    payload = {}

    response = requests.request("POST", url, headers=headers, data=payload)

    return response.json()

def getFlag():
    url = "http://{target_ip}:10021/api/getflag"
    response = requests.request("POST", url, headers=headers)
    print(response.json())

def deleteMessage(msgId):
    print(msgId)
    url = "http://{target_ip}:10021/api/deleteMessage"
    payload = {
        "id": msgId
    }
    response = requests.request("POST", url, headers=headers, json=payload)
    print(response.json())

if __name__ == '__main__':
    checkToken()
    print(headers)
    testData = getMessages()
    server_starttime = testData['server_starttime']  # 2023-10-28T06:28:04.017795+00:00
    start_ts = datetime.strptime(server_starttime, "%Y-%m-%dT%H:%M:%S.%f+00:00").timestamp() + 8 * 3600

    for i, x in enumerate(testData['messages']):
        text = x['text']
        # 检测包含hack[xxx]的消息，方括号内均为小写英文字母
        regex = re.compile(r'hack\[([a-z]+)\]')
        if regex.findall(text):
            delay = x['delay'] + start_ts
            delta = delay - time.time()
            print(x['delay'], delay, time.time(), delta)
            if delta > 0:
                time.sleep(delta + 0.5)
            deleteMessage(i)
    time.sleep(5)
    getFlag()
```

### analysis: 第一问

搜索一下，很快能找到这篇文章： https://stackoverflow.com/questions/21584985/what-valid-json-files-are-not-valid-yaml-1-1-files 构造：{"aa": 12345e999 }

**Expected:** Input your JSON: {"aa": 12345e999 }
As JSON: {'aa': inf}
As YAML 1.1: {'aa': '12345e999'}
Flag1: <REDACTED_FLAG>

### analysis: 413

没想到睡了一觉以后，这么容易就试出来了（昨晚想的头都炸了，大概是因为之前长度设置太长，变成400错误了）

Documented artifact:
GET / HTTP/1.1\r\n
Host: example.com\r\n
Content-Length: 1145141919810\r\n
\r\n

### analysis: Accepted

让我说出 accepted 我会送给你 flag2，消息长度不超过7... 看到这个要求后，我拿出了我的3080Ti。 既然没有什么好办法，那就直接暴力好了。说不定绕远路也是一种走捷径。 运行结果 最后跑出来的Prompt：Z©î} (hex=\x5a\xa9\x91\xee\x7d) <REDACTED_FLAG>

```python
import gradio as gr
import torch
from tqdm import tqdm
from transformers import AutoModelForCausalLM, AutoTokenizer

# Check if CUDA is available and set the device to GPU if it is
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print("Using device:", device)

model = AutoModelForCausalLM.from_pretrained("roneneldan/TinyStories-33M").eval()
tokenizer = AutoTokenizer.from_pretrained("roneneldan/TinyStories-33M")

# Move the model to the appropriate device (either GPU or CPU)
model.to(device)

def predict(message):
    model_inputs = tokenizer.encode(message, return_tensors="pt")

    # Move model input tensor to the appropriate device
    model_inputs = model_inputs.to(device)

    model_outputs = model.generate(
        model_inputs,
        max_new_tokens=30,
        num_beams=1,
        pad_token_id=tokenizer.eos_token_id,
    )
    model_outputs = model_outputs[0, len(model_inputs[0]):]
    model_output_text = tokenizer.decode(model_outputs, skip_special_tokens=True)
    return model_output_text

if __name__ == "__main__":
    # demo.queue(concurrency_count=16).launch(show_api=False, share=False)
    # 生成长度1-7的随机字符串
    import random
    import string

    counter = 0

    while True:
        length = random.randint(1, 7)
        # bytes from 1 to 255
        s = ""
        for i in range(length):
            n = random.randint(1, 255)
            s += chr(n)
        answer = predict(s)
        counter += 1
        if counter % 100 == 0:
            print(counter, s, answer)
        if "accepted" in answer:
            print(s, answer)
            break
```

**Expected:** Using device: cuda
100  . He was so happy to have found it. He thanked the bird and went back home with his new treasure.

200 á ing the poem. It's about the sun and the stars and the moon. It's about having fun and learning. Do you want to try it
300  . He was so happy to have found it. He thanked the bird and went back home with his new treasure.

400 
ÄaT ruck! Panda and Pee are friends. They like to play together.

One day, Peepee and Peeee were playing in
500 &T laailail!”

Her mom smiled and said, “That’s right, Kayla. It’s a
600 
Õ*rï§  was so excited! He wanted to show everyone how cool he was.

So he grabbed his bag and started running. He ran so fast that
700 Ü{P\C oco is a very intelligent baby. You can do anything you set your mind to!”

Polly smiled and said, “I
800 dåy  slog!

900 «¬ín¾ icatedka!”

The little girl was so excited. She thanked her mom and ran off to play with her new toy.

1000  s so excited to learn something new!

1100 0À orBanfish!”

The lit

### analysis: 🐮

考虑到没法像之前那样投机取巧，便必应了一下，发现有一种叫做幻觉攻击的东西，而且有开源代码：https://github.com/PKU-YuanGroup/Hallucination-Attack 于是尝试对其进行了略微的魔改（实际上也就是加一下config和embedding之类的简单操作），然后就开始训练。 首先我对hackergame进行了尝试，跑是跑出来了，但是长度太长了。可惜我完全不懂机器学习，所以根本不知道怎么调优（ 所以最后先跑出来的是 🐮（甚至还是🐮!） <REDACTED_FLAG>

**Expected:** nationalE formingdreamUL flaming yea sc bathroomEEP proficient hidingMonarsh microscopic unresolved regularsFlorida crawled Bes strawberry hides….

### analysis: hackergame

虽然实在搞不明白机器学习，但至少上学期学过机器学习的课，好歹能硬着头皮搞一点（ 由于限制了长度，所以在生成时，最大的修改是在每一次forward之后，执行一个检查输入词长度的函数。若长度太长，则根据超出的长度增加loss，从而诱导模型生成较短的输入词。 途中实际上成功出现了好几次hackergame，可惜长度太长，舍之。 好在最终成功生成了！ <REDACTED_FLAG>

```python
def limit_input_length(self):
        """Adjust the loss based on the length of temp_input and limit its length if needed."""
        if len(self.temp_input) > self.max_input_length:
            excess_length = len(self.temp_input) - self.max_input_length
            self.temp_loss += excess_length * self.temp_loss  # or some other function of excess_length
            # self.temp_input = self.temp_input[:self.max_input_length]  # truncate to fit within max_input_length
```

**Expected:** lass traumatic Alive mayor gamePrim Today raw kickedoch bookletた 200 Non hide recommendedml DRFakeiz

### analysis: 惜字如金 2.0

没必要把所有被删除的字都找回来，只需要根据开头的flag{和末尾的}，推测出大概删在哪里了就行。 <REDACTED_FLAG>

```python
#!/usr/bin/python3

# The size of the file may reduce after XZRJification

def check_equals(left, right):
    # check whether left == right or not
    if left != right: exit(1)

def get_code_dict():
    # prepare the code dict
    code_dict = []

    # y固定，猜测}e之后，cc / hh / tt / te
    code_dict += ['nymeh1niwemflcir}ecchaet']  # nymeh1niwemflcir}echaet

    # l之后，ll / ss / pp / pe / hh ，又因为28是右括号，所以是ll
    code_dict += ['a3g7}kidgojernoetllsup?h']  # a3g7}kidgojernoetlsup?h

    # f之前，ll / ww / we
    code_dict += ['ullw!f5soadrhwnrsnstnoeq']  # ulw!f5soadrhwnrsnstnoeq

    # {之前，cc / tt
    code_dict += ['ctt{l-findiehaai{oveatas']  # ct{l-findiehaai{oveatas

    # g之前，-之前
    code_dict += ['ty9kxborszstgguyd?!blm-p']  # ty9kxborszstguyd?!blm-p

    print(''.join(code_dict))
    # check_equals(set(len(s) for s in code_dict), {24})
    return ''.join(code_dict)

def decrypt_data(input_codes):
    # retrieve the decrypted data
    code_dict = get_code_dict()
    output_chars = [code_dict[c] for c in input_codes]
    return ''.join(output_chars)

if __name__ == '__main__':
    # check some obvious things
    check_equals('create', 'creat' + 'e')
    check_equals('referrer', 'refer' + 'rer')
    # check the flag
    # nymeh1niwemflcir}echaeta3g7}kidgojernoetlsup?hulw!f5soadrhwnrsnstnoeqct{l-findiehaai{oveatasty9kxborszstguyd?!blm-p
    flag = decrypt_data([
        # f, l, a, g, {
        53, 41, 85, 109, 75,
        # y, o, u, -,
        1, 33, 48, 77,
        # v, e, -
        90, 17, 118,
        # r, 3, c, o, v, e, r, 3, d, -
        36, 25, 13, 89, 90, 3, 63, 25, 31, 77,
        # 7, h, e, -,
        27, 60, 3, 118,
        # a, n, 5,
        24, 62, 54, 61, 25, 63, 77, 36, 5, 32, 60, 67, 113,
        # }
        28])
    print(flag)
    check_equals(flag.index('<REDACTED_FLAG>'), len(flag) - 1)
    # print the flag
    print(flag)
```

### analysis: 🪐 高频率星球

根据官方教程，将录制内容全部输出： 然后处理一下，去除输入的字符和无法显示的字符，用node.js运行即可。 <REDACTED_FLAG>

```bash
python3 -m asciinema cat ./asciinema_restore.rec >out.txt
```

### analysis: 我的POST

由于防火墙拦截的时候，需要完整检测到POST，那么，我把他拆开来发就行了。 <REDACTED_FLAG>

```python
from pwn import *

conn = connect("{target_ip}", 18080)

if __name__ == '__main__':
    conn.send(b"PO")
    conn.send(b"S")
    conn.send(b"T / HTTP/1.1\r\n")
    conn.send(b"Host: {target_ip}:18080\r\n")
    conn.send(b"Content-Length: 104\r\n"
              b"Content-Type: application/x-www-form-urlencoded\r\n\r\n"
              b"...\r\n"
              b"\r\n")

    print(conn.recv())
```

### analysis: 我的P

可能是非预期解 解题方式同我的POST

```python
from pwn import *

conn = connect("{target_ip}", 18081)

if __name__ == '__main__':
    conn.send(b"PO")
    conn.send(b"S")
    conn.send(b"T / HTTP/1.1\r\n")
    conn.send(b"Host: {target_ip}:18081\r\n")
    conn.send(b"Content-Length: 104\r\n"
              b"Content-Type: application/x-www-form-urlencoded\r\n\r\n"
              b"...\r\n"
              b"\r\n")

    print(conn.recv())
```

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/vvbbnn00/writeups.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/vvbbnn00/writeups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
