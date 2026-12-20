# Docker for Everyone

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-844EF04A42CC24BF`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: official/Docker for Everyone/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/official/Docker%20for%20Everyone/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：general 题目分值：150 X 是实验室机器的管理员，为了在保证安全的同时让同学们都用上 docker，他把同学的账号加入了 docker 用户组，这样就不需要给同学 sudo 权限了！ 但果真如此吗？ 提供的环境会自动登录低权限的 hg 用户。登录后的提示信息显示了如何在该环境中使用 docker。读取 /flag（注意其为软链接）获取 flag。 题目环境运行 15 分钟后会自动关闭。 你可以在下面列出的两种方法中任选其一来连接题目： 点击下面的「打开/下载题目」按钮通过网页终端与远程交互。如果采用这种方法，在正常情况下，你不需要手动输入 token。 在 Linux、macOS、WSL 或 Git Bash 等本地终端中使用 stty raw -echo; nc {target_ip} 10338; stty sane 命令来连接题目。如果采用这种方法，你必须手动输入 token（复制粘贴也可）。注意，输入的 token 不会被显示，输入结束后按 Ctrl-J 即可开始题目。 无论采用哪种方法连接题目，启动题目均需要数秒时间，出现黑屏是正常现象，请耐心等待。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？

## Concept

题目分类：general 题目分值：150 X 是实验室机器的管理员，为了在保证安全的同时让同学们都用上 docker，他把同学的账号加入了 docker 用户组，这样就不需要给同学 sudo 权限了！ 但果真如此吗？ 提供的环境会自动登录低权限的 hg 用户。登录后的提示信息显示了如何在该环境中使用 docker。读取 /flag（注意其为软链接）获取 flag。 题目环境运行 15 分钟后会自动关闭。 你可以在下面列出的两种方法中任选其一来连接题目： 点击下面的「打开/下载题目」按钮通过网页终端与远程交互。如果采用这种方法，在正常情况下，你不需要手动输入 token。 在 Linux、macOS、WSL 或 Git Bash 等本地终端中使用 stty raw -echo; nc {target_ip} 10338; stty sane 命令来连接题目。如果采用这种方法，你必须手动输入 token（复制粘贴也可）。注意，输入的 token 不会被显示，输入结束后按 Ctrl-J 即可开始题目。 无论采用哪种方法连接题目，启动题目均需要数秒时间，出现黑屏是正常现象，请耐心等待。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？

## Objective

Reproduce the documented solution for Docker for Everyone and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题解
- 题解 (command 2)

## Tools

netcat, git, docker

## Phases

### analysis: 题解

这题是 @zzh1996 的 idea，我负责实现。Docker 在配置的时候，很多人为了方便，会把自己加到 docker 的用户组里面，这么做在单人的环境下问题倒也不太大，但是在多人使用的服务器的场景下，这样做就有很大的问题，因为 docker 用户组和 root 事实上是等价的，本题也在尝试证明这一点。 解法很简单，在打开之后等待 alpine 开机，然后把 rootfs 挂（bind mount）进要运行的容器里即可： 那么实际的 rootfs 就在 /outside 目录，注意 /flag 是个软链接，所以实际上 flag 位于 /outside/dev/shm/flag。如果希望能直接读根目录的软链接的话，得设置一下 IPC 模式为 host，这样的话主机和容器的 /dev/shm 就共享了： 于是 flag 就在 /dev/shm/flag，可以直接读 /outside/flag 获取。 那么如果希望在保证安全的前提下让服务器的各个用户都能用上容器该怎么办？近年来流行的办法是启用 user namespace，然后配置 rootless container。虽然 user

```bash
docker run -it --rm -v /:/outside alpine
```

### analysis: 题解 (command 2)

这题是 @zzh1996 的 idea，我负责实现。Docker 在配置的时候，很多人为了方便，会把自己加到 docker 的用户组里面，这么做在单人的环境下问题倒也不太大，但是在多人使用的服务器的场景下，这样做就有很大的问题，因为 docker 用户组和 root 事实上是等价的，本题也在尝试证明这一点。 解法很简单，在打开之后等待 alpine 开机，然后把 rootfs 挂（bind mount）进要运行的容器里即可： 那么实际的 rootfs 就在 /outside 目录，注意 /flag 是个软链接，所以实际上 flag 位于 /outside/dev/shm/flag。如果希望能直接读根目录的软链接的话，得设置一下 IPC 模式为 host，这样的话主机和容器的 /dev/shm 就共享了： 于是 flag 就在 /dev/shm/flag，可以直接读 /outside/flag 获取。 那么如果希望在保证安全的前提下让服务器的各个用户都能用上容器该怎么办？近年来流行的办法是启用 user namespace，然后配置 rootless container。虽然 user

```bash
docker run -it --rm --ipc=host -v /:/outside alpine
```

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `official/Docker for Everyone/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/official/Docker%20for%20Everyone/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
