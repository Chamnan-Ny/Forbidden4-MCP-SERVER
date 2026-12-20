# Ore

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D56475EE3AD777BB`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Sherlocks/Ore/index.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Sherlocks/Ore/index.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** CTF 11
**Difficulty:** 

## Description

经过分析，本附件主要提供了两个开源项目的文件 grafana Linux-CatScale grafana 的文件位于 .\usr\share\grafana 文件夹内，有以下文件 D:. ├─.cache - 缓存 ├─.config │ └─lxc - lxc 配置文件 ├─.gnupg - gnupg 配置文件 │ └─private-keys-v1.d ├─.local │ └─share │ └─nano ├─bin - grafana 二进制程序 ├─conf - grafana 配置文件 │ └─provisioning - 各个组件的配置文件 │ ├─access-control │ ├─dashboards │ ├─datasources │ ├─notifiers │ └─plugins ├─data - grafana 数据存放目录 │ ├─csv │ ├─log - grafana 日志目录 │ ├─plugins │ └─png ├─plugins-bundled - 插件目录 │ └─internal │ └─input-datasource │ └─img ├─public - grafana 服务端 web 相关文件 └─scripts - grafana 启动脚本 d---- 2022/11/24 23:01 Docker d---- 2022/11/24 23:02 Logs d---- 2022/11/24 23:08 Misc d---- 2022/11/24 23:07 Persistence d---- 2022/11/24 23:0

## Concept

经过分析，本附件主要提供了两个开源项目的文件 grafana Linux-CatScale grafana 的文件位于 .\usr\share\grafana 文件夹内，有以下文件 D:. ├─.cache - 缓存 ├─.config │ └─lxc - lxc 配置文件 ├─.gnupg - gnupg 配置文件 │ └─private-keys-v1.d ├─.local │ └─share │ └─nano ├─bin - grafana 二进制程序 ├─conf - grafana 配置文件 │ └─provisioning - 各个组件的配置文件 │ ├─access-control │ ├─dashboards │ ├─datasources │ ├─notifiers │ └─plugins ├─data - grafana 数据存放目录 │ ├─csv │ ├─log - grafana 日志目录 │ ├─plugins │ └─png ├─plugins-bundled - 插件目录 │ └─internal │ └─input-datasource │ └─img ├─public - grafana 服务端 web 相关文件 └─scripts - grafana 启动脚本 d---- 2022/11/24 23:01 Docker d---- 2022/11/24 23:02 Logs d---- 2022/11/24 23:08 Misc d---- 2022/11/24 23:07 Persistence d---- 2022/11/24 23:0

## Objective

Reproduce the documented solution for Ore and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题目附件讲解
- 题目附件讲解 (command 2)
- 题目附件讲解 (command 3)

## Tools

curl, wget, python, openssl, docker, sherlock

## Phases

### analysis: 题目附件讲解

经过分析，本附件主要提供了两个开源项目的文件 grafana Linux-CatScale grafana 的文件位于 .\usr\share\grafana 文件夹内，有以下文件 D:. ├─.cache - 缓存 ├─.config │ └─lxc - lxc 配置文件 ├─.gnupg - gnupg 配置文件 │ └─private-keys-v1.d ├─.local │ └─share │ └─nano ├─bin - grafana 二进制程序 ├─conf - grafana 配置文件 │ └─provisioning - 各个组件的配置文件 │ ├─access-control │ ├─dashboards │ ├─datasources │ ├─notifiers │ └─plugins ├─data - grafana 数据存放目录 │ ├─csv │ ├─log - grafana 日志目录 │ ├─plugins │ └─png ├─plugins-bundled - 插件目录 │ └─internal │ └─input-datasource │ └─img

Documented artifact:
Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
d----          2022/11/24    23:53                .cache
d----          2022/11/24    23:53                .config
d----          2022/11/24    23:53                .gnupg
d----          2022/11/24    23:53                .local
d----          2022/11/24    23:53                bin
d----          2022/11/24    23:53                conf
d----          2022/11/24    23:53                data
d----          2022/11/24    23:53                plugins-bundled
d----          2022/11/24    23:53                public
d----          2022/11/24    23:53                scripts
-----          2022/11/24    23:53           3348 .bash_history
-----          2022/11/24    23:53             66 .selected_editor
-----          2022/11/24    23:53           8809 .viminfo
-----          2022/11/24    23:53              5 VERSION

**Expected:** `Linux-CatScale` 的文件位于 `catscale_ip-172-31-13-147-20221124-1501.tar.gz` 压缩包内，解压后得到
...
借由关键词搜索，可以确定是 grafana 的漏洞，漏洞编号
...
:::

首先，先使用 python 脚本筛选一下 web 访问的路径
...
经过筛选，可以得到 ip 数据的集合
...
得到以下 ip 的集合
...
同时，对 `syslog` 文件进行分析，查找其中可能存在的攻击行为，发现以下 ip
...
最终整合上面分析出来的信息，得到最终答案
...
定位到
...
看到以下日志

### analysis: 题目附件讲解 (command 2)

经过分析，本附件主要提供了两个开源项目的文件 grafana Linux-CatScale grafana 的文件位于 .\usr\share\grafana 文件夹内，有以下文件 D:. ├─.cache - 缓存 ├─.config │ └─lxc - lxc 配置文件 ├─.gnupg - gnupg 配置文件 │ └─private-keys-v1.d ├─.local │ └─share │ └─nano ├─bin - grafana 二进制程序 ├─conf - grafana 配置文件 │ └─provisioning - 各个组件的配置文件 │ ├─access-control │ ├─dashboards │ ├─datasources │ ├─notifiers │ └─plugins ├─data - grafana 数据存放目录 │ ├─csv │ ├─log - grafana 日志目录 │ ├─plugins │ └─png ├─plugins-bundled - 插件目录 │ └─internal │ └─input-datasource │ └─img

**Expected:** `Linux-CatScale` 的文件位于 `catscale_ip-172-31-13-147-20221124-1501.tar.gz` 压缩包内，解压后得到
...
借由关键词搜索，可以确定是 grafana 的漏洞，漏洞编号
...
:::

首先，先使用 python 脚本筛选一下 web 访问的路径
...
经过筛选，可以得到 ip 数据的集合
...
得到以下 ip 的集合
...
同时，对 `syslog` 文件进行分析，查找其中可能存在的攻击行为，发现以下 ip
...
最终整合上面分析出来的信息，得到最终答案
...
定位到
...
看到以下日志

### analysis: 题目附件讲解 (command 3)

经过分析，本附件主要提供了两个开源项目的文件 grafana Linux-CatScale grafana 的文件位于 .\usr\share\grafana 文件夹内，有以下文件 D:. ├─.cache - 缓存 ├─.config │ └─lxc - lxc 配置文件 ├─.gnupg - gnupg 配置文件 │ └─private-keys-v1.d ├─.local │ └─share │ └─nano ├─bin - grafana 二进制程序 ├─conf - grafana 配置文件 │ └─provisioning - 各个组件的配置文件 │ ├─access-control │ ├─dashboards │ ├─datasources │ ├─notifiers │ └─plugins ├─data - grafana 数据存放目录 │ ├─csv │ ├─log - grafana 日志目录 │ ├─plugins │ └─png ├─plugins-bundled - 插件目录 │ └─internal │ └─input-datasource │ └─img

Documented artifact:
由于 `Linux-CatScale` 会对一些目录下的文件进行压缩处理，所以开始处理之前先对每个文件夹下的压缩文件进行解压缩处理

## Task 1

> 哪个 CVE 导致了 EC2 的初始妥协？

在 `.\grafana\data\log\grafana.log.2022-11-18.001` 文件中，发现以下记录

**Expected:** `Linux-CatScale` 的文件位于 `catscale_ip-172-31-13-147-20221124-1501.tar.gz` 压缩包内，解压后得到
...
借由关键词搜索，可以确定是 grafana 的漏洞，漏洞编号
...
:::

首先，先使用 python 脚本筛选一下 web 访问的路径
...
经过筛选，可以得到 ip 数据的集合
...
得到以下 ip 的集合
...
同时，对 `syslog` 文件进行分析，查找其中可能存在的攻击行为，发现以下 ip
...
最终整合上面分析出来的信息，得到最终答案
...
定位到
...
看到以下日志

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Sherlocks/Ore/index.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Sherlocks/Ore/index.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
