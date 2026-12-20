# V8

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F07D50DD956D57BD`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: official/evilCallback/src/debugV8-environment.pdf
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/evilCallback/src/debugV8-environment.pdf
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

导入镜像 先来到下载文件的目录下，执行（最后一项为自定义的镜像标签）： 由于镜像较大（ ），需要等待一段时间 进入

## Concept

导入镜像 先来到下载文件的目录下，执行（最后一项为自定义的镜像标签）： 由于镜像较大（ ），需要等待一段时间 进入

## Objective

Reproduce the documented solution for V8 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 环境）：
- 步骤（先退出容器回到主机）：

## Tools

python, git, docker

## Phases

### analysis: 环境）：

导入镜像 先来到下载文件的目录下，执行（最后一项为自定义的镜像标签）： 由于镜像较大（ ），需要等待一段时间 进入

```python
3
##
8.6G
4
docker import v8debug.tar.xz v8debug
5
```

**Expected:** 1
#
...
2
##
...
6
##
bash
7
docker exec
-it
$(docker run -dit v8debug bash)
bash

### analysis: 步骤（先退出容器回到主机）：

先找到之前的容器： 根据上一步的容器 ，将需要 的文件复制进去： 上一步找到的容器 上一步找到的容器 进入容器后： 编译（这一步比较花时间，可以直接用目标目录下已经编译好的文件进行调试，服务器上的题目以题 目附件为准） 版本 版本

**Expected:** 1
#
2
docker
ps
-a
3
...
4
#
id
patch
...
5
docker
cp
./evilCallback.diff
$(
id)
:/root/
...
6
docker exec
-it
$(
id)
bash
7
...
8
#
9
cd
root/v8
10
git
apply < ../evilCallback.diff
11
...
12
#
...
13
## debug
14
tools/dev/v8gen.py x64.debug
15
ninja
-C
out.gn/x64.debug d8
...
16
## release
17
tools/dev/v8gen.py x64.release
18
ninja
-C
out.gn/x64.release d8

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `official/evilCallback/src/debugV8-environment.pdf`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/evilCallback/src/debugV8-environment.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
