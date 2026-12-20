---
id: challenge-stored-xss-into-onclick-event-with-angle-brackets-and-double-quotes-html-encoded-and-single-quotes-and-backslash-escaped-e6a274
name: Stored XSS into onclick event with angle brackets and double quotes HTML-encoded and single quotes and backslash escaped
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Stored XSS into onclick event with angle brackets and double quotes HTML-encoded and single quotes and backslash escaped! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [stored xss into onclick event with angle brackets and double, xss, unknown, stored, onclick, event, angle, brackets, double, quotes]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-8cd118f7c3f3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Stored XSS into onclick event with angle brackets and double quotes HTML-encoded and single quotes and backslash escaped

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-8cd118f7c3f3.json` (`TECH-614894B915859515`)
**Source validation:** `imported`

## When to use

- Stored XSS into onclick event with angle brackets and double quotes HTML-encoded and single quotes and backslash escaped
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: In here, we can view one of those posts: And we can leave some comments. Let's try to inject an XSS payload in the Website field: As you can see, our input is inside the tag's onclick event. Let's try to break out of that JavaScript code: So the result will be: However, our ' is HTML encoded. Let's try to escape that via \: Hmm... It escaped our \ too. Now, when the browser has parsed out the HTML tags and attributes within a response, it will perform HTML-decoding of tag attribute va

```bash
var tracker={track(){}};tracker.track('');
```

### 2. Exploitation (command 2)

Home page: In here, we can view one of those posts: And we can leave some comments. Let's try to inject an XSS payload in the Website field: As you can see, our input is inside the tag's onclick event. Let's try to break out of that JavaScript code: So the result will be: However, our ' is HTML encoded. Let's try to escape that via \: Hmm... It escaped our \ too. Now, when the browser has parsed out the HTML tags and attributes within a response, it will perform HTML-decoding of tag attribute va

```bash
';+alert(document.domain)+';
```

### 3. Exploitation (command 3)

Home page: In here, we can view one of those posts: And we can leave some comments. Let's try to inject an XSS payload in the Website field: As you can see, our input is inside the tag's onclick event. Let's try to break out of that JavaScript code: So the result will be: However, our ' is HTML encoded. Let's try to escape that via \: Hmm... It escaped our \ too. Now, when the browser has parsed out the HTML tags and attributes within a response, it will perform HTML-decoding of tag attribute va

```bash
var tracker={track(){}};tracker.track('';+alert(document.domain)+';');
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
