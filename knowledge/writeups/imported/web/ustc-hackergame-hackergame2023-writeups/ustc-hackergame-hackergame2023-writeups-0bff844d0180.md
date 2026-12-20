# 年轻人的第一届Hackergame —— Some writeups for USTC Hackergame 2023

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1A8E41AFC9E6805B`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/chihuo2104/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/chihuo2104/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

这是我参加的第一届Hackergame，作为一个什么都不会什么都不知道的屑雪生（对于我自己来说）已经算可以了，因为7天的比赛里面有5天我是缺席的（在nbfls），下次可能就要大学再见辣，Hackergame！

## Concept

这是我参加的第一届Hackergame，作为一个什么都不会什么都不知道的屑雪生（对于我自己来说）已经算可以了，因为7天的比赛里面有5天我是缺席的（在nbfls），下次可能就要大学再见辣，Hackergame！

## Objective

Reproduce the documented solution for 年轻人的第一届Hackergame —— Some writeups for USTC Hackergame 2023 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. 猫咪小测喵
- 4. 旅行照片 3.0
- 5. 赛博井字棋
- 7. 组委会模拟器

## Tools

python, file, git, docker

## Phases

### analysis: 2. 猫咪小测喵

不是ustc猫喵，不知道喵，遍历喵，得到12喵。 在arXiv翻遍了喵，找到了这篇论文喵，论文中的abstract(*We find the most restrictive upper limit from the domains considered to be 10^23 pc^−3 , which ruffles the feathers of long-standing astrophysics theory.*)中提示为23喵。 及格了喵，好耶喵！ 网上翻到了这篇文章喵，在自己的Linux电脑或者是容器输入zcat /proc/config.gz | grep BBR，得到CONFIG_TCP_CONG_BBR喵 实测执行结果喵(Kernel版本为6.5.9-arch2-1喵) 直接上Google搜索喵，搜索到了这篇论文喵，又根据这篇论文搜索到作者的博客喵，在作者的博客中介绍了参与的大会（ECOOP）喵。 满分了耶喵！ EOF

```bash
chihuo2104@konnyaku ~> zcat /proc/config.gz | grep BBR
CONFIG_TCP_CONG_BBR=m
```

**Expected:** 1. 想要借阅世界图书出版公司出版的《A Classical Introduction To Modern Number Theory 2nd ed.》，应当前往中国科学技术大学西区图书馆的哪一层？（30 分）
提示：是一个非负整数。
...
2. 今年 arXiv 网站的天体物理版块上有人发表了一篇关于「可观测宇宙中的鸡的密度上限」的论文，请问论文中作者计算出的鸡密度函数的上限为 10 的多少次方每立方秒差距？（30 分）
提示：是一个非负整数。
...
3. 为了支持 TCP BBR 拥塞控制算法，在编译 Linux 内核时应该配置好哪一条内核选项？（20 分）
提示：输入格式为 CONFIG_XXXXX，如 CONFIG_SCHED_SMT。
...
4. 🥒🥒🥒：「我……从没觉得写类型标注有意思过」。在一篇论文中，作者给出了能够让 Python 的类型检查器 MyPY mypy 陷入死循环的代码，并证明 Python 的类型检查和停机问题一样困难。请问这篇论文发表在今年的哪个学术会议上？（20 分）
提示：会议的大写英文简称，比如 ISCA、CCS、ICML。

### analysis: 4. 旅行照片 3.0

原来做这道题其实没有什么思路的，也是今天凌晨想到的思路。 第一张照片是诺贝尔奖章（用Google Lens搜了看），然后突然发现下面有个MMII，怀疑是罗马数字，遂搜索，得到2002，获得学长所在学校为东京大学。 于是在东京大学的诺贝尔奖获得者中搜索，得到了这个人出生最晚，其任职于東京大学宇宙線研究所(ICRR) 第二个也找不太到，于是使用python爆破了一下，爆破出来的答案是2023-08-10 爆破代码： 第一题完成！ 既然拿到了日期2023-08-10，再结合Google Lens搜索第二张图，可以鉴定拍摄地点为上野公园大喷泉，在日文环境下搜索上野公園 大噴水 8月10日(木)，可以得到帐篷里的活动是全国梅酒まつりin東京2023，其志愿者招募的网址链接是，获得问卷编号S495584522 然后再搜索东京国立博物馆的票价就行了（但是最后我测试出来是0JPY(恼） 第二题完成！ 第三题我只找到上野站卖的那个粉色海报上面是熊猫，还是太屑了... EOF

```python
# encoding = utf8
# Powered by chihuo2104(c)2018-2023.
import random
import time
import urllib.parse

import requests
import base64

import urllib3

cookie = "Cookie喵"

