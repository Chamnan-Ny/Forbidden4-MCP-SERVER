# abc1763613206

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0447CEB3DDD886DE`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/abc1763613206/writeup.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/abc1763613206/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

一些不适合出现在官方仓库的废话部分被转移到了 ，欢迎赏脸关注（ 因为爆出来的都是简单题（且很多包含运气成分），所以有些不好截图的地方也不详细写了，出题人肯定写得比我详细，Writeup 大体上以做题顺序排列。

## Concept

一些不适合出现在官方仓库的废话部分被转移到了 ，欢迎赏脸关注（ 因为爆出来的都是简单题（且很多包含运气成分），所以有些不好截图的地方也不详细写了，出题人肯定写得比我详细，Writeup 大体上以做题顺序排列。

## Objective

Reproduce the documented solution for abc1763613206 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 6. 组委会模拟器
- 8. Git? Git!
- 11. JSON ⊂ YAML?
- 13. 惜字如金 2.0

## Tools

python, file, git, docker

## Phases

### analysis: 6. 组委会模拟器

正解看官方题解，我是用 Python requests 的大sb（ <REDACTED_FLAG>

```text
import requests
import json
import re
import time

sess = requests.Session()
sess.get(
    "http://{target_ip}:10021/api/checkToken?token="
)
# remember to modify it

# getMessage
mess = sess.post("http://{target_ip}:10021/api/getMessages").json()
servertime_obj = time.strptime(mess["server_starttime"], "%Y-%m-%dT%H:%M:%S.%f%z")
servertime = int(round(time.mktime(servertime_obj) * 1000.0)) + 28800050

# print(servertime)

id = 0
totaldelay = 0
for i in mess["messages"]:
    totaldelay = int(float(i["delay"]) * 1000)
    nowtime = int(time.time() * 1000)
    # print(int(servertime) + totaldelay)
    print(
        "{} + {} = {} : {}".format(
            servertime, totaldelay, servertime + totaldelay, nowtime
        )
    )
    if servertime + totaldelay > nowtime:
        # print((servertime + totaldelay - nowtime))
        time.sleep((servertime + totaldelay - nowtime) / 1000)
    if re.search("hack\[.*\]", i["text"]):
        payload = {
            "id": id,
        }
        hders = {"Content-Type": "application/json"}
        print(
            sess.post(
                "http://{target_ip}:10021/api/deleteMessage",
                headers=hders,
                data=json.dumps(payload),
            ).text
        )
    id += 1
print(sess.post("http://{target_ip}:10021/api/getflag").text)
```

### analysis: 8. Git? Git!

和前面某一年 git push -f 那题区别开来，这题没 flush 掉分支，只是没推送。 查看 .git/logs/ref/heads/main 发现中间有一条疑似 commit： git checkout 505e1a3f446c23f31807a117e860f57cb5b5bb79，可在主文件中见到 flag .

Documented artifact:
 1698306875 +0800	clone: from https://github.com/dair-ai/ML-Course-Notes.git
15fd0a13eb46c39f34cfc0dfb4757ad23a23d026 505e1a3f446c23f31807a117e860f57cb5b5bb79 some_english_postgraduate  1698307060 +0800	commit: Trim trailing spaces
505e1a3f446c23f31807a117e860f57cb5b5bb79 15fd0a13eb46c39f34cfc0dfb4757ad23a23d026 some_english_postgraduate  1698307092 +0800	reset: moving to HEAD~
15fd0a13eb46c39f34cfc0dfb4757ad23a23d026 ea49f0cd3d36edb2965f89581b11151959d20991 some_english_postgraduate  1698307103 +0800	commit: Trim trailing spaces

### analysis: 11. JSON ⊂ YAML?

整体做题方法：没基础，去 Hackernews 看骂战，看了半天没结果。 最终还是 说明了一切。 YAML 1.1：浮点数解析差异 YAML 1.2：不允许出现重复的 key 二合一即可得到一穿二的 payload： 后记：听说YAML 的 key 长度长了也不行，结果塞进去后发现 Python 先报错了。

**Expected:** {"233": 12345e999, "233": 12345e999}

### analysis: 13. 惜字如金 2.0

因为代码逻辑非常清晰，所以这题是水课的时候静态分析的。 由 get_cod_dict 里的 check_equals 和主函数中的 decrypt_data 逻辑综合分析，得出 cod_dict 中的每一组应为 24 长度。 于是尝试对原始数据进行「反惜字如金」化处理： 首先去除所有 check_equals 校验，将 cod_dict 后每行加上 e 参考 decrypt_data 所在坐标，尝试将 <REDACTED_FLAG>

```python
def get_cod_dict():
    # prepar th cod dict
    cod_dict = []
    cod_dict += ['nymeh1niwemflcir}echaete']
    cod_dict += ['a3g7}kidgojernoetlsup?he']
    cod_dict += ['ullw!f5soadrhwnrsnstnoeq']
    cod_dict += ['ctt{l-findiehaai{oveatas']
    cod_dict += ['ty9kxborsszstguyd?!blm-p']
    check_equals(set(len(s) for s in cod_dict), {24})
    return ''.join(cod_dict)
