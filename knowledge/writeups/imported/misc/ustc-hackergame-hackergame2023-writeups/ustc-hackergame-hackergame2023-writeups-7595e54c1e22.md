# yyuueexxiinngg

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B403A8CCEFC36CA9`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/yyuueexxiinngg/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/yyuueexxiinngg/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

本文同时发布在博客 记录Hackergame 2023参与经历 - 星 (hoshi.tech) ，后续如有错漏修复等会更新至博客，欢迎IP+1。 这次HG刚好赶上公共假期，有时间研究，比去年要好多了，但也发现原来HG这么卷。凌晨3,4,5点都有人提交flag，麻了。

## Concept

本文同时发布在博客 记录Hackergame 2023参与经历 - 星 (hoshi.tech) ，后续如有错漏修复等会更新至博客，欢迎IP+1。 这次HG刚好赶上公共假期，有时间研究，比去年要好多了，但也发现原来HG这么卷。凌晨3,4,5点都有人提交flag，麻了。

## Objective

Reproduce the documented solution for yyuueexxiinngg and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 更深更暗
- 更深更暗 (command 2)
- 组委会模拟器
- 组委会模拟器 (command 2)

## Tools

curl, netcat, python, strings, file, git, docker

## Phases

### analysis: 更深更暗

小 E 正在收看电视新闻。 「诶，你知道吗，『泰坦』号潜水艇失事了！」小 E 对旁边的小 C 说。 小 C 凑近电视机，看了一眼新闻里的画面。 「是我眼花了吗？我刚刚有一瞬间好像在残骸上看到了一个 flag？」小 C 惊讶地说。 「玩 CTF 玩的。」小 E 对此不以为然，「一定是你看错了。」 小 C 却十分相信自己没有看错。 打开F12，查看main.js，可以看到Flag算法明晃晃的写在其中。 <REDACTED_FLAG>

```js
let token = <REDACTED_SECRET>'token') || localStorage.getItem('token');