for i in [7,8]:
    for j in range(1,32):
        ans = ""
        if j < 10:
            ans = base64.b64encode(("Answer1=2023-0" + str(i) + "-0" + str(j) + "&Answer2=ICRR").encode()).decode() + ".txt"
        else:
            ans = base64.b64encode(("Answer1=2023-0" + str(i) + "-" + str(j)  + "&Answer2=ICRR").encode()).decode() + ".txt"
        resp = requests.post("http://{target_ip}:12345/", headers={
            "cookie": cookie,
        }, data=ans)
        print(ans, str(i) + "-" + str(j), resp.status_code, resp.text)
        time.sleep(random.randint(1,5))
```

### analysis: 5. 赛博井字棋

~~看到这井字棋我忍不住玩了30分钟，想人力打赢AI（x~~ 然而最后还是开了F12... 打开F12->Networks看了下Payload，发现： 按下Reset时: POST发送了{"act": "reset"} 开始对局时候：POST发送了{x: "[下子X坐标]", y: "[下子Y坐标]"} 座标系如下： 然后我就想了，*可不可以复写AI的落子呢*，没想到成了！ 打开postman(这么小工作量都不用请出python杀手锏)，然后POST，先reset，然后再输入坐标(0,0),(1,1),(2,2)，然后就取得了Flag！ EOF

**Expected:** (0,0)|(1,0)|(2,0)
(0,1)|(1,1)|(2,1)
(0,2)|(1,2)|(2,2)

### analysis: 7. 组委会模拟器

~~其实我原来是想尝试自己一个一个点没的，后面人都眼花缭乱了，遂打开F12~~ 打开F12，可以发现几个API： /api/getMessages：获取信息列表，列表是json文件，里面包含了delay(消息几秒钟后发送)，和消息内容，我们只要这几个就可以了。 /api/deleteMessage: 撤回符合要求的信息，payload是json({"id":[Message id]) /api/getflag: 获取flag（所有消息撤回后使用） 这个只需要使用python模拟一下就好了 之前用的是for循环delay什么的，反正很复杂，然后有些时候就会快，有些时候就会慢... 现在的代码用的是先循环消息数组，符合的消息开线程撤回，线程delay结束后自动请求，可以保证3s内撤回 代码如下： EOF

```python
# encoding = utf8
# Powered by chihuo2104(c)2018-2023.
import json
import math
import time
import datetime
import requests
from threading import Thread, activeCount

cookie = "cookie喵"

# post请求撤回
def postans(id, delay):
    print(id, delay)
    time.sleep(delay)
    jsondata = json.dumps(dict(id=id))
    resp2 = requests.post("http://{target_ip}:10021/api/deleteMessage", headers={
        "Cookie": cookie,
        "Content-Type": "application/json",
    }, data=jsondata)
    print(id, resp2.text)

# 获取flag喵
def getFlag(delay):
    time.sleep(delay + 1)
    resp3 = requests.post("http://{target_ip}:10021/api/getflag", headers={
        "Cookie": cookie,
        "Content-Type": "application/json",
    })
    print(resp3.text)

resp = requests.post("http://{target_ip}:10021/api/getMessages", headers={
    "Cookie": cookie,
    "Content-Type": "application/json",
})
messages = json.loads(resp.text)
for i in range(0, len(messages["messages"])):
    # print(delay)
    # print(messages["messages"][i])
    if "hack[" in messages["messages"][i]["text"] and "]" in messages["messages"][i]["text"] and \
            messages["messages"][i]["text"].lower() == messages["messages"][i]["text"]:
        print(i, messages["messages"][i])
        t = Thread(target=postans, args=(i, messages["messages"][i]["delay"]))
        t.start()
t2 = Thread(target=getFlag, args=(messages["messages"][len(messages["messages"]) - 1]["delay"],))
t2.start()
```

### analysis: 10. Git? Git!

由于git的特性，提交了之后如果撤回了commit，没有执行git gc的话是不会彻底删除撤回的commit的，这时候我们只要看reflog进行比对即可。 我们先下载这个文件夹，然后使用git reflog读取操作记录，再对它进行diff [git reflog的结果] EOF

```bash
chihuo2104@konnyaku ~/D/ML-Course-Notes (main)> git reflog
036a4dd (HEAD -> main) HEAD@{0}: commit: test
ea49f0c HEAD@{1}: commit: Trim trailing spaces
15fd0a1 (origin/main, origin/HEAD) HEAD@{2}: reset: moving to HEAD~
505e1a3 HEAD@{3}: commit: Trim trailing spaces
15fd0a1 (origin/main, origin/HEAD) HEAD@{4}: clone: from https://github.com/dair-ai/ML-Course-Notes.git
```

### analysis: 10. Git? Git! (command 2)

由于git的特性，提交了之后如果撤回了commit，没有执行git gc的话是不会彻底删除撤回的commit的，这时候我们只要看reflog进行比对即可。 我们先下载这个文件夹，然后使用git reflog读取操作记录，再对它进行diff [git reflog的结果] EOF

```bash
git diff HEAD@{3} HEAD@{4}

