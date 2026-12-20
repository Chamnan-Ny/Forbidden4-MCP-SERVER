# wp

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-71D44214F1EC0837`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/huayi/wp.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/huayi/wp.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

紧张刺激的Hackergame2023结束了，第一次打hackergame，最后也拿到了自己十分满意的成绩当前分数：3750， 总排名：142 / 2386 写在这个仓库的wp是我做出来的题目 更多的wp和题目讨论会发布在我的博客上huayi's blog 还有我的笔记里huayi's notebook 欢迎来访！不然我的博客要变成单机游戏了😭

## Concept

紧张刺激的Hackergame2023结束了，第一次打hackergame，最后也拿到了自己十分满意的成绩当前分数：3750， 总排名：142 / 2386 写在这个仓库的wp是我做出来的题目 更多的wp和题目讨论会发布在我的博客上huayi's blog 还有我的笔记里huayi's notebook 欢迎来访！不然我的博客要变成单机游戏了😭

## Objective

Reproduce the documented solution for wp and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 组委会模拟器
- 惜字如金 2.0
- 惜字如金 2.0 (command 2)
- Accepted

## Tools

python, file, git, docker

## Phases

### analysis: 组委会模拟器

可以进化成为高频率星人后再申请组委会 如果进化失败，可以使用人类的javascript脚本

```js
setInterval(function() {
  var x = document.getElementsByClassName("fakeqq-message__bubble");
  for (var i = 0; i < x.length; i++) {
    var content = x[i].textContent;
    if (content.search(/hack\[/) != -1) {
      console.log(content);
      x[i].click();    
    }
  }
}, 1500);
```

### analysis: 惜字如金 2.0

根据代码后面提示，每行应有24个字符，而原来每行只有23个，说明被惜字如金优化了 根据flag{}的格式恢复数据 运行得到flag

```py
cod_dict += ['nymeh1niwemflcir}echaet']
    cod_dict += ['a3g7}kidgojernoetlsup?h']
    cod_dict += ['ulw!f5soadrhwnrsnstnoeq']
    cod_dict += ['ct{l-findiehaai{oveatas']
    cod_dict += ['ty9kxborszstguyd?!blm-p']
```

### analysis: 惜字如金 2.0 (command 2)

根据代码后面提示，每行应有24个字符，而原来每行只有23个，说明被惜字如金优化了 根据flag{}的格式恢复数据 运行得到flag

```py
cod_dict += ['nymeh1niwemflcir}echaete']
    cod_dict += ['a3g7}kidgojernoetlsup?he']
    cod_dict += ['ulw!ff5soadrhwnrsnstnoeq']
    cod_dict += ['ctt{l-findiehaai{oveatas']
    cod_dict += ['ty9kxborszstgguyd?!blm-p']
```

### analysis: Accepted

Python脚本随机爆破七位英文字母或六位英文字母 运气好爆破成功了，爆破出来的结果应该不尽相同 prompt: vffwmi output: accepted the cone and was so happy. She thanked the man and ran off with her cone. The cone was so delicious and she was so

```py
from transformers import AutoModelForCausalLM, AutoTokenizer, GenerationConfig

model = AutoModelForCausalLM.from_pretrained("roneneldan/TinyStories-33M")

tokenizer = AutoTokenizer.from_pretrained("EleutherAI/gpt-neo-125M")

import random

def generate_random_str(randomlength=16):
  random_str =''
  base_str ='abcdefghigklmnopqrstuvwxyz'
  length =len(base_str) -1
  for i in range(randomlength):
    random_str +=base_str[random.randint(0, length)]
  return random_str

if __name__ == '__main__':

    for i in range(10000):
        prompt = generate_random_str(6)
        # prompt = "Am I smart?"
        input_ids = tokenizer.encode(prompt, return_tensors="pt")

        # Generate completion
        output = model.generate(input_ids, max_length = 1000, num_beams=1)

        # Decode the completion
        output_text = tokenizer.decode(output[0], skip_special_tokens=True)

        # Print the generated text
        if "accepted" in output_text:
            print(i, "-> OK")
            print("prompt: ", prompt)
            print("output: ", output_text)
            break
        else:
            print(i, "-> no")
            print("prompt: ", prompt)
```

**Expected:** output: accepted the cone and was so happy.

### analysis: 🪐 流式星球

Python脚本读取二进制到flag.mp4 先尝试几个宽和高，失败后人肉调频发现w=1708，h=1708时出现了4列多行的画面 于是w=1708/4=427得到正常一帧图片的宽，最后在视频中得到flag

```py
import cv2
import numpy as np
import time

for w in range(1500, 2000):
    print("w = ", w)
    h = w
    num = int(135146688 / w / h / 3)
    # 打开二进制文件
    f = open('video.bin', 'rb')

    # 创建VideoWriter对象
    out = cv2.VideoWriter('output.mp4', cv2.VideoWriter_fourcc(*"mp4v"), num, (w, h), True)

    # 循环读取二进制数据，并转换为图像
    for i in range(0, num):
    # 读取一帧的字节数
        data = f.read(w*h*3)
        # 如果没有数据，则退出循环
        if not data:
            break
        # 将字节数据转换为一维数组
        arr = np.frombuffer(data, dtype=np.uint8)
        # 将一维数组转换为三维图像
        img = arr.reshape(w, h, 3)
        # 将图像写入视频文件
        out.write(img)

    # 释放资源
    f.close()
    out.release()

    time.sleep(3)
```

### flag_recovery: 为什么要打开 /flag 😡(1/2)

想过打包main和动态链接库（但没用） 想过在根目录写入动态链接库（但Read Only） 想过运行时改变环境变量LD_PRELOAD（但已经迟了） 最后居然是静态链接直接绕过了函数

```c
#include
#include

int is_flag(const char *pathname) {
    return 0;
}

int main()
{
  // Read Only, open flag  
  printf("where is flag:");
  FILE *fp;
  char buffer[100];

  fp = fopen("/flag", "rw");

  if (fp == NULL) {
      printf("no\n");
      return;
  }

  while (fgets(buffer, 100, fp) != NULL) {
      printf("%s", buffer);
  }

  fclose(fp);  

  return 0;
}
```

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/huayi/wp.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/huayi/wp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
