---
id: challenge-reflected-xss-into-a-javascript-string-with-angle-brackets-html-encoded-74e49d
name: Reflected XSS into a JavaScript string with angle brackets HTML encoded
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Reflected XSS into a JavaScript string with angle brackets HTML encoded! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆
category: web
triggers: [reflected xss into a javascript string with angle brackets h, xss, unknown, reflected, javascript, string, angle, brackets, html, encoded]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-156110e39488
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Reflected XSS into a JavaScript string with angle brackets HTML encoded

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-156110e39488.json` (`TECH-881A2BFA2F8F952B`)
**Source validation:** `imported`

## When to use

- Reflected XSS into a JavaScript string with angle brackets HTML encoded
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: In here, we can there is a search box. Let's search something: As you can see, our input is reflected to the web page. Let's try to inject a JavaScript code that calls function alert(): View source page: In here, we can see that our <> were HTML encoded. Also, our input is being parsed to the document.write. Let's try to break that JavaScript string: View source page: Hmm... Looks like we can't use <>'". To breaking out of a string literal, we can use: The '; is to end the string and Documented artifact: alert(document.domain)

### 2. Exploitation (command 2)

Home page: In here, we can there is a search box. Let's search something: As you can see, our input is reflected to the web page. Let's try to inject a JavaScript code that calls function alert(): View source page: In here, we can see that our <> were HTML encoded. Also, our input is being parsed to the document.write. Let's try to break that JavaScript string: View source page: Hmm... Looks like we can't use <>'". To breaking out of a string literal, we can use: The '; is to end the string and Documented artifact: 0 search results for '&lt;script&gt;alert(document.domain)&lt;/script&gt;' Search var searchTerms = '&lt;script&gt;alert(document.domain)&lt;/script&gt;'; document.write('');

### 3. Exploitation (command 3)

Home page: In here, we can there is a search box. Let's search something: As you can see, our input is reflected to the web page. Let's try to inject a JavaScript code that calls function alert(): View source page: In here, we can see that our <> were HTML encoded. Also, our input is being parsed to the document.write. Let's try to break that JavaScript string: View source page: Hmm... Looks like we can't use <>'". To breaking out of a string literal, we can use: The '; is to end the string and Documented artifact: '" onload=alert(document.domain) close="

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
