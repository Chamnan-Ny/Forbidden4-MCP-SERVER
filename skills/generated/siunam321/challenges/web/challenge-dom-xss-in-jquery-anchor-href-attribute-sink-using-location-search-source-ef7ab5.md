---
id: challenge-dom-xss-in-jquery-anchor-href-attribute-sink-using-location-search-source-ef7ab5
name: DOM XSS in jQuery anchor href attribute sink using location.search source
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: DOM XSS in jQuery anchor href attribute sink using location.search source! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [dom xss in jquery anchor href attribute sink using location., xss, unknown, dom, jquery, anchor, href, attribute, sink, location.search]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-25166eafd7ab
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# DOM XSS in jQuery anchor href attribute sink using location.search source

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-25166eafd7ab.json` (`TECH-6489672370E05691`)
**Source validation:** `imported`

## When to use

- DOM XSS in jQuery anchor href attribute sink using location.search source
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: Feedback page: View source page: In here, we see the form uses the jQuery library's $ selector function to find an anchor element, and changes its href attribute using data from location.search, which is the GET parameter returnPath. Now, in jQuery, the attr() function can change the attributes of DOM elements. If data is read from a user-controlled source like the URL, then passed to the attr() function, then it may be possible to manipulate the value sent to cause XSS. To injection Documented artifact: Home| Submit feedback| Submit feedback Name: Email: Subject: Message: Submit feedback Back

**Expected:** we see the form uses the jQuery library's $ selector function to find an anchor element, and changes its href attribute using data from location.

### 2. Exploitation (command 2)

Home page: Feedback page: View source page: In here, we see the form uses the jQuery library's $ selector function to find an anchor element, and changes its href attribute using data from location.search, which is the GET parameter returnPath. Now, in jQuery, the attr() function can change the attributes of DOM elements. If data is read from a user-controlled source like the URL, then passed to the attr() function, then it may be possible to manipulate the value sent to cause XSS. To injection

```bash
javascript:alert(document.cookie)
```

**Expected:** we see the form uses the jQuery library's $ selector function to find an anchor element, and changes its href attribute using data from location.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
