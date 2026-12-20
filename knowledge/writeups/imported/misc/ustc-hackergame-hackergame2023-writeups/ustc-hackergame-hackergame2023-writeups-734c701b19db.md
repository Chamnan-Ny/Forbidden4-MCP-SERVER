# H3arn

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-28CF71268E8F219A`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/H3arn/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/H3arn/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Unknown
**Difficulty:** 

## Description

恩，总之还是浑浑噩噩地熬到现在了。 一觉睡醒已经是 28 号下午，就没啥一血能抢了哈哈。 往这边 PR 的版本，我只截取了我觉得比较有意思的一些题目 感谢 ChatGPT 助我上大分（

## Concept

恩，总之还是浑浑噩噩地熬到现在了。 一觉睡醒已经是 28 号下午，就没啥一血能抢了哈哈。 往这边 PR 的版本，我只截取了我觉得比较有意思的一些题目 感谢 ChatGPT 助我上大分（

## Objective

Reproduce the documented solution for H3arn and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Deep♂er & dark♂er
- 我脑子有病（赛博井字棋）
- 组委会模拟器
- 组委会模拟器 (command 2)

## Tools

python, file, tshark, tcpdump, git

## Phases

### analysis: Deep♂er & dark♂er

是不是每年都有银梦梗啊，端口号怎么是 11451（ 但是呢就算一直按着 pgdown 也不是个头，就想去看看有没有哪里骗 flag 的，结果给在 main.js 里面碰上了： 那在 console 里面执行一遍就可以了：

```javascript
hash = CryptoJS.SHA256(`dEEper_@nd_d@rKer_${localStorage.token}`).toString();
flag = `<REDACTED_FLAG>
```

### analysis: 我脑子有病（赛博井字棋）

看起来前端做不了什么，没有 flag，数据丢给后端处理。 查了下，井子棋先手有不输的下法。先下在任意角，然后对手不下中间就必赢。如果对手下中间就下在对角，至少不输。 下了一整天全是平手。就盘算可能要对 POST 表单下点手脚。不敢想，真就是吃棋子。 但是观察发现 AI 很机灵，都是下中间，那我可以试试最后吃掉中间的棋子。 每次的动作都是通过 POST 表单完成。需要用的应该只有清零 'act': 'reset' 和下子 {'x':a, 'y':b} // a,b is in {0,1,2} ，然后后端把它下出来的棋盘发过来。 用 py 丢三个 POST 上去应该就行。 不知道咋回事直接 ?token= <REDACTED_SECRET> Cookie 来用，但是被奇葩的 Set-Cookie 折腾了一下午，不处理就一直是重开一局，保不住棋局的状态。requests.Session 居然在自己设置 Cookie 以后就不处理 Set-Cookie 了，我还要自己处理 response header 发来的新 Cookie. 后来听说了中间人抓包非常简单，是我太笨了。 做了一下午，我脑子有病。

```python
import requests
import logging
import http.client as http_client
import re

http_client.HTTPConnection.debuglevel = 1

# You must initialize logging, otherwise you'll not see debug output.
logging.basicConfig()
logging.getLogger().setLevel(logging.DEBUG)
requests_log = logging.getLogger("requests")
requests_log.setLevel(logging.DEBUG)
requests_log.propagate = True

def getNextCookie(header):
    SetCookie = header['Set-Cookie']
    regexp = re.compile("session\=(.*)\;\ HttpOnly\; Path\=\/")
    nextCookie = re.findall(regexp, SetCookie)[0]
    return nextCookie

with requests.Session() as hgsession:
    hgheaders = {
        'Cookie': 'session='
    }

    r = hgsession.get(
        'http://{target_ip}:10077/', 
        headers = hgheaders,
        )
    
    print(r.headers)
    # [0,0] -> [2,2] -> [1,1] 
    # so that the AI cannot win

    r = hgsession.post(
        'http://{target_ip}:10077/',
        headers = hgheaders, 
        json = { 'act': 'reset' }
        # data = { 'x':0, 'y':0 }
        )
    nextCookie = getNextCookie(r.headers)
    # print(nextCookie)
    
    r = hgsession.post(
        'http://{target_ip}:10077/',
        headers = {'Cookie': 'session=' + nextCookie}, 
        json = { 'x':0, 'y':0 }
        # data = { 'x':0, 'y':0 }
        )
    print(r.text)
    nextCookie = getNextCookie(r.headers)

    r = hgsession.post(
        'http://{target_ip}:10077/',
        headers = {'Cookie': 'session=' + nextCookie}, 
        json = { 'x':2, 'y':2 }
        # data = { 'x':0, 'y':0 }
        )
    print(r.text)
    nextCookie = getNextCookie(r.headers)

    r = hgsession.post(
        'http://{target_ip}:10077/',
        headers = {'Cookie': 'session=' + nextCookie}, 
        json = { 'x':1, 'y':1 }
        # data = { 'x':0, 'y':0 }
        )
    print(r.text)
    # nextCookie = getNextCookie(r.headers)
```

