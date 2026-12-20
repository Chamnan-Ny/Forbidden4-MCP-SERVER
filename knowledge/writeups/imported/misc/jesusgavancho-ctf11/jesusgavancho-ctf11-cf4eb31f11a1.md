# Mist

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8781C9F8E22A59E5`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/unclasified/Mist/index.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/unclasified/Mist/index.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** CTF 11
**Difficulty:** medium

## Description

Nmap scan report for {target_ip} Host is up (0.33s latency). Not shown: 65534 filtered tcp ports (no-response) PORT STATE SERVICE VERSION 80/tcp open http Apache httpd 2.4.52 ((Win64) OpenSSL/1.1.1m PHP/8.1.1) [22:57:55] 200 - 4KB - /admin.php [22:57:55] 200 - 4KB - /Admin.php [22:58:42] 200 - 2KB - /cgi-bin/printenv.pl [22:58:55] 301 - 333B - /data -> http://{target_ip}/data/ [22:58:55] 200 - 48B - /data/ [22:59:00] 301 - 333B - /docs -> http://{target_ip}/docs/ [22:59:00] 200 - 2KB - /docs/ [22:59:21] 301 - 335B - /images -> http://{target_ip}/images/ [22:59:21] 200 - 771B - /images/ [22:59:23] 403 - 300B - /index.php::$DATA [22:59:24] 200 - 4KB - /install.php [22:59:24] 200 - 4KB - /insta

## Concept

Nmap scan report for {target_ip} Host is up (0.33s latency). Not shown: 65534 filtered tcp ports (no-response) PORT STATE SERVICE VERSION 80/tcp open http Apache httpd 2.4.52 ((Win64) OpenSSL/1.1.1m PHP/8.1.1) [22:57:55] 200 - 4KB - /admin.php [22:57:55] 200 - 4KB - /Admin.php [22:58:42] 200 - 2KB - /cgi-bin/printenv.pl [22:58:55] 301 - 333B - /data -> http://{target_ip}/data/ [22:58:55] 200 - 48B - /data/ [22:59:00] 301 - 333B - /docs -> http://{target_ip}/docs/ [22:59:00] 200 - 2KB - /docs/ [22:59:21] 301 - 335B - /images -> http://{target_ip}/images/ [22:59:21] 200 - 771B - /images/ [22:59:23] 403 - 300B - /index.php::$DATA [22:59:24] 200 - 4KB - /install.php [22:59:24] 200 - 4KB - /insta

## Objective

Reproduce the documented solution for Mist and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- nmap 信息搜集
- nmap 信息搜集 (command 2)
- nmap 信息搜集 (command 3)

## Tools

nmap, curl, python, file, openssl

## Phases

### analysis: nmap 信息搜集

Nmap scan report for {target_ip} Host is up (0.33s latency). Not shown: 65534 filtered tcp ports (no-response) PORT STATE SERVICE VERSION 80/tcp open http Apache httpd 2.4.52 ((Win64) OpenSSL/1.1.1m PHP/8.1.1) [22:57:55] 200 - 4KB - /admin.php [22:57:55] 200 - 4KB - /Admin.php [22:58:42] 200 - 2KB - /cgi-bin/printenv.pl [22:58:55] 301 - 333B - /data -> http://{target_ip}/data/ [22:58:55] 200 - 48B - /data/ [22:59:00] 301 - 333B - /docs -> http://{target_ip}/docs/ [22:59:00] 200 - 2KB - /docs/ [2

Documented artifact:
## web service

尝试直接访问

根据页面，可以得知是由 [pluck](https://github.com/pluck-cms/pluck) 框架搭建的

尝试进行目录爆破

**Expected:** 在大马的窗口中执行
...
本地启动监听
...
就可以收到回连的 shell
...
## User - MS01\svc_web

直接上 PEASS-ng 脚本，以下为有价值信息
...
### 环境探测

发现一个文件夹 `C:\Common Applications`
...
可能存在其他用户点击的可能性，部署一个负载，并创建恶意快捷方式

生成载荷
...
投放
...
开启监听
...
创建恶意快捷方式
...
等待片刻之后，收到回连的shell
...
## User - MIST\Brandon.Keywarp

TODO 未完成

### analysis: nmap 信息搜集 (command 2)

Nmap scan report for {target_ip} Host is up (0.33s latency). Not shown: 65534 filtered tcp ports (no-response) PORT STATE SERVICE VERSION 80/tcp open http Apache httpd 2.4.52 ((Win64) OpenSSL/1.1.1m PHP/8.1.1) [22:57:55] 200 - 4KB - /admin.php [22:57:55] 200 - 4KB - /Admin.php [22:58:42] 200 - 2KB - /cgi-bin/printenv.pl [22:58:55] 301 - 333B - /data -> http://{target_ip}/data/ [22:58:55] 200 - 48B - /data/ [22:59:00] 301 - 333B - /docs -> http://{target_ip}/docs/ [22:59:00] 200 - 2KB - /docs/ [2

Documented artifact:
根据其原代码，可以定位到网站的配置文件目录 `/data/settings/`

注意到网站首页的 url 结构 `http://{target_ip}/?file=mist` 之后，以及存在漏洞 [Pluck CMS 4.7 - Multiple Local File Inclusion / File Disclosure Vulnerabilities](https://www.exploit-db.com/exploits/36129) 怀疑可能存在任意文件读取，尝试利用

