# Spectra

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B47C86EC7E0F526D`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/unclasified/Spectra/index.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/unclasified/Spectra/index.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** easy

## Description

PORT STATE SERVICE VERSION 22/tcp open tcpwrapped 80/tcp open tcpwrapped 3306/tcp open tcpwrapped └─$ http get http://{target_ip}/ HTTP/1.1 200 OK Accept-Ranges: bytes Connection: keep-alive Content-Length: 283 Content-Type: text/html Date: Mon, 25 Mar 2024 15:24:15 GMT ETag: "6019d26f-11b" Last-Modified: Tue, 02 Feb 2021 22:30:07 GMT Server: nginx/1.17.4 Issue Tracking Until IT set up the Jira we can configure and use this for issue tracking. Software Issue Tracker Test [+] XML-RPC seems to be enabled: http://spectra.htb/main/xmlrpc.php [+] WordPress readme found: http://spectra.htb/main/readme.html [+] The external WP-Cron seems to be enabled: http://spectra.htb/main/wp-cron.php [+] WordP

## Concept

PORT STATE SERVICE VERSION 22/tcp open tcpwrapped 80/tcp open tcpwrapped 3306/tcp open tcpwrapped └─$ http get http://{target_ip}/ HTTP/1.1 200 OK Accept-Ranges: bytes Connection: keep-alive Content-Length: 283 Content-Type: text/html Date: Mon, 25 Mar 2024 15:24:15 GMT ETag: "6019d26f-11b" Last-Modified: Tue, 02 Feb 2021 22:30:07 GMT Server: nginx/1.17.4 Issue Tracking Until IT set up the Jira we can configure and use this for issue tracking. Software Issue Tracker Test [+] XML-RPC seems to be enabled: http://spectra.htb/main/xmlrpc.php [+] WordPress readme found: http://spectra.htb/main/readme.html [+] The external WP-Cron seems to be enabled: http://spectra.htb/main/wp-cron.php [+] WordP

## Objective

Reproduce the documented solution for Spectra and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- nmap 信息搜集
- nmap 信息搜集 (command 2)
- nmap 信息搜集 (command 3)

## Tools

nmap, python, file

## Phases

### analysis: nmap 信息搜集

PORT STATE SERVICE VERSION 22/tcp open tcpwrapped 80/tcp open tcpwrapped 3306/tcp open tcpwrapped └─$ http get http://{target_ip}/ HTTP/1.1 200 OK Accept-Ranges: bytes Connection: keep-alive Content-Length: 283 Content-Type: text/html Date: Mon, 25 Mar 2024 15:24:15 GMT ETag: "6019d26f-11b" Last-Modified: Tue, 02 Feb 2021 22:30:07 GMT Server: nginx/1.17.4 Issue Tracking Until IT set up the Jira we can configure and use this for issue tracking. Software Issue Tracker Test [+] XML-RPC seems to be

Documented artifact:
然后继续访问 `http://spectra.htb/main/`

### Wordpress 漏扫

一眼 Wordpress 框架，上扫描器看看

**Expected:** ## Web service

尝试访问
...
加入 hosts 记录
...
经过尝试，数据库没有办法直接连接，此文件提供的凭据也没有办法直接登录 Wordpress 后台。经过在 Wordpress 前台进行搜集，发现用户 `administrator`
...
## User - nginx
...
### 环境探测

发现敏感凭据文件
...
根据 `/home` 目录下的数据，推测为 `katie` 用户的凭据

## User - katie
...
### flag - user
...
### 环境探测
...
### initctl 利用
...
对这个 `test2` 服务进行下手
...
两个文件都是可控的，在这里选择控制服务配置文件
...
然后启动服务
...
成功执行恶意负载

## User - root
...
### flag - root

### analysis: nmap 信息搜集 (command 2)

PORT STATE SERVICE VERSION 22/tcp open tcpwrapped 80/tcp open tcpwrapped 3306/tcp open tcpwrapped └─$ http get http://{target_ip}/ HTTP/1.1 200 OK Accept-Ranges: bytes Connection: keep-alive Content-Length: 283 Content-Type: text/html Date: Mon, 25 Mar 2024 15:24:15 GMT ETag: "6019d26f-11b" Last-Modified: Tue, 02 Feb 2021 22:30:07 GMT Server: nginx/1.17.4 Issue Tracking Until IT set up the Jira we can configure and use this for issue tracking. Software Issue Tracker Test [+] XML-RPC seems to be

Documented artifact:
没有发现有价值信息

### 目录爆破

尝试目录扫描

**Expected:** ## Web service

尝试访问
...
加入 hosts 记录
...
经过尝试，数据库没有办法直接连接，此文件提供的凭据也没有办法直接登录 Wordpress 后台。经过在 Wordpress 前台进行搜集，发现用户 `administrator`
...
## User - nginx
...
### 环境探测

发现敏感凭据文件
...
根据 `/home` 目录下的数据，推测为 `katie` 用户的凭据

## User - katie
...
### flag - user
...
### 环境探测
...
### initctl 利用
...
对这个 `test2` 服务进行下手
...
两个文件都是可控的，在这里选择控制服务配置文件
...
然后启动服务
...
成功执行恶意负载

## User - root
...
### flag - root

### analysis: nmap 信息搜集 (command 3)

PORT STATE SERVICE VERSION 22/tcp open tcpwrapped 80/tcp open tcpwrapped 3306/tcp open tcpwrapped └─$ http get http://{target_ip}/ HTTP/1.1 200 OK Accept-Ranges: bytes Connection: keep-alive Content-Length: 283 Content-Type: text/html Date: Mon, 25 Mar 2024 15:24:15 GMT ETag: "6019d26f-11b" Last-Modified: Tue, 02 Feb 2021 22:30:07 GMT Server: nginx/1.17.4 Issue Tracking Until IT set up the Jira we can configure and use this for issue tracking. Software Issue Tracker Test [+] XML-RPC seems to be

Documented artifact:
看看 `/testing` 目录里面有什么

在其中，没有办法直接读取 php 文件，因为会被解析，但是其中的 `wp-config.php.save` 文件就可以直接读取

**Expected:** ## Web service

尝试访问
...
加入 hosts 记录
...
经过尝试，数据库没有办法直接连接，此文件提供的凭据也没有办法直接登录 Wordpress 后台。经过在 Wordpress 前台进行搜集，发现用户 `administrator`
...
## User - nginx
...
### 环境探测

发现敏感凭据文件
...
根据 `/home` 目录下的数据，推测为 `katie` 用户的凭据

## User - katie
...
### flag - user
...
### 环境探测
...
### initctl 利用
...
对这个 `test2` 服务进行下手
...
两个文件都是可控的，在这里选择控制服务配置文件
...
然后启动服务
...
成功执行恶意负载

## User - root
...
### flag - root

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/unclasified/Spectra/index.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/unclasified/Spectra/index.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
