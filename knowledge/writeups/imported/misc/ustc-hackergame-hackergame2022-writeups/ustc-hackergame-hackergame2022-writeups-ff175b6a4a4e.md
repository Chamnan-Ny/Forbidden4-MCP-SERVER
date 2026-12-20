# 猫咪问答喵

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6E7A9696C0A5DEE5`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: official/猫咪问答喵/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/猫咪问答喵/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：general 题目分值：一半的题目喵（100）+ 全部的题目喵（200） 参加猫咪问答喵，参加喵咪问答谢谢喵。 提示：解出谜题不需要是科大在校学生。解题遇到困难？你可以参考以下题解： 2018 年猫咪问答题解 2020 年猫咪问答++ 题解 2021 年猫咪问答 Pro Max 题解 如果你在解出本题的过程中遇到困难，那么可以先尝试后面的题目，不必按顺序做题。 补充说明 1：第 5 小题的答案中，域名的字母共有 6 个，各不相同，该域名于 1996 年创建。

## Concept

题目分类：general 题目分值：一半的题目喵（100）+ 全部的题目喵（200） 参加猫咪问答喵，参加喵咪问答谢谢喵。 提示：解出谜题不需要是科大在校学生。解题遇到困难？你可以参考以下题解： 2018 年猫咪问答题解 2020 年猫咪问答++ 题解 2021 年猫咪问答 Pro Max 题解 如果你在解出本题的过程中遇到困难，那么可以先尝试后面的题目，不必按顺序做题。 补充说明 1：第 5 小题的答案中，域名的字母共有 6 个，各不相同，该域名于 1996 年创建。

## Objective

Reproduce the documented solution for 猫咪问答喵 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题解
- 题解 (command 2)
- 题解 (command 3)

## Tools

git

## Phases

### analysis: 题解

今年的猫咪问答题目难度不高，并且提供了总共答对题目的数量，因此直接搜索或者爆破都很方便。 1. 中国科学技术大学 NEBULA 战队（USTC NEBULA）是于何时成立的喵？ 提示：格式为 YYYY-MM，例如 2038 年 1 月即为 2038-01。 搜索「中国科学技术大学 NEBULA 战队」，可以搜索到新闻稿《中国科学技术大学星云（Nebula）战队在第六届强网杯再创佳绩》，在新闻稿的最后： 中国科学技术大学“星云战队（Nebula）”成立于2017年3月，“星云”一词来自…… 得到答案为 2017-03。 2. 2022 年 9 月，中国科学技术大学学生 Linux 用户协会（LUG @ USTC）在科大校内承办了软件自由日活动。除了专注于自由撸猫的主会场之外，还有一些和技术相关的分会场（如闪电演讲 Lightning Talk）。其中在第一个闪电演讲主题里，主讲人于 slides 中展示了一张在 GNOME Wayland 下使用 Wayland 后端会出现显示问题的 KDE 程序截图，请问这个 KDE 程序的名字是什么？ 提示：英文单词，首字母大写，其他字母小写。 LU

```c
#include 

int main(int argc, char **argv) {
    printf("argc: %d\n", argc);
    printf("argv[0]: %s\n", argv[0]);
    printf("argv[1]: %s\n", argv[1]);
    return 0;
}
```

**Expected:** [956141.320366] process 'host' launched './guest' with NULL argv: empty string added

### analysis: 题解 (command 2)

今年的猫咪问答题目难度不高，并且提供了总共答对题目的数量，因此直接搜索或者爆破都很方便。 1. 中国科学技术大学 NEBULA 战队（USTC NEBULA）是于何时成立的喵？ 提示：格式为 YYYY-MM，例如 2038 年 1 月即为 2038-01。 搜索「中国科学技术大学 NEBULA 战队」，可以搜索到新闻稿《中国科学技术大学星云（Nebula）战队在第六届强网杯再创佳绩》，在新闻稿的最后： 中国科学技术大学“星云战队（Nebula）”成立于2017年3月，“星云”一词来自…… 得到答案为 2017-03。 2. 2022 年 9 月，中国科学技术大学学生 Linux 用户协会（LUG @ USTC）在科大校内承办了软件自由日活动。除了专注于自由撸猫的主会场之外，还有一些和技术相关的分会场（如闪电演讲 Lightning Talk）。其中在第一个闪电演讲主题里，主讲人于 slides 中展示了一张在 GNOME Wayland 下使用 Wayland 后端会出现显示问题的 KDE 程序截图，请问这个 KDE 程序的名字是什么？ 提示：英文单词，首字母大写，其他字母小写。 LU

```c
#include 

int main(void) {
    execve("./guest", NULL, NULL);
    return 1;
}
```

**Expected:** [956141.320366] process 'host' launched './guest' with NULL argv: empty string added

### analysis: 题解 (command 3)

今年的猫咪问答题目难度不高，并且提供了总共答对题目的数量，因此直接搜索或者爆破都很方便。 1. 中国科学技术大学 NEBULA 战队（USTC NEBULA）是于何时成立的喵？ 提示：格式为 YYYY-MM，例如 2038 年 1 月即为 2038-01。 搜索「中国科学技术大学 NEBULA 战队」，可以搜索到新闻稿《中国科学技术大学星云（Nebula）战队在第六届强网杯再创佳绩》，在新闻稿的最后： 中国科学技术大学“星云战队（Nebula）”成立于2017年3月，“星云”一词来自…… 得到答案为 2017-03。 2. 2022 年 9 月，中国科学技术大学学生 Linux 用户协会（LUG @ USTC）在科大校内承办了软件自由日活动。除了专注于自由撸猫的主会场之外，还有一些和技术相关的分会场（如闪电演讲 Lightning Talk）。其中在第一个闪电演讲主题里，主讲人于 slides 中展示了一张在 GNOME Wayland 下使用 Wayland 后端会出现显示问题的 KDE 程序截图，请问这个 KDE 程序的名字是什么？ 提示：英文单词，首字母大写，其他字母小写。 LU

```bash
./host
argc: 1
argv[0]:
argv[1]: (null)
```

**Expected:** [956141.320366] process 'host' launched './guest' with NULL argv: empty string added

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `official/猫咪问答喵/README.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/猫咪问答喵/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
