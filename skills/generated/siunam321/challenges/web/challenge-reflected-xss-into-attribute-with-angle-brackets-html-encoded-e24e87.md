---
id: challenge-reflected-xss-into-attribute-with-angle-brackets-html-encoded-e24e87
name: Reflected XSS into attribute with angle brackets HTML-encoded
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Reflected XSS into attribute with angle brackets HTML-encoded! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [reflected xss into attribute with angle brackets html-encode, xss, unknown, reflected, attribute, angle, brackets, html-encoded]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-5dba1087b422
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Reflected XSS into attribute with angle brackets HTML-encoded

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-5dba1087b422.json` (`TECH-38CE48085FFDAE3E`)
**Source validation:** `imported`

## When to use

- Reflected XSS into attribute with angle brackets HTML-encoded
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: In here, we can see there is a search box. Let's search something: As you can see, our input is reflected to the web page. Let's try to inject an XSS payload: View souce page: Hmm... The angle brackets were HTML encoded! To bypass that, we can use event handler: The above payload creates an onfocus event that will execute JavaScript when the element receives the focus, and also adds the autofocus attribute to try to trigger the onfocus event automatically without any user interaction. Documented artifact: alert(document.domain)

### 2. Exploitation (command 2)

Home page: In here, we can see there is a search box. Let's search something: As you can see, our input is reflected to the web page. Let's try to inject an XSS payload: View souce page: Hmm... The angle brackets were HTML encoded! To bypass that, we can use event handler: The above payload creates an onfocus event that will execute JavaScript when the element receives the focus, and also adds the autofocus attribute to try to trigger the onfocus event automatically without any user interaction. Documented artifact: 0 search results for '&lt;script&gt;alert(document.domain)&lt;/script&gt;'

### 3. Exploitation (command 3)

Home page: In here, we can see there is a search box. Let's search something: As you can see, our input is reflected to the web page. Let's try to inject an XSS payload: View souce page: Hmm... The angle brackets were HTML encoded! To bypass that, we can use event handler: The above payload creates an onfocus event that will execute JavaScript when the element receives the focus, and also adds the autofocus attribute to try to trigger the onfocus event automatically without any user interaction. Documented artifact: " autofocus onfocus=alert(document.domain) closeme="

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
