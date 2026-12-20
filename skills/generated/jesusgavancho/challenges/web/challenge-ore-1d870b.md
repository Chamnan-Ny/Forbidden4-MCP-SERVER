---
id: challenge-ore-1d870b
name: Ore
description: 经过分析，本附件主要提供了两个开源项目的文件 grafana Linux-CatScale grafana 的文件位于 .\usr\share\grafana 文件夹内，有以下文件 D:. ├─.cache - 缓存 ├─.config │ └─lxc - lxc 配置文件 ├─.gnupg - gnupg 配置文件 │ └─private-keys-v1.d ├─.local │ └─share │ └─nano ├─bin - grafana 二进制程序 ├─conf - grafana 配置文件 │ └─provisioning - 各个组件的配置文件 │ ├─access-control │ ├─dashboards │ ├─datasources │ ├─notifiers │ └─plugins ├─data - grafana 数据存放目录 │ ├─csv │ ├─log - grafana 日志目录 │ ├─plugins │ └─png ├─plugins-bundled - 插件目录 │ └─internal │ └─input-datasource │ └─img ├─public - grafana 服务端 web 相关文件 └─scripts - grafana 启动脚本 d---- 2022/11/24 23:01 Docker d---- 2022/1
category: web
triggers: [ore, path_traversal, ctf 11]
tools: [curl, wget, python, openssl, docker, sherlock]
artifacts: [.log]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-ctf11-110322baa324
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Ore

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-110322baa324.json` (`TECH-D56475EE3AD777BB`)
**Source validation:** `imported`

## When to use

- Ore
- path_traversal
- CTF 11

## Steps

### 1. 题目附件讲解

经过分析，本附件主要提供了两个开源项目的文件 grafana Linux-CatScale grafana 的文件位于 .\usr\share\grafana 文件夹内，有以下文件 D:. ├─.cache - 缓存 ├─.config │ └─lxc - lxc 配置文件 ├─.gnupg - gnupg 配置文件 │ └─private-keys-v1.d ├─.local │ └─share │ └─nano ├─bin - grafana 二进制程序 ├─conf - grafana 配置文件 │ └─provisioning - 各个组件的配置文件 │ ├─access-control │ ├─dashboards │ ├─datasources │ ├─notifiers │ └─plugins ├─data - grafana 数据存放目录 │ ├─csv │ ├─log - grafana 日志目录 │ ├─plugins │ └─png ├─plugins-bundled - 插件目录 │ └─internal │ └─input-datasource │ └─img Documented artifact: Mode LastWriteTime Length Name ---- ------------- ------ ---- d---- 2022/11/24 23:53 .cache d---- 2022/11/24 23:53 .config d---- 2022/11/24 23:53 .gnupg d---- 2022/11/24 23:53 .local d---- 2022/11/24 23:53 bin d---- 2022/11/24 23:53 conf d---- 2022/11/24 23:53 data d---- 2022/11/24 23:53 plugins-bundled d---- 2022/11/24 23:53 public d---- 2022/11/24 23:53 scripts ----- 2022/11/24 23:53 3348 .bash_history ----- 2022/11/24 23:53 66 .selected_editor ----- 2022/11/24 23:53 8809

**Expected:** `Linux-CatScale` 的文件位于 `catscale_ip-172-31-13-147-20221124-1501.tar.gz` 压缩包内，解压后得到 ... 借由关键词搜索，可以确定是 grafana 的漏洞，漏洞编号 ... ::: 首先，先使用 python 脚本筛选一下 web 访问的路径 ... 经过筛选，可以得到 ip 数据的集合 ... 得到以下 ip 的集合 ... 同时，对 `syslog` 文件进行分析，查找其中可能存在的攻击行为，发现以下 ip ... 最终整合上面分析出来的信息，得到最终答案 ... 定位到 ... 看到以下日志

### 2. 题目附件讲解 (command 2)

经过分析，本附件主要提供了两个开源项目的文件 grafana Linux-CatScale grafana 的文件位于 .\usr\share\grafana 文件夹内，有以下文件 D:. ├─.cache - 缓存 ├─.config │ └─lxc - lxc 配置文件 ├─.gnupg - gnupg 配置文件 │ └─private-keys-v1.d ├─.local │ └─share │ └─nano ├─bin - grafana 二进制程序 ├─conf - grafana 配置文件 │ └─provisioning - 各个组件的配置文件 │ ├─access-control │ ├─dashboards │ ├─datasources │ ├─notifiers │ └─plugins ├─data - grafana 数据存放目录 │ ├─csv │ ├─log - grafana 日志目录 │ ├─plugins │ └─png ├─plugins-bundled - 插件目录 │ └─internal │ └─input-datasource │ └─img

**Expected:** `Linux-CatScale` 的文件位于 `catscale_ip-172-31-13-147-20221124-1501.tar.gz` 压缩包内，解压后得到 ... 借由关键词搜索，可以确定是 grafana 的漏洞，漏洞编号 ... ::: 首先，先使用 python 脚本筛选一下 web 访问的路径 ... 经过筛选，可以得到 ip 数据的集合 ... 得到以下 ip 的集合 ... 同时，对 `syslog` 文件进行分析，查找其中可能存在的攻击行为，发现以下 ip ... 最终整合上面分析出来的信息，得到最终答案 ... 定位到 ... 看到以下日志

### 3. 题目附件讲解 (command 3)

经过分析，本附件主要提供了两个开源项目的文件 grafana Linux-CatScale grafana 的文件位于 .\usr\share\grafana 文件夹内，有以下文件 D:. ├─.cache - 缓存 ├─.config │ └─lxc - lxc 配置文件 ├─.gnupg - gnupg 配置文件 │ └─private-keys-v1.d ├─.local │ └─share │ └─nano ├─bin - grafana 二进制程序 ├─conf - grafana 配置文件 │ └─provisioning - 各个组件的配置文件 │ ├─access-control │ ├─dashboards │ ├─datasources │ ├─notifiers │ └─plugins ├─data - grafana 数据存放目录 │ ├─csv │ ├─log - grafana 日志目录 │ ├─plugins │ └─png ├─plugins-bundled - 插件目录 │ └─internal │ └─input-datasource │ └─img Documented artifact: 由于 `Linux-CatScale` 会对一些目录下的文件进行压缩处理，所以开始处理之前先对每个文件夹下的压缩文件进行解压缩处理 ## Task 1 > 哪个 CVE 导致了 EC2 的初始妥协？ 在 `.\grafana\data\log\grafana.log.2022-11-18.001` 文件中，发现以下记录

**Expected:** `Linux-CatScale` 的文件位于 `catscale_ip-172-31-13-147-20221124-1501.tar.gz` 压缩包内，解压后得到 ... 借由关键词搜索，可以确定是 grafana 的漏洞，漏洞编号 ... ::: 首先，先使用 python 脚本筛选一下 web 访问的路径 ... 经过筛选，可以得到 ip 数据的集合 ... 得到以下 ip 的集合 ... 同时，对 `syslog` 文件进行分析，查找其中可能存在的攻击行为，发现以下 ip ... 最终整合上面分析出来的信息，得到最终答案 ... 定位到 ... 看到以下日志

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
