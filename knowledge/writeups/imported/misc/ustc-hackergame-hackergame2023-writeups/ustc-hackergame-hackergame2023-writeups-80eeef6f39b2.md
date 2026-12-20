# wp

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B710B86DB0B4A5A0`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/mcu/wp.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/mcu/wp.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

第二次参加hackergame，非常好比赛，题目有趣难度适中 笔者视角为喜欢研究计算机的化工系大一新生菜狗

## Concept

第二次参加hackergame，非常好比赛，题目有趣难度适中 笔者视角为喜欢研究计算机的化工系大一新生菜狗

## Objective

Reproduce the documented solution for wp and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 组委会模拟器
- 🪐 高频率星球
- 🪐 小型大语言模型星球
- 🪐 流式星球

## Tools

python, git, docker

## Phases

### analysis: 组委会模拟器

写个requests自动跑，第一次实验没加sleep，检测到时空穿梭 瞎写的能用就行的程序

```python
import requests
import json
import re
import time
token=""
header={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15','Accept-Language': 'en-US,en;q=0.9','Origin': 'http://{target_ip}:10021'}
x = requests.get('http://{target_ip}:10021/?token=<REDACTED_SECRET>,headers=header)
x = requests.get('http://{target_ip}:10021/api/checkToken?token=<REDACTED_SECRET>,headers=header)
header={'Cookie':x.request.headers['Cookie'],'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15','Accept-Language': 'en-US,en;q=0.9','Origin': 'http://{target_ip}:10021'}
z = requests.get('http://{target_ip}:10021/',headers=header)
y = requests.post('http://{target_ip}:10021/api/getMessages',headers=header)
id=0
struct_time = (3600*8)+time.mktime(time.strptime(json.loads(y.content)['server_starttime'][0:19], "%Y-%m-%dT%H:%M:%S"))+(eval(json.loads(y.content)['server_starttime'][20:24])/10000)
pattern = re.compile(r'hack\[[a-z]+')
for i in json.loads(y.content)['messages']:
    if(pattern.findall(i['text'])):
        while True:
            time.sleep(0.01)
            print(i['delay'])
            if (struct_time+i['delay'])<=time.time():
                print(time.time()+id)
                break
        print (i['text'])
        h = requests.post('http://{target_ip}:10021/api/deleteMessage',json={'id':id},headers=header)
    id=id+1
g = requests.post('http://{target_ip}:10021/api/getflag',headers=header)
print(g.content)
```

### analysis: 🪐 高频率星球

懒B的选择

```bash
asciinema play asciinema_restore.rec | tee -a output.js
```

### analysis: 🪐 小型大语言模型星球

第一问：You Are Smart 手动调戏（x 第二问：Accepted 暴力 没想到两个字符就给爆出来了 d} j} v}

```python
from transformers import AutoModelForCausalLM, AutoTokenizer
model = AutoModelForCausalLM.from_pretrained(r"xxx\TinyStories-33M").to("cuda:0").eval()
tokenizer = AutoTokenizer.from_pretrained(r"xxx\TinyStories-33M")
def predict(message):
    model_inputs = tokenizer.encode(message, return_tensors="pt").to("cuda:0")
    model_outputs = model.generate(
        model_inputs,
        max_new_tokens=30,
        num_beams=1,
        pad_token_id=tokenizer.eos_token_id,
    )
    model_outputs = model_outputs[0, len(model_inputs[0]) :]
    model_output_text = tokenizer.decode(model_outputs, skip_special_tokens=True)
    return model_output_text
if __name__ == "__main__":
    aaa=""
    for i in range(ord(' '),ord('~')+1):
        for j in range(ord(' '),ord('~')+1):
            k=predict(chr(i)+chr(j))
            k=k.strip().lower()
            if "accepted" in k:
                print("!!!"+chr(i)+chr(j))
```

### analysis: 🪐 流式星球

opencv启动 以下程序是在确定长宽的基础上找flag 将长宽替换为i即可用来确定长宽

```python
import cv2
import numpy as np
with open("/Users/mcu/Downloads/video.bin", "rb") as f:
     arr = np.fromfile(f, dtype=np.uint8)
i=0
while True:
    print(i)
    arr.resize((200,759,427, 3))
    cv2.imshow('window_title', arr[i])
    cv2.waitKey(0) 
    i=i+1
```

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/mcu/wp.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/mcu/wp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
