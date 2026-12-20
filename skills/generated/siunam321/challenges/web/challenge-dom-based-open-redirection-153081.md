---
id: challenge-dom-based-open-redirection-153081
name: DOM-based open redirection
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: DOM-based open redirection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [dom-based open redirection, general, unknown, dom-based, open, redirection]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-e4f046abff5d
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# DOM-based open redirection

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-e4f046abff5d.json` (`TECH-6CB0FA1EF589FEE8`)
**Source validation:** `imported`

## When to use

- DOM-based open redirection
- general
- Unknown

## Steps

### 1. Exploitation

Home page: In the home page, we can view other posts: View source page: As you can see, the "Back to Blog" link has an interesting onclick event. Beautified: Let's break it down: It checks the location object has url=http://anything.com or url=https://anything.com. If it has, then set the location.href attribute's property to http://anything.com or https://anything.com: Armed with above information, it's vulnerable to DOM-based open redirect. To exploit that, we can append the payload as the GET Documented artifact: Back to Blog

### 2. Exploitation (command 2)

Home page: In the home page, we can view other posts: View source page: As you can see, the "Back to Blog" link has an interesting onclick event. Beautified: Let's break it down: It checks the location object has url=http://anything.com or url=https://anything.com. If it has, then set the location.href attribute's property to http://anything.com or https://anything.com: Armed with above information, it's vulnerable to DOM-based open redirect. To exploit that, we can append the payload as the GET

```bash
returnUrl = /url=(https?:\/\/.+)/.exec(location);

if (returnUrl) {
	location.href = returnUrl[1];
} else {
	location.href = "/"
}
```

### 3. Exploitation (command 3)

Home page: In the home page, we can view other posts: View source page: As you can see, the "Back to Blog" link has an interesting onclick event. Beautified: Let's break it down: It checks the location object has url=http://anything.com or url=https://anything.com. If it has, then set the location.href attribute's property to http://anything.com or https://anything.com: Armed with above information, it's vulnerable to DOM-based open redirect. To exploit that, we can append the payload as the GET

```bash
/post?postId=7&url=https://exploit-0abd007e03655508c0bc0e3d01ea0028.exploit-server.net/
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
