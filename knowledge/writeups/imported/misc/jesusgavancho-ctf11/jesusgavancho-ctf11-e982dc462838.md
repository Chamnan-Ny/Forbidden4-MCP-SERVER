# LinkVortex

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-063DFD3CB7474696`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/unclasified/LinkVortex/index.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/unclasified/LinkVortex/index.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** CTF 11
**Difficulty:** easy

## Description

将 linkvortex.htb - {target_ip} 添加到 hosts 记录 同时尝试爆破子域名 一并更新 hosts 记录

## Concept

将 linkvortex.htb - {target_ip} 添加到 hosts 记录 同时尝试爆破子域名 一并更新 hosts 记录

## Objective

Reproduce the documented solution for LinkVortex and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 信息搜集
- Port 80 Web Service
- Git 敏感信息泄露
- Git 敏感信息泄露 (command 2)

## Tools

nmap, gobuster, python, file, git, docker

## Phases

### analysis: 信息搜集

将 linkvortex.htb - {target_ip} 添加到 hosts 记录 同时尝试爆破子域名 一并更新 hosts 记录

**Expected:** ┌──(randark ㉿ kali)-[~]
└─$ sudo nmap -v --min-rate=2000 -A -p- {target_ip}
Nmap scan report for bogon ({target_ip})
Host is up (0.17s latency).
Not shown: 65533 closed tcp ports (reset)
PORT   STATE SERVICE VERSION
22/tcp open  ssh     OpenSSH 8.9p1 Ubuntu 3ubuntu0.10 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey:
|   256 3e:f8:b9:68:c8:eb:57:0f:cb:0b:47:b9:86:50:83:eb (ECDSA)
|_  256 a2:ea:6e:e1:b6:d7:e7:c5:86:69:ce:ba:05:9e:38:13 (ED25519)
80/tcp open  http    Apache httpd
| http-methods:
|_  Supported Methods: GET HEAD POST OPTIONS
|_http-server-header: Apache
|_http-title: Did not follow redirect to http://linkvortex.htb/
Device type: general purpose
Running: Linux 4.X|5.X
OS CPE: cpe:/o:linux:linux_kernel:4 cpe:/o:linux:linux_kernel:5
OS details: Linux 4.15 - 5.19
Uptime guess: 40.922 days (since Tue Feb 25 10:23:39 2025)
Network Distance: 2 hops
TCP Sequence Prediction: Difficulty=262 (Good luck!)
IP ID Sequence Generation: All zeros
Service Info: OS: Linux; CPE: cpe:/o:linux:linux
...
┌──(randark ㉿ kali)-[~]
└─$ gobuster vhost -w /usr/share/wordlists/seclists/Discovery/DNS/subdomains-top1million-5000.txt -t 200 --append-domain -u http://linkvortex.htb/
========================

### analysis: Port 80 Web Service

尝试直接访问 linkvortex.htb 在页面底部发现 Powered by Ghost 并根据框架指纹，得到版本信息 可以查询到 CVE-2023-40028 Ghost Arbitrary File Read 漏洞信息，但是需要登录凭据 尝试访问 dev.linkvortex.htb 尝试对其进行目录爆破 那么就很明显了，存在有 .git 源码泄露

**Expected:** ┌──(randark ㉿ kali)-[~]
└─$ dirsearch -u http://dev.linkvortex.htb/
[08:43:37] 301 -  239B  - /.git  ->  http://dev.linkvortex.htb/.git/
[08:43:37] 200 -  201B  - /.git/config
[08:43:37] 200 -   73B  - /.git/description
[08:43:37] 200 -   41B  - /.git/HEAD
[08:43:37] 200 -  620B  - /.git/hooks/
[08:43:37] 200 -  401B  - /.git/logs/
[08:43:37] 200 -  240B  - /.git/info/exclude
[08:43:37] 200 -  557B  - /.git/
[08:43:37] 200 -  402B  - /.git/info/
[08:43:38] 200 -  393B  - /.git/refs/
[08:43:38] 200 -  175B  - /.git/logs/HEAD
[08:43:38] 200 -  418B  - /.git/objects/
[08:43:38] 200 -  147B  - /.git/packed-refs
[08:43:38] 301 -  249B  - /.git/refs/tags  ->  http://dev.linkvortex.htb/.git/refs/tags/
[08:43:38] 200 -  691KB - /.git/index

### analysis: Git 敏感信息泄露

尝试将 git 储存库 dump 到本地 在 dump 过程中可以发现，git 储存库存在有大量的数据丢失，最终只获得了以下信息 看一眼 Docker 源码 FROM ghost:5.58.0

```bash
┌──(randark ㉿ kali)-[~/tmp/Hackthebx-LinkVortex]
└─$ python3 ~/tools/GitHack/GitHack.py http://dev.linkvortex.htb/.git/
......
```

### analysis: Git 敏感信息泄露 (command 2)

尝试将 git 储存库 dump 到本地 在 dump 过程中可以发现，git 储存库存在有大量的数据丢失，最终只获得了以下信息 看一眼 Docker 源码 FROM ghost:5.58.0

```bash
┌──(randark ㉿ kali)-[~/tmp/Hackthebx-LinkVortex]
└─$ tree -a
.
├── dev.linkvortex.htb
│   ├── Dockerfile.ghost
│   └── ghost
│       └── core
│           └── test
│               └── regression
│                   └── api
│                       └── admin
│                           └── authentication.test.js
├── .git
│   ├── config
│   ├── description
│   ├── HEAD
│   ├── index
│   ├── info
│   ├── logs
│   │   ├── HEAD
│   │   └── refs
│   │       ├── heads
│   │       └── remotes
│   ├── objects
│   │   ├── 29
│   │   ├── Fo
│   │   ├── HT
│   │   ├── info
│   │   ├── No
│   │   ├── pack
│   │   ├── re
│   │   └── UR
│   ├── packed-refs
│   └── refs
│       ├── heads
│       ├── remotes
│       └── tags
└── index

27 directories, 9 files
```

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/unclasified/LinkVortex/index.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/unclasified/LinkVortex/index.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
