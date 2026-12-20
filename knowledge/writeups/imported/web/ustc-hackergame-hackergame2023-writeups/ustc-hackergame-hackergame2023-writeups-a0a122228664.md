# Hackergame 2023 Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9E55C0E747325515`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/Testla/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/Testla/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

随便录一段提交，可以看到相似度在 URL 里，改成 100 再访问就能通过。 网页需要授予麦克风权限才能录制，确实有隐私顾虑，另外不知道电脑没麦克风的选手能不能录。

## Concept

随便录一段提交，可以看到相似度在 URL 里，改成 100 再访问就能通过。 网页需要授予麦克风权限才能录制，确实有隐私顾虑，另外不知道电脑没麦克风的选手能不能录。

## Objective

Reproduce the documented solution for Hackergame 2023 Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 组委会模拟器
- JSON ⊂ YAML?
- Git? Git!
- Git? Git! (command 2)

## Tools

curl, netcat, python, file, wireshark, tcpdump, hashcat, ghidra, git, docker, audacity, z3

## Phases

### analysis: 组委会模拟器

开着开发者工具访问，可以看到网页请求了 /api/getMessages 获取消息列表，撤回时请求 /api/deleteMessage，最后会请求 /api/getflag。 仿照赛博井字棋，查文档写点代码，在控制台执行就行。

```javascript
// https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch

async function block() {
    const response = await fetch(
        "http://{target_ip}:10021/api/getMessages",
        {
            "method": "POST",
            "headers": {
                "Accept": "application/json, text/plain, */*",
            },
        }
    );
    const data = await response.json();
    data['messages'].forEach((element, index) => {
        if (!(/hack\[[a-z]*\]/.test(element['text']))) {
            return;
        }
        setTimeout(() => {
            fetch(
                'http://{target_ip}:10021/api/deleteMessage',
                {
                    "method": "POST",
                    "headers": {
                        "Content-Type": "application/json",
                        "Accept": "application/json, text/plain, */*",
                    },
                    "body": JSON.stringify({"id": index}),
                }
            )
        }, element['delay'] * 1000)
    });
    console.log(data);
}
block();

async function get() {
    const response = await fetch(
        "http://{target_ip}:10021/api/getflag",
        {
            "method": "POST",
            "headers": {
                "Accept": "application/json, text/plain, */*",
            },
        }
    );
    console.log(await response.json());
}
get();
```

### analysis: JSON ⊂ YAML?

一顿搜索，可以找到这个 问题 。回答内容直接就是 YAML 1.2 不兼容 JSON 的地方，映射的键值不允许重复。 再点开引用的 Wikipedia 链接，里面的脚注就是 YAML 1.1 不兼容的地方，其中一个是 UTF-32 字符的转义不兼容。

Documented artifact:
Input your JSON: "\ud83f\udfff"
As JSON: '\U0001ffff'
As YAML 1.1: '\ud83f\udfff'

**Expected:** {"a":1,"a":2}

### analysis: Git? Git!

看完题目，翻出遍历所有本地对象的命令，不管是 blob、tree 还是 commit，全 cat 出来 grep 了。 赛后看了下，还在 reflog 里。 实际上 reflog 也是可以故意 手动删除 的，但即使引用计数降到了 0，gc 时只要还没过期就不会删掉。有兴趣的读者可以跟着 做一遍实验，看看要故意删掉一个 object 有多难。

```bash
git cat-file --batch-check --batch-all-objects --unordered \
| cut -d ' ' -f 1 | xargs -n 1 git cat-file -p | grep flag
```

### analysis: Git? Git! (command 2)

看完题目，翻出遍历所有本地对象的命令，不管是 blob、tree 还是 commit，全 cat 出来 grep 了。 赛后看了下，还在 reflog 里。 实际上 reflog 也是可以故意 手动删除 的，但即使引用计数降到了 0，gc 时只要还没过期就不会删掉。有兴趣的读者可以跟着 做一遍实验，看看要故意删掉一个 object 有多难。

```bash
git reflog
# (HEAD -> main) HEAD@{0}: commit: Trim trailing spaces
# (origin/main, origin/HEAD) HEAD@{1}: reset: moving to HEAD~
# HEAD@{2}: commit: Trim trailing spaces
git show HEAD@{2} | grep flag
```

### analysis: HTTP 集邮册

