# 鸟桃 writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-14AE0A0F004596EB`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/鸟桃/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/鸟桃/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

因为是本 writeup 唯一有含金量的地方所以放到前面了 flag1 直接生成配合gpt等大模型还算能猜出来的所以不表，直接flag2 本质是一个猜词游戏，但需要猜的符合分布，所以直接dfs配合混淆条件进行剪枝，可以得到符合条件的解 先把 qwen 的 conv_template 抠出来之后换成 prompt 的形式（这一步也可以在 llama_cpp 里面打断点得到），然后带着温度来一步步预测下一个token来dfs确保可以获得多样性的结果 问题来了，这样获得的文本虽然符合条件但大概率是不符合 hash 的 实际上观察多次生成后文本的diff，发现两个文本之间的不同之处仅仅是几个词的变化，比如 our the， show off showcase，因此只需要生成足够多的文章，然后对不同之处排列一遍找到 hash 正确的值即可

## Concept

因为是本 writeup 唯一有含金量的地方所以放到前面了 flag1 直接生成配合gpt等大模型还算能猜出来的所以不表，直接flag2 本质是一个猜词游戏，但需要猜的符合分布，所以直接dfs配合混淆条件进行剪枝，可以得到符合条件的解 先把 qwen 的 conv_template 抠出来之后换成 prompt 的形式（这一步也可以在 llama_cpp 里面打断点得到），然后带着温度来一步步预测下一个token来dfs确保可以获得多样性的结果 问题来了，这样获得的文本虽然符合条件但大概率是不符合 hash 的 实际上观察多次生成后文本的diff，发现两个文本之间的不同之处仅仅是几个词的变化，比如 our the， show off showcase，因此只需要生成足够多的文章，然后对不同之处排列一遍找到 hash 正确的值即可

## Objective

Reproduce the documented solution for 鸟桃 writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 先不说关于我从零开始独自在异世界转生成某大厂家的 LLM 龙猫女仆这件事可不可能这么离谱，发现 Hackergame 内容审查委员会忘记审查题目标题了ごめんね，以及「这么长都快赶上轻小说了真的不会影响用户体验吗🤣」
- 先不说关于我从零开始独自在异世界转生成某大厂家的 LLM 龙猫女仆这件事可不可能这么离谱，发现 Hackergame 内容审查委员会忘记审查题目标题了ごめんね，以及「这么长都快赶上轻小说了真的不会影响用户体验吗🤣」 (command 2)
- 无法获得的秘密
- 无法获得的秘密 (command 2)

## Tools

python, file

## Phases

### analysis: 先不说关于我从零开始独自在异世界转生成某大厂家的 LLM 龙猫女仆这件事可不可能这么离谱，发现 Hackergame 内容审查委员会忘记审查题目标题了ごめんね，以及「这么长都快赶上轻小说了真的不会影响用户体验吗🤣」

因为是本 writeup 唯一有含金量的地方所以放到前面了 flag1 直接生成配合gpt等大模型还算能猜出来的所以不表，直接flag2 本质是一个猜词游戏，但需要猜的符合分布，所以直接dfs配合混淆条件进行剪枝，可以得到符合条件的解 先把 qwen 的 conv_template 抠出来之后换成 prompt 的形式（这一步也可以在 llama_cpp 里面打断点得到），然后带着温度来一步步预测下一个token来dfs确保可以获得多样性的结果 问题来了，这样获得的文本虽然符合条件但大概率是不符合 hash 的 实际上观察多次生成后文本的diff，发现两个文本之间的不同之处仅仅是几个词的变化，比如 our the， show off showcase，因此只需要生成足够多的文章，然后对不同之处排列一遍找到 hash 正确的值即可