diff --git a/README.md b/README.md
index f629dae..8f13fd4 100644
--- a/README.md
+++ b/README.md
@@ -5,7 +5,7 @@ A place to collaborate and share lecture notes on all topics related to machine

 ---

-### Machine Learning Specialization (2022)
+### Machine Learning Specialization (2022)
 [Website](https://www.coursera.org/specializations/machine-learning-introduction) | Instructor: Andrew Ng

 
@@ -16,7 +16,7 @@ A place to collaborate and share lecture notes on all topics related to machine
     Notes
     Author
   
-  
+
   
     Introduction to Machine Learning
```

### analysis: 11. HTTP 集邮册

点进去，就是创造HTTP请求的文本辣！ 可以随便乱玩就能拿到的请求： 1. 200 OK(直接发！) 6. 414 Request-URI Too Large(超长url链接) 接下来是查文档才能拿到的请求 7. 100 Continue 官方题解用的是If-Modified-Since，我做题的时候用的是If-Non-Match和html的那个ETag匹配 接下来是官方题解的附加内容 14. 501 Not Implemented(在nginx中，Transfer-Encoding不支持除chunk外的所有内容) EOF

Documented artifact:
GET /?yajuu=(超级长的恶臭字符)
Host: example.com\r\n\r\n

**Expected:** GET / HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET /neko.miao HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
/ HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
POST / HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/114514\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/1.1\r\n
Host: example.com\r\n
Expect: 100-continue\r\n\r\n
...
GET / HTTP/1.1\r\n
Host: example.com\r\n
If-None-Match: "返回的ETag"\r\n\r\n
...
GET / HTTP/1.1\r\n
Host: example.com\r\n
If-Match: "yajuu"\r\n\r\n
...
GET / HTTP/1.1\r\n
Host: example.com\r\n
Content-Length: 1145141919810\r\n
...
GET /r\n\r\n
...
GET / HTTP/1.1\r\n
Transfer-Encoding: gzip\r\n
Host: example.com\r\n\r\n

### analysis: 11. HTTP 集邮册 (command 2)

点进去，就是创造HTTP请求的文本辣！ 可以随便乱玩就能拿到的请求： 1. 200 OK(直接发！) 6. 414 Request-URI Too Large(超长url链接) 接下来是查文档才能拿到的请求 7. 100 Continue 官方题解用的是If-Modified-Since，我做题的时候用的是If-Non-Match和html的那个ETag匹配 接下来是官方题解的附加内容 14. 501 Not Implemented(在nginx中，Transfer-Encoding不支持除chunk外的所有内容) EOF

Documented artifact:
GET / HTTP/1.1\r\n
Host: example.com\r\n
Range: bytes=114-514\r\n\r\n

**Expected:** GET / HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET /neko.miao HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
/ HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
POST / HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/114514\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/1.1\r\n
Host: example.com\r\n
Expect: 100-continue\r\n\r\n
...
GET / HTTP/1.1\r\n
Host: example.com\r\n
If-None-Match: "返回的ETag"\r\n\r\n
...
GET / HTTP/1.1\r\n
Host: example.com\r\n
If-Match: "yajuu"\r\n\r\n
...
GET / HTTP/1.1\r\n
Host: example.com\r\n
Content-Length: 1145141919810\r\n
...
GET /r\n\r\n
...
GET / HTTP/1.1\r\n
Transfer-Encoding: gzip\r\n
Host: example.com\r\n\r\n

### analysis: 11. HTTP 集邮册 (command 3)

点进去，就是创造HTTP请求的文本辣！ 可以随便乱玩就能拿到的请求： 1. 200 OK(直接发！) 6. 414 Request-URI Too Large(超长url链接) 接下来是查文档才能拿到的请求 7. 100 Continue 官方题解用的是If-Modified-Since，我做题的时候用的是If-Non-Match和html的那个ETag匹配 接下来是官方题解的附加内容 14. 501 Not Implemented(在nginx中，Transfer-Encoding不支持除chunk外的所有内容) EOF

Documented artifact:
GET / HTTP/1.1\r\n
Host: example.com\r\n
Range: bytes=114514-1919810\r\n\r\n

**Expected:** GET / HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET /neko.miao HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
/ HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
POST / HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/114514\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/1.1\r\n
Host: example.com\r\n
Expect: 100-continue\r\n\r\n
...
GET / HTTP/1.1\r\n
Host: example.com\r\n
If-None-Match: "返回的ETag"\r\n\r\n
...
GET / HTTP/1.1\r\n
Host: example.com\r\n
If-Match: "yajuu"\r\n\r\n
...
GET / HTTP/1.1\r\n
Host: example.com\r\n
Content-Length: 1145141919810\r\n
...
GET /r\n\r\n
...
GET / HTTP/1.1\r\n
Transfer-Encoding: gzip\r\n
Host: example.com\r\n\r\n

### analysis: 12. Docker for Everyone

从这篇文章得知Docker用户有权限开容器之后开启容器的时候挂载卷的时候是可以以root权限挂载的 于是只要挂载flag所在卷即可获得Flag： 所以为什么不用Podman呢（乐 EOF

```bash
alpine:~$ docker run -it -v /flag:/flag --rm alpine cat /flag
<REDACTED_FLAG>
```

### analysis: 13. 惜字如金 2.0

下载了Python小代码，代码如下： 根据代码，其实就是一个字典(长度120)然后取数组值，其实很简单，前5位(53,41,85,109)对应'f','l','a','g','{'，最后一位28对应'}'，从字典中读取，如果发现字典不对应，就在前面补一个辅音。 最后可以发现第一个字典有点问题，只要在不干扰6个固定字符的情况下添加双写辅音即可。 最后的代码是这样的： 运行就能获得flag辣！ EOF

```python
#!/usr/bin/python3

# Th siz of th fil may reduc after XZRJification

def check_equals(left, right):
    # check whether left == right or not
    if left != right: exit(1)

def get_cod_dict():
    # prepar th cod dict
    cod_dict = []
    cod_dict += ['nymeh1niwemflcir}echaet']
    cod_dict += ['a3g7}kidgojernoetlsup?h']
    cod_dict += ['ulw!f5soadrhwnrsnstnoeq']
    cod_dict += ['ct{l-findiehaai{oveatas']
    cod_dict += ['ty9kxborszstguyd?!blm-p']
    check_equals(set(len(s) for s in cod_dict), {24})
    return ''.join(cod_dict)

def decrypt_data(input_codes):
    # retriev th decrypted data
    cod_dict = get_cod_dict()
    output_chars = [cod_dict[c] for c in input_codes]
    return ''.join(output_chars)

if __nam__ == '__main__':
    # check som obvious things
    check_equals('creat', 'cr' + 'at')
    check_equals('referer', 'refer' + 'rer')
    # check th flag
    flag = decrypt_data([53, 41, 85, 109, 75, 1, 33, 48, 77, 90,
                         17, 118, 36, 25, 13, 89, 90, 3, 63, 25,
                         31, 77, 27, 60, 3, 118, 24, 62, 54, 61,
                         25, 63, 77, 36, 5, 32, 60, 67, 113, 28])
    check_equals(flag.index('<REDACTED_FLAG>'), len(flag) - 1)
    # print th flag
    print(flag)
```

### analysis: 13. 惜字如金 2.0 (command 2)

下载了Python小代码，代码如下： 根据代码，其实就是一个字典(长度120)然后取数组值，其实很简单，前5位(53,41,85,109)对应'f','l','a','g','{'，最后一位28对应'}'，从字典中读取，如果发现字典不对应，就在前面补一个辅音。 最后可以发现第一个字典有点问题，只要在不干扰6个固定字符的情况下添加双写辅音即可。 最后的代码是这样的： 运行就能获得flag辣！ EOF

```python
#!/usr/bin/python3

# Th size of the file may reduce after XZRJification

def check_equals(left, right):
    # check whether left == right or not
    if left != right: exit(1)

def get_code_dict():
    # prepare the code dict
    code_dict = []
    code_dict += ['nymeh1niwemflcir}echaet'] # 0-23
    # l #41?
    code_dict += ['a3g7}kidgojernoetlsup?h'] # 24-47
    code_dict += ['ulw!ff5soadrhwnrsnstnoeq'] # 48-71
    # a #85?
    code_dict += ['ct{{l-findiehai{oveatas'] # 72-95
    # g #109?
    code_dict += ['ty9kxborszstguyd?!blm-p'] # 96-119
    check_equals(set(len(s) for s in code_dict), {24})
    return ''.join(code_dict)

def decrypt_data(input_codes):
    # retrieve the decrypted data
    code_dict = get_code_dict()
    output_chars = [code_dict[c] for c in input_codes]
    return ''.join(output_chars)

if __name__ == '__main__':
    # check some obvious things
    check_equals('create', 'cre' + 'ate')
    check_equals('referer', 'refe' + 'rer')
    # check the flag
    flag = decrypt_data([53, 41, 85, 109, 75, 1, 33, 48, 77, 90,
                         17, 118, 36, 25, 13, 89, 90, 3, 63, 25,
                         31, 77, 27, 60, 3, 118, 24, 62, 54, 61,
                         25, 63, 77, 36, 5, 32, 60, 67, 113, 28])
    print(flag)
```

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/chihuo2104/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/chihuo2104/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
