# CTF | 2023 USTC Hackergame WriteUp

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8A4BEA2696AAA0A7`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/MiaoTony/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/MiaoTony/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

本 Writeup 的更新、更详细版本发布于 MiaoTony 的博客，之后若有修正请以博客内容为准，仓库内的版本应该不再维护了。 欢迎来 喵喵的博客 转转喵~

## Concept

本 Writeup 的更新、更详细版本发布于 MiaoTony 的博客，之后若有修正请以博客内容为准，仓库内的版本应该不再维护了。 欢迎来 喵喵的博客 转转喵~

## Objective

Reproduce the documented solution for CTF | 2023 USTC Hackergame WriteUp and recover the flag.

## Prerequisites

- Install: pip install PyYAML==6.0.1 ruamel.yaml==0.17.40 ruamel.yaml.clib==0.2.8; apt-get install asciinema

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 组委会模拟器
- JSON ⊄ YAML 1.1
- JSON ⊄ YAML 1.2
- 12 种状态码

## Tools

python, file, git, docker

## Phases

### analysis: 组委会模拟器

看起来会先 POST http://{target_ip}:10021/api/getMessages 这个接口然后拿到消息以及对应的延迟 删除消息的话 最后调用 POST http://{target_ip}:10021/api/getflag 来拿 flag 写个脚本一把梭

```python
import requests
import re
import time

cookies = {
    'session': 'ey...'
}

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/118.0',
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'zh-CN,zh;q=0.8,zh-TW;q=0.7,zh-HK;q=0.5,en-US;q=0.3,en;q=0.2',
    # 'Accept-Encoding': 'gzip, deflate',
    'Origin': 'http://{target_ip}:10021',
    'DNT': '1',
    'Connection': 'keep-alive',
    'Referer': 'http://{target_ip}:10021/',
    'X-Forwarded-For': '{target_ip}',
    'Pragma': 'no-cache',
    'Cache-Control': 'no-cache'
}

def deleteMsg(id: int):
    json_data = {
        'id': id,
    }
    response = requests.post(
        'http://{target_ip}:10021/api/deleteMessage',
        cookies=cookies,
        headers=headers,
        json=json_data,
        verify=False,
    )
    print(response.text)

response = requests.post(
    'http://{target_ip}:10021/api/getMessages', cookies=cookies, headers=headers)
msgs = response.json()['messages']

flag = re.compile(r"hack\[[a-z]+\]", re.M)

time_begin = time.time()

for k, msg in enumerate(msgs):
    text = msg['text']
    delay = msg['delay']
    if flag.findall(text):
        print(k, delay, text)
        time_gone = time.time() - time_begin
        time_delay = delay - time_gone
        if time_delay >= 0:
            time.sleep(time_delay)
        deleteMsg(k)

response = requests.post(
    'http://{target_ip}:10021/api/getflag', cookies=cookies, headers=headers)

