# Kierkegaard

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FA6F869705E523F4`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Battlegrounds/Kierkegaard.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Battlegrounds/Kierkegaard.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

那就是云原生场景了，准备好 kubectl 与靶机服务进行交互 估计是从云原生入手，可能是 k3s 未授权

## Concept

那就是云原生场景了，准备好 kubectl 与靶机服务进行交互 估计是从云原生入手，可能是 k3s 未授权

## Objective

Reproduce the documented solution for Kierkegaard and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 信息搜集
- k3s server

## Tools

nmap

## Phases

### analysis: 信息搜集

web servie 为空 那就是打 k3s server 了

**Expected:** ┌──(randark㉿kali)-[~]
└─$ sudo nmap -v --min-rate=2000 -p- {target_ip}
PORT     STATE SERVICE
21/tcp   open  ftp
22/tcp   open  ssh
80/tcp   open  http
8443/tcp open  https-alt

(remote) root@htb:/var/www/html# netstat -anopt | grep ":::"
tcp6       0      0 :::80                   :::*                    LISTEN      1038/apache2         off (0.00/0/0)
tcp6       0      0 :::22                   :::*                    LISTEN      973/sshd: /usr/sbin  off (0.00/0/0)
tcp6       0      0 :::8443                 :::*                    LISTEN      979/k3s server       off (0.00/0/0)
...
(remote) root@htb:/var/www/html# ls -lah
total 20K
drwxrwxrwx 2 admin admin 4.0K Feb 14  2022 .
drwxr-xr-x 3 root  root  4.0K Feb 14  2022 ..
-rw-r--r-- 1 root  root   11K Feb 14  2022 index.html

### analysis: k3s server

那就是云原生场景了，准备好 kubectl 与靶机服务进行交互 估计是从云原生入手，可能是 k3s 未授权

```bash
(remote) root@htb:/var/www/html# /usr/local/bin/k3s --version
k3s version v1.22.6+k3s1 (3228d9cb)
go version go1.16.10
```

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Battlegrounds/Kierkegaard.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Battlegrounds/Kierkegaard.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
