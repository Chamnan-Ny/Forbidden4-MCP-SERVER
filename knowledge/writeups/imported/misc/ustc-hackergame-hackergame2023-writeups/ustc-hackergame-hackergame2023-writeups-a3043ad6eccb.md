# 惜字如金 2.0

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-69A4B71C5BD615FF`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: official/惜字如金 2.0/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/official/惜字如金%202.0/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

A program for printing th flag of this chaleng has been procesed through XZRJification and packed into th atachment. Al you need to do is to retriev th program output.

## Concept

A program for printing th flag of this chaleng has been procesed through XZRJification and packed into th atachment. Al you need to do is to retriev th program output.

## Objective

Reproduce the documented solution for 惜字如金 2.0 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题解
- 题解 (command 2)
- 解法一：穷举
- 解法二：推理

## Tools

python

## Phases

### analysis: 题解

这道题有两种不同的预期解法，一种基于穷举，一种基于推理。 首先观察题目给出的「源代码」（print_flag.py），不难注意到以下五行： cod_dict（实为 code_dict，以下简称「码表」）的每个元素都看起来有 23 个字符，但后面的代码提醒我们实际上有 24 个： 说明码表的每个元素都有一个字符被惜字如金化去掉了。根据惜字如金化的规则，我们可以得知被去掉的字符一定位于辅音字母后面，并按照两条原则分别得知： 第一原则：如果后面不再是字母，则该辅音字母后面可能是 e 或者 E。 第二原则：该辅音字母后面可能是其本身的小写或大写形式。 我们需要做的就是找到被去掉的字符，以及它所在的位置。事实证明，位置其实比字符本身是什么更关键。

```python
cod_dict += ['nymeh1niwemflcir}echaet']
cod_dict += ['a3g7}kidgojernoetlsup?h']
cod_dict += ['ulw!f5soadrhwnrsnstnoeq']
cod_dict += ['ct{l-findiehaai{oveatas']
cod_dict += ['ty9kxborszstguyd?!blm-p']
```

### analysis: 题解 (command 2)

这道题有两种不同的预期解法，一种基于穷举，一种基于推理。 首先观察题目给出的「源代码」（print_flag.py），不难注意到以下五行： cod_dict（实为 code_dict，以下简称「码表」）的每个元素都看起来有 23 个字符，但后面的代码提醒我们实际上有 24 个： 说明码表的每个元素都有一个字符被惜字如金化去掉了。根据惜字如金化的规则，我们可以得知被去掉的字符一定位于辅音字母后面，并按照两条原则分别得知： 第一原则：如果后面不再是字母，则该辅音字母后面可能是 e 或者 E。 第二原则：该辅音字母后面可能是其本身的小写或大写形式。 我们需要做的就是找到被去掉的字符，以及它所在的位置。事实证明，位置其实比字符本身是什么更关键。

```python
check_equals(set(len(s) for s in cod_dict), {24})
```

### analysis: 解法一：穷举

确定了每一个可能被被去掉的字符及其位置后，我们就可以通过穷举找到结果： 在命题人的笔记本电脑（Intel(R) Core(TM) i7-9750H CPU @ 2.60GHz）上，得到结果大约需要 2 分钟时间。 注意第二个判断的条件：它不仅要求最后一个字符是 }，还要求了这个字符只出现一次。

```python
#!/usr/bin/python3

from itertools import product

consonants = 'bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ'
letters = consonants + 'aeiouAEIOU'

def recover(chars):
    results = []
    for i in range(0, len(chars)):
        if chars[i] in consonants:
            results.append(chars[:i] + chars[i].lower() + chars[i:])
            results.append(chars[:i] + chars[i].upper() + chars[i:])
            if i == len(chars) - 1 or chars[i + 1] not in letters:
                results.append(chars[:i] + 'e' + chars[i:])
                results.append(chars[:i] + 'E' + chars[i:])
    return results

flag_collection = set([])
choice_indexes = [53, 41, 85, 109, 75, 1, 33, 48, 77, 90,
                  17, 118, 36, 25, 13, 89, 90, 3, 63, 25,
                  31, 77, 27, 60, 3, 118, 24, 62, 54, 61,
                  25, 63, 77, 36, 5, 32, 60, 67, 113, 28]

