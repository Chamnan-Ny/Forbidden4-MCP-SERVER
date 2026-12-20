# wind mask's Hackergame 2023

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9308C240139CF14F`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/wind_mask/wind_mask's Hackergame 2023.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/wind_mask/wind_mask's%20Hackergame%202023.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

（~~其实可以线下快打~~），直接到官网搜索书籍，确定是西区图书馆外文书籍，查一下外文书籍楼层所在（百度百科就有），得。

## Concept

（~~其实可以线下快打~~），直接到官网搜索书籍，确定是西区图书馆外文书籍，查一下外文书籍楼层所在（百度百科就有），得。

## Objective

Reproduce the documented solution for wind mask's Hackergame 2023 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 组委会模拟器
- 惜字如金 2.0
- Komm, süsser Flagge
- 为什么要打开 /flag 😡

## Tools

python, file, git, docker

## Phases

### analysis: 组委会模拟器

打开题目抓包一看解析json+正则表达式+发包就是了。 发包会受延迟影响，所以直接拿本地time减了。

```python
import re
import string
from time import sleep
import time
import requests
import json

headers = {'Cookie': '抓个就是了',
           'Content-Type': 'application/json',
           'Host': '{target_ip}:10021'}
response = requests.post(
    'http://{target_ip}:10021/api/getMessages', headers=headers)
t0 = time.time()
msgjson = json.loads(response.text)['messages']
delay = 0
j = 0
r = re.compile(r'hack\[[a-z]*\]')
for i in msgjson:
    if r.search((i['text'])) != None:
        print(i['text'])
        re = requests.post(
            'http://{target_ip}:10021/api/deleteMessage',
            headers=headers,
            json={"id": j})
        print(re.json())
    sleep(max(0, i['delay']-time.time()+t0))
    j += 1
res = requests.post('http://{target_ip}:10021/api/getflag',
                    headers=headers)
print(res.json())
```

### analysis: 惜字如金 2.0

根据规则改了下载的代码复原各种可能

```python
#!/usr/bin/python3

# Th size of th file may reduce after XZRJification

def check_equals(left, right):
    # check whether left == right or not
    if left != right:
        return False
    return True

def get_code_dict():
    # prepare the code dict
    check_equals(set(len(s) for s in code_dict), {24})
    return ''.join(code_dict)

def decrypt_data(input_codes):
    # retriev th decrypted data
    code_dict = get_code_dict()
    output_chars = [code_dict[c] for c in input_codes]
    return ''.join(output_chars)

if __name__ == '__main__':
    # check som obvious things
    check_equals('create', 'crea' + 'te')
    check_equals('referer', 'refer' + 'er')
    # check th flag
    y = [[], [], [], [], []]
    x = ['', '', '', '', '']
    x[0] = 'nymeh1niwemflcir}echaet'
    x[1] = 'a3g7}kidgojernoetlsup?h'
    x[2] = 'ulw!f5soadrhwnrsnstnoeq'
    x[3] = 'ct{l-findiehaai{oveatas'
    x[4] = 'ty9kxborszstguyd?!blm-p'
    f = 'bcdfghjklmnpqrstvwxyz'
    for i in range(5):
        for j, c in enumerate(x[i]):
            if c in f:
                sl = list(x[i])
                sl.insert(j, c)
                s = ''.join(sl)
                y[i] += [s]
        if x[i][-1] in f:
            y[i] += [x[i]+'e']
        for k in y[i]:
            assert len(k) == 24
    print(y)
    for i in range(len(y[0])):
        for j in range(len(y[1])):
            for k in range(len(y[2])):
                for l in range(len(y[3])):
                    for m in range(len(y[4])):
                        code_dict = []
                        code_dict += [y[0][i]]
                        code_dict += [y[1][j]]
                        code_dict += [y[2][k]]
                        code_dict += [y[3][l]]
                        code_dict += [y[4][m]]
                        flag = decrypt_data([53, 41, 85, 109, 75,
                                             1, 33, 48, 77, 90,
                                             17, 118, 36, 25, 13,
                                             89, 90, 3, 63, 25,
                                             31, 77, 27, 60, 3,
                                             118, 24, 62, 54, 61,
                                             25, 63, 77, 36, 5,
                                             32, 60, 67, 113, 28])
                        if flag.find('<REDACTED_FLAG>') != -1:
                            if check_equals(flag.index('<REDACTED_FLAG>'), len(flag) - 1):
                                print(flag)
```

### flag_recovery: Komm, süsser Flagge

第一个检查POST整个字符串，那就把HTTP Request分两次发吧 同样内容对第二试了一下也过了，但其实看不懂第二个什么意思。 第三个想到了要往ip option或tcp option里插东西，但是没搞定。

```python
import socket
s = socket.socket()
s.connect(("{target_ip}", 18080))
s.send(b"PO")
s.send(b'ST / HTTP/1.1\r\nHost: {target_ip}:18080 \
       \r\nContent-Length: 自己算\r\n \
       Content-Type: application/x-www-form-urlencoded\r\n\r\n你的token')
buffer = []
while True:
    # 每次最多接收1k字节:
    d = s.recv(1024)
    if d:
        buffer.append(d)
    else:
        break
data = b''.join(buffer)
s.close()
print(data)
```

### flag_recovery: 为什么要打开 /flag 😡

不懂什么binary，只看出第一题C库不准打开flag，那就不用C吧。 用rust写了一个可执行文件，得 第二问只看到crate的文档说存在 TOCTOU（Time Of Check, Time Of Use）的风险，但是肯定不懂的，无。

```rust
use std::fs::File;
use std::io::{ BufReader, BufRead, Error};

fn main() -> Result {
    let path = "flag";
    let input = File::open(path)?;
    let buffered = BufReader::new(input);
    for line in buffered.lines() {
        println!("{}", line?);
    }
    Ok(())
}
```

### analysis: O(1) 用户登录系统

看了半天对Merkle Tree的第二原像攻击，其实都没用。 问题在于不记录树的高度，把admin:xxx伪造到上面节点不行，似乎可以把它伪造到一个user:pass的叶子下面。 如果输入第一截是admin:xxx:ccc，易见要满足（此处略去关于hash1>hash2的讨论，自行调整即可）(sha1("admin:xxx".encode())+ccc)=sha1("uasr:pass".encode()), 也即sha1("admin:xxx".encode())+ccc="user:pass".encode() 那就随机一下xxx，使"admin:xxx".encode()的Sha1值可以编码为utf8可打印字符（我懒得考虑怎么处理不可打印字符了，大不了让电脑多跑一会就是了(这里的计算量估计了一下数量级反正跑的出来就是了)） 接下来拿着得到的admin:xxx和d=sha1(ap.encode()).digest().decode()在d后面接上一串:1451411451411451489（随便选的就是了，补上:且编码后长度和sha1一样就是了，这里可能要注意一下hash1>has

```python
while True:
 ap = 'admin:'+''.join([random.choice(ascii_letters) for _ in range(10)])
 ha = sha1(ap.encode()).digest()
 try:
        if ha.decode().encode() != ha:
            continue
        d = ha.decode()
        if d.isprintable() == False:
            continue
        if d.find('\n') != -1 or d.find(' ') != -1:
            continue
        print("ha=", ha.hex())
        print("hd=", d.encode().hex())
        print("ap=", ap)
        print("d=", d)
        break
 except:
        continue
```

**Expected:** d:1451411451411451489
:
EOF

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/wind_mask/wind_mask's Hackergame 2023.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/wind_mask/wind_mask's%20Hackergame%202023.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
