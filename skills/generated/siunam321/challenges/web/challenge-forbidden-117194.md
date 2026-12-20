---
id: challenge-forbidden-117194
name: Forbidden
description: Welcome to my another writeup! In this TryHackMe MD2PDF room, you'll learn: Exploiting PDF generator, SSRF (Server-Side Request Forgery) and more! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [forbidden, xss, tryhackme]
tools: [gobuster, curl, strings, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-0570ca27464c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Forbidden

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-0570ca27464c.json` (`TECH-245D06F8AEF8CF92`)
**Source validation:** `imported`

## When to use

- Forbidden
- xss
- TryHackMe

## Steps

### 1. Service Enumeration

As usual, scan the machine for open ports via rustscan! Rustscan: According to rustscan result, we have 3 ports are opened:

**Expected:** ┌[siunam♥earth]-(~/ctf/thm/ctf/MD2PDF)-[2023.02.13|17:39:52(HKT)] └> export RHOSTS={target_ip} ┌[siunam♥earth]-(~/ctf/thm/ctf/MD2PDF)-[2023.02.13|17:39:58(HKT)] └> rustscan --ulimit 5000 -b 4500 -t 2000 --range 1-65535 $RHOSTS -- -sC -sV -oN rustscan/rustscan.txt [...] PORT STATE SERVICE REASON VERSION 22/tcp open ssh syn-ack OpenSSH 8.2p1 Ubuntu 4ubuntu0.5 (Ubuntu Linux; protocol 2.0) | ssh-hostkey: | 3072 383467947befbc164e461f6f15c5b814 (RSA) | ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABgQDnD7lBp26C

### 2. HTTP on Port 80

Adding a new host to /etc/hosts: Home page: Hmm... Markdown to PDF? View source page: Let's try to convert something: When we clicked the "Convert to PDF" button, it'll send a POST request to /convert, with our Markdown form's data. Then, when it's process finished, it'll open up a pop up window, with a UUID version 1 link and using blob object instance, which is a a file-like object of immutable, raw data. Hmm... I remember NahamSec has a tweet that says 99% of all PDF generators are vulnerable

```bash
┌[siunam♥earth]-(~/ctf/thm/ctf/MD2PDF)-[2023.02.13|17:46:31(HKT)]
└> echo "$RHOSTS md2pdf.thm" | sudo tee -a /etc/hosts
```

**Expected:** [...] [...] ... ┌[siunam♥earth]-(~/ctf/thm/ctf/MD2PDF)-[2023.02.13|18:02:55(HKT)] └> gobuster dir -u http://md2pdf.thm/ -w /usr/share/seclists/Discovery/Web-Content/raft-large-files.txt -t 100 [...] ┌[siunam♥earth]-(~/ctf/thm/ctf/MD2PDF)-[2023.02.13|18:05:00(HKT)] └> gobuster dir -u http://md2pdf.thm/ -w /usr/share/seclists/Discovery/Web-Content/raft-large-directories.txt -t 100 [...] /admin (Status: 403) [Size: 166] /convert (Status: 405) [Size: 178]

### 3. HTTP on Port 80 (command 2)

Adding a new host to /etc/hosts: Home page: Hmm... Markdown to PDF? View source page: Let's try to convert something: When we clicked the "Convert to PDF" button, it'll send a POST request to /convert, with our Markdown form's data. Then, when it's process finished, it'll open up a pop up window, with a UUID version 1 link and using blob object instance, which is a a file-like object of immutable, raw data. Hmm... I remember NahamSec has a tweet that says 99% of all PDF generators are vulnerable

```bash
┌[siunam♥earth]-(~/ctf/thm/ctf/MD2PDF)-[2023.02.13|18:07:18(HKT)]
└> curl -vv http://md2pdf.thm/admin
* Trying {target_ip}:80...
* Connected to md2pdf.thm ({target_ip}) port 80 (#0)
GET /admin HTTP/1.1
Host: md2pdf.thm
User-Agent: curl/7.87.0
Accept: */*
>
* Mark bundle as not supporting multiuse
< HTTP/1.1 403 FORBIDDEN
< Content-Type: text/html; charset=utf-8
< Content-Length: 166
<

HTML PUBLIC "-//W3C//DTD HTML 3.2 Final//EN"

403 Forbidden

This page can only be seen internally (localhost:5000)
```

**Expected:** [...] [...] ... ┌[siunam♥earth]-(~/ctf/thm/ctf/MD2PDF)-[2023.02.13|18:02:55(HKT)] └> gobuster dir -u http://md2pdf.thm/ -w /usr/share/seclists/Discovery/Web-Content/raft-large-files.txt -t 100 [...] ┌[siunam♥earth]-(~/ctf/thm/ctf/MD2PDF)-[2023.02.13|18:05:00(HKT)] └> gobuster dir -u http://md2pdf.thm/ -w /usr/share/seclists/Discovery/Web-Content/raft-large-directories.txt -t 100 [...] /admin (Status: 403) [Size: 166] /convert (Status: 405) [Size: 178]

## Placeholders to review

`MD2PDF`, `HKT`, `RHOSTS`, `GET`, `FORBIDDEN`, `PUBLIC`, `W3C`, `DTD`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
