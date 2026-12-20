# Docker for Everyone Plus

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E5E988FC4634511E`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: official/Docker for Everyone Plus/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/Docker%20for%20Everyone%20Plus/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：general 题目分值：No Enough Privilege（200）+ Unbreakable!（200） X 是实验室机器的管理员，为了在保证安全的同时让同学们都用上 Docker，之前他直接将同学的用户加入 docker 组，但在去年参加了信息安全大赛之后，他发现将用户加入 docker 用户组相当于给了 root 权限。于是他想到了一个好方法，只授予普通用户使用 sudo 运行特定 Docker 命令的权限，这样就不需要给同学完整的 sudo 权限，也不用将同学加入 docker 组了！ 但果真如此吗？ 本题有两个小题。 可以使用 {target_ip} 的 10338 端口或 这个链接 访问第一小题。 可以使用 {target_ip} 的 10340 端口或 这个链接 访问第二小题。 提供的环境会自动登录低权限的 user 用户。登录后可以通过特定的 sudo docker 命令使用 Docker，通过 sudo -l 可以查看允许提权执行的命令。读取 /flag（注意其为软链接）获取 flag。 提供的环境中有 rz 命令，可以使用 ZMODEM 接收文件。 题目环境运行 15 分钟后会自动关闭。 你可以在下面列出的两种方法中任选其一来连接题目： 点击上面的链接，通过网页终端与远程交互。如果采用这种方法，在正常情况下，你不需要手动输入 token。 在 Linux、macOS、WSL 或 Git Bash 等本地终端中使用 stty raw -echo; nc {target_ip} 10338; stty sane（第一小题）或 stty

## Concept

题目分类：general 题目分值：No Enough Privilege（200）+ Unbreakable!（200） X 是实验室机器的管理员，为了在保证安全的同时让同学们都用上 Docker，之前他直接将同学的用户加入 docker 组，但在去年参加了信息安全大赛之后，他发现将用户加入 docker 用户组相当于给了 root 权限。于是他想到了一个好方法，只授予普通用户使用 sudo 运行特定 Docker 命令的权限，这样就不需要给同学完整的 sudo 权限，也不用将同学加入 docker 组了！ 但果真如此吗？ 本题有两个小题。 可以使用 {target_ip} 的 10338 端口或 这个链接 访问第一小题。 可以使用 {target_ip} 的 10340 端口或 这个链接 访问第二小题。 提供的环境会自动登录低权限的 user 用户。登录后可以通过特定的 sudo docker 命令使用 Docker，通过 sudo -l 可以查看允许提权执行的命令。读取 /flag（注意其为软链接）获取 flag。 提供的环境中有 rz 命令，可以使用 ZMODEM 接收文件。 题目环境运行 15 分钟后会自动关闭。 你可以在下面列出的两种方法中任选其一来连接题目： 点击上面的链接，通过网页终端与远程交互。如果采用这种方法，在正常情况下，你不需要手动输入 token。 在 Linux、macOS、WSL 或 Git Bash 等本地终端中使用 stty raw -echo; nc {target_ip} 10338; stty sane（第一小题）或 stty

## Objective

Reproduce the documented solution for Docker for Everyone Plus and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- No Enough Privilege
- No Enough Privilege (command 2)
- Unbreakable!

## Tools

netcat, git, docker

## Phases

### privilege_escalation: No Enough Privilege

这个小题很简单，观察 sudo -l 的输出，发现 user 用户可以执行 docker image load，但 docker run 不能指定 root 用户，因此只需要制作自定义镜像，在其中嵌入合适的具有 SUID 的程序用来提权即可。下面的 Dockerfile 构建了一个简单的镜像。 然后将该镜像导出后使用 ZModem 上传至环境，执行 sudo docker image load 导入，最后执行并把主机 / 挂入容器，提权即可获得 flag。

Documented artifact:
FROM docker.io/library/alpine:latest

RUN apk add --no-cache su-exec && \
    chmod +s /sbin/su-exec

### privilege_escalation: No Enough Privilege (command 2)

这个小题很简单，观察 sudo -l 的输出，发现 user 用户可以执行 docker image load，但 docker run 不能指定 root 用户，因此只需要制作自定义镜像，在其中嵌入合适的具有 SUID 的程序用来提权即可。下面的 Dockerfile 构建了一个简单的镜像。 然后将该镜像导出后使用 ZModem 上传至环境，执行 sudo docker image load 导入，最后执行并把主机 / 挂入容器，提权即可获得 flag。

```bash
docker run --rm -u 1000:1000 -it --privileged -v /:/host:ro (image name)
exec su-exec root /bin/ash
cat /host/flag
```

### analysis: Unbreakable!

这个小题稍微增加了一些限制，从 sudo -l 可以看出 docker run 命令必须带上 --security-opt=no-new-privileges 参数，因此不能在容器内提权。但注意到 mount 的输出中 /var/lib/docker 挂载点没有 nodev 选项，而 flag 又位于 /dev/vdb，具有固定的设备号，因此我们可以加载一个带对应设备文件，且该文件所有者为 1000:1000 的镜像来读取 flag。 然而，Docker 采用了 cgroup 进行资源限制，其中 Device Controller 阻止容器访问未经授权的设备，同时也可以注意到，运行带 --privileged 或 --device 的 Docker 命令是被禁止的，因此无法从容器内读取 flag。但我们可以另辟蹊径，procfs 中提供了一个“穿越点”，即 /proc//root，可以用于访问对应进程的挂载命名空间的根目录，而 sudo docker run 启动的容器是以 user 的 UID 执行的，因此 user 可以访问主机上 procfs 中容器内进程的目录。所以只需要预制一

Documented artifact:
FROM docker.io/library/alpine:latest

RUN mknod /flag b 253 16 && \
    chown 1000:1000 /flag

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `official/Docker for Everyone Plus/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/Docker%20for%20Everyone%20Plus/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
