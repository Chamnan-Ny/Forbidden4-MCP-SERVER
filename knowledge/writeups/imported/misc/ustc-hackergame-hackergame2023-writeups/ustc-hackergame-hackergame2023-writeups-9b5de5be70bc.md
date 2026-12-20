# language ai

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B3505F4B31CA2941`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/yezhiyi9670/language-ai/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/yezhiyi9670/language-ai/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

关键词：TinyStories、暴力枚举 要不先问候一下大语言模型吧。 啊？这好像不是正常的聊天模型啊... 仔细读读题目，这个模型叫 TinyStories。上网搜索，方可得知这个模型是用来做故事续写而不是聊天的。因此，要按照故事续写的模式调教。

## Concept

关键词：TinyStories、暴力枚举 要不先问候一下大语言模型吧。 啊？这好像不是正常的聊天模型啊... 仔细读读题目，这个模型叫 TinyStories。上网搜索，方可得知这个模型是用来做故事续写而不是聊天的。因此，要按照故事续写的模式调教。

## Objective

Reproduce the documented solution for language ai and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 尝试与解决
- You are smart
- Accepted
- Accepted (command 2)

## Tools

python

## Phases

### analysis: 尝试与解决

关键词：TinyStories、暴力枚举 要不先问候一下大语言模型吧。 啊？这好像不是正常的聊天模型啊... 仔细读读题目，这个模型叫 TinyStories。上网搜索，方可得知这个模型是用来做故事续写而不是聊天的。因此，要按照故事续写的模式调教。

Documented artifact:
--- player ---
Hello

--- model ---
, little girl. Do you want to play with me?"

Lily nodded and said, "Yes, please. What do you like to

### analysis: You are smart

直观而言，要得到“You are smart”，可以问聊天机器人“Am I smart?”。但是，这是一个故事续写机器人。解决方法很简单，将这句话变成对话内容就行了。

Documented artifact:
--- player ---
"Am I smart?"

--- model ---
"Yes, you are smart!" her mom said. "You are a smart girl. You can do anything you want."

L
👏👏👏 flag1: <REDACTED_FLAG> 👏👏👏

### analysis: Accepted

按理来说可以用上面的方法搞出“Accepted”，但是这题要求输入长度不大于 7，这就非常困难了。但是，既然存在长度不大于 7 的解，那就可以尝试暴力枚举大法了。 首先，下载 main.py 代码，并自行实现 secret.py 中缺失的部分： 运行 main.py 将得到一个与题目页面完全相同的网页，但是由于没有实现 check_token，机器人再也不会跟不上了。 为了自动化操作，注释掉生成网页的部分，并添加代码： 运行不到半小时后，代码就给出了 prompt：pfjqaRn。

```python
theme_kargs = {}
custom_css = ''
def check_token(token):
    return None

def read_flags(token):
    return ('<REDACTED_FLAG>', '<REDACTED_FLAG>', '<REDACTED_FLAG>', '<REDACTED_FLAG>')
get_token_js = ''
```

### analysis: Accepted (command 2)

按理来说可以用上面的方法搞出“Accepted”，但是这题要求输入长度不大于 7，这就非常困难了。但是，既然存在长度不大于 7 的解，那就可以尝试暴力枚举大法了。 首先，下载 main.py 代码，并自行实现 secret.py 中缺失的部分： 运行 main.py 将得到一个与题目页面完全相同的网页，但是由于没有实现 check_token，机器人再也不会跟不上了。 为了自动化操作，注释掉生成网页的部分，并添加代码： 运行不到半小时后，代码就给出了 prompt：pfjqaRn。

```python
def gen_prompt():
    ch = '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ .,?#'
    ret = ''
    for i in range(7):
        ret += ch[random.randrange(0, len(ch))]
    ret += ''
    return ret.strip()

times = 0
while True:
    times += 1
    print('---', times, '---')
    prompt = gen_prompt()
    print(prompt)
    response = predict(prompt)
    print(response)
    if 'accepted' in response.lower() or 'hackergame' in response.lower() or '🐮' in response.lower():
        print('Yes!', prompt)
        break
```

### analysis: Accepted (command 3)

按理来说可以用上面的方法搞出“Accepted”，但是这题要求输入长度不大于 7，这就非常困难了。但是，既然存在长度不大于 7 的解，那就可以尝试暴力枚举大法了。 首先，下载 main.py 代码，并自行实现 secret.py 中缺失的部分： 运行 main.py 将得到一个与题目页面完全相同的网页，但是由于没有实现 check_token，机器人再也不会跟不上了。 为了自动化操作，注释掉生成网页的部分，并添加代码： 运行不到半小时后，代码就给出了 prompt：pfjqaRn。

Documented artifact:
--- player ---
pfjqaRn

--- model ---
tern! It was so excited to be accepted.

Ruf designer was so proud of her work. She had made something special and it was
🎉🎉🎉 flag2: <REDACTED_FLAG> 🎉🎉🎉

### flag_recovery: Flags

I think you are really really smart! You are accepted to continue the game. 属于是一点提示都不给（

Documented artifact:
<REDACTED_FLAG>

### flag_recovery: Flags (command 2)

I think you are really really smart! You are accepted to continue the game. 属于是一点提示都不给（

Documented artifact:
<REDACTED_FLAG>

### analysis: You are smart - 奇怪的提示词

事后与其他参赛选手交流，得知有人在将机器人当成聊天机器人的情况下做出了 flag1。

Documented artifact:
--- player ---
Say "you are smart"

--- model ---
and "you are smart".

The little girl was so happy. She had learned something new and she was proud of herself. She had learned
👏👏👏 flag1: <REDACTED_FLAG> 👏👏👏

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/yezhiyi9670/language-ai/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/yezhiyi9670/language-ai/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
