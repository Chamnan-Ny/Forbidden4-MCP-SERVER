---
id: challenge-blog-4b1ea7
name: Blog
description: Billy Joel made a blog on his home computer and has started working on it. It's going to be so awesome! Enumerate this box and find the 2 flags that are hiding on it! Billy has some weird things going on his laptop. Can you maneuver around and get what you need? Or will you fall down the rabbit hole... In order to get the blog to work with AWS, you'll need to add blog.thm to your /etc/hosts file. Credit to Sq00ky for the root privesc idea ;) root.txt <REDACTED_HASH>* user.txt <REDACTED_HASH>* Where was user.txt found? Not where you think! /media/usb* What CMS was Billy using? wordpress* What v
category: web
triggers: [blog, sql_injection, unknown]
tools: [nmap, wget, file, steghide, ltrace, smbclient]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-2cd715b27958
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Blog

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-2cd715b27958.json` (`TECH-D85F62F44FB223AA`)
**Source validation:** `imported`

## When to use

- Blog
- sql_injection
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** ┌──(root㉿kali)-[/home/kali] └─# echo '{target_ip} blog.thm' >> /etc/hosts ┌──(kali㉿kali)-[~] └─$ wpscan --url http://blog.thm --enumerate u _______________________________________________________________ __ _______ _____ \ \ / / __ \ / ____| \ \ /\ / /| |__) | (___ ___ __ _ _ __ ® \ \/ \/ / | ___/ \___ \ / __|/ _` | '_ \ \ /\ / | | ____) | (__| (_| | | | | \/ \/ |_| |_____/ \___|\__,_|_| |_| WordPress Security Scanner by the WPScan Team Version 3.8.22 Sponsored by Automattic - https://automattic

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: view-source:http://blog.thm/ powered-by-wordpress content="WordPress 5.0"

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
