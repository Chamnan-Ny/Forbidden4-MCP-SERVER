# Hackergame 2023 Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C8CBA803BB6AE766`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/Ciel/writeup.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/Ciel/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

转眼间 Hackergame 走到了它的第 10 个年头，这 10 年我打了 8 年，在 JLU 协办了 5 年，给我和朋友们留下了无数的快乐记忆，也结识了科大一批又一批的同学们，只是可惜本人的水平还是没什么长进。今年的时间赶在 10 月末，很不巧碰上了一个充满 ddl 的月份，勉强还是抓住比赛的尾巴，最后快速 rush 了一波。今年的题目感觉很有意思，有不少谜题都设计得非常新鲜巧妙。

## Concept

转眼间 Hackergame 走到了它的第 10 个年头，这 10 年我打了 8 年，在 JLU 协办了 5 年，给我和朋友们留下了无数的快乐记忆，也结识了科大一批又一批的同学们，只是可惜本人的水平还是没什么长进。今年的时间赶在 10 月末，很不巧碰上了一个充满 ddl 的月份，勉强还是抓住比赛的尾巴，最后快速 rush 了一波。今年的题目感觉很有意思，有不少谜题都设计得非常新鲜巧妙。

## Objective

Reproduce the documented solution for Hackergame 2023 Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 组委会模拟器
- Git? Git!
- HTTP 集邮册
- Docker for Everyone

## Tools

python, john, git, docker, pngcheck

## Phases

### analysis: 组委会模拟器

FLXG: <REDACTED_FLAG> Web 编程很好玩 按照 Hackergame 的惯例，这应该是一道机器速算题，只不过这次出成了 web ，这个 UI 实在是太精致了，精致的不像 CTF 。打开 F12 看请求，发现消息内容和延时是一次性下发，然后撤回消息的请求按指定时间发出，不太想在那个 JS 里搅合，就直接上 Python requests 了。一开始延时没控制好，提前发请求被后台检测到一堆时空穿越。。

```python
import re
import time
import requests

s = requests.Session()
s.cookies.set('session', '')

r = s.post('http://{target_ip}:10021/api/getMessages')
messages = r.json()['messages']
t0 = time.time()

for i in range(1000):
    message = messages[i]
    if re.search(r'hack\[[a-z]+\]', message['text']) is None:
        continue
    while t0+message['delay'] > time.time():
        continue
    r = s.post('http://{target_ip}:10021/api/deleteMessage', json={'id': i})
    print(f'{i}: {r.json()}')

r = s.post('http://{target_ip}:10021/api/getflag')
print(r.json())
```

### analysis: Git? Git!

FLXG: <REDACTED_FLAG> Git 中总是有后悔药 我们知道，Git 中的改变一经提交，绝大多数操作都是可逆可撤销的，甚至可以撤销撤销。根据题意的「撤销了这次提交」，暂时不清楚是使用了 git revert （创建新提交改回去，两次修改均会保留在历史中）还是 git reset --hard HEAD^ （回退到上一个提交的状态，废弃无主的提交可能被清理掉）。于是先看一下 git log ，看提交信息不像是使用 revert ，于是查看 git reflog 找到如下记录： 直接 git reset --hard 505e1a3 再次 reset 回到上次 reset 前的状态即可找到 flag 。

Documented artifact:
ea49f0c (HEAD -> main) HEAD@{0}: commit: Trim trailing spaces
15fd0a1 (origin/main, origin/HEAD) HEAD@{1}: reset: moving to HEAD~
505e1a3 HEAD@{2}: commit: Trim trailing spaces
15fd0a1 (origin/main, origin/HEAD) HEAD@{3}: clone.......

### analysis: HTTP 集邮册

FLXG: <REDACTED_FLAG> 攒状态码很好玩吧 FLXG: <REDACTED_FLAG> NGINX 的向后兼容很赞吧 FLXG: <REDACTED_FLAG> 我想，等积累了这么多状态码，也就过了一辈子 下面列出 12 个状态码需要加的请求头和修改的请求行

