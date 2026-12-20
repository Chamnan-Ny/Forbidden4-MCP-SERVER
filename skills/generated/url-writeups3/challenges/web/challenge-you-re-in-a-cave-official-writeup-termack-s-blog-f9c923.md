---
id: challenge-you-re-in-a-cave-official-writeup-termack-s-blog-f9c923
name: You’re in a cave official Writeup | Termack’s blog
description: > Source: https://termack.github.io/thm_writeups/inacave # Termack's blog Here i'll post writeups i make for tryhackme rooms and maybe other things in the future Check me up on: [Github](https://github.com/Termack) , [Tryhackme](https://tryhackme.com/p/Termack) * * * Project maintained by [Termack](https://github.com/Termack) Hosted on GitHub Pages — Theme by [mattgraham](https://twitter.com/mattgraham) # You’re in a cave official Writeup
category: web
triggers: [you re in a cave official writeup termack s blog, web, cave, official, writeup, termack, blog]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups3-2026-12-03-ed14db3e4a64
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# You’re in a cave official Writeup | Termack’s blog

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups3-2026-12-03-ed14db3e4a64.json` (`TECH-6FDDF4E424BC96C3`)
**Source validation:** `imported`

## When to use

- You’re in a cave official Writeup | Termack’s blog
- web

## Steps

### 1. Enumeration

First we’ll start scanning ports with nmap. PORT STATE SERVICE VERSION 80/tcp open http Apache httpd 2.4.41 ((Ubuntu)) | http-methods: |_ Supported Methods: GET HEAD POST OPTIONS |_http-server-header: Apache/2.4.41 (Ubuntu) |_http-title: Document 2222/tcp open ssh OpenSSH 8.2p1 Ubuntu 4ubuntu0.1 (Ubuntu Linux; protocol 2.0) 3333/tcp open dec-notes? Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel Okay, there’s ssh running on port 2222, a http server on port 80 and a weird service running on port 3333. Let’s take a look at this service running on port 3333. When we connect to it we receive this: You find yourself in a cave, what do you do? If we try to write some things it says that no

**Expected:** Section objective confirmed.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