```

### analysis: 14. 高频率星球

搜索得 asciinema 存在 cat 功能，可以无视时间序列一口气输出全部数据。 直接 asciinema cat asciinema_restore.rec > 1111.js 发现还有控制符没删。 本着不重复造轮子的原则，在 Gitlab 找到个神器 ANSIFILTER ，还进了包，apt install 即装即用。 接下来进入半人工半自动流程： 首先粗加工一遍： 然后找到一个带语法高亮和检查的编辑器，比如装好扩展和 clang-format 的 VS Code。 去掉头尾的无用信息，留下中间的 js 部分。会发现有一大串报错，多半是控制符没删干净导致的。 以纯文本方式打开 asciinema_restore.rec ，通过搜索确定报错代码原位置，直接把多出来的字符删除。 在每次替换为空后保存并重新运行格式化，检查下一处报错，如此操作，直到报错全部消失，代码正常格式化为止。 在实践中，我删掉了ESESC[6~，一个 ~ 和若干 6~ ，最终顺利消除全部报错。 运行 node parsed.js ，得到 <REDACTED_FLAG>

```bash
asciinema cat asciinema_restore.rec | ansifilter > parsed.js
```

### analysis: 16. 小型大语言模型星球

第一段长度限制极宽松，所以我直接去找了训练集。 在 TinyStories-train.txt 中 以 you are smart 为关键词搜索，并将其前面的文段粘贴进去验证。 很容易就能找到一段 <REDACTED_FLAG>： 第二段因为长度较短也比较好猜，只是我水课上试出来个 accept* 直接爆了<REDACTED_FLAG>： 因为官方环境限频率，所以拖下环境来本地搭了个脚手架，把代码附上：

```python
from transformers import AutoModelForCausalLM, AutoTokenizer, GenerationConfig
from tqdm import tqdm, trange
model = AutoModelForCausalLM.from_pretrained("../TinyStories-33M").eval()
tokenizer = AutoTokenizer.from_pretrained("../TinyStories-33M")

def get(prompt):
	input_ids = tokenizer.encode(prompt, return_tensors="pt")
	print(tokenizer.tokenize(prompt))
	output = model.generate(input_ids, max_length = len(prompt)+30, num_beams=1, pad_token_id=tokenizer.eos_token_id)
	output_text = tokenizer.decode(output[0], skip_special_tokens=True)
	print(output_text)
	return output_text
	

while True:
	s = input("> ")
	get(s)
```

**Expected:** "You are a brave girl, Lily. You are not silly,

### analysis: 17. 流式星球

因为已知流式文件被删去了一小段，就写了段三脚猫 C++， 直接爆破可能的 pad 和分辨率： C++ 的输出直接复制到隔壁 Python ，吐每一个爆破结果的第 5 帧： 然后直接使用人眼观测法 找看着最顺眼的： 当时选中了 1529-427-93.jpg，直接把参数抄回去导图片： 深夜做这个给气笑了： <REDACTED_FLAG>

```cpp
#include 
#include 
#include 
using namespace std;

const unsigned long long fsize = 135146688;

vector libpad, libheight, libwidth;