Documented artifact:
100 Continue
Expect: 100-continue\r\n
要求服务器通过 100 响应通知我继续发送

200 OK
啥也不用改

206 Partial Content
Range: bytes=2-\r\n
请求资源的部分内容

304 Not Modified
If-Modified-Since: Tue, 15 Aug 2023 17:03:04 GMT\r\n
提供“本地缓存”的修改时间，一致时不再发送

400 Bad Request
GET / HTTP/1.1\r\n\r\n
吃掉 Host 头或者随便乱改改，让后端无法解释即可

404 Not Found
GET /aaa HTTP/1.1\r\n
随便请求一下别的 URL

405 Method Not Allowed
POST / HTTP/1.1\r\n
尝试使用别的请求方法如 POST PUT

412 Precondition Failed
If-Match: \r\n
使用一些 If-* 头部设置无法满足的条件

413 Payload Too Large
Content-Length: 1145141919810\r\n
不用实际写很多，加个头声称请求体很大即可

414 URI Too Long
GET /aaaaaaa......
这个确实要写出很长。。

416 Range Not Satisfiable
Range: bytes=114514-\r\n
要求根本不存在的字节段即可

505 HTTP Version Not Supported
GET / HTTP/3\r\n
难得的 5xx 错误

此外，还有一个没有返回状态码的，发送
GET /\r\n
即可，此为 HTTP/1.0 的简单请求，返回时没有响应头

### analysis: Docker for Everyone

FLXG: <REDACTED_FLAG> 请使用 Rootless 容器！ 进去看了看发现 flag 放在 400 权限的 /dev/shm/flag 里，于是找了找在 Docker 里使用共享内存的文章，使用 启动容器，挂载了共享内存，容器内 root 权限即可直接读取。

```bash
docker run --rm -it -v /dev/shm:/dev/shm alpine
```

### analysis: 小型大语言模型星球

FLXG: <REDACTED_FLAG> 我觉得你真的很聪明 FLXG: <REDACTED_FLAG> 你被接受继续进行游戏 一开始还以为是 ChatGPT 那种对话式，所以我直接问他 am i smart? ，结果他上来就开始接着写什么 little girl ，给我写青春恋爱轻小说，给我都整蒙了。随便打了点啥，发现它训练出来的语言风格确实这样，我也只好入乡随俗，给他先写一段："Am I smart?" the boy asked ，回复如下： 第二问要难弄一些，因为输入长度有限制了，我一开始以为是单词，看了代码才发现是字符，感觉根本无法正常说出一个有意义的词组。在下载的模型里搜索了一下 accepted 发现有个数值还不低的样子，而且乱打字这个模型也会写小说，不如随便暴力 fuzz 点试试，说不定就吐了，于是把环境装上（我们 System 人电脑上都没有 PyTorch 的），写个暴力： 爆破的结果是 jtaTiGm 对应回复： 后两问感觉需要研究模型结构，搞手术刀式的微

Documented artifact:
.

"Yes, you are smart," the girl said.

The boy smiled and said, "Let's go on the slide together
👏👏👏 flag1: <REDACTED_FLAG> 👏👏👏

### analysis: 小型大语言模型星球 (command 2)

FLXG: <REDACTED_FLAG> 我觉得你真的很聪明 FLXG: <REDACTED_FLAG> 你被接受继续进行游戏 一开始还以为是 ChatGPT 那种对话式，所以我直接问他 am i smart? ，结果他上来就开始接着写什么 little girl ，给我写青春恋爱轻小说，给我都整蒙了。随便打了点啥，发现它训练出来的语言风格确实这样，我也只好入乡随俗，给他先写一段："Am I smart?" the boy asked ，回复如下： 第二问要难弄一些，因为输入长度有限制了，我一开始以为是单词，看了代码才发现是字符，感觉根本无法正常说出一个有意义的词组。在下载的模型里搜索了一下 accepted 发现有个数值还不低的样子，而且乱打字这个模型也会写小说，不如随便暴力 fuzz 点试试，说不定就吐了，于是把环境装上（我们 System 人电脑上都没有 PyTorch 的），写个暴力： 爆破的结果是 jtaTiGm 对应回复： 后两问感觉需要研究模型结构，搞手术刀式的微

