# Hackergame 2023 Writeup by Simplxs

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-774A2F13F25A65F5`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/Simplxs/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/Simplxs/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

每年的经典签到题, 熟练的 F12 启动, 随便录制一段提交, 发现 chrome 顶部地址栏直接跳转到了 https://cnhktrz3k5nc.hack-challenge.lug.ustc.edu.cn:13202/?similarity={similarity} 直接把 similarity 改成 9999 然后回车就能看到下图: 直接获取flag: 不对是这张 (: 然后复制提交一把梭, 一看排名20+(悲). (话说我打开 F12 干嘛来着)

## Concept

每年的经典签到题, 熟练的 F12 启动, 随便录制一段提交, 发现 chrome 顶部地址栏直接跳转到了 https://cnhktrz3k5nc.hack-challenge.lug.ustc.edu.cn:13202/?similarity={similarity} 直接把 similarity 改成 9999 然后回车就能看到下图: 直接获取flag: 不对是这张 (: 然后复制提交一把梭, 一看排名20+(悲). (话说我打开 F12 干嘛来着)

## Objective

Reproduce the documented solution for Hackergame 2023 Writeup by Simplxs and recover the flag.

## Prerequisites

- Install: sudo apt install asciinema

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 猫咪小测
- 猫咪小测 (command 2)
- 更深更暗
- 组委会模拟器

## Tools

python, file, git, docker

## Phases

### analysis: 猫咪小测

1. 想要借阅世界图书出版公司出版的《A Classical Introduction To Modern Number Theory 2nd ed.》，应当前往中国科学技术大学西区图书馆的哪一层？（30 分） Google 搜索中科大图书馆, 尝试直接搜索书名号中的内容, 结果没查到书. 然后截取 A Classical Introduction To Modern Number Theory 搜索, 第一个结果就是世界图书出版公司出版的, 点击查看馆藏, 能看到 西区外文书库. 但我当时直接单击西区外文书库, 发现不能打开, 而且楞是没发现只要把鼠标移动到上面就能显示楼层. 到处搜索西区外文书库无果, 直接抄起 python 爆破. 跑 3 秒就能发现答案为 *12*. 2. 今年 arXiv 网站的天体物理版块上有人发表了一篇关于「可观测宇宙中的鸡的密度上限」的论文，请问论文中作者计算出的鸡密度函数的上限为 10 的多少次方每立方秒差距？（30 分） Google 搜索引号内容, 得到 10^(-23). 这里问次方, 所以是 *23*. 3. 为了支持 TCP BBR 拥塞控制

```python
import requests
import re

r = requests.session()

r.get("http://{target_ip}:11461/",
      params={"token": "{id}:{token}"})

r.headers.update({'Content-Type': 'application/x-www-form-urlencoded'})

for i in range(100):
    ret = r.post('http://{target_ip}:10001/',
                 data=f'q1={i}&q2=&q3=&q4=')
    score = re.findall('本次测验总得分为 (.*)。', ret.text)[0]
    print(i, a)
    if score == '30':
        break
```

### analysis: 猫咪小测 (command 2)

1. 想要借阅世界图书出版公司出版的《A Classical Introduction To Modern Number Theory 2nd ed.》，应当前往中国科学技术大学西区图书馆的哪一层？（30 分） Google 搜索中科大图书馆, 尝试直接搜索书名号中的内容, 结果没查到书. 然后截取 A Classical Introduction To Modern Number Theory 搜索, 第一个结果就是世界图书出版公司出版的, 点击查看馆藏, 能看到 西区外文书库. 但我当时直接单击西区外文书库, 发现不能打开, 而且楞是没发现只要把鼠标移动到上面就能显示楼层. 到处搜索西区外文书库无果, 直接抄起 python 爆破. 跑 3 秒就能发现答案为 *12*. 2. 今年 arXiv 网站的天体物理版块上有人发表了一篇关于「可观测宇宙中的鸡的密度上限」的论文，请问论文中作者计算出的鸡密度函数的上限为 10 的多少次方每立方秒差距？（30 分） Google 搜索引号内容, 得到 10^(-23). 这里问次方, 所以是 *23*. 3. 为了支持 TCP BBR 拥塞控制

```python
import requests
import re