挺有教育意义的题目。一开始看到解码方式以为要用特殊字符，实际是对着文档一个个试出来的。 你目前收集到了 12 个状态码：[100, 200, 206, 304, 400, 404, 405, 412, 413, 416, 501, 505] 直接放请求内容和返回，有特别的地方会说明。 400 Bad Request 404 Not Found 405 Not Allowed 505 HTTP Version Not Supported 100 Continue 413 Request Entity Too Large 这里本来想要 417 Expectation Failed，结果没出来。 101 Switching Protocols 也是不行。 206 Partial Content 416 Requested Range Not Satisfiable 412 Precondition Failed 本来想要 304，结果出了这个。 304 Not Modified 501 Not Implemented 原来好像不是想要这个的，但是忘了。 flag2 卡了比较久，搜索引擎和 L

Documented artifact:
GET ../ HTTP/1.1\r\n
Host: example.com\r\n\r\n

### analysis: HTTP 集邮册 (command 2)

挺有教育意义的题目。一开始看到解码方式以为要用特殊字符，实际是对着文档一个个试出来的。 你目前收集到了 12 个状态码：[100, 200, 206, 304, 400, 404, 405, 412, 413, 416, 501, 505] 直接放请求内容和返回，有特别的地方会说明。 400 Bad Request 404 Not Found 405 Not Allowed 505 HTTP Version Not Supported 100 Continue 413 Request Entity Too Large 这里本来想要 417 Expectation Failed，结果没出来。 101 Switching Protocols 也是不行。 206 Partial Content 416 Requested Range Not Satisfiable 412 Precondition Failed 本来想要 304，结果出了这个。 304 Not Modified 501 Not Implemented 原来好像不是想要这个的，但是忘了。 flag2 卡了比较久，搜索引擎和 L

Documented artifact:
GET /asddf HTTP/1.1\r\n
Host: example.com\r\n\r\n

### analysis: HTTP 集邮册 (command 3)

挺有教育意义的题目。一开始看到解码方式以为要用特殊字符，实际是对着文档一个个试出来的。 你目前收集到了 12 个状态码：[100, 200, 206, 304, 400, 404, 405, 412, 413, 416, 501, 505] 直接放请求内容和返回，有特别的地方会说明。 400 Bad Request 404 Not Found 405 Not Allowed 505 HTTP Version Not Supported 100 Continue 413 Request Entity Too Large 这里本来想要 417 Expectation Failed，结果没出来。 101 Switching Protocols 也是不行。 206 Partial Content 416 Requested Range Not Satisfiable 412 Precondition Failed 本来想要 304，结果出了这个。 304 Not Modified 501 Not Implemented 原来好像不是想要这个的，但是忘了。 flag2 卡了比较久，搜索引擎和 L

Documented artifact:
POST / HTTP/1.1\r\n
Host: example.com\r\n\r\n\r\n

### analysis: Docker for Everyone

先看看 /flag 的实际位置，bind mount 到容器里就能读。 看了官方题解，我的浏览器开始冒标签页了。

```bash
ls -l /flag
# lrwxrwxrwx    1 root     root            13 Oct  8 12:10 /flag -> /dev/shm/flag
ls -l /dev/shm/flag
# -r--------    1 root     root           512 Nov  4 19:51 /dev/shm/flag
docker images
# REPOSITORY   TAG       IMAGE ID       CREATED        SIZE
# alpine       latest    187eae39ad94   2 months ago   5.54MB
docker run -it --rm -v /dev/shm/flag:/flag alpine
cat /flag
```

### analysis: 惜字如金 2.0

先手动还原一部分代码，可以看出 code_dict 每个字符串都被删掉了一个字符，最后是从 code_dict 的指定下标取字符拼起来。首尾的 flag{ 和 } 是确定的，先把检查注释掉，看看这几个字符目前的下标。 跟“密文”对照后可以知道对应关系是 50 - 53、40 - 41、81 - 85、104 - 109、71 - 75、27 - 28。 因为 40 - 41 偏移是 1，说明第二个字符串删掉的字符在 40 的 l 的后面（否则偏移应该是 2）。以此类推，可以知道除了第一个以外其他几个被删掉的字符可能在的范围。 这时我先乱填了几个字符到边界，分别是第一个字符串结尾，第二个 l 的后面，等等。先解密一下看看，发现很像 flag，提交就通过了。 实际上“密文”有一些在不确定的区间内，比如 <REDACTED_FLAG> 的规则，答案确实是唯一的。

