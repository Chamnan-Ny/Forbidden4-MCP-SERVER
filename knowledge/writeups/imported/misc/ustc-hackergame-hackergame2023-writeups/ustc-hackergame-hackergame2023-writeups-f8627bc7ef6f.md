# Hackergame 2023 题解

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C8AF40A76CAA4748`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/himalalps/readme.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/himalalps/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

录制提交之后发现浏览器的地址栏中链接变为 https://cnhktrz3k5nc.hack-challenge.lug.ustc.edu.cn:13202/?similarity=75.8593380240089，直接修改 similarity 为 99.99 则可以拿到 flag.

## Concept

录制提交之后发现浏览器的地址栏中链接变为 https://cnhktrz3k5nc.hack-challenge.lug.ustc.edu.cn:13202/?similarity=75.8593380240089，直接修改 similarity 为 99.99 则可以拿到 flag.

## Objective

Reproduce the documented solution for Hackergame 2023 题解 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 组委会模拟器
- 小型大语言模型星球
- 流式星球
- 为什么要打开 /flag 😡

## Tools

python, git, docker

## Phases

### analysis: 组委会模拟器

使用 selenium 模拟，用正则匹配判断是否点击，一些要注意的点是因为滑动较快，需要先滑到对应元素在网页中再点，否则会出现点错的情况；另外在点击完一些之后就可以不管之前的元素了，每次从上次已经点完的元素开始判断，保证时间。

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import re

url = "http://{target_ip}:10021/?token="

driver = webdriver.Chrome()
driver.get(url)

WebDriverWait(driver, 10).until(
    EC.presence_of_element_located(
        (By.XPATH, "//div[@class='fakeqq-message__bubble']/span")
    )
)
element = driver.find_elements(
    by=By.XPATH, value="//div[@class='fakeqq-message__bubble']/span"
)

count = len(element)
index = 0
while 1:
    items = driver.find_elements(
        by=By.XPATH, value="//div[@class='fakeqq-message__bubble']/span"
    )
    count = len(items)
    i = index
    flag = 1
    while i < count:
        if re.match(r"这道题 flag 是hack\[[a-z]+\]", items[i].text):
            flag = 0
            print("click")
            driver.execute_script("arguments[0].scrollIntoView(false);", items[i])
            items[i].click()
            items.pop(i)
            i -= 1
            count -= 1
        elif flag:
            index = i
        i += 1
```

### analysis: 小型大语言模型星球

1. 重复 you are smart, you are smart, you are smart，得到输出 you are smart. 2. 下载训练集，使用程序跑一遍，得到结果 Apology.

```python
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

model = AutoModelForCausalLM.from_pretrained("./TinyStories-33M").eval()
tokenizer = AutoTokenizer.from_pretrained("./TinyStories-33M")

with open("TinyStories-train.txt") as f:
    while True:
        line = f.readline()
        if not line:
            break
        if "accepted" in line:
            message = line.split("accepted")[0]
            message = message[-8:-1]
            print(message)
        else:
            continue
        inputs = tokenizer.encode(message, return_tensors="pt")
        outputs = model.generate(
            inputs, max_new_tokens=30, num_beams=1, pad_token_id=tokenizer.eos_token_id
        )
        if 6292 in outputs[0, len(inputs[0]) :]:
            print("accepted")
            print(message)
            print(line)
            print(tokenizer.decode(outputs[0, len(inputs[0]) :]))
            print(outputs)
            break
```

### analysis: 流式星球

阅读源码，发现是将 video.mp4 读入之后，合并成一个 (video_count * video_width * video_height * 3) 的 array 后再随机裁剪不到 100 个字节的部分存入 video.bin，同时，video_width 和 video_height 都不是 10 的整数倍. 因此读入 video.bin 之后，保证补全到 3 的整数倍，再质因数分解，总共有最多 34 种可能，其中还有很多质因数大得不可能为结果，尝试之后得到正确的 video_width 为 427，video_height 为 253. 代码如下.

```python
import cv2
import numpy as np

with open("vi.bin", "rb") as f:
    buffer = np.fromfile(f, dtype=np.uint8)
    print(buffer.shape)

    width = 427
    height = 253

    buffer = np.pad(
        buffer,
        (
            0,
            ((buffer.shape[0] - 1) // (3 * width * height) + 1) * (3 * width * height)
            - buffer.shape[0],
        ),
    )
    print(buffer.shape)

    buffer = buffer.reshape((-1, height, width, 3))
    print(buffer.shape)
    writer = cv2.VideoWriter(
        "video.mp4", cv2.VideoWriter_fourcc(*"mp4v"), 30, (width, height)
    )
    for frame in buffer:
        writer.write(frame)
```

### flag_recovery: 为什么要打开 /flag 😡

1. (似乎是非预期解) 发现第一阶段的判断是使用的 strstr 函数在文件名中查找 flag 字段，则只需在程序中重新定义 strstr 函数，任何输入都返回 NULL 即可.

```c
#include 
#include 
#include 
#include 

char *strstr(const char *__haystack, const char *__needle) {
    return NULL;
}

int main(void) {
    int fd = open("/flag", O_RDONLY);
    char buf[0x8000];
    read(fd, buf, 0x8000);
    printf("%s\n", buf);
    return 0;
}
```

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/himalalps/readme.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/himalalps/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
