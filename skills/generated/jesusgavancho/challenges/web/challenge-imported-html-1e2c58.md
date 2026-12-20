---
id: challenge-imported-html-1e2c58
name: Imported HTML (b57745)
description: PORT STATE SERVICE VERSION 53/tcp open domain? 80/tcp open http Apache httpd 2.4.52 ((Win64)) 88/tcp open kerberos-sec Microsoft Windows Kerberos (server time: 2024-03-11 14:05:19Z) 135/tcp open msrpc Microsoft Windows RPC 139/tcp open netbios-ssn Microsoft Windows netbios-ssn 389/tcp open ldap Microsoft Windows Active Directory LDAP (Domain: amzcorp.local0., Site: Default-First-Site-Name) 445/tcp open microsoft-ds? 464/tcp open kpasswd5? 593/tcp open ncacn_http Microsoft Windows RPC over HTTP 1.0 636/tcp open tcpwrapped 2179/tcp open vmrdp? 3268/tcp open ldap Microsoft Windows Active Director
category: web
triggers: [imported html, general, ctf 11, imported, html]
tools: [nmap, python, pwntools]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-ctf11-bc26dd1fc7da
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [crackmapexec]
---
# Imported HTML

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-bc26dd1fc7da.json` (`TECH-8AC1A8BA05C5B605`)
**Source validation:** `imported`

## When to use

- Imported HTML
- general
- CTF 11

## Steps

### 1. First of all

PORT STATE SERVICE VERSION 53/tcp open domain? 80/tcp open http Apache httpd 2.4.52 ((Win64)) 88/tcp open kerberos-sec Microsoft Windows Kerberos (server time: 2024-03-11 14:05:19Z) 135/tcp open msrpc Microsoft Windows RPC 139/tcp open netbios-ssn Microsoft Windows netbios-ssn 389/tcp open ldap Microsoft Windows Active Directory LDAP (Domain: amzcorp.local0., Site: Default-First-Site-Name) 445/tcp open microsoft-ds? 464/tcp open kpasswd5? 593/tcp open ncacn_http Microsoft Windows RPC over HTTP 1

**Expected:** ## Introduction ... ## Early Access 尝试直接通过 ip 地址进行访问 ... 添加以下 hosts 记录 ... 在其中，注意到 ... 那么就可以通过脚本，基于对 uuid 的爆破，来获取到管理员权限的 token 数据 由于我本地环境使用 kali 上的 socks5 来访问环境，所以我的脚本添加了额外的对于代理的处理

### 2. First of all (command 2)

PORT STATE SERVICE VERSION 53/tcp open domain? 80/tcp open http Apache httpd 2.4.52 ((Win64)) 88/tcp open kerberos-sec Microsoft Windows Kerberos (server time: 2024-03-11 14:05:19Z) 135/tcp open msrpc Microsoft Windows RPC 139/tcp open netbios-ssn Microsoft Windows netbios-ssn 389/tcp open ldap Microsoft Windows Active Directory LDAP (Domain: amzcorp.local0., Site: Default-First-Site-Name) 445/tcp open microsoft-ds? 464/tcp open kpasswd5? 593/tcp open ncacn_http Microsoft Windows RPC over HTTP 1

**Expected:** ## Introduction ... ## Early Access 尝试直接通过 ip 地址进行访问 ... 添加以下 hosts 记录 ... 在其中，注意到 ... 那么就可以通过脚本，基于对 uuid 的爆破，来获取到管理员权限的 token 数据 由于我本地环境使用 kali 上的 socks5 来访问环境，所以我的脚本添加了额外的对于代理的处理

### 3. First of all (command 3)

PORT STATE SERVICE VERSION 53/tcp open domain? 80/tcp open http Apache httpd 2.4.52 ((Win64)) 88/tcp open kerberos-sec Microsoft Windows Kerberos (server time: 2024-03-11 14:05:19Z) 135/tcp open msrpc Microsoft Windows RPC 139/tcp open netbios-ssn Microsoft Windows netbios-ssn 389/tcp open ldap Microsoft Windows Active Directory LDAP (Domain: amzcorp.local0., Site: Default-First-Site-Name) 445/tcp open microsoft-ds? 464/tcp open kpasswd5? 593/tcp open ncacn_http Microsoft Windows RPC over HTTP 1 Documented artifact: 再次进行访问 可以尝试创建一个用户 登陆后得到 在页面资源中，看到 `app.js` 使用 JJEncode 进行解码

**Expected:** ## Introduction ... ## Early Access 尝试直接通过 ip 地址进行访问 ... 添加以下 hosts 记录 ... 在其中，注意到 ... 那么就可以通过脚本，基于对 uuid 的爆破，来获取到管理员权限的 token 数据 由于我本地环境使用 kali 上的 socks5 来访问环境，所以我的脚本添加了额外的对于代理的处理

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
