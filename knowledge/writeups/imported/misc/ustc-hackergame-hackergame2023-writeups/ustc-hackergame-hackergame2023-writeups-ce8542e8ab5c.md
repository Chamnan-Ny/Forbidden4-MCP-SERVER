# sparkcyf

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4AE05BF45E83A620`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/sparkcyf/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/sparkcyf/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

这是本人第四次参加USTC的hackergame了233，有赖今年许多题目正好和运维和~~环境学~~知识相关和~~ChatGPT的横空出世~~，本人的排名总算第一次进了前100。 也欢迎各位来我的博客上查看这篇文章：https://sparktour.me/2023/11/04/ustc-hackergame-2023-writeup/

## Concept

这是本人第四次参加USTC的hackergame了233，有赖今年许多题目正好和运维和~~环境学~~知识相关和~~ChatGPT的横空出世~~，本人的排名总算第一次进了前100。 也欢迎各位来我的博客上查看这篇文章：https://sparktour.me/2023/11/04/ustc-hackergame-2023-writeup/

## Objective

Reproduce the documented solution for sparkcyf and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Hackergame 启动
- 赛博井字棋
- 赛博井字棋 (command 2)
- 组委会模拟器

## Tools

curl, python, file, john, git, docker

## Phases

### analysis: Hackergame 启动

注意到网页有一个similarity=的param，提交similarity=100即可

Documented artifact:
https://cnhktrz3k5nc.hack-challenge.lug.ustc.edu.cn:13202/?similarity=

### analysis: 赛博井字棋

理论上跟正确实现算法的AI下棋，最多只能平局。因此翻阅js，注意到了它发送棋盘的请求是阻塞的： 那猜测直接快速发下三个连起来的棋位置的请求，就能赢了：

```js
async run() {
      if (this.isRunning || this.queue.length === 0) {
        return;
      }
      this.isRunning = true;
      const { func, context, args, resolve, reject } = this.queue.shift();
      try {
        const result = await func.apply(context, args);
        resolve(result);
      } catch (error) {
        reject(error);
      }
  
      this.isRunning = false;
      this.run();
    }
```

### analysis: 赛博井字棋 (command 2)

理论上跟正确实现算法的AI下棋，最多只能平局。因此翻阅js，注意到了它发送棋盘的请求是阻塞的： 那猜测直接快速发下三个连起来的棋位置的请求，就能赢了：

```python
# convert above curl to python requests
url = 'http://{target_ip}:10077'
# create new session
s = requests.Session()
cookies = {'session': '.eJyr...'}
# post with cookie and data {"x":"1","y":"1"}
# 发送的足够快就行
headers = {'Content-Type': 'application/json'}
r = s.post(url, cookies=cookies, headers=headers, data='{"x":"0","y":"1"}')
r = s.post(url, cookies=cookies, headers=headers, data='{"x":"1","y":"1"}')
r = s.post(url, cookies=cookies, headers=headers, data='{"x":"2","y":"1"}')
print(r.text)
# {"board":[[1,-1,0],[0,-1,0],[0,-1,0]],"msg":"<REDACTED_FLAG>"}
```

### analysis: 组委会模拟器

第一次请求就会拿到这1000条消息的列表，然后根据消息发出的delay发撤回的请求就行：

```python
url = 'http://{target_ip}:10021/api/getMessages'
def send_callback(msgid):
    url = "http://{target_ip}:10021/api/deleteMessage"
    headers = {'Content-Type': 'application/json'}
    data = {'id': msgid}
    response = requests.post(url, cookies=cookies, headers=headers, data=json.dumps(data))
    # print resp
    print(response.text)
    
# create new request session
session = requests.Session()
response = session.post(url, cookies=cookies)
# dump to json
resp_json = response.json()

start_time = time.time()
item_id = 0
for item in resp_json['messages']:
    # 计算自上一个条目以来已经过去的时间
    elapsed_time = time.time() - start_time
    # 计算还需要等待多长时间
    delay = item['delay'] - elapsed_time
    if delay > 0:
        time.sleep(delay)
    text = item['text']
    match = re.search(r'hack\[([a-zA-Z]*)\]', text)
    if match:
        print(delay, text)
        # id is the index of the message
        id = item_id
        send_callback(id)
    item_id += 1

# sleep 3 seconds
time.sleep(3)
flag_resp = session.post('http://{target_ip}:10021/api/getflag', cookies=cookies)
print(flag_resp.text)
#{"flag":"<REDACTED_FLAG>","success":true}
```

### analysis: JSON ⊄ YAML 1.2

翻到了I accidentally used YAML.parse instead of JSON.parse and it worked | Hacker News (ycombinator.com)和YAML Ain’t Markup Language (YAML™) Version 1.2，他们提到了： JSON's RFC4627 requires that mappings keys merely “SHOULD” be unique, while YAML insists they “MUST” be. Technically, YAML therefore complies with the JSON spec, choosing to treat duplicates as an error. In practice, since JSON is silent on the semantics of such duplicates, the only portable JSON files are those with unique keys, which are th

**Expected:** {"a": 1,"a": 1}

### analysis: Git? Git!

一个一个找就能看到README.md里有 了

```bash
# git reflog
ea49f0c (HEAD -> main) HEAD@{0}: commit: Trim trailing spaces
15fd0a1 (origin/main, origin/HEAD) HEAD@{1}: reset: moving to HEAD~
505e1a3 HEAD@{2}: commit: Trim trailing spaces
15fd0a1 (origin/main, origin/HEAD) HEAD@{3}: clone: from https://github.com/dair-ai/ML-Course-Notes.git

# git reset --hard 505e1a3
```

### analysis: 没有状态……哈？（非预期）

用CONNECT/TRACE似乎都可以做到（做的时候想起来了“HTTP代理”）

**Expected:** CONNECT / \r\nHost: a.com\r\n\r\n

### analysis: [`206 Partial Content`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/206)

读取一个文件的部分区间

Documented artifact:
GET / HTTP/1.1\r\n
Host: example.com\r\n
Range: bytes=1-2\r\n
Connection: close\r\n\r\n

### analysis: [`304 Not Modified`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/304)

自某个etag后没有修改过

Documented artifact:
GET / HTTP/1.1\r\n
Host: example.com\r\n
If-None-Match: "64dbafc8-267"\r\n
Connection: close\r\n\r\n

### analysis: [`400 Bad Request`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/400)

HTTP换成乱七八糟的东西就行

**Expected:** GET / FOO/1.1\r\n
Host: example.com\r\n
Connection: close\r\n\r\n

### analysis: [`405 Method Not Allowed`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/405)

在不支持POST的地方POST

**Expected:** POST / HTTP/1.1\r\n
Host: example.com\r\n
Connection: close\r\n\r\n

### recon: [`412 Precondition Failed`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/412)

和304类似，但时间取一个很久以前（文件创建之前）的时间

**Expected:** GET /index.html HTTP/1.1\r\n
Host: example.com\r\n
If-Unmodified-Since: Sun, 15 Apr 2018 20:00:00 GMT\r\n\r\n

## Failed Approaches / Negative Results

- 和304类似，但时间取一个很久以前（文件创建之前）的时间

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/sparkcyf/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/sparkcyf/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
