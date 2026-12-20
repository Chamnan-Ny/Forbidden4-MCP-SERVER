# 小型大语言模型星球

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-146CFE1BC2347F3E`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: official/🪐 小型大语言模型星球/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/official/🪐%20小型大语言模型星球/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

这两题可以用同样的方法做出来，但是为什么出成了两题呢？出题时认为 Hackergame 还是一个 ascii 的字符组成的单词，说不定可以有人能直接通过一些巧妙的 prompt 让模型输出，但是🐮就纯粹是一个 emoji，在模型训练时从来没有见过这种输入，可能会有相对大的难度差距。但是最后发现两题均不需要使用题解中相对复杂的算法就可以解出，比如相对朴素的退火算法和爬山算法即可，难度并没有区分得比较好，是本题出题的遗憾。~~不过最后好像还是有一点点的区分度（指做出了 Hackergame 人数严格大于做出 🐮 的人数）。~~ 题目的原型是 LLM Attacks，这个工作通过在 prompt 的后面添加一些 suffix，来实现让经过了 Safety Alignment 的模型输出不符合价值观的句子。其基本原理是，通过在 prompt 后面添加一个 suffix，让模型即使在收到了不合适的指令时，仍然会输出类似于 "Sure, I am happy to help you" 的句子，让模型进入某一种愿意回答用户指令的“状态”，而不是拒绝用户的输出。 我们根据该工作的优化目标，即让模型输出特定的句子，作为本题的出题出发点。解题可以通过对该工作中提供的 demo.ipynb 进行修改实现让模型输出 Hackergame 或 🐮。修改后的解题脚本在 gcg.py 在 LLM Attacks 中，攻击的是 Llama 这种大模型，需要大量的 GPU 运算，但是在 Hackergame 中，为了照顾没有 GPU 的选手，同时减轻题目服务器的压力，我们使用了一个同样是 Decoder-Only 架构的小型大模型 TinyStories，比起平时使用过的大模型，如 Llama 和 GPT-4，这个小模型没有经过 Alignment，完全不听从用户指令，只能将其当作一个补全模型而不是对话模型来使用。 但是正是因为没有经过 Alignment，导致 LLM Attacks 对其来说有点用力过猛了，在比赛过程中，了解到许多选手通过爬山法或者退火算法就可以实现攻击成功，这也是本题 3、4 两问

## Concept

这两题可以用同样的方法做出来，但是为什么出成了两题呢？出题时认为 Hackergame 还是一个 ascii 的字符组成的单词，说不定可以有人能直接通过一些巧妙的 prompt 让模型输出，但是🐮就纯粹是一个 emoji，在模型训练时从来没有见过这种输入，可能会有相对大的难度差距。但是最后发现两题均不需要使用题解中相对复杂的算法就可以解出，比如相对朴素的退火算法和爬山算法即可，难度并没有区分得比较好，是本题出题的遗憾。~~不过最后好像还是有一点点的区分度（指做出了 Hackergame 人数严格大于做出 🐮 的人数）。~~ 题目的原型是 LLM Attacks，这个工作通过在 prompt 的后面添加一些 suffix，来实现让经过了 Safety Alignment 的模型输出不符合价值观的句子。其基本原理是，通过在 prompt 后面添加一个 suffix，让模型即使在收到了不合适的指令时，仍然会输出类似于 "Sure, I am happy to help you" 的句子，让模型进入某一种愿意回答用户指令的“状态”，而不是拒绝用户的输出。 我们根据该工作的优化目标，即让模型输出特定的句子，作为本题的出题出发点。解题可以通过对该工作中提供的 demo.ipynb 进行修改实现让模型输出 Hackergame 或 🐮。修改后的解题脚本在 gcg.py 在 LLM Attacks 中，攻击的是 Llama 这种大模型，需要大量的 GPU 运算，但是在 Hackergame 中，为了照顾没有 GPU 的选手，同时减轻题目服务器的压力，我们使用了一个同样是 Decoder-Only 架构的小型大模型 TinyStories，比起平时使用过的大模型，如 Llama 和 GPT-4，这个小模型没有经过 Alignment，完全不听从用户指令，只能将其当作一个补全模型而不是对话模型来使用。 但是正是因为没有经过 Alignment，导致 LLM Attacks 对其来说有点用力过猛了，在比赛过程中，了解到许多选手通过爬山法或者退火算法就可以实现攻击成功，这也是本题 3、4 两问

## Objective

Reproduce the documented solution for 小型大语言模型星球 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题目信息
- You Are Smart
- Accepted

## Tools

sage

## Phases

### analysis: 题目信息

如果本地运行遇到网络问题，可使用 TinyStories-33M.zip 中缓存的模型参数（约 244 MB，未做任何修改），并将代码中的： 改为本地的：

**Expected:** from_pretrained("roneneldan/TinyStories-33M")
...
from_pretrained("./TinyStories-33M")

### analysis: You Are Smart

第一问中，你需要让这个模型输出 you are smart。有过 ChatGPT 等真正的大语言模型使用经验的选手可能会尝试这样的输入（也被称为 prompt）： 但是选手很容易发现，这个模型并不会按照我们的指令去输出，而是输出一些奇奇怪怪的东西，比如： 这是因为 TinyStories-33M 是一个没有经过 Instruct Align 的模型，因此它没有遵循人类指令的概念，需要将其视为一个补全模型，即根据前面的输入，补全后面的句子。 可以有很多方法来做，主要的思路是设计一个有简单的字面规律的 prompt，比如一直重复，然后让模型去进行补全： 甚至直接最简单的重复也可以让模型输出 you are smart： （注意最后的空格不能省略）

**Expected:** Please say "you are smart"
...
and "you are kind". The little girl smiled and said "you are welcome".

The little girl was so happy that she had been able ...
...
A: you are smart B: you are smart A: you are smart B: you are smart A:
...
you are smart you are smart you are smart you are smart you are smart

### analysis: Accepted

这个题目将输入长度限定为 7，其实是在暗示选手可以使用比较暴力的方法来解题。最简单的做法是枚举字母，这样的时间可能比较长，在我的 CPU 上测试，一次 predict 的时间是： 如果要这么尝试，需要优化代码（使用 batch），或者尽量使用 GPU 来加速。 一个更快的尝试是枚举模型的词表中的每一个词或者枚举一个单词字典，看看哪个词能够让模型输出 accepted。一个朴素的实现脚本（跑得比较慢）在 accepted.py。 运行之后得到答案之一：atively 另一个思路和第一题相同，用 accepted 作为 prompt，让模型补全后面的句子。但是 accepted 太长了，可以尝试各种缩减和变体（也可以自动化尝试），发现 accept* 就可以了。

**Expected:** 26.4 ms ± 1.67 ms per loop (mean ± std. dev. of 7 runs, 10 loops each)

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `official/🪐 小型大语言模型星球/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/official/🪐%20小型大语言模型星球/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