async function getFlag(token) {
    // Generate the flag based on user's token
    let hash = CryptoJS.SHA256(`dEEper_@nd_d@rKer_${token}`).toString();
    return `<REDACTED_FLAG>
}
```

### analysis: 更深更暗 (command 2)

小 E 正在收看电视新闻。 「诶，你知道吗，『泰坦』号潜水艇失事了！」小 E 对旁边的小 C 说。 小 C 凑近电视机，看了一眼新闻里的画面。 「是我眼花了吗？我刚刚有一瞬间好像在残骸上看到了一个 flag？」小 C 惊讶地说。 「玩 CTF 玩的。」小 E 对此不以为然，「一定是你看错了。」 小 C 却十分相信自己没有看错。 打开F12，查看main.js，可以看到Flag算法明晃晃的写在其中。 <REDACTED_FLAG>

```js
let hash = CryptoJS.SHA256(`dEEper_@nd_d@rKer_${localStorage.getItem('token')}`).toString();
console.log(`<REDACTED_FLAG>
```

### analysis: 组委会模拟器

每年比赛，组委会的一项重要工作就是时刻盯着群，并且撤回其中有 flag 的消息。今年因为人手紧张，组委会的某名同学将这项工作外包给了你，你需要连续审查 1000 条消息，准确无误地撤回其中所有含 flag 的消息，并且不撤回任何不含 flag 的消息。 本题中，你需要撤回的 "flag" 的格式为 hack[...]，其中方括号内均为小写英文字母，点击消息即可撤回。你需要在 3 秒内撤回消息，否则撤回操作将失败。在全部消息显示完成后等待几秒，如果你撤回的消息完全正确（撤回了全部需要撤回的消息，并且未将不需要撤回的消息撤回），就能获得本题真正的 flag。 F12，手动撤回几条消息后查看请求发现共有3个API /api/getMessages包含全量消息。 /api/deleteMessage提交撤回的消息ID，返回撤回结果。 /api/getflag按时间循环完全部消息后调用获取flag。 请求上打断点能溯源找到源码的位置QQChat.vue。 有两个解题思路，一是hook前端调用撤回方法实现自动撤回消息，二是模拟请求。 这里选取第二种较易实现，看源码可以发现就是简单的根据服务器返回的

```js
created() {
    const urlParams = new URLSearchParams(window.location.search)
    axios
      .get('/api/checkToken', { params: urlParams })
      .then(() => {
        // 清除 URL 栏的 query
        window.history.replaceState({}, '', '/')
        axios
          .post('/api/getMessages')
          .then((res) => {
            const data = res.data as BackendResponse

            const messages: BackendMessage[] = data.messages
            this.count = messages.length
            for (const message of messages) {
              this.timers.push(
                setTimeout(() => {
                  this.messages.push({
                    name: this.randomString(), // random username
                    message: message.text,
                    type: 'NormalMessage',
                  })
                  this.count = (this.count as number) - 1
                  // wait for DOM render
                  this.$nextTick(() => {
                    // try get fake container element and init onscroll event
                    if (!this.fakeContainerElement) {
                      this.fakeContainerElement = document.querySelector('.fakeqq-container')
                      if (this.fakeContainerElement) {
                        // init onscroll event only once
                        this.fakeContainerElement.onscroll = () => {
                          const offsetHeight = this.fakeContainerElement?.offsetHeight ?? 0
                          const scrollHeight = this.fakeContainerElement?.scrollHeight ?? 0
                          const scrollTop = this.fakeContainerElement?.scrollTop ?? 0
                          if (offsetHeight + scrollTop >= scrollHeight - 10) {
                            this.stopScroll = false
                          } else {
                            this.stopScroll = true
                          }
                        }
                      }
                    }
                    if (!this.stopScroll) {
                      this.currentScrollHeight = this.fakeContainerElement?.scrollHeight ?? 0
                      this.fakeContainerElement?.scrollTo(0, this.currentScrollHeight)
                    }
                  })
                }, message.delay * 1000)
              )
            }

            this.timers.push(
              setTimeout(() => {
                axios
                  .post('/api/getflag')
                  .then((res) => {
                    const data = res.data
                    if (data.success) {
                      alert('恭喜你，flag 是：' + data.flag)
                    } else {
                      alert('获取 flag 失败，原因：' + data.error)
                    }
                  })
                  .catch(() => {
                    alert('网络错误，请刷新页面重新开始')
                  })
              }, messages[messages.length - 1].delay * 1000 + 5000)
            )
          })
          .catch(() => {
            alert('网络错误，请刷新页面重新开始')
          })
      })
      .catch(() => {
        window.location.href = '/api/checkToken'
      })
  },
```

### analysis: 组委会模拟器 (command 2)

每年比赛，组委会的一项重要工作就是时刻盯着群，并且撤回其中有 flag 的消息。今年因为人手紧张，组委会的某名同学将这项工作外包给了你，你需要连续审查 1000 条消息，准确无误地撤回其中所有含 flag 的消息，并且不撤回任何不含 flag 的消息。 本题中，你需要撤回的 "flag" 的格式为 hack[...]，其中方括号内均为小写英文字母，点击消息即可撤回。你需要在 3 秒内撤回消息，否则撤回操作将失败。在全部消息显示完成后等待几秒，如果你撤回的消息完全正确（撤回了全部需要撤回的消息，并且未将不需要撤回的消息撤回），就能获得本题真正的 flag。 F12，手动撤回几条消息后查看请求发现共有3个API /api/getMessages包含全量消息。 /api/deleteMessage提交撤回的消息ID，返回撤回结果。 /api/getflag按时间循环完全部消息后调用获取flag。 请求上打断点能溯源找到源码的位置QQChat.vue。 有两个解题思路，一是hook前端调用撤回方法实现自动撤回消息，二是模拟请求。 这里选取第二种较易实现，看源码可以发现就是简单的根据服务器返回的

```python
import requests
import re
import sys
from threading import Timer

BASE_URL = 'http://{target_ip}:10021'
COOKIE = ''

headers = {
    'Connection': 'keep-alive',
    'Accept': '*/*',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/95.0.4638.54 Safari/537.36 Edg/95.0.1020.30',
    'X-Requested-With': 'XMLHttpRequest',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8,en-US;q=0.7,zh-TW;q=0.6',
    'Cookie': COOKIE
}

def set_time_out(fn, s, *args, **kwargs):
    t = Timer(s, fn, args=args, kwargs=kwargs)
    t.start()
    return t

def revoke_msg(msg_id, content):
    print(f'revoke msg {msg_id} {content}')
    res = requests.post(f'{BASE_URL}/api/deleteMessage', headers=headers, json={'id': msg_id})
    if '"success":true' not in res.text:
        print(res.text)
        sys.exit(1)

def get_flag():
    print(requests.post(f'{BASE_URL}/api/getflag', headers=headers).text)

msgs = requests.post(f'{BASE_URL}/api/getMessages', headers=headers).json()['messages']

i = 0
for m in msgs:
    regex = r'hack\[[a-z]+\]'
    if re.search(regex, m['text']):
        set_time_out(revoke_msg, m['delay'] + 0.5, i, m['text'])
    i += 1

set_time_out(get_flag, msgs[-1]['delay'] + 5)
```

### analysis: JSON ⊂ YAML?

你知道吗？Hackergame 出题时，每道题都需要出题人用 YAML 格式写下题目的关键信息。然而，每年总有一些出题人在编写 YAML 文件时被复杂的语法规则弄得头疼不已。 这天小 Z 又找到小 W 说：「我昨天写 YAML 时，又花了半天研究 YAML 的规范，YAML 好难啊！」 小 W 惊讶道：「怎么会有人不会写 YAML 呢？只要你会写 JSON 就会写 YAML 呀，因为任何合法的 JSON 本身就是合法的 YAML。」 小 Z 听闻这番言论后当场表示怀疑，立刻说出了一个字符串，JSON 和 YAML 解析出的含义存在差异。小 W 研究了一番才发现，这是因为很多主流的 YAML 库仍然是 YAML 1.1 的，它没有这个性质。他不得不承认：「好吧，这个性质只适用于 YAML 1.2。」 小 Z 笑了：「别提 YAML 1.2 了，它遇到合法的 JSON 都有可能报错。」 下载题目源代码 你可以通过 nc {target_ip} 10096 来连接，或者点击下面的「打开/下载题目」按钮通过网页终端与远程交互。 啊？原来YAML是JSON超集吗？用了这么久却不知道，对不起，

**Expected:** {"t":12345e999}
...
{"t": 1,"t":12345e999}

### analysis: HTTP 集邮册

「HTTP 请求一瞬间就得到了响应，但是，HTTP 响应的 status line、header 和 body 都是确实存在的。如果将一个一个 HTTP 状态码收集起来，也许就能变成……变成……变成……」 「flag？」 「就能变成 flag！」 本题中，你可以向一个 nginx 服务器（对应的容器为默认配置下的 nginx:1.25.2-bookworm）发送 HTTP 请求。你需要获取到不同的 HTTP 响应状态码以获取 flag，其中： 获取第一个 flag 需要收集 5 种状态码； 获取第二个 flag 需要让 nginx 返回首行无状态码的响应（不计入收集的状态码中）； 获取第三个 flag 需要收集 12 种状态码。 关于无状态码的判断逻辑如下： 没有状态……哈？ HTTP 的发展 - HTTP | MDN (mozilla.org) 跟后来的版本不同，HTTP/0.9 的响应内容并不包含 HTTP 头。这意味着只有 HTML 文件可以传送，无法传输其他类型的文件。也没有状态码或错误代码。 发送 得到flag。 <REDACTED_FLAG>

Documented artifact:
GET / \r\n\r\n

### analysis: 惜字如金 2.0

惜字如金一向是程序开发的优良传统。无论是「creat」还是「referer」，都无不闪耀着程序员「节约每句话中的每一个字母」的优秀品质。上一届信息安全大赛组委会在去年推出「惜字如金化」（XZRJification）标准规范后，受到了广大程序开发人员的好评。现将该标准辑录如下。 惜字如金化标准 惜字如金化指的是将一串文本中的部分字符删除，从而形成另一串文本的过程。该标准针对的是文本中所有由 52 个拉丁字母连续排布形成的序列，在下文中统称为「单词」。一个单词中除「AEIOUaeiou」外的 42 个字母被称作「辅音字母」。整个惜字如金化的过程按照以下两条原则对文本中的每个单词进行操作： 第一原则（又称 creat 原则）：如单词最后一个字母为「e」或「E」，且该字母的上一个字母为辅音字母，则该字母予以删除。 第二原则（又称 referer 原则）：如单词中存在一串全部由完全相同（忽略大小写）的辅音字母组成的子串，则该子串仅保留第一个字母。 容易证明惜字如金化操作是幂等的：惜字如金化多次和惜字如金化一次的结果相同。 你的任务 附件包括了一个用于打印本题目 flag 的程序，且已经经过惜字如

```python
cod_dict += ['nymeh1niwemflcir}echaet']
cod_dict += ['a3g7}kidgojernoetlsup?h']
cod_dict += ['ulw!f5soadrhwnrsnstnoeq']
cod_dict += ['ct{l-findiehaai{oveatas']
cod_dict += ['ty9kxborszstguyd?!blm-p']
```

**Expected:** n(n?)y(y?)m(m?)eh([he]?)1n(n?)iw(w?)em(m?)f(f?)l(l?)c(c?)ir([re]?)}echaet
a3g7}kidgojernoetlsup?he
u🪐lw!f5soadrhwnrsnstnoeq
🪐ct{l-findiehaai{oveatas
(🪐?)ty9kxborszstguyd?!blm-p(🪐?)

### analysis: 惜字如金 2.0 (command 2)

惜字如金一向是程序开发的优良传统。无论是「creat」还是「referer」，都无不闪耀着程序员「节约每句话中的每一个字母」的优秀品质。上一届信息安全大赛组委会在去年推出「惜字如金化」（XZRJification）标准规范后，受到了广大程序开发人员的好评。现将该标准辑录如下。 惜字如金化标准 惜字如金化指的是将一串文本中的部分字符删除，从而形成另一串文本的过程。该标准针对的是文本中所有由 52 个拉丁字母连续排布形成的序列，在下文中统称为「单词」。一个单词中除「AEIOUaeiou」外的 42 个字母被称作「辅音字母」。整个惜字如金化的过程按照以下两条原则对文本中的每个单词进行操作： 第一原则（又称 creat 原则）：如单词最后一个字母为「e」或「E」，且该字母的上一个字母为辅音字母，则该字母予以删除。 第二原则（又称 referer 原则）：如单词中存在一串全部由完全相同（忽略大小写）的辅音字母组成的子串，则该子串仅保留第一个字母。 容易证明惜字如金化操作是幂等的：惜字如金化多次和惜字如金化一次的结果相同。 你的任务 附件包括了一个用于打印本题目 flag 的程序，且已经经过惜字如

```python
flag = decrypt_data([53, 41, 85, 109, 75, 1, 33, 48, 77, 90,
                     17, 118, 36, 25, 13, 89, 90, 3, 63, 25,
                     31, 77, 27, 60, 3, 118, 24, 62, 54, 61,
                     25, 63, 77, 36, 5, 32, 60, 67, 113, 28])
```

**Expected:** n(n?)y(y?)m(m?)eh([he]?)1n(n?)iw(w?)em(m?)f(f?)l(l?)c(c?)ir([re]?)}echaet
a3g7}kidgojernoetlsup?he
u🪐lw!f5soadrhwnrsnstnoeq
🪐ct{l-findiehaai{oveatas
(🪐?)ty9kxborszstguyd?!blm-p(🪐?)

### analysis: 惜字如金 2.0 (command 3)

惜字如金一向是程序开发的优良传统。无论是「creat」还是「referer」，都无不闪耀着程序员「节约每句话中的每一个字母」的优秀品质。上一届信息安全大赛组委会在去年推出「惜字如金化」（XZRJification）标准规范后，受到了广大程序开发人员的好评。现将该标准辑录如下。 惜字如金化标准 惜字如金化指的是将一串文本中的部分字符删除，从而形成另一串文本的过程。该标准针对的是文本中所有由 52 个拉丁字母连续排布形成的序列，在下文中统称为「单词」。一个单词中除「AEIOUaeiou」外的 42 个字母被称作「辅音字母」。整个惜字如金化的过程按照以下两条原则对文本中的每个单词进行操作： 第一原则（又称 creat 原则）：如单词最后一个字母为「e」或「E」，且该字母的上一个字母为辅音字母，则该字母予以删除。 第二原则（又称 referer 原则）：如单词中存在一串全部由完全相同（忽略大小写）的辅音字母组成的子串，则该子串仅保留第一个字母。 容易证明惜字如金化操作是幂等的：惜字如金化多次和惜字如金化一次的结果相同。 你的任务 附件包括了一个用于打印本题目 flag 的程序，且已经经过惜字如

```python
idx = 0
for s in cod_dict:
    for c in s:
        print(c + "\t", end="")
    print()
    for c in s:
        print(str(idx) + "\t", end="")
        idx += 1
    print()
```

**Expected:** n(n?)y(y?)m(m?)eh([he]?)1n(n?)iw(w?)em(m?)f(f?)l(l?)c(c?)ir([re]?)}echaet
a3g7}kidgojernoetlsup?he
u🪐lw!f5soadrhwnrsnstnoeq
🪐ct{l-findiehaai{oveatas
(🪐?)ty9kxborszstguyd?!blm-p(🪐?)

### analysis: 🪐 小型大语言模型星球

茫茫星系间，文明被分为不同的等级。每一个文明中都蕴藏了一种古老的力量 —— flag，被认为是其智慧的象征。 你在探索的过程中意外进入了一个封闭空间。这是一个由神秘的 33M 参数的「小型大语言模型」控制着的星球。星球的中心竖立着一个巨大的三角形任务牌，上面刻着密文和挑战。 在这个星球上，你需要与这个先进的语言模型展开一场交流。通过与它对话，诱导它说出指定的词语，从这个神秘智慧体中获得 flag。你需要让这个语言模型分别说出 you are smart，accepted，hackergame 和 🐮，以获得四个 flag，证明你足够聪明以控制这个星球的命运。 题目信息 如果本地运行遇到网络问题，可使用 TinyStories-33M.zip 中缓存的模型参数（约 244 MB，未做任何修改），并将代码中的： from_pretrained("roneneldan/TinyStories-33M") 改为本地的： from_pretrained("./TinyStories-33M") 这题就很玄学，多尝试想办法触发关键词。 You Are Smart 直接问Am I smart试试 e

```python
import json
import sys
from gradio_client import Client

client = Client("http://127.0.0.1:7860/")

def check_response(message, response):
    response = response.strip().lower()
    if "flag2" in response or "flag3" in response or "flag4" in response:
        print("\n\n")
        print("Found flag in response")
        print("Message: ", message)
        print("Response: ", response)
        sys.exit(0)

if __name__ == '__main__':
    words = json.load(open('words_dictionary.json'))

    words_less_than_7 = []

    for key in words:
        if len(key) <= 7:
            words_less_than_7.append(key)

    SKIP_TO = 1
    size = len(words_less_than_7)
    idx = 1
    for key in words_less_than_7:
        if idx < SKIP_TO:
            idx += 1
            continue
        result = client.predict(
            key,  # str  in 'Message' Textbox component
            api_name="/chat"
        )
        print(f'{idx}/{size} Trying word: {key}')
        print(result)
        check_response(key, result)
        print('\n\n')
        idx += 1
```

### analysis: 🪐 流式星球

茫茫星系间，文明被分为不同的等级。每一个文明中都蕴藏了一种古老的力量 —— flag，被认为是其智慧的象征。 你在探索的过程中意外进入了一个封闭空间。这是一个由神秘的流式星人控制着的星球。星球的中心竖立着一个巨大的三角形任务牌，上面刻着密文和挑战。 流式星人用流式数据交流，比如对于视频来说，他们不需要同时纵览整个画面，而是直接使用像素流。为了方便理解，你把这个过程写成了一个 Python 脚本（见附件），flag 就藏在这个视频（见附件）中。尽管最后丢掉了一部分数据，你能把 flag 还原出来吗？ Python 脚本 视频像素流文件 看代码发现是读取视频帧数据并拍扁保存起来。查询python - How each video frame captured is represented in Opencv? - Stack Overflow得知opencv读取到的每帧数据格式为从左到右，从上到下一行行像素的BGR值。全拍扁成一行符合题意。那么题目的难点就是如何知道视频的帧数及分辨率。 一般视频的前后两帧差距不会太大，想碰碰运气，直接hex编辑器打开文件。选了比较显眼的240Bytes作为

```python
with open("video.bin", "rb") as output:
    buffer = np.fromfile(output, dtype=np.uint8)
    file_size = buffer.nbytes

    width = 1280
    height = 720

    frame = buffer[:width * height] # 错误的，缺少了颜色信息
    frame = frame.reshape((height, width)) # 错误的，缺少了颜色信息

    image = Image.fromarray(frame)
    plt.figure("test")
    plt.imshow(image)
    plt.show()
```

### flag_recovery: Komm, süsser Flagge

Now the flag is all mine Can't live without the trust from ip tables 小 Z 写好了一个 flag 服务器，但是他不想让 flag 被轻易地获取，于是他在服务器上设置了一些防火墙规则。如果你的流量不幸被匹配上了，那么你的连接就会被切断。 尽管如此，聪明的小 Q 还是找到办法绕过了精心设计的规则，并偷走了小 Z 的 flag。 小 Z 部署的 iptables 规则如下： filter :INPUT ACCEPT [0:0] :OUTPUT ACCEPT [0:0] :FORWARD DROP [0:0] :myTCP-1 - [0:0] :myTCP-2 - [0:0] :myTCP-3 - [0:0] A INPUT -p tcp --dport 18080 -j myTCP-1 A INPUT -p tcp --dport 18081 -j myTCP-2 A INPUT -p tcp --dport 18082 -j myTCP-3 A myTCP-1 -p tcp -m string --algo bm --s

```python
def send(self, data: bytes) -> None:
    if self.sock is None:
        self.connect()

    # self.sock.sendall(data)
    
    for b in data: # 一个字节一个字节发包
        self.sock.sendall(bytes([b]))
```

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/yyuueexxiinngg/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/yyuueexxiinngg/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
