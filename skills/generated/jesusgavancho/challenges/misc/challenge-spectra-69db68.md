---
id: challenge-spectra-69db68
name: Spectra
description: PORT STATE SERVICE VERSION 22/tcp open tcpwrapped 80/tcp open tcpwrapped 3306/tcp open tcpwrapped └─$ http get http://{target_ip}/ HTTP/1.1 200 OK Accept-Ranges: bytes Connection: keep-alive Content-Length: 283 Content-Type: text/html Date: Mon, 25 Mar 2024 15:24:15 GMT ETag: "6019d26f-11b" Last-Modified: Tue, 02 Feb 2021 22:30:07 GMT Server: nginx/1.17.4 Issue Tracking Until IT set up the Jira we can configure and use this for issue tracking. Software Issue Tracker Test [+] XML-RPC seems to be enabled: http://spectra.htb/main/xmlrpc.php [+] WordPress readme found: http://spectra.htb/main/read
category: misc
triggers: [spectra, general, ctf 11]
tools: [nmap, python, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-127ed5bac3b7
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Spectra

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-127ed5bac3b7.json` (`TECH-B47C86EC7E0F526D`)
**Source validation:** `imported`

## When to use

- Spectra
- general
- CTF 11

## Steps

### 1. nmap 信息搜集

PORT STATE SERVICE VERSION 22/tcp open tcpwrapped 80/tcp open tcpwrapped 3306/tcp open tcpwrapped └─$ http get http://{target_ip}/ HTTP/1.1 200 OK Accept-Ranges: bytes Connection: keep-alive Content-Length: 283 Content-Type: text/html Date: Mon, 25 Mar 2024 15:24:15 GMT ETag: "6019d26f-11b" Last-Modified: Tue, 02 Feb 2021 22:30:07 GMT Server: nginx/1.17.4 Issue Tracking Until IT set up the Jira we can configure and use this for issue tracking. Software Issue Tracker Test [+] XML-RPC seems to be Documented artifact: 然后继续访问 `http://spectra.htb/main/` ### Wordpress 漏扫 一眼 Wordpress 框架，上扫描器看看

**Expected:** ## Web service 尝试访问 ... 加入 hosts 记录 ... 经过尝试，数据库没有办法直接连接，此文件提供的凭据也没有办法直接登录 Wordpress 后台。经过在 Wordpress 前台进行搜集，发现用户 `administrator` ... ## User - nginx ... ### 环境探测 发现敏感凭据文件 ... 根据 `/home` 目录下的数据，推测为 `katie` 用户的凭据 ## User - katie ... ### flag - user ... ### 环境探测 ... ### initctl 利用 ... 对这个 `test2` 服务进行下手 ... 两个文件都是可控的，在这里选择控制服务配置文件 ... 然后启动服务 ... 成功执行恶意负载 ## User - root ... ### flag - root

### 2. nmap 信息搜集 (command 2)

PORT STATE SERVICE VERSION 22/tcp open tcpwrapped 80/tcp open tcpwrapped 3306/tcp open tcpwrapped └─$ http get http://{target_ip}/ HTTP/1.1 200 OK Accept-Ranges: bytes Connection: keep-alive Content-Length: 283 Content-Type: text/html Date: Mon, 25 Mar 2024 15:24:15 GMT ETag: "6019d26f-11b" Last-Modified: Tue, 02 Feb 2021 22:30:07 GMT Server: nginx/1.17.4 Issue Tracking Until IT set up the Jira we can configure and use this for issue tracking. Software Issue Tracker Test [+] XML-RPC seems to be Documented artifact: 没有发现有价值信息 ### 目录爆破 尝试目录扫描

**Expected:** ## Web service 尝试访问 ... 加入 hosts 记录 ... 经过尝试，数据库没有办法直接连接，此文件提供的凭据也没有办法直接登录 Wordpress 后台。经过在 Wordpress 前台进行搜集，发现用户 `administrator` ... ## User - nginx ... ### 环境探测 发现敏感凭据文件 ... 根据 `/home` 目录下的数据，推测为 `katie` 用户的凭据 ## User - katie ... ### flag - user ... ### 环境探测 ... ### initctl 利用 ... 对这个 `test2` 服务进行下手 ... 两个文件都是可控的，在这里选择控制服务配置文件 ... 然后启动服务 ... 成功执行恶意负载 ## User - root ... ### flag - root

### 3. nmap 信息搜集 (command 3)

PORT STATE SERVICE VERSION 22/tcp open tcpwrapped 80/tcp open tcpwrapped 3306/tcp open tcpwrapped └─$ http get http://{target_ip}/ HTTP/1.1 200 OK Accept-Ranges: bytes Connection: keep-alive Content-Length: 283 Content-Type: text/html Date: Mon, 25 Mar 2024 15:24:15 GMT ETag: "6019d26f-11b" Last-Modified: Tue, 02 Feb 2021 22:30:07 GMT Server: nginx/1.17.4 Issue Tracking Until IT set up the Jira we can configure and use this for issue tracking. Software Issue Tracker Test [+] XML-RPC seems to be Documented artifact: 看看 `/testing` 目录里面有什么 在其中，没有办法直接读取 php 文件，因为会被解析，但是其中的 `wp-config.php.save` 文件就可以直接读取

**Expected:** ## Web service 尝试访问 ... 加入 hosts 记录 ... 经过尝试，数据库没有办法直接连接，此文件提供的凭据也没有办法直接登录 Wordpress 后台。经过在 Wordpress 前台进行搜集，发现用户 `administrator` ... ## User - nginx ... ### 环境探测 发现敏感凭据文件 ... 根据 `/home` 目录下的数据，推测为 `katie` 用户的凭据 ## User - katie ... ### flag - user ... ### 环境探测 ... ### initctl 利用 ... 对这个 `test2` 服务进行下手 ... 两个文件都是可控的，在这里选择控制服务配置文件 ... 然后启动服务 ... 成功执行恶意负载 ## User - root ... ### flag - root

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