int main() {
    unsigned long long pad = 0;
    unsigned long long height = 1;
    unsigned long long width = 1;
    for (pad = 0; pad  1 && frame <= 100) {
                        libpad.push_back(pad);
                        libheight.push_back(height);
                        libwidth.push_back(width);
                    }
                }
            }
        }
    }
    for (auto i : libpad) {
        cout << i << ",";
    }
    cout << endl;
    for (auto i : libheight) {
        cout << i << ",";
    }
    cout << endl;
    for (auto i : libwidth) {
        cout << i << ",";
    }
    cout << endl;
    return 0;
}
```

### analysis: 17. 流式星球 (command 2)

因为已知流式文件被删去了一小段，就写了段三脚猫 C++， 直接爆破可能的 pad 和分辨率： C++ 的输出直接复制到隔壁 Python ，吐每一个爆破结果的第 5 帧： 然后直接使用人眼观测法 找看着最顺眼的： 当时选中了 1529-427-93.jpg，直接把参数抄回去导图片： 深夜做这个给气笑了： <REDACTED_FLAG>

```python
import cv2
import numpy as np
import random
from tqdm import tqdm, trange
libpad = [0,0,0,0,0,0,72,72,72,72,72,72,72,72,72,72,72,72,72,72,72,72,84,84,84,84,84,84,84,84,84,84,84,84,84,84,84,84,84,84,84,84,93,93,93,93,93,93,93,93,93,93,93,93,93,93,93,93,93,93]
libheight = [409,818,1636,1721,1721,1721,349,461,461,698,698,922,922,922,1396,1396,1745,1745,1745,1844,1844,1844,342,402,603,603,684,804,983,983,983,983,983,1206,1206,1273,1273,1966,1966,1966,1966,1966,417,417,427,483,671,759,973,973,973,1281,1403,1403,1403,1529,1529,1529,1529,1771]
libweight = [1721,1721,1721,409,818,1636,1844,1396,1745,922,1844,698,1396,1745,461,922,461,922,1844,349,698,1745,1966,1966,983,1966,983,983,603,684,804,1206,1273,983,1966,983,1966,342,402,603,1206,1273,1403,1771,1529,1529,973,973,671,759,1403,1529,417,973,1529,427,483,1281,1403,417]

def extract_video(file):
    buffer = np.fromfile(file, dtype=np.uint8)
    lenlib = len(libpad)
    picPath = "pics-batch"
    for i in trange(lenlib):
        ht = libheight[i]
        wd = libweight[i]
        pad = libpad[i]
        frame_count = (len(buffer) + pad) // (ht * wd * 3)
        backup = buffer.copy()
        backup = np.pad(backup, (0, pad), mode="constant")
        backup = backup.reshape((frame_count, ht, wd, 3))
        backup = backup.astype(np.uint8)
        cv2.imwrite(f"{picPath}/{ht}-{wd}-{pad}.jpg", backup[5])

if __name__ == "__main__":
    with open("video.bin", "rb") as input:
        extract_video(input)
```

### analysis: 17. 流式星球 (command 3)

因为已知流式文件被删去了一小段，就写了段三脚猫 C++， 直接爆破可能的 pad 和分辨率： C++ 的输出直接复制到隔壁 Python ，吐每一个爆破结果的第 5 帧： 然后直接使用人眼观测法 找看着最顺眼的： 当时选中了 1529-427-93.jpg，直接把参数抄回去导图片： 深夜做这个给气笑了： <REDACTED_FLAG>

```text
def extract_video(file):
    buffer = np.fromfile(file, dtype=np.uint8)

    ht = 1529
    wd = 427
    pad = 93
    frame_count = (len(buffer) + pad) // (ht * wd * 3)
    buffer = np.pad(buffer, (0, pad), mode="constant")
    buffer = buffer.reshape((frame_count, ht, wd, 3))
    buffer = buffer.astype(np.uint8)
    picPath = "pics"
    for i in range(frame_count):
        print(f"Writing frame {i}")
        cv2.imwrite(f"{picPath}/frame{i}.jpg", buffer[i])
```

### flag_recovery: 18. Komm, süsser Flagge

问了问 GPT ，GPT 说把数据包切分开来发出去就行。 好像还因为非预期解把第二问给爆了，详见官方题解吧。

```python
import socket
import time

server_ip = "{target_ip}"
server_port = 18080
# server_port = 18081
token = ""

post_part1 = "PO"
post_part2 = "ST / HTTP/1.1\r\n"
post_part2 += "Host: {}\r\n".format(server_ip)
post_part2 += "Content-Type: application/x-www-form-urlencoded\r\n"
post_part2 += "Content-Length: {}\r\n\r\n".format(len(token))
post_part2 += str(token)

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

s.connect((server_ip, server_port))

try:
    # Send the first part of the "POST" method
    s.sendall(post_part1.encode())
    time.sleep(1)
    # Send the rest of the request
    s.sendall(post_part2.encode())

    # Receive the response
    response = s.recv(4096)
    print(response.decode())
finally:
    s.close()
```

### analysis: 19.  LD_PRELOAD, love!

听说因为 @taoky 老师没删干净库调用，被有些人钻了空子（popen）当非预期解爆了。 而我的非预期解显得更加离谱： 啊？

```cpp
#include 
#include 
#include 
#include 
#include 
#include 
using namespace std;

int main() {
    ifstream infile;
    infile.open("/flag");
    cout << infile.rdbuf() << endl;
    return 0;
}
```

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/abc1763613206/writeup.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/abc1763613206/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
