---
id: challenge-kierkegaard-9b7f55
name: Kierkegaard
description: 那就是云原生场景了，准备好 kubectl 与靶机服务进行交互 估计是从云原生入手，可能是 k3s 未授权
category: web
triggers: [kierkegaard, general, ctf 11]
tools: [nmap]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-ctf11-c39c6b5b3bc9
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Kierkegaard

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-c39c6b5b3bc9.json` (`TECH-FA6F869705E523F4`)
**Source validation:** `imported`

## When to use

- Kierkegaard
- general
- CTF 11

## Steps

### 1. 信息搜集

web servie 为空 那就是打 k3s server 了

**Expected:** ┌──(randark㉿kali)-[~] └─$ sudo nmap -v --min-rate=2000 -p- {target_ip} PORT STATE SERVICE 21/tcp open ftp 22/tcp open ssh 80/tcp open http 8443/tcp open https-alt (remote) root@htb:/var/www/html# netstat -anopt | grep ":::" tcp6 0 0 :::80 :::* LISTEN 1038/apache2 off (0.00/0/0) tcp6 0 0 :::22 :::* LISTEN 973/sshd: /usr/sbin off (0.00/0/0) tcp6 0 0 :::8443 :::* LISTEN 979/k3s server off (0.00/0/0) ... (remote) root@htb:/var/www/html# ls -lah total 20K drwxrwxrwx 2 admin admin 4.0K Feb 14 2022 . d

### 2. k3s server

那就是云原生场景了，准备好 kubectl 与靶机服务进行交互 估计是从云原生入手，可能是 k3s 未授权

```bash
(remote) root@htb:/var/www/html# /usr/local/bin/k3s --version
k3s version v1.22.6+k3s1 (3228d9cb)
go version go1.16.10
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