print(response.text)
```

**Expected:** POST /api/deleteMessage HTTP/1.1
Host: {target_ip}:10021
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/118.0
Content-Type: application/json
Content-Length: 10
Origin: http://{target_ip}:10021
Referer: http://{target_ip}:10021/
Cookie: ...

{"id":345}

### analysis: JSON ⊄ YAML 1.1

What valid JSON files are not valid YAML 1.1 files? 或者 YAML 当成是字符串了

**Expected:** 12345e999
...
{"a": 1e2}

### analysis: JSON ⊄ YAML 1.2

还是上面那个链接里有一句 YAML 1.2 is (with one minor caveat regarding duplicate keys) a superset of JSON, so any valid JSON file is also a valid YAML file. 也就是 JSON's RFC4627 requires that mappings keys merely “SHOULD” be unique, while YAML insists they “MUST” be. Technically, YAML therefore complies with the JSON spec, choosing to treat duplicates as an error. In practice, since JSON is silent on the semantics of such duplicates, the only portable JSON files are those with unique keys, which are therefore

```bash
pip install PyYAML==6.0.1 ruamel.yaml==0.17.40 ruamel.yaml.clib==0.2.8
```

**Expected:** {"a":123451243, "a":"afgafds"}
...
# ...
  File "D:\Programs\Anaconda\lib\site-packages\ruamel\yaml\constructor.py", line 276, in check_mapping_key
    raise DuplicateKeyError(*args)
ruamel.yaml.constructor.DuplicateKeyError: while constructing a mapping
  in "", line 1, column 1:
    {"a":123451243, "a":"afgafds"}
    ^ (line: 1)
found duplicate key "a" with value "afgafds" (original value: "123451243")
  in "", line 1, column 17:
    {"a":123451243, "a":"afgafds"}
                    ^ (line: 1)

### analysis: 12 种状态码

继续试试其他的请求 分段请求 Range -> 206 Partial Content HTTP/2 -> 505 HTTP Version Not Supported 超过范围的 Range -> 416 Requested Range Not Satisfiable 501 Not Implemented 304 Not Modified 或者用 If-None-Match: "64dbafc8-1f1" 类似这样也行 构造一个 Content-Length 大于 nginx 设定的最大值的 -> 413 Request Entity Too Large Expect Large message body -> 100 但是这里如果用 PUT 会405，于是还是改用 GET 了，发现其实也是会校验 Expect 字段的 The server checks the headers and generates the response. The server sends 100 (Continue), which instructs the client to send the mes

Documented artifact:
GET / HTTP/1.1\r\n
Host: example.com\r\n
Range: bytes=0-4\r\n\r\n

### analysis: 12 种状态码 (command 2)

继续试试其他的请求 分段请求 Range -> 206 Partial Content HTTP/2 -> 505 HTTP Version Not Supported 超过范围的 Range -> 416 Requested Range Not Satisfiable 501 Not Implemented 304 Not Modified 或者用 If-None-Match: "64dbafc8-1f1" 类似这样也行 构造一个 Content-Length 大于 nginx 设定的最大值的 -> 413 Request Entity Too Large Expect Large message body -> 100 但是这里如果用 PUT 会405，于是还是改用 GET 了，发现其实也是会校验 Expect 字段的 The server checks the headers and generates the response. The server sends 100 (Continue), which instructs the client to send the mes

Documented artifact:
GET / HTTP/1.1\r\n
Host: example.com\r\n
Range: bytes=6599\r\n\r\n

### analysis: 12 种状态码 (command 3)

继续试试其他的请求 分段请求 Range -> 206 Partial Content HTTP/2 -> 505 HTTP Version Not Supported 超过范围的 Range -> 416 Requested Range Not Satisfiable 501 Not Implemented 304 Not Modified 或者用 If-None-Match: "64dbafc8-1f1" 类似这样也行 构造一个 Content-Length 大于 nginx 设定的最大值的 -> 413 Request Entity Too Large Expect Large message body -> 100 但是这里如果用 PUT 会405，于是还是改用 GET 了，发现其实也是会校验 Expect 字段的 The server checks the headers and generates the response. The server sends 100 (Continue), which instructs the client to send the mes

Documented artifact:
GET / HTTP/1.1\r\n
Host: example.com\r\n
Transfer-Encoding: chunked\r\n\r\n

### analysis: 没有状态……哈？

对应的容器为默认配置下的 nginx:1.25.2-bookworm 配置为 gzip 是关闭的，看来不能拿来整活了。 随手试了一下，发送不完整或格式错误的请求，这样就能出了 <REDACTED_FLAG> 看起来是后向兼容的设计？没响应头部的数据只有 body 的了。 查了下，其实就是 HTTP/0.9 的规范了 那确实直接 GET /1\r\n\r\n 就行了，哈哈 See also: MDN: HTTP 的发展

```nginx
user  nginx;
worker_processes  auto;

error_log  /var/log/nginx/error.log notice;
pid        /var/run/nginx.pid;

events {
    worker_connections  1024;
}

