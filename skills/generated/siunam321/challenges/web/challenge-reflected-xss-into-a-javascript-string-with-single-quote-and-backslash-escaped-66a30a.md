---
id: challenge-reflected-xss-into-a-javascript-string-with-single-quote-and-backslash-escaped-66a30a
name: Reflected XSS into a JavaScript string with single quote and backslash escaped
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Reflected XSS into a JavaScript string with single quote and backslash escaped! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆
category: web
triggers: [reflected xss into a javascript string with single quote and, xss, unknown, reflected, javascript, string, single, quote, backslash, escaped]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-b9313936b6d2
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Reflected XSS into a JavaScript string with single quote and backslash escaped

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-b9313936b6d2.json` (`TECH-AA955237AC4B40CC`)
**Source validation:** `imported`

## When to use

- Reflected XSS into a JavaScript string with single quote and backslash escaped
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: In here, we can see there is a search box. Let's try to search something: As you can see, our input is reflected to the web page. View source page: In here, the searchTerms is inside the document.write JavaScript function's string. Let's try to escape it: However, it escaped ". How about \? Same. Which means we need to use event handlers: Hence the application's JavaScript will be: Let's try it: Nice! Documented artifact: Search var searchTerms = 'test'; document.write('');

### 2. Exploitation (command 2)

Home page: In here, we can see there is a search box. Let's try to search something: As you can see, our input is reflected to the web page. View source page: In here, the searchTerms is inside the document.write JavaScript function's string. Let's try to escape it: However, it escaped ". How about \? Same. Which means we need to use event handlers: Hence the application's JavaScript will be: Let's try it: Nice! Documented artifact: >'+'alert(document.domain)'

### 3. Exploitation (command 3)

Home page: In here, we can see there is a search box. Let's try to search something: As you can see, our input is reflected to the web page. View source page: In here, the searchTerms is inside the document.write JavaScript function's string. Let's try to escape it: However, it escaped ". How about \? Same. Which means we need to use event handlers: Hence the application's JavaScript will be: Let's try it: Nice! Documented artifact:

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