```python
def find_all(c: str, s: str):
    l = []
    start = 0
    while True:
        pos = s.find(c, start)
        if pos == -1:
            break
        l.append(pos)
        start = pos + 1
    return l

code_dict = get_code_dict()
for c in '<REDACTED_FLAG>':
    print(find_all(c, code_dict))
# [11, 50, 74]
# [12, 40, 47, 72, 111]
# [20, 23, 54, 81, 82, 88, 90]
# [25, 31, 104]
# [71, 84]
# [16, 27]
```

### analysis: 🪐 高频率星球

打开录像，是 JSON 格式，但是有 2021 年 透明的文件 出过的 控制序列。 下载官方的 播放器，编辑 HTML，在本地 python -m http.server 启动服务。可以看到是执行了 less 命令，我们需要从中获取文件内容。 因为前面尝到了甜头，正好播放器也提供了 API，打算继续用 JavaScript。先按 . 快捷键跳到目标位置，然后 player.getCurrentTime() 获取时间，可以知道开始时间是 6.913002，结束的后一帧时间是 62.902046。把这段范围内的时间戳提取出来，先 seek 过去，然后把最下面一行以外的内容保存起来。执行报错，发现有重复内容。 加了个判断，当内容与上一个屏幕相同时跳过，还是不对。失败尝试放在附件 index.html。 又看了看录像，原来有很多时间戳只输出了一点点内容，直接 seek 可能会看到中间状态。但是 . 快捷键对应的 step 不在 API 里。 看到通过人数很多，应该不会很难。还是用回 Python 了。先无脑把对应时间段的输出全部拼起来，然后替换掉其中出现的控制序列字符串（只有 2 种），开头和

```python
import json
import typing

junk: str = json.loads(r'"\r\u001b[K \u001b[KESC\b\b\bESC\u001b[K[\b[\u001b[K6\b6\u001b[K~\b~\r\u001b[K"')

with open('asciinema_restore.rec', 'r') as f:
    # Discard the first line
    f.readline()
    records: typing.List[typing.Tuple[float, str]] = []
    for line in f:
        timestamp, event_code, text = json.loads(line)
        assert(event_code == 'o')
        records.append((timestamp, text))
    start = 38
    assert(records[start][0] == 8.01591)
    end = 1882
    assert(records[end][0] == 62.902046)
    assert(records[38][1] == junk)
    assert(records[40][1] == junk)
    result = []
    first_screen = '\r\n'.join(records[37][1].split('\r\n')[:-1]) + '\r\n'
    result.append(first_screen)
    for i in range(start, end):
        result.append(records[i][1])
    blob = ''.join(result)
    blob = blob.replace(junk, '')
    blob = blob.replace(":\u001b[K", '')
    trailing = '\u001b[7m(END)\u001b[27m\u001b[K'
    assert(blob.endswith(trailing))
    blob = blob[:-len(trailing)]
    print(blob.count('\u001b'))
    print(len(blob))
    with open('out.js', 'wb') as f:
        f.write(blob.encode('utf-8'))
```

### analysis: 🪐 小型大语言模型星球

第一问随便试的，一发通过。 第二问跟 AI 聊了几十个回合，发现 AI 好像没有记忆力，而且补全的内容经常不合逻辑。 看通过人数很多，于是改改 代码 枚举词汇表，看哪个能输出 accepted。没有处理那个特殊字符，还好结果也不含，结果是 atively。

Documented artifact:
Say "you are smart"

and "you are smart".

The little girl was so happy. She had learned something new and she was proud of herself. She had learned
👏👏👏 flag1: <REDACTED_FLAG>

### analysis: 🪐 小型大语言模型星球 (command 2)

第一问随便试的，一发通过。 第二问跟 AI 聊了几十个回合，发现 AI 好像没有记忆力，而且补全的内容经常不合逻辑。 看通过人数很多，于是改改 代码 枚举词汇表，看哪个能输出 accepted。没有处理那个特殊字符，还好结果也不含，结果是 atively。

Documented artifact:
atively

accepted the challenge.

The little girl was so excited. She had never been asked to do something like this before. She was determined to succeed
🎉🎉🎉 flag2: <REDACTED_FLAG>

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/Testla/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/Testla/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