**Expected:** [0,0] -> [2,2] -> [1,1]

### analysis: 组委会模拟器

看了下要处理的元素长这样： 大概感觉是用个 userscript 去帮我 click，但我不会 js 啊，那就指挥 chatgpt 帮我写（ prompt 如下： 多次迭代后，最终得到了如下能用的回复： To quickly find and interact with newly added elements on a page that scrolls quickly, you can use Mutation Observers. A Mutation Observer is a JavaScript API that allows you to watch for changes in the DOM (Document Object Model) and react to those changes in real-time. Here's how you can use a Mutation Observer to find and interact with newly added elements: In this code: The handleMutations f

Documented artifact:
I need to write a js userscript to capture some content and perform a click for the specific element. How should I start it

the element I need to find looks like this: "这道题 flag 是hack[vbzpobcbwyioysfz]"

The condition to click is that the  element contains a  substring that starts with "hack", then a pair of square brackets with some chars in it.

well, the page scrolls very quickly. so I need to quickly find the newly added elements, how to do that?

### analysis: 组委会模拟器 (command 2)

看了下要处理的元素长这样： 大概感觉是用个 userscript 去帮我 click，但我不会 js 啊，那就指挥 chatgpt 帮我写（ prompt 如下： 多次迭代后，最终得到了如下能用的回复： To quickly find and interact with newly added elements on a page that scrolls quickly, you can use Mutation Observers. A Mutation Observer is a JavaScript API that allows you to watch for changes in the DOM (Document Object Model) and react to those changes in real-time. Here's how you can use a Mutation Observer to find and interact with newly added elements: In this code: The handleMutations f

```javascript
(function() {
    // Function to check if a message is a "hack" message
    function isHackMessage(messageText) {
        return messageText && messageText.startsWith("这道题 flag 是hack[") && messageText.endsWith("]");
    }

    // Function to process a single message
    function processMessage(messageBubble) {
        const messageText = messageBubble.querySelector('span');
        if (isHackMessage(messageText.textContent.trim())) {
            console.log('Captured content:', messageText.textContent.trim());
            messageBubble.click();
        }
    }
    
    // Callback function for the Mutation Observer
    function handleMutations(mutationsList, observer) {
        for (const mutation of mutationsList) {
            if (mutation.type === 'childList') {
                // New elements have been added
                for (const node of mutation.addedNodes) {
                    if (node.nodeType === Node.ELEMENT_NODE) {
                        const messageBubble = node.querySelector('.fakeqq-message__bubble');
                        if (messageBubble) {
                            processMessage(messageBubble);
                        }
                    }
                }
            }
        }
    }
    
    // Set up a Mutation Observer to watch for changes in the DOM
    const targetNode = document.body; // You can change the target node to be more specific
    const config = { childList: true, subtree: true };
    const observer = new MutationObserver(handleMutations);
    observer.observe(targetNode, config);
})();
```

### analysis: 模仿游戏 图灵再世（惜字如金 2.0）

