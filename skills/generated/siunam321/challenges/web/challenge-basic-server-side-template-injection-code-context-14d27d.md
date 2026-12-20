---
id: challenge-basic-server-side-template-injection-code-context-14d27d
name: Basic server-side template injection (code context)
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Basic server-side template injection (code context)! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [basic server-side template injection code context, command_injection, unknown, basic, server-side, template, injection, code, context]
tools: [burpsuite, python, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-aa99895f2eba
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Basic server-side template injection (code context)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-aa99895f2eba.json` (`TECH-3FE5A2B27AA6168A`)
**Source validation:** `imported`

## When to use

- Basic server-side template injection (code context)
- command_injection
- Unknown

## Steps

### 1. Exploitation

Home page: First, let's detect is there any Server-Side Template Injection vulnerability. Post comment: Based on my experience, some comments functionality in a web page, it might be using some template engine to render users' comment. Let's try to fuzz that via Burp Suite! Nope. I don't think it's vulnerable to SSTI. Let's login as user wiener: In here, we can pick our preferred name. Let's try to submit it: When we clicked Submit button, it'll send a POST request to /my-account/change-blog-pos

```python
blog-post-author-display = getQueryParameter('blog-post-author-display')
engine.render("Hello {{"+blog-post-author-display+"}}", data)
```

**Expected:** {{trigger_error}} ... {% import os %}{{os.system("cmd_here")}} ... {% import os %}{{os.system("ls")}} {% import os %}{{os.system("rm morale.txt")}}

### 2. Exploitation (command 2)

Home page: First, let's detect is there any Server-Side Template Injection vulnerability. Post comment: Based on my experience, some comments functionality in a web page, it might be using some template engine to render users' comment. Let's try to fuzz that via Burp Suite! Nope. I don't think it's vulnerable to SSTI. Let's login as user wiener: In here, we can pick our preferred name. Let's try to submit it: When we clicked Submit button, it'll send a POST request to /my-account/change-blog-pos Documented artifact: user.name}}-SSTI payload...{{7*7}}

**Expected:** {{trigger_error}} ... {% import os %}{{os.system("cmd_here")}} ... {% import os %}{{os.system("ls")}} {% import os %}{{os.system("rm morale.txt")}}

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
