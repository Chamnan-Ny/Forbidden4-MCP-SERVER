# Hackergame 2022 Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-099507249A40C31E`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: players/Testla/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/Testla/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

开赛立马点开。看到 0 秒已经不指望能画出来了，打开开发者工具随便画画提交，发现就在 URL query string 里。修改 URL 再次访问即可。 <REDACTED_FLAG>

## Concept

开赛立马点开。看到 0 秒已经不指望能画出来了，打开开发者工具随便画画提交，发现就在 URL query string 里。修改 URL 再次访问即可。 <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Hackergame 2022 Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 家目录里的秘密
- LaTeX 机器人
- 微积分计算小练习
- 传达不到的文件

## Tools

netcat, objdump, file, ghidra, strace, z3

## Phases

### analysis: 家目录里的秘密

先 grep 一下看看，得到第一个 flag。 然后下载了 VSCode portable，把数据迁移过去一顿翻，无果。看 .bash_history 有配置过 rclone。打开 .config/rclone/rclone.conf 里面是一个 FTP 配置。复制配置用 rclone 连不上，我原来还以为 example.com 真的有 ftp 服务。那 flag 应该就是 FTP 密码了，想到抓包看，但感觉有点麻烦。发现有人发了 golang 代码 ，找个 playground 执行一下就行。 <REDACTED_FLAG>

```bash
grep -r "<REDACTED_FLAG>"
.config/Code/User/History/2f23f721/DUGV.c:// <REDACTED_FLAG>
```

### analysis: LaTeX 机器人

搜索一下然后提交试试（ <REDACTED_FLAG> <REDACTED_FLAG>

Documented artifact:
\<REDACTED_FLAG>
\catcode`\#=12 \catcode`\_=12 \<REDACTED_FLAG>

### analysis: 微积分计算小练习

先走一遍流程，然后看代码可以知道 flag 在 cookies 里，程序会提取并返回元素的内容。 观察成绩 URL，里面的 result 是分数 + ":" + 名字，所以就是要控制的这个 result 来修改元素了。先尝试了 ，发现通过 innerHTML 添加的不会被执行。 iframe 猜想读不到父页面的 cookies 没有尝试（后来看群发现是可以的）。看到可以用 的 onerror ，在浏览器实验一下就成功了。 <REDACTED_FLAG>

Documented artifact:
:nobody

### analysis: 传达不到的文件

打开网页终端，藏有 flag 的两个文件确实没有权限。有 busybox， 好消息是有很多重要目录都有权限。ldconfig -p 看了一下，libc 确实可写，配合 suid 的 chall 可以为所欲为。但自己编译 libc 还是有点麻烦，而且也不知道 chall 调用了哪个函数，先试试 preload。复习一下 TLPI 42 章，LD_PRELOAD 确实对 suid 程序无效，但 /etc/ld.so.preload 可以。编译一个动态库，base64 上传，设置 preload 再运行 chall，就能拿到两个 flag。 <REDACTED_FLAG> <REDACTED_FLAG>

```bash
gcc -shared -fPIC h.c -o h.so
base64 h.so
vi b
base64 -d b > h.so
echo /h.so > /etc/ld.so.preload
```

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `players/Testla/README.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/Testla/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