本来差点放弃了，但是仔细看了一遍代码以后发现 flag{ 和 } 是固定的。 我不由得想起 *The Imitation Game* 当中，破译 Enigma 的灵光一闪：德国人每天早上的广播的结尾是一样的。 代码里面有这样一行： 决定了每行必加一个字母。 对于每一行，这样加完以后，首尾的 offset 应该与如下值完全一致： 我们就先不加上那一个字母，但是按照新的 offset 去算。 就近选字母，以每行开头参照，算出新的 offset. 而在输出 flag 代码里的预期值是： 就知道如果少于预期值就在这个字符前面补，否则在后面补 实际操作的时候赌了一把，全部在最前面和最后面加。 第一行没有涉及上面的字符，大胆地加在了最后。 完整代码 最后发现有一个字母变成了大写的 C，那就是第三行开头的。 flag 看起来是一个英文句子，大胆猜测是本来应该是小写 u，还原惜字如金应该补在后面（uClw!） 蒙对。

```python
check_equals(set(len(s) for s in cod_dict), {24})
```

### analysis: 模仿游戏 图灵再世（惜字如金 2.0） (command 2)

本来差点放弃了，但是仔细看了一遍代码以后发现 flag{ 和 } 是固定的。 我不由得想起 *The Imitation Game* 当中，破译 Enigma 的灵光一闪：德国人每天早上的广播的结尾是一样的。 代码里面有这样一行： 决定了每行必加一个字母。 对于每一行，这样加完以后，首尾的 offset 应该与如下值完全一致： 我们就先不加上那一个字母，但是按照新的 offset 去算。 就近选字母，以每行开头参照，算出新的 offset. 而在输出 flag 代码里的预期值是： 就知道如果少于预期值就在这个字符前面补，否则在后面补 实际操作的时候赌了一把，全部在最前面和最后面加。 第一行没有涉及上面的字符，大胆地加在了最后。 完整代码 最后发现有一个字母变成了大写的 C，那就是第三行开头的。 flag 看起来是一个英文句子，大胆猜测是本来应该是小写 u，还原惜字如金应该补在后面（uClw!） 蒙对。

Documented artifact:
00    23
24    47
48    71
72    95
96    119

### analysis: 模仿游戏 图灵再世（惜字如金 2.0） (command 3)

本来差点放弃了，但是仔细看了一遍代码以后发现 flag{ 和 } 是固定的。 我不由得想起 *The Imitation Game* 当中，破译 Enigma 的灵光一闪：德国人每天早上的广播的结尾是一样的。 代码里面有这样一行： 决定了每行必加一个字母。 对于每一行，这样加完以后，首尾的 offset 应该与如下值完全一致： 我们就先不加上那一个字母，但是按照新的 offset 去算。 就近选字母，以每行开头参照，算出新的 offset. 而在输出 flag 代码里的预期值是： 就知道如果少于预期值就在这个字符前面补，否则在后面补 实际操作的时候赌了一把，全部在最前面和最后面加。 第一行没有涉及上面的字符，大胆地加在了最后。 完整代码 最后发现有一个字母变成了大写的 C，那就是第三行开头的。 flag 看起来是一个英文句子，大胆猜测是本来应该是小写 u，还原惜字如金应该补在后面（uClw!） 蒙对。

Documented artifact:
f 52     L3
l 41     L2
a 84/85  L4
g 108    L5
{ 74     L4
} 28     L2

### analysis: 为什么！（流式星球）

读了小半天代码大概看出来是把每一帧都读出来，然后顺序输出成二进制。 我自己的理解是这样的 那要做的就是进行一个反变换，但是反过来就是因数分解，肯定更难。而且生成流的代码会在最后随机删除 0-100 个字节，使得通过字节数猜测分辨率和帧数几乎不可能，只能猜。内容只有视频流所以不考虑其他，无脑相乘就行。 一开始不太确信这个代码能用，还自己用了 kazam 录了一个很小的屏，再用题目给的代码转成流，再转换回来。虽然画质稍有下降，但应该恢复了了八成。 当然了，这里的帧数和宽高是要自己指定的。 这个代码有个不好就是：每次都要提前算好帧数和对应的比特流大小，然后用 split 把题目给的 bin 切成这个大小（所以你才会看到 xaa 这个文件名。就这都比我一开始傻不拉叽用 dd bs=1 好多了） 拿几个常见的分辨率了一下，只有 640*480 的勉强能看，然后大概知道 flag 在视频后半段。 这个画面实在是太模拟电视了，梦回世纪之交 P.S. 我非常在意为什么会出现这样的图像，以前是真的因为分辨率不足，那这又是为什么？* P.P.S. 好了，看完神司的 wp 以后就懂了。同一行上两个重复内容的

