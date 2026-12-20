# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8AC1A8BA05C5B605`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/fortresses/AWS/Tutorial/tut3/index.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/fortresses/AWS/Tutorial/tut3/index.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

PORT STATE SERVICE VERSION 53/tcp open domain? 80/tcp open http Apache httpd 2.4.52 ((Win64)) 88/tcp open kerberos-sec Microsoft Windows Kerberos (server time: 2024-03-11 14:05:19Z) 135/tcp open msrpc Microsoft Windows RPC 139/tcp open netbios-ssn Microsoft Windows netbios-ssn 389/tcp open ldap Microsoft Windows Active Directory LDAP (Domain: amzcorp.local0., Site: Default-First-Site-Name) 445/tcp open microsoft-ds? 464/tcp open kpasswd5? 593/tcp open ncacn_http Microsoft Windows RPC over HTTP 1.0 636/tcp open tcpwrapped 2179/tcp open vmrdp? 3268/tcp open ldap Microsoft Windows Active Directory LDAP (Domain: amzcorp.local0., Site: Default-First-Site-Name) 3269/tcp open tcpwrapped 5985/tcp op

## Concept

PORT STATE SERVICE VERSION 53/tcp open domain? 80/tcp open http Apache httpd 2.4.52 ((Win64)) 88/tcp open kerberos-sec Microsoft Windows Kerberos (server time: 2024-03-11 14:05:19Z) 135/tcp open msrpc Microsoft Windows RPC 139/tcp open netbios-ssn Microsoft Windows netbios-ssn 389/tcp open ldap Microsoft Windows Active Directory LDAP (Domain: amzcorp.local0., Site: Default-First-Site-Name) 445/tcp open microsoft-ds? 464/tcp open kpasswd5? 593/tcp open ncacn_http Microsoft Windows RPC over HTTP 1.0 636/tcp open tcpwrapped 2179/tcp open vmrdp? 3268/tcp open ldap Microsoft Windows Active Directory LDAP (Domain: amzcorp.local0., Site: Default-First-Site-Name) 3269/tcp open tcpwrapped 5985/tcp op

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- First of all
- First of all (command 2)
- First of all (command 3)

## Tools

nmap, python, pwntools, crackmapexec

## Phases

### analysis: First of all

PORT STATE SERVICE VERSION 53/tcp open domain? 80/tcp open http Apache httpd 2.4.52 ((Win64)) 88/tcp open kerberos-sec Microsoft Windows Kerberos (server time: 2024-03-11 14:05:19Z) 135/tcp open msrpc Microsoft Windows RPC 139/tcp open netbios-ssn Microsoft Windows netbios-ssn 389/tcp open ldap Microsoft Windows Active Directory LDAP (Domain: amzcorp.local0., Site: Default-First-Site-Name) 445/tcp open microsoft-ds? 464/tcp open kpasswd5? 593/tcp open ncacn_http Microsoft Windows RPC over HTTP 1

**Expected:** ## Introduction
...
## Early Access

尝试直接通过 ip 地址进行访问
...
添加以下 hosts 记录
...
在其中，注意到
...
那么就可以通过脚本，基于对 uuid 的爆破，来获取到管理员权限的 token 数据

由于我本地环境使用 kali 上的 socks5 来访问环境，所以我的脚本添加了额外的对于代理的处理

### analysis: First of all (command 2)

PORT STATE SERVICE VERSION 53/tcp open domain? 80/tcp open http Apache httpd 2.4.52 ((Win64)) 88/tcp open kerberos-sec Microsoft Windows Kerberos (server time: 2024-03-11 14:05:19Z) 135/tcp open msrpc Microsoft Windows RPC 139/tcp open netbios-ssn Microsoft Windows netbios-ssn 389/tcp open ldap Microsoft Windows Active Directory LDAP (Domain: amzcorp.local0., Site: Default-First-Site-Name) 445/tcp open microsoft-ds? 464/tcp open kpasswd5? 593/tcp open ncacn_http Microsoft Windows RPC over HTTP 1

**Expected:** ## Introduction
...
## Early Access

尝试直接通过 ip 地址进行访问
...
添加以下 hosts 记录
...
在其中，注意到
...
那么就可以通过脚本，基于对 uuid 的爆破，来获取到管理员权限的 token 数据

由于我本地环境使用 kali 上的 socks5 来访问环境，所以我的脚本添加了额外的对于代理的处理

### analysis: First of all (command 3)

PORT STATE SERVICE VERSION 53/tcp open domain? 80/tcp open http Apache httpd 2.4.52 ((Win64)) 88/tcp open kerberos-sec Microsoft Windows Kerberos (server time: 2024-03-11 14:05:19Z) 135/tcp open msrpc Microsoft Windows RPC 139/tcp open netbios-ssn Microsoft Windows netbios-ssn 389/tcp open ldap Microsoft Windows Active Directory LDAP (Domain: amzcorp.local0., Site: Default-First-Site-Name) 445/tcp open microsoft-ds? 464/tcp open kpasswd5? 593/tcp open ncacn_http Microsoft Windows RPC over HTTP 1

Documented artifact:
再次进行访问

可以尝试创建一个用户

登陆后得到

在页面资源中，看到 `app.js`

使用 JJEncode 进行解码

**Expected:** ## Introduction
...
## Early Access

尝试直接通过 ip 地址进行访问
...
添加以下 hosts 记录
...
在其中，注意到
...
那么就可以通过脚本，基于对 uuid 的爆破，来获取到管理员权限的 token 数据

由于我本地环境使用 kali 上的 socks5 来访问环境，所以我的脚本添加了额外的对于代理的处理

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/fortresses/AWS/Tutorial/tut3/index.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/fortresses/AWS/Tutorial/tut3/index.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
