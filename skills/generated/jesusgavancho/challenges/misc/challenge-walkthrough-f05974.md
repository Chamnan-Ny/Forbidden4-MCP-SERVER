---
id: challenge-walkthrough-f05974
name: Walkthrough (1b4ea4)
description: 1,Recon Page check From http://linkvortex.htb/ghost/#/signin, I found the login page and can also get the version of ghost 5.58 And also, I get the sitemap Very luckily, I found that. In this place, .git/HEAD should be our target. Then we successfully get the .git Dump git repo on dev subdomain with git-dumper. git-dumper http://dev.linkvortex.htb/.git/ ./git-repo-dump Then we can found the admin certification ./git-repo-dump/ghost/core/test/regression/api/admin/authentication.test.js We have known the version of ghost v5.58.0 By searching this version, I found Ghost vulnerable to arbitrary fi
category: misc
triggers: [walkthrough, general, ctf 11]
tools: [ffuf, file, git]
artifacts: [.txt, .xml]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-a7b8c902d455
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-a7b8c902d455.json` (`TECH-6E8DCC8C22BE1330`)
**Source validation:** `imported`

## When to use

- Walkthrough
- general
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT STATE SERVICE VERSION 22/tcp open ssh OpenSSH 8.9p1 Ubuntu 3ubuntu0.10 (Ubuntu Linux; protocol 2.0) | ssh-hostkey: | 256 3e:f8:b9:68:c8:eb:57:0f:cb:0b:47:b9:86:50:83:eb (ECDSA) |_ 256 a2:ea:6e:e1:b6:d7:e7:c5:86:69:ce:ba:05:9e:38:13 (ED25519) 80/tcp open http Apache httpd |_http-title: Did not follow redirect to http://linkvortex.htb/ |_http-server-header: Apache Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: favicon.ico [Status: 200, Size: 15406, Words: 43, Lines: 2, Duration: 104ms] LICENSE [Status: 200, Size: 1065, Words: 149, Lines: 23, Duration: 46ms] robots.txt [Status: 200, Size: 121, Words: 7, Lines: 7, Duration: 39ms] server-status [Status: 403, Size: 199, Words: 14, Lines: 8, Duration: 15ms] sitemap.xml [Status: 200, Size: 527, Words: 6, Lines: 1, Duration: 36ms]

### 3. Documented command 3

Run the documented command 3 and inspect its output. Documented artifact: User-agent: * Sitemap: http://linkvortex.htb/sitemap.xml Disallow: /ghost/ Disallow: /p/ Disallow: /email/ Disallow: /r/

### 4. Documented command 4

Run the documented command 4 and inspect its output. Documented artifact: Copyright (c) 2013-2022 Ghost Foundation Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions: The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software. THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTIO

### 5. Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** dev [Status: 200, Size: 2538, Words: 670, Lines: 116, Duration: 26ms]

### 6. Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** .hta [Status: 403, Size: 199, Words: 14, Lines: 8, Duration: 13ms] .htpasswd [Status: 403, Size: 199, Words: 14, Lines: 8, Duration: 14ms] [Status: 200, Size: 2538, Words: 670, Lines: 116, Duration: 14ms] .git/HEAD [Status: 200, Size: 41, Words: 1, Lines: 2, Duration: 21ms] .htaccess [Status: 403, Size: 199, Words: 14, Lines: 8, Duration: 21ms] cgi-bin/ [Status: 403, Size: 199, Words: 14, Lines: 8, Duration: 13ms] index.html [Status: 200, Size: 2538, Words: 670, Lines: 116, Duration: 13ms] serve

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