Documented artifact:
buffer[frame][height][width][color_channel]

buffer[frame*height*width][color_channel]

buffer[frame*height*width*color_channel]

### analysis: 为什么！（流式星球） (command 2)

读了小半天代码大概看出来是把每一帧都读出来，然后顺序输出成二进制。 我自己的理解是这样的 那要做的就是进行一个反变换，但是反过来就是因数分解，肯定更难。而且生成流的代码会在最后随机删除 0-100 个字节，使得通过字节数猜测分辨率和帧数几乎不可能，只能猜。内容只有视频流所以不考虑其他，无脑相乘就行。 一开始不太确信这个代码能用，还自己用了 kazam 录了一个很小的屏，再用题目给的代码转成流，再转换回来。虽然画质稍有下降，但应该恢复了了八成。 当然了，这里的帧数和宽高是要自己指定的。 这个代码有个不好就是：每次都要提前算好帧数和对应的比特流大小，然后用 split 把题目给的 bin 切成这个大小（所以你才会看到 xaa 这个文件名。就这都比我一开始傻不拉叽用 dd bs=1 好多了） 拿几个常见的分辨率了一下，只有 640*480 的勉强能看，然后大概知道 flag 在视频后半段。 这个画面实在是太模拟电视了，梦回世纪之交 P.S. 我非常在意为什么会出现这样的图像，以前是真的因为分辨率不足，那这又是为什么？* P.P.S. 好了，看完神司的 wp 以后就懂了。同一行上两个重复内容的

```python
import cv2
import numpy as np

def convert_binary_to_mp4(input_file, output_file, frame_width, frame_height, frame_count):
    # Read the binary data from the file
    buffer = np.fromfile(input_file, dtype=np.uint8)
    
    # Reshape the data to the original shape
    buffer = buffer.reshape((frame_count, frame_height, frame_width, 3))
    
    # Create a VideoWriter object to save the frames as an MP4 video
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')  # Codec for MP4 format
    out = cv2.VideoWriter(output_file, fourcc, 30, (frame_width, frame_height))
    
    # Write each frame to the video file
    for frame in buffer:
        out.write(frame)
    
    # Release the VideoWriter
    out.release()

if __name__ == "__main__":
    input_file = "xaa"
    output_file = "output_video.mp4"
    frame_width =  427    # Enter the frame width used in your original code
    frame_height = 759  # Enter the frame height used in your original code
    frame_count =  138   # Enter the frame count used in your original code

    convert_binary_to_mp4(input_file, output_file, frame_width, frame_height, frame_count)
```

### analysis: 为什么！（流式星球） (command 3)

读了小半天代码大概看出来是把每一帧都读出来，然后顺序输出成二进制。 我自己的理解是这样的 那要做的就是进行一个反变换，但是反过来就是因数分解，肯定更难。而且生成流的代码会在最后随机删除 0-100 个字节，使得通过字节数猜测分辨率和帧数几乎不可能，只能猜。内容只有视频流所以不考虑其他，无脑相乘就行。 一开始不太确信这个代码能用，还自己用了 kazam 录了一个很小的屏，再用题目给的代码转成流，再转换回来。虽然画质稍有下降，但应该恢复了了八成。 当然了，这里的帧数和宽高是要自己指定的。 这个代码有个不好就是：每次都要提前算好帧数和对应的比特流大小，然后用 split 把题目给的 bin 切成这个大小（所以你才会看到 xaa 这个文件名。就这都比我一开始傻不拉叽用 dd bs=1 好多了） 拿几个常见的分辨率了一下，只有 640*480 的勉强能看，然后大概知道 flag 在视频后半段。 这个画面实在是太模拟电视了，梦回世纪之交 P.S. 我非常在意为什么会出现这样的图像，以前是真的因为分辨率不足，那这又是为什么？* P.P.S. 好了，看完神司的 wp 以后就懂了。同一行上两个重复内容的