**Expected:** 在大马的窗口中执行
...
本地启动监听
...
就可以收到回连的 shell
...
## User - MS01\svc_web

直接上 PEASS-ng 脚本，以下为有价值信息
...
### 环境探测

发现一个文件夹 `C:\Common Applications`
...
可能存在其他用户点击的可能性，部署一个负载，并创建恶意快捷方式

生成载荷
...
投放
...
开启监听
...
创建恶意快捷方式
...
等待片刻之后，收到回连的shell
...
## User - MIST\Brandon.Keywarp

TODO 未完成

### analysis: nmap 信息搜集 (command 3)

Nmap scan report for {target_ip} Host is up (0.33s latency). Not shown: 65534 filtered tcp ports (no-response) PORT STATE SERVICE VERSION 80/tcp open http Apache httpd 2.4.52 ((Win64) OpenSSL/1.1.1m PHP/8.1.1) [22:57:55] 200 - 4KB - /admin.php [22:57:55] 200 - 4KB - /Admin.php [22:58:42] 200 - 2KB - /cgi-bin/printenv.pl [22:58:55] 301 - 333B - /data -> http://{target_ip}/data/ [22:58:55] 200 - 48B - /data/ [22:59:00] 301 - 333B - /docs -> http://{target_ip}/docs/ [22:59:00] 200 - 2KB - /docs/ [2

Documented artifact:
直接使用 [crackstation.net](https://crackstation.net/) 进行破解

|                               Hash                               |  Type  |  Result   |
| :--------------------------------------------------------------: | :----: | :-------: |
| c81dde783f9543114ecd9fa14e8440a2a868bfe0bacdf14d29fce0605c09d5a2 |        |           |
| bcd2028d0d7a3fa805573d074faa15d6361f44aec9a6efe18b754b3c265ce81e | sha512 | lexypoo97 |

得到用户密码

**Expected:** 在大马的窗口中执行
...
本地启动监听
...
就可以收到回连的 shell
...
## User - MS01\svc_web

直接上 PEASS-ng 脚本，以下为有价值信息
...
### 环境探测

发现一个文件夹 `C:\Common Applications`
...
可能存在其他用户点击的可能性，部署一个负载，并创建恶意快捷方式

生成载荷
...
投放
...
开启监听
...
创建恶意快捷方式
...
等待片刻之后，收到回连的shell
...
## User - MIST\Brandon.Keywarp

TODO 未完成

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/unclasified/Mist/index.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/unclasified/Mist/index.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
