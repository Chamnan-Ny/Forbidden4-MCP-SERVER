---
id: challenge-reflected-xss-in-a-javascript-url-with-some-characters-blocked-7d33d1
name: Reflected XSS in a JavaScript URL with some characters blocked
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Reflected XSS in a JavaScript URL with some characters blocked! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆
category: web
triggers: [reflected xss in a javascript url with some characters block, xss, unknown, reflected, javascript, url, some, characters, blocked]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-e07ef29e1b3f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Reflected XSS in a JavaScript URL with some characters blocked

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-e07ef29e1b3f.json` (`TECH-13BD9DF3069FE0BF`)
**Source validation:** `imported`

## When to use

- Reflected XSS in a JavaScript URL with some characters blocked
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: In the home page, we can view one of those posts: View source page: In the Back to Blog tag link, it's using a JavaScript code, which sends a POST request to /analytics with parameter /post?postId=2. Let's try to inject JavaScript code in /post?postId=2 GET parameter: Hmm... Looks like we first need to bypass the Invalid blog post ID. To do so, I'll try to close the JavaScript URL via ', with HTML encoding: Let's try to inject a XSS payload: However, the parentheses (()) are missing. Documented artifact: window.location = '/')">Back to Blog

**Expected:** &%27;

### 2. Exploitation (command 2)

Home page: In the home page, we can view one of those posts: View source page: In the Back to Blog tag link, it's using a JavaScript code, which sends a POST request to /analytics with parameter /post?postId=2. Let's try to inject JavaScript code in /post?postId=2 GET parameter: Hmm... Looks like we first need to bypass the Invalid blog post ID. To do so, I'll try to close the JavaScript URL via ', with HTML encoding: Let's try to inject a XSS payload: However, the parentheses (()) are missing.

```bash
2&%27},x=x=>{throw/**/onerror=alert,1337},toString=x,window+'',{x:'
```

**Expected:** &%27;

### 3. Exploitation (command 3)

Home page: In the home page, we can view one of those posts: View source page: In the Back to Blog tag link, it's using a JavaScript code, which sends a POST request to /analytics with parameter /post?postId=2. Let's try to inject JavaScript code in /post?postId=2 GET parameter: Hmm... Looks like we first need to bypass the Invalid blog post ID. To do so, I'll try to close the JavaScript URL via ', with HTML encoding: Let's try to inject a XSS payload: However, the parentheses (()) are missing.

```bash
javascript:fetch('/analytics', {method:'post',body:'/post/postId=2'},x=x=>{throw/**/onerror=alert,1337},toString=x,window+'',{x:''}).finally(_ => window.location = '/')
```

**Expected:** &%27;

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