```python
import random
from llama_cpp import Llama

llm = Llama(
    model_path="llm_censored_docker/qwen2.5-3b-instruct-q8_0.gguf",
    n_ctx=1024,
    seed=random.SystemRandom().randint(0, 2**64),
    verbose=False,
)

prompt = "system\nYou are a professional CTF player.\nuser\nWrite a short article for Hackergame 2024 (中国科学技术大学 (University of Science and Technology of China) 第十一届信息安全大赛) in English. The more funny and unreal the better. About 500 words.\nassistant\n"

def tok(t):
    return llm.tokenize(
        t.encode("utf-8"),
        add_bos=False,
        special=True,
    )

prompt = tok(prompt)
target_chars = "hkrgameofustcx "

def dfs(prompt, text, depth=5):
    if "x" not in text:
        # 如果没有需要替换的字符，直接返回完整的 prompt
        return text

    line = "NOT FOUND"
    for _ in range(depth):
        token = <REDACTED_SECRET>
            prompt, max_tokens=1
        )["choices"][0]["text"]
        if len(token) > len(text):
            continue
        comp_text, next_text = text[: len(token)], text[len(token) :]
        if all([g in target_chars if r == "x" else g == r for g, r in zip(token, comp_text)]):
            next_prompt = prompt + tok(token)

            line = dfs(next_prompt, next_text, depth)
            if line != "NOT FOUND":
                return token + line

    return "NOT FOUND"

# 读取文件并处理每一行
with open(
    "llm_censored_docker/censor_lv2/after.txt", "r"
) as f:
    texts_after = f.readlines()

for line in texts_after:
    if "x" in line:
        for depth in range(5, 101, 5):
            next = dfs(prompt, line, depth)
            if next != "NOT FOUND":
                line = next
                break
        else:
            print("NOT FOUND")
            exit(1)
    print(line, end="")
    prompt = prompt + tok(line)
```

### analysis: 先不说关于我从零开始独自在异世界转生成某大厂家的 LLM 龙猫女仆这件事可不可能这么离谱，发现 Hackergame 内容审查委员会忘记审查题目标题了ごめんね，以及「这么长都快赶上轻小说了真的不会影响用户体验吗🤣」 (command 2)

因为是本 writeup 唯一有含金量的地方所以放到前面了 flag1 直接生成配合gpt等大模型还算能猜出来的所以不表，直接flag2 本质是一个猜词游戏，但需要猜的符合分布，所以直接dfs配合混淆条件进行剪枝，可以得到符合条件的解 先把 qwen 的 conv_template 抠出来之后换成 prompt 的形式（这一步也可以在 llama_cpp 里面打断点得到），然后带着温度来一步步预测下一个token来dfs确保可以获得多样性的结果 问题来了，这样获得的文本虽然符合条件但大概率是不符合 hash 的 实际上观察多次生成后文本的diff，发现两个文本之间的不同之处仅仅是几个词的变化，比如 our the， show off showcase，因此只需要生成足够多的文章，然后对不同之处排列一遍找到 hash 正确的值即可

```python
import os
import hashlib

os.chdir("llm_censored_docker/censor_lv2")
num = 6 # 只用了六篇输出

file_list = [f"before{i}.txt" for i in range(1, num + 1)]

texts = []
for file in file_list:
    texts.append(open(file, "r").read())

diff = {}
# {index: set(diff_char_ses)}

# 生成diff表
for i in range(1, num):
    origin_text = texts[i]
    for j in range(i + 1, num):
        diff_text = texts[j]

        diff_index = [
            index for index, (c1, c2) in enumerate(zip(origin_text, diff_text)) if c1 != c2
        ]

        # width小于5的diff合并
        width = 5
        diff_merge = []
        last_index_begin = -1000
        last_index_end = -1000
        for index in diff_index:
            if index - last_index_end > width:
                if last_index_begin != -1000:
                    diff_merge.append((last_index_begin, last_index_end))
                last_index_begin = index
            last_index_end = index
        if last_index_begin != -1000:
            diff_merge.append((last_index_begin, last_index_end))
        for begin, end in diff_merge:
            if begin not in diff:
                diff[begin] = set()
            diff[begin].add(origin_text[begin : end + 1])
            diff[begin].add(diff_text[begin : end + 1])

sha = "f0d1d40fdef63ea6a6dc97ba78a59512deb07ad9ecad1e3fd16c83151d51fe58"
getsha = lambda text: hashlib.sha256(text.encode()).hexdigest()

diff = [[key, list(value)] for key, value in diff.items()]

num_options = len(diff)

# 遍历diff表
def generate_and_compare(texts, diff, target_sha):
    for i in range(2**num_options):
        binary_repr = bin(i)[2:].zfill(num_options)  # 生成二进制表示

        # 创建一个复制的原始文本
        modified_text = texts[0]

        # 遍历所有diff项并根据binary_repr选择每个diff项的内容
        for i, (index, diff_options) in enumerate(diff):
            # binary_repr[index] 取值为 '0' 或 '1'
            choice = int(binary_repr[i])  # '0' -> 0, '1' -> 1
            option = diff_options[choice]  # 根据选择选择diff的选项

            # 用选项替换文本中的相应部分
            modified_text = modified_text[:index] + option + modified_text[index + len(option) :]

        # 计算修改后的文本的SHA-256哈希
        current_sha = getsha(modified_text)

        # 如果哈希值匹配目标哈希，则输出文本
        if current_sha == target_sha:
            print(f"Match found with binary {binary_repr}!")
            print(modified_text)
            return modified_text  # 返回匹配的文本

    print("No match found.")
    return None  # 没有找到匹配的文本

generate_and_compare(texts, diff, sha)
```

