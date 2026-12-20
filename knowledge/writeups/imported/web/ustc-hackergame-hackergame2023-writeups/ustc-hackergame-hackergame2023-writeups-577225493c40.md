# 猫咪小测

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-36CE634FECEFD0C4`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: official/猫咪小测/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/official/猫咪小测/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：general 题目分值：及格喵（100）+ 满分喵（150） 注意看，这只可爱的橙猫猫叫小喵。 只要有阳光的地方就能见到它的身影，只要有鱼干的地方就能听到它的喵声。但今天的小喵有些不同，它的眼神充满了紧张与期待，因为一年一度的风云际会，大师喵主办的全校猫咪小测马上就要开始了。 「在科大，即使身为猫咪，也要兼备充分的科大常识、扎实的数理基础、以及独立的科研能力」大师喵蹲坐在主席台上，目光炯炯。 小喵乖巧地坐在课桌前，爪子紧按着用来答题的鼠标，似乎一松开鼠标就会自己溜走一样。 不得不承认，这场小测并不容易。 「生而为猫，我很抱歉」 后排传来了一声沮丧而近乎绝望的呜咽，应该是今年刚入校的少年喵。本就有着比众喵更小的年龄，其当年足可引以为傲的天赋在科大里却也算不上什么，于是每次测验都只能位居末流。 小喵还没来得及回头，大师喵「噌」地一下从讲台上腾跃而下，扑到后排那名猫咪的身前，用舌头细细梳理这名猫咪的后颈上的绒毛。 「不可以这样说哦，静心努力你也可以做出来的喵~」 啊，大师喵那一如既往的温柔。 少年喵非常感动。「嗯嗯我明白了。それなら別の言い方をしよう：猫として生まれて、すみません」 「给我好好做题（敲），不是要你换一种语言再说一遍啊（kusa）」 「不愧是大师喵」，小喵钦佩地望着大师喵的身影。 「这种说话还能带括号的技巧我也想学！」 提示：解出谜题不需要是科大在校猫咪。解题遇到困难？你可以参考以下题解： 2018 年猫咪问答题解 2020 年猫咪问答++ 题解 2021 年猫咪问答 Pro Max 题解 2022 年猫咪问答喵题解

## Concept

题目分类：general 题目分值：及格喵（100）+ 满分喵（150） 注意看，这只可爱的橙猫猫叫小喵。 只要有阳光的地方就能见到它的身影，只要有鱼干的地方就能听到它的喵声。但今天的小喵有些不同，它的眼神充满了紧张与期待，因为一年一度的风云际会，大师喵主办的全校猫咪小测马上就要开始了。 「在科大，即使身为猫咪，也要兼备充分的科大常识、扎实的数理基础、以及独立的科研能力」大师喵蹲坐在主席台上，目光炯炯。 小喵乖巧地坐在课桌前，爪子紧按着用来答题的鼠标，似乎一松开鼠标就会自己溜走一样。 不得不承认，这场小测并不容易。 「生而为猫，我很抱歉」 后排传来了一声沮丧而近乎绝望的呜咽，应该是今年刚入校的少年喵。本就有着比众喵更小的年龄，其当年足可引以为傲的天赋在科大里却也算不上什么，于是每次测验都只能位居末流。 小喵还没来得及回头，大师喵「噌」地一下从讲台上腾跃而下，扑到后排那名猫咪的身前，用舌头细细梳理这名猫咪的后颈上的绒毛。 「不可以这样说哦，静心努力你也可以做出来的喵~」 啊，大师喵那一如既往的温柔。 少年喵非常感动。「嗯嗯我明白了。それなら別の言い方をしよう：猫として生まれて、すみません」 「给我好好做题（敲），不是要你换一种语言再说一遍啊（kusa）」 「不愧是大师喵」，小喵钦佩地望着大师喵的身影。 「这种说话还能带括号的技巧我也想学！」 提示：解出谜题不需要是科大在校猫咪。解题遇到困难？你可以参考以下题解： 2018 年猫咪问答题解 2020 年猫咪问答++ 题解 2021 年猫咪问答 Pro Max 题解 2022 年猫咪问答喵题解

## Objective

Reproduce the documented solution for 猫咪小测 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题解
- 其他

## Tools

wget, python

## Phases

### analysis: 题解

今年猫咪问答四道题目的设计上目标明确：测试和培养选手的基本信息获取能力。四道题目对应了四个方面，校园生活、数理基础、动手能力和论文检索。虽然解出本题并不一定依赖如下条件，但是本题默认选手可以使用 Google，并且所在学校可以提供主流学术期刊会议论文的阅读权限。 1. 想要借阅世界图书出版公司出版的《A Classical Introduction To Modern Number Theory 2nd ed.》，应当前往中国科学技术大学西区图书馆的哪一层？ 搜索「中国科学技术大学西区图书馆」，前两条结果分别是 中国科学技术大学图书馆 和 西区图书馆简介。点开第一条结果，我们首先尝试在「检索馆藏纸本图书」处检索「A Classical Introduction To Modern Number Theory 2nd ed.」，发现无符合条件的书籍。注意到最后两个单词代表第二版，去掉后检索「A Classical Introduction To Modern Number Theory」的第一条结果即为符合题意的书籍。查看其馆藏信息，可以看到馆藏地在西区外文书库。将鼠标移上去可以看到悬浮

```bash
wget https://cdn.kernel.org/pub/linux/kernel/v6.x/linux-6.6.tar.xz
tar xvf linux-6.6.tar.xz && cd linux-6.6
# 使用图形界面配置内核需要安装 C 编译器以及一些额外的库
# sudo apt install libncurses-dev flex bison
make menuconfig
```

### analysis: 其他

@taoky: 关于第四题 第四题的源头是被最后砍掉的一道我出的题目（因为太简单 + 无聊，这道 Python 的沙箱题绕过太轻松了），原题目如下： 文案灵感来源于 Ruby on Rails 的作者 DHH 在 Turbo 中删除了所有的 TypeScript 代码。（~~DHH 祥子说？~~） 然后第一小题（预期解就是找到这篇论文，然后直接用里面的 payload）最后就变成了本次猫咪小测的第四题，当然不至于猫咪小测后端还跑个 mypy 看它崩不崩，所以就变成了文献搜索题。这道的文案梗也随之散落在了其他题目里面。 另外给大型 Python 项目加（能通过 mypy 检查的）类型标注确实是件头疼的事情： 「我……从没觉得写类型标注有意思过」*

Documented artifact:
# It's MyPY!!!!!

- 题目分类：general

- 题目分值：我不会再触发段错误了（150）+ 满脑子都只想着类型呢（150）

「我要把我们的 Python 代码库的类型标注全部删掉。」

「诶？」

「为什么？出什么事了吗？如果我们有不好的地方，可以改……」

「这是我自己的想法。」

「为什么……之前写类型标注多开心呀，你也说过之后也会写吧。」

「我没说过。」

「但是，提出要加类型标注的是你……」

「好好沟通一下，好吗？难得之前都挺开心的，你也这么觉得吧。」

「**我……从没觉得写类型标注有意思过。**」

---

第一小题中，
你需要给出能够让 mypy 1.5.1 段错误（Segmentation Fault）的 Python 代码。
代码会被 mypy 检查，但不会被执行。

第二小题中，
你需要给出在 strict 模式下能够通过 mypy 检查的代码。该代码会作为模块导入，执行时如果
判定脚本认为你的模块抛出了 `TypeError` 异常，则视为成功（具体信息详见题目附件）。

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `official/猫咪小测/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/official/猫咪小测/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
