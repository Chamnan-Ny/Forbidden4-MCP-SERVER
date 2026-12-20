# git object

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8D71997A83BEBB2A`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/yezhiyi9670/git-object/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/yezhiyi9670/git-object/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

关键词：Git、孤儿节点 按题目描述，包含 flag 的提交已经从仓库中删掉了，不能再从历史中找到。然而，删除提交只是将节点标记为删除，并且从树中切掉，使其称为“孤儿节点”，并不会立即删掉相关的节点和对象。下一次执行 git prune 时，无用的节点才会被彻底删除。 于是，上网搜索“git restore orphan”，就可以找到手把手教操作的文章。照着做： 已经找到了一个孤儿节点，并成功确认了相关信息。继续操作，将提交检出到一个新的 flag 分支。 此时观察检出的 README.md，即可找到包含 flag 的注释。

## Concept

关键词：Git、孤儿节点 按题目描述，包含 flag 的提交已经从仓库中删掉了，不能再从历史中找到。然而，删除提交只是将节点标记为删除，并且从树中切掉，使其称为“孤儿节点”，并不会立即删掉相关的节点和对象。下一次执行 git prune 时，无用的节点才会被彻底删除。 于是，上网搜索“git restore orphan”，就可以找到手把手教操作的文章。照着做： 已经找到了一个孤儿节点，并成功确认了相关信息。继续操作，将提交检出到一个新的 flag 分支。 此时观察检出的 README.md，即可找到包含 flag 的注释。

## Objective

Reproduce the documented solution for git object and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 尝试与解决
- 尝试与解决 (command 2)
- 尝试与解决 (command 3)
- Flag

## Tools

file, git

## Phases

### analysis: 尝试与解决

关键词：Git、孤儿节点 按题目描述，包含 flag 的提交已经从仓库中删掉了，不能再从历史中找到。然而，删除提交只是将节点标记为删除，并且从树中切掉，使其称为“孤儿节点”，并不会立即删掉相关的节点和对象。下一次执行 git prune 时，无用的节点才会被彻底删除。 于是，上网搜索“git restore orphan”，就可以找到手把手教操作的文章。照着做： 已经找到了一个孤儿节点，并成功确认了相关信息。继续操作，将提交检出到一个新的 flag 分支。 此时观察检出的 README.md，即可找到包含 flag 的注释。

```bash
git fsck --lost-found
Checking object directories: 100% (256/256), done.
Checking objects: 100% (177/177), done.
dangling commit 505e1a3f446c23f31807a117e860f57cb5b5bb79
git cat-file -p 505e1a3f446c23f31807a117e860f57cb5b5bb79
tree 738cad0f94e7a927d5ff69d8d94763df30652d3f
parent 15fd0a13eb46c39f34cfc0dfb4757ad23a23d026
author some_english_postgraduate  1698307060 +0800
committer some_english_postgraduate  1698307060 +0800

Trim trailing spaces
```

### analysis: 尝试与解决 (command 2)

关键词：Git、孤儿节点 按题目描述，包含 flag 的提交已经从仓库中删掉了，不能再从历史中找到。然而，删除提交只是将节点标记为删除，并且从树中切掉，使其称为“孤儿节点”，并不会立即删掉相关的节点和对象。下一次执行 git prune 时，无用的节点才会被彻底删除。 于是，上网搜索“git restore orphan”，就可以找到手把手教操作的文章。照着做： 已经找到了一个孤儿节点，并成功确认了相关信息。继续操作，将提交检出到一个新的 flag 分支。 此时观察检出的 README.md，即可找到包含 flag 的注释。

```bash
git checkout -b flag 505e1a3f446c23f31807a117e860f57cb5b5bb79
```

### analysis: 尝试与解决 (command 3)

关键词：Git、孤儿节点 按题目描述，包含 flag 的提交已经从仓库中删掉了，不能再从历史中找到。然而，删除提交只是将节点标记为删除，并且从树中切掉，使其称为“孤儿节点”，并不会立即删掉相关的节点和对象。下一次执行 git prune 时，无用的节点才会被彻底删除。 于是，上网搜索“git restore orphan”，就可以找到手把手教操作的文章。照着做： 已经找到了一个孤儿节点，并成功确认了相关信息。继续操作，将提交检出到一个新的 flag 分支。 此时观察检出的 README.md，即可找到包含 flag 的注释。

Documented artifact:
Author
  
  
  
    Introduction to Machine Learning

### flag_recovery: Flag

There's always a regret pill in Git. 在 Git 里做错操作，例如误删东西，（几乎）总是有后悔药吃的。

Documented artifact:
TheRe5_@lwAy5_a_R3GreT_pi1l_1n_G1t

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/yezhiyi9670/git-object/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/yezhiyi9670/git-object/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