for choice in product(recover('nymeh1niwemflcir}echaet'),
                      recover('a3g7}kidgojernoetlsup?h'),
                      recover('ulw!f5soadrhwnrsnstnoeq'),
                      recover('ct{l-findiehaai{oveatas'),
                      recover('ty9kxborszstguyd?!blm-p')):
    chars = [choice[c // 24][c % 24] for c in choice_indexes]
    if chars[:5] == ['f', 'l', 'a', 'g', '{'] and chars[-1] == '}':
        if '}' not in chars[5:-1]: flag_collection.add(''.join(chars))

for flag in flag_collection: print(flag)
```

### analysis: 解法二：推理

那是否有办法不通过编写计算机程序得到结果呢？答案是肯定的。 总的来说，输出一共 40 个字符，满足条件的输出共有三个要求： 输出字符 0-4 分别是 <REDACTED_FLAG> 字符 39 是 } 我们先从输出字符 0 开始。在定义码表的五个元素中，输出字符 0 对应码表第三个元素的字符 5（53）。然而，第三个元素惜字如金化后的字符 5 是 5，字符 4 才是 f，这说明被惜字如金化的字符在字符 4 前——这样才能把 f 顺延到惜字如金化前的字符 5 的位置。这样做带来了一个确定的事情，就是：惜字如金化前 f 及之后的字符已经全部确定了，我们简记为： 然后是输出字符 1，它对应码表第二个元素的字符 17（41）。第二个元素惜字如金化后的字符 17 正是 l，这说明被惜字如金化的字符在字符 17 后——惜字如金化前第二个元素我们确定如下： 对输出字符 2-4 及 39 能够得到以下的结果： 还有大量的字符我们仍然没有头绪。但实质上第一行仍然可以确定很多字符——这是由输出字符 10 确定的，它对应码表第一个元素的字符 17（17）。我们注意到第一个元素惜字如金化后的字符 17

Documented artifact:
*****f5soadrhwnrsnstnoeq

### analysis: 解法二：推理 (command 2)

那是否有办法不通过编写计算机程序得到结果呢？答案是肯定的。 总的来说，输出一共 40 个字符，满足条件的输出共有三个要求： 输出字符 0-4 分别是 <REDACTED_FLAG> 字符 39 是 } 我们先从输出字符 0 开始。在定义码表的五个元素中，输出字符 0 对应码表第三个元素的字符 5（53）。然而，第三个元素惜字如金化后的字符 5 是 5，字符 4 才是 f，这说明被惜字如金化的字符在字符 4 前——这样才能把 f 顺延到惜字如金化前的字符 5 的位置。这样做带来了一个确定的事情，就是：惜字如金化前 f 及之后的字符已经全部确定了，我们简记为： 然后是输出字符 1，它对应码表第二个元素的字符 17（41）。第二个元素惜字如金化后的字符 17 正是 l，这说明被惜字如金化的字符在字符 17 后——惜字如金化前第二个元素我们确定如下： 对输出字符 2-4 及 39 能够得到以下的结果： 还有大量的字符我们仍然没有头绪。但实质上第一行仍然可以确定很多字符——这是由输出字符 10 确定的，它对应码表第一个元素的字符 17（17）。我们注意到第一个元素惜字如金化后的字符 17

Documented artifact:
a3g7}kidgojernoetl******

### analysis: 解法二：推理 (command 3)

那是否有办法不通过编写计算机程序得到结果呢？答案是肯定的。 总的来说，输出一共 40 个字符，满足条件的输出共有三个要求： 输出字符 0-4 分别是 <REDACTED_FLAG> 字符 39 是 } 我们先从输出字符 0 开始。在定义码表的五个元素中，输出字符 0 对应码表第三个元素的字符 5（53）。然而，第三个元素惜字如金化后的字符 5 是 5，字符 4 才是 f，这说明被惜字如金化的字符在字符 4 前——这样才能把 f 顺延到惜字如金化前的字符 5 的位置。这样做带来了一个确定的事情，就是：惜字如金化前 f 及之后的字符已经全部确定了，我们简记为： 然后是输出字符 1，它对应码表第二个元素的字符 17（41）。第二个元素惜字如金化后的字符 17 正是 l，这说明被惜字如金化的字符在字符 17 后——惜字如金化前第二个元素我们确定如下： 对输出字符 2-4 及 39 能够得到以下的结果： 还有大量的字符我们仍然没有头绪。但实质上第一行仍然可以确定很多字符——这是由输出字符 10 确定的，它对应码表第一个元素的字符 17（17）。我们注意到第一个元素惜字如金化后的字符 17

Documented artifact:
************************
a3g7}kidgojernoetl******
*****f5soadrhwnrsnstnoeq
***{l-findiehaai{oveatas
*************guyd?!blm-p

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `official/惜字如金 2.0/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/official/惜字如金%202.0/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
