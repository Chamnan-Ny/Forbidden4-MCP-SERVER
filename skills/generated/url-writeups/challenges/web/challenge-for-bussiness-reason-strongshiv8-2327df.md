---
id: challenge-for-bussiness-reason-strongshiv8-2327df
name: For Bussiness Reason | StrongShiv8
description: > Source: https://strongshiv8.github.io/posts/For-Bussiness-Reason/ For Bussiness Reason For Bussiness Reason
category: web
triggers: [for bussiness reason strongshiv8, tryhackme, web, bussiness, reason, strongshiv8]
tools: [curl]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups-2026-12-03-a982724ae438
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# For Bussiness Reason | StrongShiv8

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups-2026-12-03-a982724ae438.json` (`TECH-14676891659C1185`)
**Source validation:** `imported`

## When to use

- For Bussiness Reason | StrongShiv8
- TryHackMe
- web

## Steps

### 1. Description ⤵️ __

This machine is _`For Bussiness Reasons`_ , It is from TryHackMe Platform and categorized as Medium machine . This Machine is based on Pivoting .

**Expected:** Section objective confirmed; continue to the next documented step.

### 2. Port Scan Results ⤵️ __

__ ` 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 | ┌──(kali㉿kali)-[~/Downloads/Tryhackme/For_Bussiness_Reasons] └─$ sudo nmap -sC -sV -p- -T4 -oN Nmap_Result.txt 10.10.61.57 [sudo] password for kali: Starting Nmap 7.94 ( https://nmap.org ) at 2023-11-03 21:22 IST Nmap scan report for 10.10.61.57 Host is up (0.21s latency). Not shown: 65531 filtered tcp ports (no-response) PORT STATE SERVICE VERSION 22/tcp closed ssh 80/tcp open http Apache httpd 2.4.38 ((Debian)) | http-robots.txt: 1 disallowed entry |_/wp-admin/ |_http-generator: WordPress 5.4.2 |_http-title: MilkCo Test/POC site &#8211; Just another WordPress site |_http-server-header: Apache/2.4.38 (Debian) 2377/tcp closed swarm 7946/tcp cl

**Expected:** Section objective confirmed; continue to the next documented step.

### 3. Web Enumeration ⤵️ __

I loaded the port 80 and I got a wordpress site so I immediatly used the WPScan Tool for it → __ ` 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99 100 101 102 103 104 105 106 107 108 109 110 111 112 113 114 115 116 117 118 119 120 121 122 123 124 125 126 127 128 129 130 131 132 133 134 135 136 137 138 139 140 141 142 143 144 145 146 147 148 149 150 | ┌──(kali㉿kali)-[~/Downloads/Tryhackme/For_Bussiness_Reasons] └─$ wpscan --url http://10.10.61.57/ -e u,p,t

**Expected:** Section objective confirmed; continue to the next documented step.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