r = requests.session()

r.get("http://{target_ip}:11461/",
      params={"token": "{id}:{token}"})

r.headers.update({'Content-Type': 'application/x-www-form-urlencoded'}

s = 'ABCDEFGHILKMNOPQRSTUVWXYZ'
for i in range(pow(len(s), 3)):
    ss = s[i // pow(len(s), 2)] + s[i // len(s) % len(s)] + s[i % len(s)]
    print(ss)
    ret = r.post('http://{target_ip}:10001/',
                 data=f'q1=12&q2=23&q3=CONFIG_TCP_CONG_BBR&q4={ss}')
    a = re.findall('本次测验总得分为 (.*)。', ret.text)[0]
    print(a)
    if a == '100':
        break
```

### analysis: 更深更暗

没看题干, 一打开网页看到蓝底白字的英文吓得我直接回题目链接仔细读题去了, 看了好一会才明白是要"打捞"这艘船. 于是乎往下翻网页, 翻了一会发现好像有点看不到头, 而且也没滑动条, 直接 F12 启动. 随便追踪下就能找到一段非常显眼的代码: 直接提交, pass.

Documented artifact:

                               /
                               \
                               |
                             __|__
                            |     \
                                    /
     ____  _________________|___ ___\__________/ ____
    &lt;   /                                            \____________  |
     /         <REDACTED_FLAG>       \ (_)
~~~~~~     O       O       O                                       &gt;=)~~~~~~~
       \_______/ ____________\  /_________________________________/ (_)

### analysis: 组委会模拟器

打开网页抓包观察一下, 然后直接上脚本.

```python
import requests
import re

r = requests.session()

r.get("http://{target_ip}:11461/",
      params={"token": "{id}:{token}"})
msg = r.post('http://{target_ip}:10021/api/getMessages')

t = time.time()
id = 0
for i in msg.json()['messages']:
    m = re.match('.*hack\[.*\].*', i['text'])
    tt = time.time()
    if (tt-t < i['delay']):
        time.sleep(1)
    if m is not None:
        print(r.post('http://{target_ip}:10021/api/deleteMessage',
              json={'id': id}).json())
    id += 1

res = r.post('http://{target_ip}:10021/api/getflag')

print(res.json())
```

### analysis: JSON ⊂ YAML?

直接 Google 搜寻"yaml 1.2 json"能找到一些讨论。 所以第一题答案为:

**Expected:** {"a": 1e2}
...
{"a": 0, "a": 0}

### analysis: Git? Git!

谷歌搜索"git 恢复撤销的commit", 可以找到文章.

```bash
git reflog
ea49f0c (HEAD -> main) HEAD@{0}: commit: Trim trailing spaces
15fd0a1 (origin/main, origin/HEAD) HEAD@{1}: reset: moving to HEAD~
505e1a3 HEAD@{2}: commit: Trim trailing spaces
15fd0a1 (origin/main, origin/HEAD) HEAD@{3}: clone: from https://github.com/dair-ai/ML-Course-Notes.git
git reset --hard 505e1a3
HEAD is now at 505e1a3 Trim trailing spaces
```

### analysis: HTTP 集邮册

状态码为在 Mozilla 上查的. 100 Continue 200 OK 304 Not Modified 400 Bad Request 413 Content Too Large 414 URI Too Long 505 HTTP Version Not Supported 无状态码

Documented artifact:
GET / HTTP/1.1\r\n
Host: example.com\r\n
Range: bytes=114-514\r\n\r\n

**Expected:** GET / HTTP/1.1\r\n
Host: example.com\r\n
Expect: 100-continue\r\n\r\n
...
GET / HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/1.1\r\n
Host: example.com\r\n
If-Modified-Since: Tue, 15 Aug 2023 17:03:04 GMT\r\n\r\n
...
GET / HTTP/1.1\r\n
...
GET /114514 HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
POST / HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/1.1\r\n
Host: example.com\r\n
If-Match: 114514\r\n\r\n
...
GET / HTTP/1.1\r\n
Host: example.com\r\n
Content-Length: 1145141919810\r\n\r\n
...
GET /(... 此处省略 1kb 乱码 ...) HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/1.1\r\n
Host: example.com\r\n
Transfer-Encoding: homo\r\n\r\n
...
GET / HTTP/114.514\r\n
Host: example.com\r\n\r\n
...
GET /\r\n
Host: example.com\r\n\r\n

### analysis: HTTP 集邮册 (command 2)

状态码为在 Mozilla 上查的. 100 Continue 200 OK 304 Not Modified 400 Bad Request 413 Content Too Large 414 URI Too Long 505 HTTP Version Not Supported 无状态码

Documented artifact:
GET / HTTP/1.1\r\n
Host: example.com\r\n
Range: bytes=114514-1919810\r\n\r\n

**Expected:** GET / HTTP/1.1\r\n
Host: example.com\r\n
Expect: 100-continue\r\n\r\n
...
GET / HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/1.1\r\n
Host: example.com\r\n
If-Modified-Since: Tue, 15 Aug 2023 17:03:04 GMT\r\n\r\n
...
GET / HTTP/1.1\r\n
...
GET /114514 HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
POST / HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/1.1\r\n
Host: example.com\r\n
If-Match: 114514\r\n\r\n
...
GET / HTTP/1.1\r\n
Host: example.com\r\n
Content-Length: 1145141919810\r\n\r\n
...
GET /(... 此处省略 1kb 乱码 ...) HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/1.1\r\n
Host: example.com\r\n
Transfer-Encoding: homo\r\n\r\n
...
GET / HTTP/114.514\r\n
Host: example.com\r\n\r\n
...
GET /\r\n
Host: example.com\r\n\r\n

### analysis: Docker for Everyone

这题明摆着就是要挂载文件到docker下读取.

```bash
alpine:~$ docker run -it -v /dev/shm/flag:/flag --rm alpine
/ # cat /flag
<REDACTED_FLAG>
```

### analysis: 惜字如金 2.0

首先观察 get_code_dict 发现会检查 cod_dict 是不是每行都是 24 个字符, 但实际每行只有 23 个字符, 说明每次都少了一个字母。 那么首先在前两个 dict 结尾加上 e, 然后第三行, 第四行和第五行开头的 l(u 为元音), c, t 双写, 得到: 跑一遍测试得到: *<REDACTED_FLAG>* 这就过了???

```python
cod_dict = []
    cod_dict += ['nymeh1niwemflcir}echaete']
    cod_dict += ['a3g7}kidgojernoetlsup?he']
    cod_dict += ['ullw!f5soadrhwnrsnstnoeq']
    cod_dict += ['cct{l-findiehaai{oveatas']
    cod_dict += ['tty9kxborszstguyd?!blm-p']
```

### analysis: 🪐 高频率星球

首先 Google 一下 asciinema, 发现是个 Linux 的命令行录制工具. 直接 WSL 启动. 然后发现这段命令似乎是在编辑一个 js 文件. 于是将 flag.js 提取了出来, 但是其中包含许多重复的控制字符, 用 VScode 批量替换一下, 然后node flag.js即可得到 flag. (不知道为啥我的 sha256 和提供的对不上, 不过能跑就行)

```bash
sudo apt install asciinema
asciinema cat asciinema_restore.rec >output.txt
```

### analysis: You Are Smart

Flag 1 非常好拿。

Documented artifact:
"Yes, you are smart," the girl said.

The boy smiled and said, "Let's go on the slide together!"
👏👏👏 flag1: <REDACTED_FLAG> 👏👏👏

**Expected:** "Am I smart?" the boy said.

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/Simplxs/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/Simplxs/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