```python
assert frame_width % 10 != 0
    assert frame_height % 10 != 0
```

### flag_recovery: Batter my heart, three-personed God (Komm, süsser Flagge)

从没觉得 TCP 有意思过 过滤字符串 POST 的 想了下 payload 应该可以切开，那要么试试？ === 那样就和单纯的复制没什么区别了 问 GPT，GPT 说 TCP Payload 的第一个字不能是 \x50 也就是 P。 我一开始傻不拉叽看反了，然后直接把第一问改了端口发出去了 flag 拿到了就没多想，现在一看是非预期（ === 为什么 Layer 3 的东西都是又难又冷门的 一开始想着是不是 TCP payload 的前五十个字，不行，发 SYN 的时候就给重置了 一查，结果好家伙，给我看到这个： The --to option gives you the maximal offset at which your string can start. The offset is relative to the start of the IP packet. If you add up: 20 bytes for the IP header, 20 bytes for the TCP header, 12 bytes for some TCP options you'll

```python
import socket

ip = "{target_ip}"
port = 18082
token = <REDACTED_SECRET>"

# establish TCP conn
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((ip, port))

# "PO"
s.send(b"PO")

# "ST / HTTP/1.1"
request = "ST / HTTP/1.1\r\nHost: {}\r\nContent-Length: {}\r\n\r\n{}".format(ip, len(token), token)
s.send(request.encode())
# get response
response = s.recv(4096)
print(response.decode())

# close conn
s.close()
```

**Expected:** -A myTCP-1 -p tcp -m string --algo bm --string "POST" -j REJECT --reject-with tcp-reset
...
-A myTCP-3 -p tcp -m string --algo bm --from 0 --to 50 --string "GET / HTTP" -j ACCEPT
-A myTCP-3 -p tcp -j REJECT --reject-with tcp-reset
...
iptables -A OUTPUT -d {target_ip}/32 -p tcp -m tcp --tcp-flags RST RST -j DROP

### flag_recovery: Batter my heart, three-personed God (Komm, süsser Flagge) (command 2)

从没觉得 TCP 有意思过 过滤字符串 POST 的 想了下 payload 应该可以切开，那要么试试？ === 那样就和单纯的复制没什么区别了 问 GPT，GPT 说 TCP Payload 的第一个字不能是 \x50 也就是 P。 我一开始傻不拉叽看反了，然后直接把第一问改了端口发出去了 flag 拿到了就没多想，现在一看是非预期（ === 为什么 Layer 3 的东西都是又难又冷门的 一开始想着是不是 TCP payload 的前五十个字，不行，发 SYN 的时候就给重置了 一查，结果好家伙，给我看到这个： The --to option gives you the maximal offset at which your string can start. The offset is relative to the start of the IP packet. If you add up: 20 bytes for the IP header, 20 bytes for the TCP header, 12 bytes for some TCP options you'll

Documented artifact:
-A myTCP-2 -p tcp -m u32 --u32 "0 >> 22 & 0x3C @ 12 >> 26 @ 0 >> 24 = 0x50" -j REJECT --reject-with tcp-reset

**Expected:** -A myTCP-1 -p tcp -m string --algo bm --string "POST" -j REJECT --reject-with tcp-reset
...
-A myTCP-3 -p tcp -m string --algo bm --from 0 --to 50 --string "GET / HTTP" -j ACCEPT
-A myTCP-3 -p tcp -j REJECT --reject-with tcp-reset
...
iptables -A OUTPUT -d {target_ip}/32 -p tcp -m tcp --tcp-flags RST RST -j DROP

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/H3arn/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/H3arn/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
