# Git? Git!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C8CA873D9991DF3B`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: official/Git Git!/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/official/Git%20Git!/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：general 题目分值：150 图片使用 AI 技术生成，与真实人物无关。 「幸亏我发现了……」马老师长吁了一口气。 「马老师，发生甚么事了？」马老师的一位英国研究生问。 「刚刚一不小心，把 flag 提交到本地仓库里了。」马老师回答，「还好我发现了，撤销了这次提交，不然就惨了……」 「这样啊，那太好了。」研究生说。 马老师没想到的是，这位年轻人不讲武德，偷偷把他的本地仓库拷贝到了自己的电脑上，然后带出了实验室，想要一探究竟…… 打开/下载题目

## Concept

题目分类：general 题目分值：150 图片使用 AI 技术生成，与真实人物无关。 「幸亏我发现了……」马老师长吁了一口气。 「马老师，发生甚么事了？」马老师的一位英国研究生问。 「刚刚一不小心，把 flag 提交到本地仓库里了。」马老师回答，「还好我发现了，撤销了这次提交，不然就惨了……」 「这样啊，那太好了。」研究生说。 马老师没想到的是，这位年轻人不讲武德，偷偷把他的本地仓库拷贝到了自己的电脑上，然后带出了实验室，想要一探究竟…… 打开/下载题目

## Objective

Reproduce the documented solution for Git? Git! and recover the flag.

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

下载并解压附件，然后进入 ML-Course-Notes 目录。根据题目描述，首先使用 git reflog 查看完整的操作历史： 可以看到，clone 后最近的一次提交 hash 是 505e1a3，猜测这就是马老师~~故意~~不小心提交 flag 的 commit。使用 git reset 回退到这次提交： 查看 README.md 文件，发现 flag：

```bash
ubuntu@some-linux:/home/ubuntu/ML-Course-Notes$ git reflog
ea49f0c (HEAD -> main) HEAD@{0}: commit: Trim trailing spaces
15fd0a1 (origin/main, origin/HEAD) HEAD@{1}: reset: moving to HEAD~
505e1a3 HEAD@{2}: commit: Trim trailing spaces
15fd0a1 (origin/main, origin/HEAD) HEAD@{3}: clone: from https://github.com/dair-ai/ML-Course-Notes.git
```

### analysis: 题解 (command 2)

下载并解压附件，然后进入 ML-Course-Notes 目录。根据题目描述，首先使用 git reflog 查看完整的操作历史： 可以看到，clone 后最近的一次提交 hash 是 505e1a3，猜测这就是马老师~~故意~~不小心提交 flag 的 commit。使用 git reset 回退到这次提交： 查看 README.md 文件，发现 flag：

```bash
ubuntu@some-linux:/home/ubuntu/ML-Course-Notes$ git reset --hard 505e1a3
HEAD is now at 505e1a3 Trim trailing spaces
```

### analysis: 题解 (command 3)

下载并解压附件，然后进入 ML-Course-Notes 目录。根据题目描述，首先使用 git reflog 查看完整的操作历史： 可以看到，clone 后最近的一次提交 hash 是 505e1a3，猜测这就是马老师~~故意~~不小心提交 flag 的 commit。使用 git reset 回退到这次提交： 查看 README.md 文件，发现 flag：

```bash
ubuntu@some-linux:/home/ubuntu/ML-Course-Notes$ cat .\README.md
...
  
...
```

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `official/Git Git!/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/official/Git%20Git!/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
