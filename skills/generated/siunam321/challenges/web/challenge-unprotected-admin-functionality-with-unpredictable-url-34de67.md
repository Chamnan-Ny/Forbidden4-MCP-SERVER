---
id: challenge-unprotected-admin-functionality-with-unpredictable-url-34de67
name: Unprotected admin functionality with unpredictable URL
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Unprotected admin functionality with unpredictable URL! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [unprotected admin functionality with unpredictable url, general, unknown, unprotected, admin, functionality, unpredictable, url]
tools: [curl, file]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-9e42e677e3da
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Unprotected admin functionality with unpredictable URL

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-9e42e677e3da.json` (`TECH-A3DD8D00F5ECB6B5`)
**Source validation:** `imported`

## When to use

- Unprotected admin functionality with unpredictable URL
- general
- Unknown

## Steps

### 1. Exploitation

Home page: In the previous lab, we found an admin panel via robots.txt, let's do the same thing again: Hmm... The file doesn't exist. Let's view the source page: We can see something interesting here: When we click the Home link, it'll run a JavaScript code: If isAdmin is true, it creates a new link with the Admin panel, and the location is: /admin-fnrrou! Armed with above information, we can just go there! Now, we can delete user carlos!!

**Expected:** ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/Access-Control/AC-2] └─# curl https://0a4f006f0487ca37c0a0910b00450047.web-security-academy.net/robots.txt curl: (52) Empty reply from server ... [...] Home| var isAdmin = false; if (isAdmin) { var topLinksTag = document.getElementsByClassName("top-links")[0]; var adminPanelTag = document.createElement('a'); adminPanelTag.setAttribute('href', '/admin-fnrrou'); adminPanelTag.innerText = 'Admin panel'; topLinksTag.append(adminPanelTag); var pTag = document.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