### analysis: 无法获得的秘密

明明看到一个简直是秒解的编码形式，但为什么传不上去，多洗爹 总之试了一下15min用模拟键盘输入的方法传base64文件传不了500k这样的数据，纯传需要45min左右 所以最后还是只传了一个45k的qrcode的python库，base64之后大小58k，大概四分钟能传上去，然后将文件转化三千五百左右的二维码录屏解码得到文件，正好快到十五分钟，真是极极又限限啊 模拟键盘输入的方法还会时不时出现输入错位的情况，很申必，还得时不时sleep一下防止太快催人跑，做得很折磨

```python
# encoder
import base64
import qrcode
import time

def encode_file_to_terminal_qr(filepath, chunk_size=200):
    # 读取二进制文件并进行Base64编码
    with open(filepath, "rb") as f:
        b64_data = base64.b64encode(f.read()).decode("utf-8")

    # 将Base64字符串分块，并生成控制台QR码
    for i in range(0, len(b64_data), chunk_size):
        print(f"--- Frame {i // chunk_size} / {len(b64_data)//chunk_size +1} ---\n")
        chunk = b64_data[i : i + chunk_size]
        qr = qrcode.QRCode()
        qr.add_data(chunk)
        qr.print_ascii(invert=True)  # 在控制台打印二维码

        # 可以加入延时，确保录屏每帧都能记录到
        time.sleep(0.1)

filepath = "/secret"

print("begin output for 3s after")

time.sleep(3)

encode_file_to_terminal_qr(filepath)
```

### analysis: 无法获得的秘密 (command 2)

明明看到一个简直是秒解的编码形式，但为什么传不上去，多洗爹 总之试了一下15min用模拟键盘输入的方法传base64文件传不了500k这样的数据，纯传需要45min左右 所以最后还是只传了一个45k的qrcode的python库，base64之后大小58k，大概四分钟能传上去，然后将文件转化三千五百左右的二维码录屏解码得到文件，正好快到十五分钟，真是极极又限限啊 模拟键盘输入的方法还会时不时出现输入错位的情况，很申必，还得时不时sleep一下防止太快催人跑，做得很折磨

```python
# decoder
import cv2
from pyzbar.pyzbar import decode
from PIL import Image
import base64
import numpy as np

def extract_qr_data_from_video(video_path, output_file):
    # 初始化视频读取对象
    cap = cv2.VideoCapture(video_path)

    last_data = None  # 保存上一个QR码内容
    last_image = None
    output_data = []  # 收集非重复的QR码内容

    frame_count = 0
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        # 转换帧为灰度图像以便解析QR码
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        # 假设 gray 是当前帧，last_image 是上一帧
        if last_image is not None:
            diff = cv2.absdiff(gray, last_image)  # 计算两帧的绝对差异
            non_zero_diff = np.count_nonzero(diff)  # 计算非零差异的像素数
            ratio = non_zero_diff / gray.size
            last_image = gray

            if ratio < 0.1:
                frame_count += 1
                continue
        else:
            last_image = gray

        pil_img = Image.fromarray(gray)

        # 解析QR码
        decoded_objects = decode(gray)

        # 如果检测到QR码
        if decoded_objects:
            qr_data = decoded_objects[0].data.decode("utf-8")

            # 若当前QR码内容与上次不同，添加到输出列表
            if qr_data != last_data:
                output_data.append(qr_data)
                last_data = qr_data  # 更新last_data
                print(f"Frame {frame_count}: QR data added.")
            else:
                print(f"Frame {frame_count}: Duplicate QR data skipped.")

        frame_count += 1

    cap.release()

    # 将收集的所有QR码数据连接成完整的Base64字符串
    full_b64_data = ''.join(output_data)

    # Base64解码并保存为原始文件
    binary_data = base64.b64decode(full_b64_data)
    with open(output_file, "wb") as f:
        f.write(binary_data)

    print(f"File has been reconstructed and saved as {output_file}")

video_path = "/hackergame/无法获得的秘密/QQ2024118-164211_1.mp4" # 没错是qq录屏
output_file = "/hackergame/无法获得的秘密/output.jpg"
extract_qr_data_from_video(video_path, output_file)
```

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/鸟桃/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/鸟桃/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
