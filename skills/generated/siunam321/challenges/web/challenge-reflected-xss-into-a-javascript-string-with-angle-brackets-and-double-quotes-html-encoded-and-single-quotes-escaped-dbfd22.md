---
id: challenge-reflected-xss-into-a-javascript-string-with-angle-brackets-and-double-quotes-html-encoded-and-single-quotes-escaped-dbfd22
name: Reflected XSS into a JavaScript string with angle brackets and double quotes HTML-encoded and single quotes escaped
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Reflected XSS into a JavaScript string with angle brackets and double quotes HTML-encoded and single quotes escaped! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [reflected xss into a javascript string with angle brackets a, xss, unknown, reflected, javascript, string, angle, brackets, double, quotes]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-bc217c5ae28e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Reflected XSS into a JavaScript string with angle brackets and double quotes HTML-encoded and single quotes escaped

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-bc217c5ae28e.json` (`TECH-7521527AB13D3EC6`)
**Source validation:** `imported`

## When to use

- Reflected XSS into a JavaScript string with angle brackets and double quotes HTML-encoded and single quotes escaped
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: In here, we can see there is a search box. Let's search something: As you can see, our input is reflected to the web page. View source page: In here, the source (input) is being parsed to the document.write sink. Let's try to inject an XSS payload: As you can see, our <> is HTML encoded. Let's try to break out of the JavaScript code: However, our ' is being escaped. We can try to escape the \: So the result will be: Nice! Documented artifact: Search var searchTerms = 'test'; document.write('');

### 2. Exploitation (command 2)

Home page: In here, we can see there is a search box. Let's search something: As you can see, our input is reflected to the web page. View source page: In here, the source (input) is being parsed to the document.write sink. Let's try to inject an XSS payload: As you can see, our <> is HTML encoded. Let's try to break out of the JavaScript code: However, our ' is being escaped. We can try to escape the \: So the result will be: Nice! Documented artifact:

### 3. Exploitation (command 3)

Home page: In here, we can see there is a search box. Let's search something: As you can see, our input is reflected to the web page. View source page: In here, the source (input) is being parsed to the document.write sink. Let's try to inject an XSS payload: As you can see, our <> is HTML encoded. Let's try to break out of the JavaScript code: However, our ' is being escaped. We can try to escape the \: So the result will be: Nice!

```bash
';alert(document.domain)//
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
