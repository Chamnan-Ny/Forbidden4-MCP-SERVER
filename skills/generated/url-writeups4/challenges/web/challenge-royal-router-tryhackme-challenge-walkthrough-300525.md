---
id: challenge-royal-router-tryhackme-challenge-walkthrough-300525
name: Royal Router | TryHackMe Challenge Walkthrough 💀
description: > Source: https://medium.com/@nashra432/royal-router-tryhackme-challenge-walkthrough-b52024847430 [Tryhackme](https://medium-com.translate.goog/tag/tryhackme?source=post_page---header_tags--b52024847430------------------------------------------&_x_tr_sl=auto&_x_tr_tl=en&_x_tr_hl=en) [Tryhackme Walkthrough](https://medium-com.translate.goog/tag/tryhackme-walkthrough?source=post_page---header_tags--b52024847430------------------------------------------&_x_tr_sl=auto&_x_tr_tl=en&_x_tr_hl=en) [IoT](https://medium-com.translate.goog/tag/iot?source=post_page---header_tags--b52024847430--------------
category: web
triggers: [royal router tryhackme challenge walkthrough, web, royal, router, tryhackme, challenge, walkthrough]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups4-2026-12-03-54b14d134049
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Royal Router | TryHackMe Challenge Walkthrough 💀

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups4-2026-12-03-54b14d134049.json` (`TECH-8C007A0A2C77AFDC`)
**Source validation:** `imported`

## When to use

- Royal Router | TryHackMe Challenge Walkthrough 💀
- web

## Steps

### 1. Reconnaissance

nmap nmap -sC -sV 10.10.110.22 Starting Nmap 7.95 ( <https://nmap.org> ) at 2025-10-22 13:49 +04 Nmap scan report for 10.10.110.22 Host is up (0.24s latency). Not shown: 996 closed tcp ports (reset) PORT STATE SERVICE VERSION 22/tcp open ssh OpenSSH 8.9p1 Ubuntu 3ubuntu0.13 (Ubuntu Linux; protocol 2.0) | ssh-hostkey: | 256 bb:ef:01:4d:53:7b:1d:0b:89:99:0f:73:1c:73:ea:b3 (ECDSA) |_ 256 b1:4c:c4:7c:b1:44:2e:1b:86:ce:e7:b6:3a:12:9f:41 (ED25519) 23/tcp open telnet? 80/tcp open http DD-WRT milli_httpd |_http-server-header: httpd |_http-title: D-LINK CORPORATION, INC | WIRELESS ROUTER | LOGIN 9999/tcp open abyss? Service Info: OS: Linux; Device: WAP; CPE: cpe:/o:linux:linux_kernel Service detectio

**Expected:** Section objective confirmed.

### 2. Exploitation

I did some research `dir-615 vulnerabilities` I have found an amazing article

**Expected:** Section objective confirmed.

### 3. [Hacking the dlink DIR-615 for fun and no profit Part 3: CVE-2020-10213? Hi. This is another writeup of my hacking the d

Press enter or click to view image in full size Here the article explains there are possible Command Injection on endpoint `do_wps.asp` (`set_sta_enrollee_pin.cgi`) at parameter `set_sta_enrollee_pin` Turn on the burp suite After login → Wireless Settings → Add Wireless device with WPS → Auto click next → u can see the endpoint `do_wps.asp` → enter 12345670 → connect → You will see timer Press enter or click to view image in full size Press enter or click to view image in full size Press enter or click to view image in full size Press enter or click to view image in full size Go to burpsuite and look for end point set_enrollee_pin.cgi and send this to repeater Press enter or click to view im

**Expected:** Section objective confirmed.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