http {
    include       /etc/nginx/mime.types;
    default_type  application/octet-stream;

    log_format  main  '$remote_addr - $remote_user [$time_local] "$request" '
                      '$status $body_bytes_sent "$http_referer" '
                      '"$http_user_agent" "$http_x_forwarded_for"';

    access_log  /var/log/nginx/access.log  main;

    sendfile        on;
    #tcp_nopush     on;

    keepalive_timeout  65;

    #gzip  on;

    include /etc/nginx/conf.d/*.conf;
}
```

### analysis: 没有状态……哈？ (command 2)

对应的容器为默认配置下的 nginx:1.25.2-bookworm 配置为 gzip 是关闭的，看来不能拿来整活了。 随手试了一下，发送不完整或格式错误的请求，这样就能出了 <REDACTED_FLAG> 看起来是后向兼容的设计？没响应头部的数据只有 body 的了。 查了下，其实就是 HTTP/0.9 的规范了 那确实直接 GET /1\r\n\r\n 就行了，哈哈 See also: MDN: HTTP 的发展

Documented artifact:
GET /HTTP/1.1\r\n
Host: yourserver.com\r\n\r\n

### analysis: Docker for Everyone

经典日机器/提权/容器逃逸的方法了，哈哈

```bash
alpine:~$ docker run -v /flag:/flag alpine:latest cat /flag
<REDACTED_FLAG>
```

### analysis: 题目 3-4 这是什么活动？

3、帐篷中活动招募志愿者时用于的在线问卷的编号（以字母 S 开头后接数字）是多少？ 4、学长购买自己的博物馆门票时，花费了多少日元？ 28th International Conference on Statistical Physics, Statphys28 日本东京都文京区本乡 5 Chome−23−11 らーめん 一信 https://www.google.com/maps/@35.7093013,139.7603584,3a,77.5y,243.16h,95.42t/data=!3m7!1e1!3m5!1sj3OENOF4WAsKrHXENxxK5A!2e0!6shttps:%2F%2Fstreetviewpixels-pa.googleapis.com%2Fv1%2Fthumbnail%3Fpanoid%3Dj3OENOF4WAsKrHXENxxK5A%26cb_client%3Dmaps_sv.tactile.gps%26w%3D203%26h%3D100%26yaw%3D187.5142%26pitch%3D0%26thumbfov%3D100!7i16384!8i81

Documented artifact:
<REDACTED_FLAG>

### analysis: 题目 5-6 后会有期，学长！

5、学长当天晚上需要在哪栋标志性建筑物的附近集合呢？（请用简体中文回答，四个汉字） 6、进站时，你在 JR 上野站中央检票口外看到「ボタン＆カフリンクス」活动正在销售动物周边商品，该活动张贴的粉色背景海报上是什么动物（记作 A，两个汉字）？ 在出站处附近建筑的屋顶广告牌上，每小时都会顽皮出现的那只 3D 动物是什么品种？（记作 B，三个汉字）？（格式：A-B） 当晚是有个 Banqiet 宴会 https://statphys28.org/program/0810.html gallery https://statphys28.org/photogallery.html#06 STATPHYS28 Banquet on “Yakatabune” Boat 船上宴会，真有意思 集合点在 Yasuda Auditorium，~~安田礼堂~~ 安田讲堂 翻译错了搞了半天不对然后怀疑人生了，草* 第6问 搜索 JR 上野 ボタン＆カフリンクス https://plaza.rakuten.co.jp/ayumilife/diary/202308110000/ 熊猫 ~~开往马里奥世界的电车 是说

Documented artifact:
<REDACTED_FLAG>

### analysis: 惜字如金 2.0

甚至比去年的还简单，根据 flag 对应的位置，人工推理一下就行了 恢复后的一种可能代码： <REDACTED_FLAG> 感觉特地选了那些影响不大的位了（

```python
#!/usr/bin/python3

# The size of the file may reduce after XZRJification

def check_equals(left, right):
    # check whether left == right or not
    if left != right: exit(1)

def get_code_dict():
    # prepare the code dict
    code_dict = []
    code_dict += ['nymeh1niwemflcir}echaete']
    code_dict += ['a3g7}kidgojernoetllsup?h']
    code_dict += ['ulw!ff5soadrhwnrsnstnoeq']
    code_dict += ['ctt{l-findiehaai{oveatas']
    code_dict += ['ty9kxborszstgguyd?!blm-p']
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
    check_equals('referrer', 'refer' + 'rer')
    # check the flag
    flag = decrypt_data([53, 41, 85, 109, 75, 1, 33, 48, 77, 90,
                         17, 118, 36, 25, 13, 89, 90, 3, 63, 25,
                         31, 77, 27, 60, 3, 118, 24, 62, 54, 61,
                         25, 63, 77, 36, 5, 32, 60, 67, 113, 28])
    check_equals(flag.index('<REDACTED_FLAG>'), len(flag) - 1)
    # print the flag
    print(flag)
```

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/MiaoTony/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/MiaoTony/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
