---
id: challenge-reflected-xss-in-canonical-link-tag-8381a7
name: Reflected XSS in canonical link tag
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Reflected XSS in canonical link tag! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [reflected xss in canonical link tag, xss, unknown, reflected, canonical, link, tag]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-7ea24cb690a5
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Reflected XSS in canonical link tag

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-7ea24cb690a5.json` (`TECH-0140F733C1716DFD`)
**Source validation:** `imported`

## When to use

- Reflected XSS in canonical link tag
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: View source page: In here, we can see that there is a tag is using canonical link tag. To exploit it, we can try to inject accesskey attribute with an onclick event: Result: Now press: On Windows: Alt + Shift + x On MacOS: Ctrl + Alt + x On Linux: Alt + x Note: It only works in Chrome browser. Nice! Documented artifact: Reflected XSS in canonical link tag

### 2. Exploitation (command 2)

Home page: View source page: In here, we can see that there is a tag is using canonical link tag. To exploit it, we can try to inject accesskey attribute with an onclick event: Result: Now press: On Windows: Alt + Shift + x On MacOS: Ctrl + Alt + x On Linux: Alt + x Note: It only works in Chrome browser. Nice! Documented artifact: /?'accesskey='x'onclick='alert(document.domain)

### 3. Exploitation (command 3)

Home page: View source page: In here, we can see that there is a tag is using canonical link tag. To exploit it, we can try to inject accesskey attribute with an onclick event: Result: Now press: On Windows: Alt + Shift + x On MacOS: Ctrl + Alt + x On Linux: Alt + x Note: It only works in Chrome browser. Nice!

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
