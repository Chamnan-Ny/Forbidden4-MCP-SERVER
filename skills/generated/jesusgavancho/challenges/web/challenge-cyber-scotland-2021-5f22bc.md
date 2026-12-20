---
id: challenge-cyber-scotland-2021-5f22bc
name: Cyber Scotland 2021
description: Follow along tutorials for Scottish Cyberweek Demos
category: web
triggers: [cyber scotland 2021, general, cyber scotland 2021.md, cyber, scotland]
tools: [python, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-b106a4c1f95e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Cyber Scotland 2021

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-b106a4c1f95e.json` (`TECH-6D0B5253C8A22575`)
**Source validation:** `imported`

## When to use

- Cyber Scotland 2021
- general
- Cyber Scotland 2021.md

## Steps

### 1. **Using TryHackMe**

Start Machine TryHackMe TryHackMe is a cybersecurity training company which allows you to deploy vulnerable machines in the cloud. There are a huge range of "rooms" (pages on the site which contain teaching content and/or a challenge) already on the site; however, it is also possible to create private content for a specific use, which is what we've built for you here! ﻿Deployable Machines One of the biggest strengths of TryHackMe is the ability to upload and deploy vulnerable machines in the clo Documented artifact: root@ip-10-10-245-241:~# echo "{target_ip} repairshop.sbrc" >> /etc/hosts root@ip-10-10-245-241:~# echo "127.0.0.1 fonts.googleapis.com" >> /etc/hosts root@ip-10-10-245-241:~# tail /etc/hosts 127.0.0.1 localhost {target_ip} tryhackme.lan tryhackme # The following lines are desirable for IPv6 capable hosts ::1 localhost ip6-localhost ip6-loopback ff02::1 ip6-allnodes ff02::2 ip6-allrouters {target_ip} repairshop.sbrc 127.0.0.1 fonts.googleapis.com

### 2. **Social Engineering Toolkit**

Now that you understand the basics of TryHackMe it's time for us to do some hacking of our own. This task will demonstrate how attackers can impersonate legitimate services in order to steal customers' personal information. Often hackers will create fake emails pretending to be a bank or online retailer asking users to click on a link and log into their account. The link will lead to a website that looks just like the genuine one but it's actually a fake, owned by the hacker and used to simply t

**Expected:** root@ip-10-10-245-241:~# whoami root root@ip-10-10-245-241:~# cat /etc/setoolkit/set.config ################################################################################################## ################################################################################################## ## ## ## The following config file will allow you to customize settings within ## ## the Social-Engineer Toolkit. The lines that do not have comment code ## ## ("#") are the fields you want to toy with. They ar

### 3. **Wordpress Hacking**

Wordpress is an easy-to-use Content Management System (CMS) which has been used to build a vast number of websites world-wide. Unfortunately, it can be relatively easy to hack if out of date or configured incorrectly. There are three main things which can lead to the compromise of a Wordpress site: Human Error: There is a common saying in hacker circles:- "The weakest link is the human link". This is very often the case. For example, if a site administrator happens to have a weak password then t

**Expected:** root@ip-10-10-245-241:/etc/setoolkit# wpscan --url http://repairshop.sbrc --no-update -e u _______________________________________________________________ __ _______ _____ \ \ / / __ \ / ____| \ \ /\ / /| |__) | (___ ___ __ _ _ __ ® \ \/ \/ / | ___/ \___ \ / __|/ _` | '_ \ \ /\ / | | ____) | (__| (_| | | | | \/ \/ |_| |_____/ \___|\__,_|_| |_| WordPress Security Scanner by the WPScan Team Version 3.8.7 Sponsored by Automattic - https://automattic.com/ @_WPScan_, @ethicalhack3r, @erwan_lr, @firef

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
