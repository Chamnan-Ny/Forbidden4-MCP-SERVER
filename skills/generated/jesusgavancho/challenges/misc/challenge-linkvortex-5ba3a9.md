---
id: challenge-linkvortex-5ba3a9
name: LinkVortex
description: 将 linkvortex.htb - {target_ip} 添加到 hosts 记录 同时尝试爆破子域名 一并更新 hosts 记录
category: misc
triggers: [linkvortex, networking, ctf 11]
tools: [nmap, gobuster, python, file, git, docker]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-ctf11-e982dc462838
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# LinkVortex

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-e982dc462838.json` (`TECH-063DFD3CB7474696`)
**Source validation:** `imported`

## When to use

- LinkVortex
- networking
- CTF 11

## Steps

### 1. 信息搜集

将 linkvortex.htb - {target_ip} 添加到 hosts 记录 同时尝试爆破子域名 一并更新 hosts 记录

**Expected:** ┌──(randark ㉿ kali)-[~] └─$ sudo nmap -v --min-rate=2000 -A -p- {target_ip} Nmap scan report for bogon ({target_ip}) Host is up (0.17s latency). Not shown: 65533 closed tcp ports (reset) PORT STATE SERVICE VERSION 22/tcp open ssh OpenSSH 8.9p1 Ubuntu 3ubuntu0.10 (Ubuntu Linux; protocol 2.0) | ssh-hostkey: | 256 3e:f8:b9:68:c8:eb:57:0f:cb:0b:47:b9:86:50:83:eb (ECDSA) |_ 256 a2:ea:6e:e1:b6:d7:e7:c5:86:69:ce:ba:05:9e:38:13 (ED25519) 80/tcp open http Apache httpd | http-methods: |_ Supported Methods

### 2. Port 80 Web Service

尝试直接访问 linkvortex.htb 在页面底部发现 Powered by Ghost 并根据框架指纹，得到版本信息 可以查询到 CVE-2023-40028 Ghost Arbitrary File Read 漏洞信息，但是需要登录凭据 尝试访问 dev.linkvortex.htb 尝试对其进行目录爆破 那么就很明显了，存在有 .git 源码泄露

**Expected:** ┌──(randark ㉿ kali)-[~] └─$ dirsearch -u http://dev.linkvortex.htb/ [08:43:37] 301 - 239B - /.git -> http://dev.linkvortex.htb/.git/ [08:43:37] 200 - 201B - /.git/config [08:43:37] 200 - 73B - /.git/description [08:43:37] 200 - 41B - /.git/HEAD [08:43:37] 200 - 620B - /.git/hooks/ [08:43:37] 200 - 401B - /.git/logs/ [08:43:37] 200 - 240B - /.git/info/exclude [08:43:37] 200 - 557B - /.git/ [08:43:37] 200 - 402B - /.git/info/ [08:43:38] 200 - 393B - /.git/refs/ [08:43:38] 200 - 175B - /.git/logs/H

### 3. Git 敏感信息泄露

尝试将 git 储存库 dump 到本地 在 dump 过程中可以发现，git 储存库存在有大量的数据丢失，最终只获得了以下信息 看一眼 Docker 源码 FROM ghost:5.58.0

```bash
┌──(randark ㉿ kali)-[~/tmp/Hackthebx-LinkVortex]
└─$ python3 ~/tools/GitHack/GitHack.py http://dev.linkvortex.htb/.git/
......
```

### 4. Git 敏感信息泄露 (command 2)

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

## Placeholders to review

`HEAD`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
