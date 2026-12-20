---
id: challenge-reflected-xss-into-a-template-literal-with-angle-brackets-single-double-quotes-backslash-and-backticks-unicode-escaped-d38b13
name: Reflected XSS into a template literal with angle brackets, single, double quotes, backslash and backticks Unicode-escaped
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Reflected XSS into a template literal with angle brackets, single, double quotes, backslash and backticks Unicode-escaped! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [reflected xss into a template literal with angle brackets si, xss, unknown, reflected, template, literal, angle, brackets, single, double]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-e6c0a27ed955
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Reflected XSS into a template literal with angle brackets, single, double quotes, backslash and backticks Unicode-escaped

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-e6c0a27ed955.json` (`TECH-F77CCB11C9BEFA93`)
**Source validation:** `imported`

## When to use

- Reflected XSS into a template literal with angle brackets, single, double quotes, backslash and backticks Unicode-escaped
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: In here, we can see there is a search box. Let's search something: As you can see, our input is reflected in the web page. View source page: In here, the innerText sink is equal to message, which is a JavaScript template literal. Literals are string literals that allow embedded JavaScript expressions. The embedded expressions are evaluated and are normally concatenated into the surrounding text. Template literals are encapsulated in backticks instead of normal quotation marks, and emb Documented artifact: var message = `0 search results for 'test'`; document.getElementById('searchMessage').innerText = message;

### 2. Exploitation (command 2)

Home page: In here, we can see there is a search box. Let's search something: As you can see, our input is reflected in the web page. View source page: In here, the innerText sink is equal to message, which is a JavaScript template literal. Literals are string literals that allow embedded JavaScript expressions. The embedded expressions are evaluated and are normally concatenated into the surrounding text. Template literals are encapsulated in backticks instead of normal quotation marks, and emb

```bash
${alert(document.domain)}
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