```python
while True:
    s = ''.join(random.choices(
        string.ascii_letters + string.digits + ' ?,!.',
        k=7
    ))
    r = predict(s)
    if 'accepted' in r or 'hackergame' in r:
        print(s)
        print(r)
        exit(233)
```

### analysis: 小型大语言模型星球 (command 3)

FLXG: <REDACTED_FLAG> 我觉得你真的很聪明 FLXG: <REDACTED_FLAG> 你被接受继续进行游戏 一开始还以为是 ChatGPT 那种对话式，所以我直接问他 am i smart? ，结果他上来就开始接着写什么 little girl ，给我写青春恋爱轻小说，给我都整蒙了。随便打了点啥，发现它训练出来的语言风格确实这样，我也只好入乡随俗，给他先写一段："Am I smart?" the boy asked ，回复如下： 第二问要难弄一些，因为输入长度有限制了，我一开始以为是单词，看了代码才发现是字符，感觉根本无法正常说出一个有意义的词组。在下载的模型里搜索了一下 accepted 发现有个数值还不低的样子，而且乱打字这个模型也会写小说，不如随便暴力 fuzz 点试试，说不定就吐了，于是把环境装上（我们 System 人电脑上都没有 PyTorch 的），写个暴力： 爆破的结果是 jtaTiGm 对应回复： 后两问感觉需要研究模型结构，搞手术刀式的微

Documented artifact:
oo accepted the invitation and they entered the circus. They saw clowns, elephants, lions, and more. They were amazed by the tricks and the
🎉🎉🎉 flag2: <REDACTED_FLAG> 🎉🎉🎉

### analysis: 流式星球

FLXG: <REDACTED_FLAG> 春日影视频即使没有元信息也很好复原 ~~*为什么？为什么要演奏春日影？？*~~ 大概就是把每帧以行扫描顺序把每个像素的 RGB 值一字排开……关键问题是要猜测出视频的宽度。写了个简单的脚本，换了一种方式表达，发现下面这一串在文件的开头周期性出现： 虽然每周期后面有所不同，这个规律也很快消失，但是每个周期都恰好是 427 像素。写个简单的 Python 脚本还原每一帧（我们 System 人电脑上都没有 OpenCV 的）： 其中图像的高度，只会影响切割帧时是否准确，不影响内容的可读性，试一下就知道一帧是多少行了。 这段视频的字幕是「为什么？」「为什么要 <REDACTED_FLAG>」。

```python
buffer = np.fromfile(open('video.bin', 'rb'), dtype=np.uint8)
W=427
H=759
N=139
buffer.resize(3*H*W*N)
buffer = buffer.reshape((N, H, W, 3))

for frame in buffer:
    image = Image.fromarray(frame)
    image.save(f'a/{n}.png')
```

**Expected:** 06080ax8 07090bx40 06080ax24 07090bx39 07090ax1 070a09x24 080b0ax8 070a09x15 07090ax1 07090bx8...

### analysis: 异星歧途

FLXG: <REDACTED_FLAG> 小心爆炸 按照 Hackergame 的惯例，这应该是一道游戏题。去 AUR 下好了游戏运行起来，感觉机制不是很好摸透……先随便点点吧……诶这个会动、诶这个会亮……诶这个怎么越来越红..BOOOOOM!%^$#%@&^@#&!!! 吓死孩子了 重新加载地图，好好观察了一下，好像是四个部分，每个部分控制下面冲击反应堆的一个组件，猜测是都导通下面就可以运行了。这样一来的话，四个部分可以分别爆破。右侧的电缆网络最好做，跟着一些模糊的感觉走很快试出来了，中间的这几个不太好做，尤其是第三组还带爆炸的，花了一些时间隔离危险的选项，半观察半爆破，算是把机器都开起来了，原来那个会爆炸的如果有 Cyrofluid 就不会爆炸了。

Documented artifact:
10100101
11000100
10001100
01110111

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/Ciel/writeup.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/Ciel/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
